---
title: 强网杯青少赛
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/b5d3
published_at: '2025-12-21'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 'WEB：web1： 打开题目发现传参的方法不对（上图）： bp抓包改成POST传参直接传个1，拿到flag（上图）： web02:代码审计： 访问文件并传参： 拿到flag： MISC1：misc1：首先拼接四张二维码： 接着解码:
  拿到flag： misc2:打开文件发现文件头为gif： 更改文件后缀，用工具拆分：...'
license: 版权归原作者所有
content_hash: sha256:1af4a5f9a64bbfcb600d262cb403a7a00d34f0262fd49a20d9730ac7b6e9d6d5
---

> **原文标题**：强网杯青少赛
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/b5d3>
> **发布日期**：2025-12-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# **WEB：**

## web1：

![](./images/01.webp)

**打开题目发现传参的方法不对（上图）：**

![](./images/02.webp)

**bp抓包改成POST传参直接传个1，拿到flag（上图）：**

## **web02:**

代码审计：

![](./images/03.webp)

**访问文件并传参：**

![](./images/04.webp)

**拿到flag：**

![](./images/05.webp)

# **MISC1：**

## misc1：

**首先拼接四张二维码：**

![](./images/06.webp)

**接着解码:**

![](./images/07.webp)

**拿到flag：**

![](./images/08.webp)

## misc2:

**打开文件发现文件头为gif：**

![](./images/09.png)

**更改文件后缀，用工具拆分：**

![](./images/10.webp)

**拿到flag：**

![](./images/11.webp)

# REVERSE

### 1.EnterGame

![](./images/12.webp)

经过查位数之后，我们打开这个之后，发现有个cha20加密，输入是s，s2是密文（以为是s1和s2比较），点开加密看看

![](./images/13.webp)

判断出加密后的密文是s1

这个发现chacha20_block的参数都是已知量，后面又是一个异或，直接使用对称试试，随便输入参数

![](./images/14.webp)

![](./images/15.webp)

然后直接运行到加密后的值点开S1值

![](./images/16.webp)

### 2.apk

这个题卡很久的原因就是不知道系统库这个定义是什么，

![](./images/17.webp)

看到这个很明显的native层逆向，，直接ida反编译.so文件

![](./images/18.webp)

这里必须得注意看逻辑，就是那个v16进行一个rc4加密加上DES加密，

![](./images/19.webp)

其实点进去这个RC4之后发现都系统函数，所以一定要注意，两个加密的密钥都是flagflag，最终进行异或再比较。

```python
from Crypto.Cipher import ARC4, DES

# 密钥（必须是16位）
key = b'flagflag'

# 要加密的数据
data = b"\x61\x34\x63\x33\x66\x38\x39\x32\x37\x64\x39\x62\x38\x65\x36\x64\x36\x65\x34\x38\x33\x66\x61\x32\x63\x64\x30\x31\x39\x33\x62\x30\x61\x36\x65\x32\x66\x31\x39\x63\x38\x62\x34\x37\x64\x35\x61\x38\x66\x33\x63\x37\x61\x39\x31\x65\x38\x64\x34\x62\x39\x66\x36\x37"

# 创建ARC4对象并进行加密
cipher = ARC4.new(key)
RC4_res = cipher.encrypt(data)

print("Encrypted data:", len(RC4_res))
cipher = DES.new(key, DES.MODE_ECB)
DES_data = cipher.encrypt(RC4_res)
print("Encrypted data:", len(list(DES_data)))

res= [0x1E, 0x58, 0x81, 0x79, 0x1A, 0xD9, 0x62, 0xF4, 0xE3, 0x9E, 0xA7, 0xA6, 0xA9, 0x01, 0x00, 0x78, 0xA6, 0x2D, 0xC6, 0xF3, 0xC8, 0x1F, 0x14, 0x47, 0x95, 0x4F, 0xF1, 0xCB, 0xA1, 0xBE, 0xD0, 0xAF, 0x93, 0xAF, 0x33, 0x81, 0x50, 0xAB, 0xDD, 0x89, 0xE2, 0x8E]
res_key1 = list(DES_data)
res_key0 = 0x21

# print("res_key1:", hex(ord('l')^res_key0^res_key1[1]))
index = 0
flag = ""
while index < 42:
    for char in range(32, 127):
        if char^res_key0^res_key1[index] == res[index]:
            # print("get char:", chr(char))
            flag += chr(char)
            index += 1
            break
print("flag:", flag)
```

# Crypto

### 1.Classics

下载并打开文件

![](./images/20.webp)

网上找一个CiberChef

![](./images/21.webp)

倒回解密

![](./images/22.webp)

Encod改为Decode

To改为From

### 2.AES

打开之后发现就是一个AES加密，这里可以点开这个key和IV，明文是那个hello，Bob！

![](./images/23.webp)

![](./images/24.webp)

![](./images/25.webp)

![](./images/26.webp)

直接在线加密就可以了。
