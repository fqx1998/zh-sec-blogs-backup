---
title: 2025年Solar应急响应公益月赛-5月
author: butt3rf1y
blog_name: (｡･ω･｡)Welcome~
blog_url: https://buutt3rf1y.github.io/
source_url: https://buutt3rf1y.github.io/2025/06/06/2025%E5%B9%B4Solar%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94%E5%85%AC%E7%9B%8A%E6%9C%88%E8%B5%9B-5%E6%9C%88
published_at: '2025-06-06'
archived_at: '2027-01-02'
category: 07-blueteam-defense
tags:
- 应急响应
summary: 开源项目打开 ConsoleApplication2.vcxproj 文件 丢入CyberChef 解密 1$target = "LHDh1x1zdIiVS+a5qYJrBPb0ixqHTxd+uJ/3tckUdOqG+mn113E=";$k="FixedKey123!";$d=[System.Text.Encodin...
license: 版权归原作者所有
content_hash: sha256:b560848325047804cd7084325c4d82cbc80dedd4cd54a2694219d88c7f7bd0af
---

> **原文标题**：2025年Solar应急响应公益月赛-5月
> **作者 / 博客**：butt3rf1y（[(｡･ω･｡)Welcome~](https://buutt3rf1y.github.io/)）
> **原文链接**：<https://buutt3rf1y.github.io/2025/06/06/2025%E5%B9%B4Solar%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94%E5%85%AC%E7%9B%8A%E6%9C%88%E8%B5%9B-5%E6%9C%88>
> **发布日期**：2025-06-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 开源项目

打开 ConsoleApplication2.vcxproj 文件

![image-20250531150015351](https://img.dkdun.cn/v1/2025/12/807cc719c562c9b7.png)

丢入CyberChef 解密

![image-20250531150828101](https://img.dkdun.cn/v1/2025/12/daac402461fa3e11.png)

```shell
$target = "LHDh1x1zdIiVS+a5qYJrBPb0ixqHTxd+uJ/3tckUdOqG+mn113E=";$k="FixedKey123!";$d=[System.Text.Encoding]::UTF8.GetBytes((Read-Host "输入字符串"));$s=0..255;$j=0;0..255|%{$j=($j+$s[$_]+[byte]$k[$_%$k.Length])%256;$s[$_],$s[$j]=$s[$j],$s[$_]};$i=$j=0;$r=@();$d|%{$i=($i+1)%256;$j=($j+$s[$i])%256;$s[$i],$s[$j]=$s[$j],$s[$i];$r+=$_-bxor$s[($s[$i]+$s[$j])%256]}; [System.Convert]::ToBase64String($r) -eq $target
```

简单 base64 和 RC4 加密，解密脚本

```python
import base64

def rc4(data: bytes, key: bytes) -> bytes:
    S = list(range(256))
    j = 0
    out = []

    # KSA
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    # PRGA
    i = j = 0
    for byte in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        K = S[(S[i] + S[j]) % 256]
        out.append(byte ^ K)

    return bytes(out)

target_base64 = "LHDh1x1zdIiVS+a5qYJrBPb0ixqHTxd+uJ/3tckUdOqG+mn113E="
ciphertext = base64.b64decode(target_base64)
key = b"FixedKey123!"

plaintext = rc4(ciphertext, key)

try:
    print("解密结果（UTF-8）:", plaintext.decode("utf-8"))
except UnicodeDecodeError:
    print("解密失败，原文可能不是 UTF-8。原始内容为（十六进制）:")
    print(plaintext.hex())
```

拿到 flag

```dust
flag{rqweripqwe[rqwe[rjqw[eprjqweprij}
```

# 系统每天晚上系统都会卡卡的帮小明找到问题出在了那？

```sqf
题目描述
flag为配置名称（无空格）
flag{xxxxx}
```

查看计划任务发现每天晚上都会触发

![image-20250531112655794](./images/01.webp)

```dust
flag{sqlbackingup}
```

# 攻击者使用什么漏洞获取了服务器的配置文件？

```avrasm
题目描述
某某文化有限公司的运维小王刚刚搭建服务器发现cpu莫名的异常的升高请你帮助小王排查一下服务器
pass:Ngy@667788
flag格式为：flag{CVE-2020-12345}
```

搜索 CrushFTPCVE 找到 [CVE-2025-31161](https://nvd.nist.gov/vuln/detail/CVE-2025-31161)

```apache
flag{CVE-2025-31161}
```

# 恶意域名是什么？

执行脚本直接挖矿

![image-20250531111921005](https://img.dkdun.cn/v1/2025/12/33375800b1fac575.png)

发现域名

![image-20250531111724214](https://img.dkdun.cn/v1/2025/12/2e2eb3c0763e74de.png)

```stylus
flag{b.oracleservice.top}
```

# 疑似是什么组织发动的攻击？

根据的 b.oracleservice.top 域名找到相关信息：8220 组织

![](https://img.dkdun.cn/v1/2025/12/3d2816f2bfe6a47b.png)

```apache
flag{8220Gang}
```

# 攻击者C2服务器IP是什么？

查看日志，发现下载了 ps 文件

![image-20250531171445456](https://img.dkdun.cn/v1/2025/12/ef504118092a3efa.png)

然后找到 IP

![image-20250531172207174](./images/02.webp)

```apache
flag{156.238.230.57}
```
