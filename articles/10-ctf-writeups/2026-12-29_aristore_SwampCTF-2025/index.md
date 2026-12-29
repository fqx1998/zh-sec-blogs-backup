---
title: SwampCTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/SwampCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: SwampCTF 2025 解题记录涵盖图片隐写、EXIF 坐标提取、Windows GPP 组策略 AES 密码解密、SMB 流量分析及 NTLMv2 哈希破解、Access 锁定文件分析、磁盘镜像删除文档恢复等技术与挑战。
license: 版权归原作者所有
content_hash: sha256:77686876e3910824056fc541c9584d4158f768af8f2812bb62f93a30e6ba7160
---

> **原文标题**：SwampCTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/SwampCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[SwampCTF 2025](https://ctf.swampctf.com/)
>
> 比赛时间：29 Mar 2025 05:00 CST - 31 Mar 2025 05:00 CST
>
> 复现的题目用🔁标注

# Misc

## Pretty Picture: Double Exposure

### Challenge

> Pretty Picture: Double Exposure
>
> Hidden in the bits below, an image wait’s to be shown.

![SwampCTF2025-1](./images/01.webp)

### Solution

![SwampCTF2025-2](./images/02.webp)

用StegSolve打开翻几下就看到了

flag

```
🚩swampCTF{m3ss4g3s_0r_c0de_c4n_b3_h1dd3n_1n_1m4g3s}
```

---

# OSINT

## Party Time!

### Challenge

> Party Time!
>
> By: lyngo
>
> This party house is known for its 3AM outings, but you’ve gotta work for the location if you want to come! Enter the GPS coordinates of the location!
>
> Example: swampCTF{xx.xx.xx,xx.xx.xx}, swampCTF{xx.xx, xx.xx}

[附件【IMG_4048.HEIC】下载](https://gitlab.com/aristorechina/writeup_imgur1/-/raw/main/2025/IMG_4048_e23520f1ff3ec238.HEIC)

### Solution

![SwampCTF2025-3](./images/03.webp)

在属性这里就能看到经纬度

flag

```
🚩swampCTF{29.39.10,82.19.59}
```

## Party Time! Level 2

### Challenge

> Party Time! Level 2
>
> The party just ended, but people are hungry. Find the nearest fast food spot to see where everyone went!
>
> The flag format is swampCTF{…}. You will not need to wrap it yourself.
>
> 查看提示
>
> The reviews love the racecar fast service.

### Solution

先是找到了这个地方的实际位置[蓋恩斯維爾, 佛羅里達 - Google 地圖](https://www.google.com/maps/@29.6525542,-82.3334145,3a,15y,34.69h,93t/data=!3m7!1e1!3m5!1sBzeaEozziTERTQHAlDraCQ!2e0!6shttps:%2F%2Fstreetviewpixels-pa.googleapis.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D-3.0041985881993867%26panoid%3DBzeaEozziTERTQHAlDraCQ%26yaw%3D34.68882149217101!7i16384!8i8192)

![SwampCTF2025-4](./images/04.webp)

然后搜索附近的快餐店

![SwampCTF2025-5](./images/05.webp)

于是找到了这条评论

flag

```
🚩swampCTF{Checkers_Yum}
```

---

# Forensics

## Preferential Treatment

### Challenge

> Preferential Treatment
>
> We have an old Windows Server 2008 instance that we lost the password for. Can you see if you can find one in this packet capture?
>
> [gpnightmare.pcap](https://ctf.swampctf.com/files/2211e0ac61f19713bb139806967bd267/gpnightmare.pcap?token=eyJ1c2VyX2lkIjo3NTUsInRlYW1faWQiOjQwNCwiZmlsZV9pZCI6MTR9.Z-fQYw.MjjmHne2dl6vuyPv6vcMFiqYkDY)

### Solution

搜索`CTF`找到了这条流量

![SwampCTF2025-6](./images/06.webp)

追踪流发现这段XML数据

![SwampCTF2025-7](./images/07.webp)

xml

```xml
1<?xml version="1.0" encoding="utf-8"?>
2<Groups clsid="{3125E937-EC16-4b4c-9934-544FC6D24D26}">
3    <User clsid="{DF5F1855-52E5-4d24-8B1A-D9BDE98BA1D1}" name="swampctf.com\Administrator" image="2"
4          changed="2018-07-18 20:46:06" uid="{EF57DA28-5F69-4530-A59E-AAB58578219D}">
5        <Properties action="U" newName="" fullName="" description=""
6                    cpassword="dAw7VQvfj9rs53A8t4PudTVf85Ca5cmC1Xjx6TpI/cS8WD4D8DXbKiWIZslihdJw3Rf+ijboX7FgLW7pF0K6x7dfhQ8gxLq34ENGjN8eTOI="
7                    changeLogon="0" noChange="1" neverExpires="1" acctDisabled="0" userName="swampctf.com\Administrator"/>
8    </User>
9</Groups>
```

经过搜索得知在 Windows Server 2008 及更早版本中，微软引入了组策略首选项（Group Policy Preferences, GPP）功能，允许管理员通过组策略来配置用户账户和密码。为了存储这些密码，微软选择使用 AES 加密算法对密码进行加密，并将加密后的结果存储为 `cpassword` 字段。然而微软使用了一个 **静态的、硬编码的 AES 密钥** 来加密所有 `cpassword` 字段，这个密钥是公开的，任何知道该密钥的人都可以解密 `cpassword`。

以下是公开的 AES 密钥（以十六进制表示）：

text

```
14e9906e8fcb66cc9faf49310620ffee8f496e806cc057990209b09a433b66c1b
```

exp如下

python

```python
1import base64
2from Crypto.Cipher import AES
3
4AES_KEY = bytes.fromhex("4e9906e8fcb66cc9faf49310620ffee8f496e806cc057990209b09a433b66c1b")
5
6def decrypt_cpassword(cpassword):
7    encrypted_password = base64.b64decode(cpassword)
8    cipher = AES.new(AES_KEY, AES.MODE_CBC, IV=b"\x00" * 16)
9    decrypted_password = cipher.decrypt(encrypted_password)
10    return decrypted_password[:-decrypted_password[-1]].decode()
11
12cpassword = "dAw7VQvfj9rs53A8t4PudTVf85Ca5cmC1Xjx6TpI/cS8WD4D8DXbKiWIZslihdJw3Rf+ijboX7FgLW7pF0K6x7dfhQ8gxLq34ENGjN8eTOI="
13print(decrypt_cpassword(cpassword))
```

运行得到flag

flag

```
🚩swampCTF{4v3r463_w1nd0w5_53cur17y}
```

## 🔁MuddyWater

### Challenge

> MuddyWater
>
> We caught a threat actor, called MuddyWater, bruteforcing a login for our Domain Controller. We have a packet capture of the intrustion. Can you figure out which account they logged in to and what the password is?
>
> Flag format is `swampCTF{<username>:<password>}`
>
> [muddywater.pcap](https://ctf.swampctf.com/files/c0644099bc8e896f924e72858f29c64f/muddywater.pcap?token=eyJ1c2VyX2lkIjo3NTUsInRlYW1faWQiOjQwNCwiZmlsZV9pZCI6MzJ9.Z-7PCQ.gjDrwrW0pKXJFujHUVZUcREr4Ew)

### Solution

![SwampCTF2025-8](./images/08.webp)

分析发现 SMB2 的分组数占比最高

题目问登录了哪个账号那就说明登录成功了，那么现在就筛选出登录成功的数据包

`smb2.cmd == 0x01` 限定为 `SMB2_NEGOTIATE` 命令，这是是客户端和服务器之间的第一个交互步骤，用于确认协议协商是否成功

根据SMB2协议规范，`nt_status`字段等于`0x00000000`表示`STATUS_SUCCESS`，即操作成功完成

因此构造出下面这个过滤条件

text

```
1smb2.nt_status == 0x00000000 && smb2.cmd == 0x01
```

![SwampCTF2025-9](./images/09.webp)

筛选得到这一条流量

然后追踪流，把这28个分组导出到一个新的流量包并上传到 [apackets](https://apackets.com/pcaps/creds)（一个用于提取 NTLMv2 哈希的在线工具）

![SwampCTF2025-10](./images/10.webp)

Net-NTLMv2 格式为 `<username>::<domain>:<server_challenge>:<NTLMv2_response>:<blob>:<password>`

得到了 Net-NTLMv2 哈希值

text

```
1hackbackzip::DESKTOP-0TNOE4V:D102444D56E078F4:EB1B0AFC1EEF819C1DCCD514C9623201:01010000000000006F233D3D9F9EDB01755959535466696D0000000002001E004400450053004B0054004F0050002D00300054004E004F0045003400560001001E004400450053004B0054004F0050002D00300054004E004F0045003400560004001E004400450053004B0054004F0050002D00300054004E004F0045003400560003001E004400450053004B0054004F0050002D00300054004E004F00450034005600070008006F233D3D9F9EDB010900280063006900660073002F004400450053004B0054004F0050002D00300054004E004F004500340056000000000000000000
```

把它存到 `hash.txt` 下，用 hashcat 破解，字典用的是 `rockyou.txt`

text

```
1hashcat -m 5600 hash.txt ./wordlists/rockyou.txt
```

![SwampCTF2025-11](./images/11.webp)

因此账号是 `hackbackzip` ，密码是 `pikeplace`

flag

```
🚩swampCTF{hackbackzip:pikeplace}
```

## 🔁Planetary Storage

### Challenge

> Planetary Storage
>
> My friend found this strange file while perusing his computer, but we can’t read it. Can you figure out what it is and get the information from it?
>
> Difficulty: Easy/Medium
>
> The flag is in the standard format.
>
> [PlanetaryStorage.zip](https://ctf.swampctf.com/files/e763c3f65b8404b65b880f6c9d35f0f0/PlanetaryStorage.zip)

### Solution

`.ldb` 文件是由 Microsoft Access 在多用户环境下自动生成的锁定文件，存储在与 `.mdb` 或 `.accdb` 数据库文件相同的目录中，用于记录当前访问数据库的用户信息及其锁定状态，以协调并发访问并防止数据冲突。

逐个检查这三个 `.ldb` 文件的内容，最终在 `000010.ldb` 的 payload 中发现了 flag

![SwampCTF2025-12](./images/12.webp)

![SwampCTF2025-13](./images/13.webp)

flag

```
🚩swampCTF{1pf5-b453d-d474b453}
```

## 🔁Homework Help

### Challenge

> Homework Help
>
> I accidently lost some of my class notes! Can you help me recover it? (Note: Unzipped size is 4GB)
>
> [SWAMP_D_image.zip](https://ctf.swampctf.com/files/e399e62814591af3a8c33cce90c861f8/SWAMP_D_image.zip)

### Solution

![SwampCTF2025-14](./images/14.webp)

下载下来的磁盘镜像用 FTK 打开，然后在 `Hacking` 文件夹下发现了这个被删除的 `.docx` 文档

恢复文档就可以看到 flag 了

![SwampCTF2025-15](./images/15.webp)

flag

```
🚩swampCTF{n0thing_i5_3v3r_d3l3t3d}
```
