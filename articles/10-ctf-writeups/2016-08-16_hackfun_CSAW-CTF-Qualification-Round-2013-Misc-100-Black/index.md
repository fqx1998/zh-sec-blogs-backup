---
title: CSAW CTF Qualification Round 2013 Misc 100 Black White
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/16/CSAW-CTF-Qualification-Round-2013--Misc-100-Black-White
published_at: '2016-08-16'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- ctf
- forensics
- steganography
- steg
- stegsolve
summary: '#0X00-题目0X00 题目 chal.png [https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/black-and-white-100/chal.png]
  #0X01-解题0X01 解题 下载图片 [https://gi...'
license: 版权归原作者所有
content_hash: sha256:4b035c5b24258dd6a7b125503f835b83d9631e008f023c051061e24e01f1fd0e
---

> **原文标题**：CSAW CTF Qualification Round 2013 Misc 100 Black White
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/16/CSAW-CTF-Qualification-Round-2013--Misc-100-Black-White>
> **发布日期**：2016-08-16 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

> [chal.png](https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/black-and-white-100/chal.png)

## 0x01 解题

下载[图片](https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/black-and-white-100/chal.png)打开发现是一片空白，图片是png格式，24位深度，一般是R、G、B通道各占8位，根据题目标题和图片文件名推测可能是一道基于LSB隐藏的隐写题目。使用stegsolve打开图片浏览R、G、B通道最低位(第0位)发现隐藏信息:

![CSAW CTF Qualification Round 2013 Misc 100 forensics.gif](https://www.hackfun.org/usr/uploads/2016/08/2653264204.gif)

flag:key{forensics_is_fun}
