---
title: 御网杯 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/ywbCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 御网杯 2025 CTF Misc 题目 writeup，涉及 XOR 爆破、binwalk 提取与压缩包密码爆破、LSB 隐写、EXIF 信息提取、十进制转换、Base64/Base58 解码、文件格式篡改与解压技巧。
license: 版权归原作者所有
content_hash: sha256:a5950439e1c883fd6d71d5392aa4ef04e6e703ce0128f1cb35245a0fbed60385
---

> **原文标题**：御网杯 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/ywbCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Misc

## ez_xor

写一个Python脚本爆破 XOR 加密的谜题 ，找出以 `flag{` 开头的明文内容

python

```python
1def xor_decrypt(ciphertext_bytes, key):
2    return bytes(b ^ key for b in ciphertext_bytes)
3
4def is_printable_ascii(data):
5    try:
6        decoded = data.decode('ascii')
7        return all(32 <= c <= 126 for c in data)
8    except Exception:
9        return False
10
11def find_flag(ciphertext_hex):
12    ciphertext_bytes = bytes.fromhex(ciphertext_hex.replace('-', ''))
13
14    for key in range(256):
15        decrypted = xor_decrypt(ciphertext_bytes, key)
16
17        if is_printable_ascii(decrypted):
18            text = decrypted.decode('ascii')
19            if 'flag{' in text:
20                print(f"[+] Key found: {hex(key)}")
21                print(f"Decrypted text: {text}")
22                return text
23    print("[-] No valid flag found.")
24    return None
25
26ciphertext = "5f-55-58-5e-42-71-7a-6d-7f-48-4e-5c-78-6a-7d-08-0e-0a-44"
27find_flag(ciphertext)
```

![ywbCTF2025-1](./images/01.webp)

flag

```
🚩flag{HCTFqweASD173}
```

## 光隙中的寄生密钥

使用 binwalk 提取文件中的内容

![ywbCTF2025-2](./images/02.webp)

爆破得到压缩包密码 `9864`

![ywbCTF2025-3](./images/03.webp)

解压得到 `5a6d78685a337452647a4d685254643057535231535634346231413066513d3d`

![ywbCTF2025-4](./images/04.webp)

将数据转换为 16 进制并转成字符

![ywbCTF2025-5](./images/05.webp)

最后进行 Base64 解码

![ywbCTF2025-6](./images/06.webp)

flag

```
🚩flag{Qw3!E7tY$uI^8oP4}
```

## 被折叠的显影图纸

![ywbCTF2025-7](./images/07.webp)

010 editor 打开直接搜就是了

flag

```
🚩flag{0ff!ce_3asy_cr@ck3d}
```

## ez_picture

`15.png` LSB 隐写拿到压缩包解压密码 `999999999`

![ywbCTF2025-8](./images/08.webp)

解压后的图片 `1.jpg` 在 exif 找到 `Image XPSubject`

![ywbCTF2025-9](./images/09.webp)

base64 解密拿到 flag

![ywbCTF2025-10](./images/10.webp)

flag

```
🚩flag{HNCTFmZ5bM1ZYAi7}
```

## easy_misc

十进制转字符 -> base64解码 -> rot13

[From Decimal, From Base64, From Base58 - CyberChef](https://gchq.github.io/CyberChef/#recipe=From_Decimal('Space',false)From_Base64('A-Za-z0-9%2B/%3D',true,false)From_Base58('123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz',false))

![ywbCTF2025-11](./images/11.webp)

flag

```
🚩flag{HNCTF2ypZRYzFeH6U}
```

## 套娃

附件第一步 `套娃.xlsx` 改为 `套娃.zip` 然后解压

解压得到 `套娃.txt` ，然后还是改成 `.zip`

![ywbCTF2025-12](./images/12.webp)

发现这是 Word 文档的特征，于是后缀改成 `.docx`

![ywbCTF2025-13](./images/13.webp)

flag 被改成白色了

flag

```
🚩flag{HNCTF0hZFXnNia}
```
