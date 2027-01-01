---
title: 2025年Solar应急响应公益月赛-9月 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/solar-9
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- writeup
summary: Wireshark 有点像陇剑杯的那道webshell，但其实想复杂了 常规蚁剑流量 12345 123456 123456789
license: 版权归原作者所有
content_hash: sha256:2ce21a97648a1736fe5ae9faaa62b1f52ad37cbad48b4ed099169438aabfbd76
---

> **原文标题**：2025年Solar应急响应公益月赛-9月 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/solar-9>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Wireshark

有点像陇剑杯的那道webshell，但其实想复杂了

常规蚁剑流量

![image-20250927171159503](https://oss.n0o0b.com/img/202509271711618.png)

![image-20250927100438258](https://oss.n0o0b.com/img/202509271004423.png)

```
12345
123456
123456789
test1
password
12345678
zinch
g_czechout
asdf
qwerty
1234567890
1234567
Aa123456.
iloveyou
1234
abc123
111111
123123
dubsmash
test
princess
qwertyuiop
sunshine
BvtTest123
11111
ashley
00000
000000
password1
monkey
livetest
55555
soccer
charlie
asdfghjkl
654321
family
michael
123321
football
baseball
q1w2e3r4t5y6
nicole
jessica
purple
shadow
hannah
chocolate
michelle
daniel
maggie
qwerty123
hello
112233
jordan
tigger
666666
987654321
superman
12345678910
summer
1q2w3e4r5t
fitness
bailey
zxcvbnm
fuckyou
121212
buster
butterfly
dragon
jennifer
amanda
justin
cookie
basketball
shopping
pepper
joshua
hunter
ginger
matthew
abcd1234
taylor
samantha
whatever
andrew
1qaz2wsx3edc
thomas
jasmine
animoto
madison
0987654321
54321
flower
Password
maria
babygirl
lovely
sophie
Chegg123
```

到这，告诉你其实上面都没用

下面全是哥斯拉流量，php-eval-xor-base64，pass直接可以解出密钥

![image-20250927111155134](https://oss.n0o0b.com/img/202509271111291.png)

解出实际执行的命令（另一个参数传入的）

![image-20250927111353928](https://oss.n0o0b.com/img/202509271113012.png)

解密回显

![image-20250927111108632](https://oss.n0o0b.com/img/202509271111684.png)

## RE

ai一把嗦

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# decrypt_flag.py
# 用法: python decrypt_flag.py FLAG.ENC > FLAG.TXT

import sys
from pathlib import Path

def u16le(b, offset=0):
    return b[offset] | (b[offset+1] << 8)

def to_u16le(v):
    return bytes([v & 0xFF, (v >> 8) & 0xFF])

def decrypt_file(enc_path: Path) -> bytes:
    data = enc_path.read_bytes()
    if len(data) < 10:
        raise ValueError("文件太短，非预期格式")
    if data[:7] != b"ZX_LOCK":
        raise ValueError("前缀不是 ZX_LOCK，可能不是目标文件")
    parity = data[7]  # 0 或 1
    di = u16le(data, 8)
    cipher = data[10:]
    if len(cipher) % 2 != 0:
        raise ValueError("密文长度应为偶数")
    out = bytearray()
    # 每个 16-bit 字对应一个 key: di + 0xFADE * (j+1)
    WORD_INC = 0xFADE
    num_words = len(cipher) // 2
    for j in range(num_words):
        offset = j * 2
        cw = u16le(cipher, offset)
        key = (di + WORD_INC * (j + 1)) & 0xFFFF
        pw = cw ^ key
        out.append(pw & 0xFF)
        out.append((pw >> 8) & 0xFF)
    # 如果 parity == 1，说明原始字节数是奇数，最后多出的一个填充字节需删除
    if parity == 1:
        # 原始长度 = len(out) - 1
        out = out[:-1]
    return bytes(out)

def main():
    if len(sys.argv) != 2:
        print("用法: python decrypt_flag.py FLAG.ENC", file=sys.stderr)
        sys.exit(2)
    p = Path(sys.argv[1])
    if not p.exists():
        print("文件不存在:", p, file=sys.stderr)
        sys.exit(2)
    try:
        plain = decrypt_file(p)
    except Exception as e:
        print("解密失败:", e, file=sys.stderr)
        sys.exit(1)
    # 输出到 stdout（可重定向保存）
    sys.stdout.buffer.write(plain)

if __name__ == "__main__":
    main()
```

flag{D0s_L0ck3r_WitH_n4Nd_ExpRs!|solarsec_202509}

## 特洛伊挖矿木马事件排查

> 你是一名初级安全工程师，运维团队报告，公司的一台核心开发服务器（Ubuntu 22.04 LTS）出现CPU使用率异常飙高告警及安全设备检出外联挖矿事件。现在，你需要登录该服务器，排查并处置这一安全事件，并最终找出问题的根源。账号：root，密码：P@ssw0rd

### 1

> 任务名称：提交挖矿文件的绝对路径
>
> 任务分数：100.00
>
> 任务类型：静态Flag
>
> 提交挖矿文件的绝对路径，最终以flag{/xxx/xxx}格式提交

/tmp/kworkerds

![image-20250927112730022](https://oss.n0o0b.com/img/202509271127064.png)

### 2

> 任务名称：提交挖矿文件的外联IP与端口
>
> 任务分数：100.00
>
> 任务类型：静态Flag
>
> 提交挖矿文件的外联的IP与端口，最终以flag{ip:port}格式提交

104.21.6.99:10235

![image-20250927113026049](https://oss.n0o0b.com/img/202509271130101.png)

### 3

> 任务名称：守护进程脚本的绝对路径
>
> 任务分数：100.00
>
> 任务类型：静态Flag
>
> 停止挖矿进程并尝试删除挖矿程序，根据异常判断，提交守护进程脚本的绝对路径，最终以flag{/xxx/xxx/xxx/xxx}提交

![image-20250927121006302](https://oss.n0o0b.com/img/202509271210444.png)

### 4

> 任务名称：异常处理
>
> 任务分数：100.00
>
> 任务类型：静态Flag
>
> 根据出现的异常及守护进程脚本，继续排查，以人为本，使用环境内浏览器访问：<http://chat.internal-dev.net:8081> 获取可疑网址，最终以flag{<http://www.example.com>}格式提交

![image-20250927121647939](https://oss.n0o0b.com/img/202509271216035.png)

flag{<http://www.superlog-pro.com>}

### 5

> 任务名称：分析病毒文件
>
> 任务分数：100.00
>
> 任务类型：静态Flag
>
> 分析病毒文件，提交其感染的所有程序，最终以flag{md5(/usr/bin/whoai,/usr/bin/ls,/usr/bin/top)}进行提交，顺序需以病毒文件中为准

ls -altr

![image-20250927122417615](https://oss.n0o0b.com/img/202509271224672.png)

![image-20250927145551125](https://oss.n0o0b.com/img/202509271455221.png)

![image-20250927145450064](https://oss.n0o0b.com/img/202509271454128.png)

下载查看字符串

![image-20250927165115326](https://oss.n0o0b.com/img/202509271651419.png)

### 6

> 任务名称：修复系统并恢复文件完整性
>
> 任务分数：100.00
>
> 任务类型：静态Flag
>
> 修复系统并恢复文件完整性：已知所有程序被感染，当前系统属于断网状态，所以作者贴心的在/deb_final目录下存放了对应程序的deb包，请尝试恢复所有程序，恢复完毕后在/var/flag/1文件获取flag

![image-20250927162647524](https://oss.n0o0b.com/img/202509271626598.png)

### 7

> 任务名称：最终清理
>
> 任务分数：100.00
>
> 任务类型：静态Flag
>
> 最终清理：删除挖矿程序、删除计划任务及守护进程及清除相关进程，等待片刻在/var/flag/2获取flag

```
rm /usr/bin/.0guardian
kill 307
rm /etc/cron.d/0guardian
rm /tmp/kword*
cat /var/flag/1
```

flag{081ce3688c6cd6e2946125081381087c}
