---
title: 第六章 流量特征分析-小王公司收到的钓鱼邮件
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/ebb6f8f
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:410cec7878e18ce48440675761342009fe6271642f441b2678ae896d43cfe8af
---

> **原文标题**：第六章 流量特征分析-小王公司收到的钓鱼邮件
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/ebb6f8f>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
服务器场景操作系统 None
服务器账号密码 None None
下载数据包文件 hacker1.pacapng，分析恶意程序访问了内嵌 URL 获取了 zip 压缩包，该 URL 是什么将该 URL作为 FLAG 提交 FLAG（形式：flag{xxxx.co.xxxx/w0ks//?YO=xxxxxxx}） (无需 http、https)；
下载数据包文件 hacker1.pacapng，分析获取到的 zip 压缩包的 MD5 是什么 作为 FLAG 提交 FLAG（形式：flag{md5}）；
下载数据包文件 hacker1.pacapng，分析 zip 压缩包通过加载其中的 javascript 文件到另一个域名下载后续恶意程序， 该域名是什么?提交答案:flag{域名}(无需 http、https)
```

打开文件过滤`http`

![/posts/ebb6f8f/images/7ec2543d240be4e76539382053c2fc59.png](./images/01.webp)

第一问：flag{tsdandassociates.co.sz/w0ks//?YO=1702920835}

还是追踪http，

![/posts/ebb6f8f/images/931cce8721239d9636a2cf95a07cc35a.png](./images/02.webp)

典型的zip压缩包开头，导出

![/posts/ebb6f8f/images/ce1eaa00a367aa7513b91a35a1dd6e9f.png](./images/03.webp)

![/posts/ebb6f8f/images/bbf677197b9b6bf48a4fdccaa191983f.png](./images/04.webp)

第二问 ：flag{F17DC5B1C30C512137E62993D1DF9B2F}

加载js文件

![/posts/ebb6f8f/images/f41c8f49d5105aa4fecebc1eac01df21.png](./images/05.webp)

发现大量注释，发现`o457607380`参数后面的就是域名

![/posts/ebb6f8f/images/b13f9d083829155b33950faa7a5f0759.png](./images/06.webp)

查找拼接一下
第三问：flag{shakyastatuestrade.com}
