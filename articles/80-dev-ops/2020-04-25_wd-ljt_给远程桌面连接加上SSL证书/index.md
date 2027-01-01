---
title: 给远程桌面连接加上SSL证书
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0425/350.html
published_at: '2020-04-25'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 通常情况下，第一次连接远程会有以下提示 但是我一般都不会管他，为了测试Proxifier装了个Server系统 …
license: 版权归原作者所有
content_hash: sha256:3c2240db71934f8c8d0b4a7bede68669907b016e33506587cbbdddfd0f4e2780
---

> **原文标题**：给远程桌面连接加上SSL证书
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0425/350.html>
> **发布日期**：2020-04-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2020-04-25
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
2033 阅读

通常情况下，第一次连接远程会有以下提示

![](./images/01.webp)

但是我一般都不会管他，为了测试Proxifier装了个Server系统才看到有这玩意。于是想到整个ssl证书上去

![](./images/02.webp)

先转换为Windows认识的证书格式
`openssl pkcs12 -export -out output.pfx -inkey <私钥>.key -in <证书>.crt`，密码随意~~，反正用完就删~~

直接双击 PFX 打开，证书导入向导里选择 **本地计算机-个人** 作为证书存储

![](./images/03.webp)

![](./images/04.webp)

![](./images/05.webp)

记录如上的证书指纹，我是直接打开crt证书查看的，不是pfx证书

管理员打开cmd，输入 `wmic /namespace:\\root\cimv2\TerminalServices PATH Win32_TSGeneralSetting Set SSLCertificateSHA1Hash="<指纹>"` ，之后重启你的远程桌面服务
`net stop termservice && net start termservice`

然后你的远程桌面就断了，重连就行了

![](./images/06.webp)

获得安全小锁，我还没测试过证书过期之后连接上去是什么样，欢迎比我更闲的人来测试XD

参考：<https://techcommunity.microsoft.com/t5/ask-the-performance-team/listener-certificate-configurations-in-windows-server-2012-2012/ba-p/375467>

THE END

xml version="1.0" standalone="no"?

0

分享

二维码

xml version="1.0" standalone="no"?
 海报

给远程桌面连接加上SSL证书

通常情况下，第一次连接远程会有以下提示
但是我一般都不会管他，为了测试Proxifier装了个Server系统才看到有这玩意。于是想到整个ssl证书上去
……

![](./images/07.webp)

[[问谛居] 49 元换小米 6 官方电池实记](https://www.wd-ljt.com/post/0318/311.html)

[<<上一篇](https://www.wd-ljt.com/post/0318/311.html)

[.net 4.6.2安装失败 已处理证书链，但是在不受信任提供程序信任的根证书中终止。](https://www.wd-ljt.com/post/0826/422.html)

[下一篇>>](https://www.wd-ljt.com/post/0826/422.html)
