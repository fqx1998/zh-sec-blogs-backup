---
title: '[实验室日题][20201201][Misc]crc碰撞 LSB低位隐写 WriteUp'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/dayattack/411.html
published_at: '2020-12-01'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- crc32爆破
- crc碰撞
- CTF
- LSB隐写
- WriteUp
- 日题
summary: WriteUp 下载题目附件，得到一个带密码的length3.zip，看到length3我第一感觉是密码长度为3位，于是就用ARCHPR爆破了一波，结果自然是点到为止，没有成功。 于是观察压缩包，发现其中txt文件都是tiny级别的，只有3字节大小，那就crc碰撞直接出呗。关于crc碰…
license: 版权归原作者所有
content_hash: sha256:58f5bae40a06f50cc77db508ec5518838d3f35adfddc5ffde4f4567a033c48a4
---

> **原文标题**：[实验室日题][20201201][Misc]crc碰撞 LSB低位隐写 WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/dayattack/411.html>
> **发布日期**：2020-12-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## WriteUp

下载题目附件，得到一个带密码的`length3.zip`，看到`length3`我第一感觉是密码长度为`3`位，于是就用`ARCHPR`爆破了一波，结果自然是点到为止，没有成功。

于是观察压缩包，发现其中txt文件都是`tiny`级别的，只有`3`字节大小，那就`crc碰撞`直接出呗。**关于`crc碰撞`可以看这篇：[记一次压缩包中短文本文件的crc32碰撞](https://www.wkr.moe/ctf/339.html "记一次压缩包中短文本文件的crc32碰撞")**。得到结果如下：

```
ea8b08f8:067
3d01a5b2:114
8aab3930:099
831d751b:095
28c5fe0e:051
5fc2ce98:050
```

本来以为密码就是`067114099095051050`，去试了一下发现不对，于是猜测被编码，观察一波，纯数字的特征，应当是进制编码，然后存在`9`，应当是十进制编码，直接`010`里粘贴自十进制，光速得到明文`Crc_32`，拿去解压，得到`minify.png`。

`minify.png`是个二维码文件，扫码发现中套了，于是回头康康这个文件有啥异常。

`010`模板无异常、`pngcheck`无异常，`Stegsolve`提取数据发现`R₀G₀B₀`存在`Row`方向的`LSB`隐写，得到flag。

## flag

> `flag{nynu_ls6}`
