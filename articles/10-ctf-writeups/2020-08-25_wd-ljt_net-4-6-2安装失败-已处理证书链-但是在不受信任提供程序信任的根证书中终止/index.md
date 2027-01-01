---
title: .net 4.6.2安装失败 已处理证书链，但是在不受信任提供程序信任的根证书中终止。
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0826/422.html
published_at: '2020-08-25'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: 解决方案 下载证书：http://download.microsoft.com/download/2/4/8/ …
license: 版权归原作者所有
content_hash: sha256:26e4e854ef8cc3790fae5583be5ea60601b75e839d308e16ed5b1c8feb4e33a4
---

> **原文标题**：.net 4.6.2安装失败 已处理证书链，但是在不受信任提供程序信任的根证书中终止。
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0826/422.html>
> **发布日期**：2020-08-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2020-08-26
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
1988 阅读

![](./images/01.webp)

## 解决方案

下载证书：<http://download.microsoft.com/download/2/4/8/248D8A62-FCCD-475C-85E7-6ED59520FC0F/MicrosoftRootCertificateAuthority2011.cer>

![](./images/02.webp)

![](./images/03.webp)

![](./images/04.webp)

以此点击“将所有的证书xxxx”左侧的按钮，选择“受信任的根证书颁发机构”，“确定”，“下一步”

![](./images/05.webp)

点击完成

![](./images/06.webp)

点击“是”，出现导入成功即可。

THE END

xml version="1.0" standalone="no"?

1

分享

二维码

xml version="1.0" standalone="no"?
 海报

.net 4.6.2安装失败 已处理证书链，但是在不受信任提供程序信任的根证书中终止。

解决方案
下载证书：http://download.microsoft.com/download/2/4/8/248D8A62-FCCD-475C-85E7-6ED59520FC0F/MicrosoftRootCertificateAuthority2011.c……

![](./images/07.webp)

[给远程桌面连接加上SSL证书](https://www.wd-ljt.com/post/0425/350.html)

[<<上一篇](https://www.wd-ljt.com/post/0425/350.html)

[SWPU CTF 2020 菜鸡的 WriteUp](https://www.wd-ljt.com/post/1206/463.html)

[下一篇>>](https://www.wd-ljt.com/post/1206/463.html)
