---
title: NewStar 2024-Misc-Week 1
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/newstar-2024-misc-week-1
published_at: '2024-10-18'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
- NewStar
- WriteUp
summary: 1.兑换码 kali中无法打开 猜测宽高被修改了 查看宽高发现是2560\ 1075 常见尺寸是2560\ 1660 将1075（04 33）改为1660（06 7C） flag{La\ vaguelette} ! /uploads/article
  imports/newstar 2024 misc week 1/17
license: 版权归原作者所有
content_hash: sha256:4af721ed107e75810a37c42058d8e6f660393e79e817f39bed7ae09f41505ecb
---

> **原文标题**：NewStar 2024-Misc-Week 1
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/newstar-2024-misc-week-1>
> **发布日期**：2024-10-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1.兑换码

- kali中无法打开
- 猜测宽高被修改了
- 查看宽高发现是2560*1075
- 常见尺寸是2560*1660
- 将1075（04 33）改为1660（06 7C）
- flag{La_vaguelette}

![](./images/01.webp)

## 2.Labyrinth

- 根据题目提示用StegSlove打开
- 在RED 0通道中发现二维码
- 扫码得到flag{e33bb7a1-ac94-4d15-8ff7-fd8c88547b43}

## 3.WhereIsFlag

- （不会，最烦jail了）
- 我是傻逼

```bash
cd proc/self
ls
cat environ
```

- 至于如何找到的，总之就是一个个文件夹打开来看
- flag{4bce9a77-95da-4977-9212-ac8cca9bcf46}

## 4.pleasingMusic

- 1：06之后出现莫斯密码
- 题目提示正反，CyberChef对摩斯密码先反转在解密
- flag{ez_morse_code}

## 5.decompress

- 不断解压得到一个password_hint：`^([a-z]){3}\d[a-z]$`
- ARCHPR五位字符爆破得到xtr4m
- flag{U_R_th3_ma5ter_0f_dec0mpress}
