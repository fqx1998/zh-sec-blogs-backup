---
title: 2025 CISCN&长城杯半决赛部分题解
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/2025-ciscn-ccb-semi-wp
published_at: '2025-03-16'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- 技术
- 题解
summary: 所以做这么点题就能进决赛啊
license: 版权归原作者所有
content_hash: sha256:a3117b06556e233491c63fcc1e05b6b26b4e56b0be43a2e251c97d411c0d187f
---

> **原文标题**：2025 CISCN&长城杯半决赛部分题解
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/2025-ciscn-ccb-semi-wp>
> **发布日期**：2025-03-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### AWDP

#### php-master

fix: 直接preg_match限制掉.php后缀的内容即可。

#### time-capsule

fix: 删掉某一个没用的类就行了。

### ISW

#### 应急响应

用DiskDrill可以从磁盘里恢复到**已删除**的脚本。然后可以找到/tmp/.system。

然后tcpdump一直开着能找到除了ssh和dns之外的请求，就是回连IP。

后面没做了，放个巨魔的wp吧

[2025 长城杯 & 国赛 半决赛 ISW | Target Machines WriteUp](https://tryhackmyoffsecbox.github.io/Target-Machines-WriteUp/blog/2025CCB&CISCN-Semis-ISW)

2025 长城杯 & 国赛 半决赛 ISW 应急响应

#### Web-Git

扫目录能扫到.git泄露，这里能找到flag1。

还有backup/www.zip。

登录界面还有注入，可以sqlmap进去拿数据库（但是时间盲注，有点慢），也可以直接登录进去。

能找到管理页面，尝试上传1.php，访问发现确实有这个东西（但不是上传的内容？好神奇）拿到shell，可以antsword登上去，或者pwncat拿反弹shell。用户是apache，目录里看能找到flag4。

数据库里可以爆出来用户ryan的账号密码，切换shell发现还真是。找到一个python脚本以root权限运行，再弹一个shell，即有root权限。

扫端口找到打开的smtp，imap，pop服务，用mac的邮件服务器登录，可以看到gitlab的几个邮件。同样后面没做了

#### 数据管理系统

有个pwn在65533端口，二进制内容在8081。丢给pwn手

然后8080是个登录，看到JSESSION盲猜shiro（？这怎么猜）结果真有，利用工具种马拿shell，进去发现base64 suid提权。可以读到flag1。
