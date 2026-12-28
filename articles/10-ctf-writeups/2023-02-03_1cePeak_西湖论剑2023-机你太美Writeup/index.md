---
title: 西湖论剑2023｜机你太美Writeup
author: 1cePeak
blog_name: 1cePeak
blog_url: https://1cepeak.cn/
source_url: https://1cepeak.cn/posts/xhlj2023-writeup
published_at: '2023-02-03'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- Writeup
summary: 随手记录下西湖论剑2023机你太美题目的Writeup
license: 版权归原作者所有
content_hash: sha256:69e40c83b98fd4c12e81ad9e7fcddd40ae76c027c63202aa7ac3722ee6d8c331
---

> **原文标题**：西湖论剑2023｜机你太美Writeup
> **作者 / 博客**：1cePeak（[1cePeak](https://1cepeak.cn/)）
> **原文链接**：<https://1cepeak.cn/posts/xhlj2023-writeup>
> **发布日期**：2023-02-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

随手记录下西湖论剑2023机你太美题目的Writeup

查看dasctf.npbk所给附件后发现是夜神模拟器的备份文件，遂考虑导入恢复，但是夜神模拟器提示版本不匹配，最后发现直接将npbk的后缀改为7z，解压后提取vmdk数据即可导入夜神模拟器。

![/images/1675402654144.png](./images/01.webp)

启动系统后发现存在锁屏密码，尝试进入adb shell来清除密码，需要删除/data/system/目录下的数据
rm /data/system/locksettings.db

![/images/1675402798344.png](./images/02.webp)

打开后发现安装了QQ和Skred应用，猜测是QQ、Skred取证，所以考虑提取聊天记录和文件。打开Skred应用：

![/images/1675402819056.png](./images/03.webp)

再打开和bbb的聊天对话框：

![/images/1675402838208.png](./images/04.webp)

![/images/1675402854408.png](./images/05.webp)

![/images/1675402857274.png](./images/06.webp)

发现聊天记录果然传输了文件，可以使用adb pull来提取文件。

![/images/1675402891745.png](./images/07.webp)

查看75.jpg文件的exif信息后发现有hint：XOR DASCTF2022

![/images/1675402962586.png](./images/08.webp)

再使用Stegsolve分析41.png发现Alpha 2通道有数据

![/images/1675402973670.png](./images/09.webp)

写脚本提取该像素数据

```
# -*- coding: UTF-8 -*-
from PIL import Image

def GetPixel():
    img = Image.open("a2.bmp")
    flag = ''
    for i in range(400, 401):
        for j in range(382, 638):
            data = (img.getpixel((i, j)))
            if data == (0, 0, 0):
                flag += '0'
            if data == (255, 255, 255):
                flag += '1'
    print(flag)

GetPixel()
```

提取后发现是

```bash
0110010100110000001100010011010100110100001101000110000100111001001100110011001100110011011001010110011000110110001100100110000100110011011000010110000100110010001101110011001100110101001101110110010101100010001101010011001001100101011000010011100001100001
```

转ascii后可得压缩包密码e01544a9333ef62a3aa27357eb52ea8a

![/images/1675403030814.png](./images/10.webp)

解压后发现文件内容乱码无意义，考虑之前拿到的hint，需要XOR DASCTF2022即可拿到flag

![/images/1675403039666.png](./images/11.webp)
