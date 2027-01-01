---
title: Backdoor CTF 2013 电子取证 250
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/03/Backdoor-CTF-2013-forensics-250
published_at: '2016-08-03'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- backdoor ctf 2013
- ctf
- forensics
- misc
- 电子取证
summary: '#0X00-题目0X00 题目 h4x0r厌烦了你对他的城堡的所有攻击，所以他决定报复攻击你，他给你发来一封带有图片 [https://www.hackfun.org/usr/uploads/2016/08/3293183484.png]
  的邮件作为警告，希望你能找出他的警告消息:-) 消息的MD5值就是flag。'
license: 版权归原作者所有
content_hash: sha256:060e9957ba56bc933c5d5a9e1f13542d8c6b80ece2dab573a329607f2cf27e90
---

> **原文标题**：Backdoor CTF 2013 电子取证 250
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/03/Backdoor-CTF-2013-forensics-250>
> **发布日期**：2016-08-03 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

> h4x0r厌烦了你对他的城堡的所有攻击，所以他决定报复攻击你，他给你发来一封带有[图片](https://www.hackfun.org/usr/uploads/2016/08/3293183484.png)的邮件作为警告，希望你能找出他的警告消息:-)
>
> 消息的MD5值就是flag。

## 0x01 解题法1

给出的图片：

![Backdoor CTF 2013 Forensics 250 bbb.png](https://www.hackfun.org/usr/uploads/2016/08/3293183484.png)

用[StegSolve](http://www.caesum.com/handbook/Stegsolve.jar)(基于Java开发的流行图片隐写分析软件)打开图片，浏览图片各个颜色通道，发现Blue plane 0通道时图片左上角突然多了一些内容，应该就是隐藏的二进制信息。

![blue plane 0.jpg](https://www.hackfun.org/usr/uploads/2016/08/4203179710.jpg)

所以使用StegSolve中Analyse选项下Data Extract功能查看Blue plane 0通道：

![Backdoor CTF 2013 Forensics 250 Extract Preview.jpg](https://www.hackfun.org/usr/uploads/2016/08/3966525860.jpg)

计算出MD5值

```shell
root@kali:~# echo modernwarfare | md5sum3c87b2bc2f0e1143ecb67aa8570ffc1b  -root@kali:~# echo -n modernwarfare | md5sum /* 选项-n表示输出文字后不换行*/d2432052b887f9e09fb8fa44b11861ef  -
```

## 0x02 解题法2

用StegSolve打开图片，浏览图片的Gray bits通道：

![Backdoor CTF 2013 Forensics 250 stegsolve.png](https://www.hackfun.org/usr/uploads/2016/08/2922411903.png)

将Gray bits通道时的图片另存为solved.bmp：

![Backdoor CTF 2013 Forensics 250 solved.bmp](https://www.hackfun.org/usr/uploads/2016/08/1148452280.bmp)

编写脚本提取这些信息,将它们转换为0和1二进制:

```py
from PIL import Imageflag_img = Image.open("solved.bmp")w,h = flag_img.sizemsg=''for x in range(0, flag_img.size[1]):	g,b,a = flag_img.getpixel((x,0))	if g==255: msg +='0'	else: msg+='1'print msg
```

提取出的隐藏二进制数值

```shell
root@kali:~# python get.py 011011010110111101100100011001010111001001101110011101110110000101110010011001100110000101110010011001010000000000000000000000000000
```

使用编码转换神器[JPK](https://github.com/4ido10n/JPK_406-JPocketKnife_v4.06a)将二进制串转换为ASCII字符串：

![Backdoor CTF 2013 Forensics 250 bin to ascii.gif](https://www.hackfun.org/usr/uploads/2016/08/3957977083.gif)

计算出MD5值

```shell
root@kali:~# echo modernwarfare | md5sum3c87b2bc2f0e1143ecb67aa8570ffc1b  -root@kali:~# echo -n modernwarfare | md5sum /* 选项-n表示输出文字后不换行*/d2432052b887f9e09fb8fa44b11861ef  -
```
