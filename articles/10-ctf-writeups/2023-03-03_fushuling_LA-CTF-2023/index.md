---
title: LA CTF 2023
author: fushuling
blog_name: fushulingのblog
blog_url: https://fushuling.com/
source_url: https://fushuling.com/index.php/2023/03/03/la-ctf-2023
published_at: '2023-03-03'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 这次比赛和su一起打的，做了两道misc，最后69名，简单复现下比赛时没做出来的题，水子哥说做社工题的人很低能…
license: 版权归原作者所有
content_hash: sha256:fe3cda9e1fb759f142e681851102e3a303d9303043e164eccd9c1219f68c50c6
---

> **原文标题**：LA CTF 2023
> **作者 / 博客**：fushuling（[fushulingのblog](https://fushuling.com/)）
> **原文链接**：<https://fushuling.com/index.php/2023/03/03/la-ctf-2023>
> **发布日期**：2023-03-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这次比赛和su一起打的，做了两道misc，最后69名，简单复现下比赛时没做出来的题，水子哥说做社工题的人很低能，我觉得他说的对，所以不复现社工了。

# WEB

## my-chemical-romance

抓包后可以发现一个Mercurial，那是一个已经失去很多人气的SCM，我们可以使用TortoiseHg克隆该网站，从历史提交记录中找到flag：

![](./images/01.webp)

![](./images/02.webp)

# MISC

## hidden_in_the_plain_sheets

网站链接是一个只有可读权限的谷歌表格：

![](./images/03.webp)

可以发现这里有一个隐藏的表格藏有flag，但我们没有权限访问：

![](./images/04.webp)

事实上我们可以通过正则匹配在查找和替换功能看到被隐藏的信息：

```
[!-}]+
```

![](./images/05.webp)

现在我们知道隐藏的单元格在flag!，然后我们可以用这种方式获得单元格A1到AR1里的每一个字母.：

![](./images/06.webp)

![](./images/07.webp)

最后得到flag：

```
lactf{H1dd3n_&_prOt3cT3D_5h33T5_Ar3_n31th3r}
```
