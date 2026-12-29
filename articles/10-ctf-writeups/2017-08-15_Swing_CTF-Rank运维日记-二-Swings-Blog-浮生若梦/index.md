---
title: CTF-Rank运维日记 （二） // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/How-to-add-ssh-key.html
published_at: '2017-08-15'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 这次把ssh密码登陆去掉了，换上了ssh-key验证
license: 版权归原作者所有
content_hash: sha256:f4654756d8b56bc2dfbbf1b225f8e1fb75dbfb79225e4a1f62182b5d2b591efb
---

> **原文标题**：CTF-Rank运维日记 （二） // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/How-to-add-ssh-key.html>
> **发布日期**：2017-08-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20170816

第一步：

客户机 生成公钥
 `ssh-keygen -t rsa`

## 第二步：

将公钥传到服务器
`scp id_rsa.pub root@ip:/root/.ssh/`
 将公钥导入keys文件
`cat /root/.ssh/id_rsa.pub >> /root/.ssh/authorized_keys`

## 第三步：

修改ssh配置文件
 `Vim /etc/ssh/sshd_config`

[![](http://oayoilchh.bkt.clouddn.com/17-8-16/92667768.jpg)](http://oayoilchh.bkt.clouddn.com/17-8-16/92667768.jpg)

## 第四步：

重启服务
 `service sshd restart`

EOFCHECKSUM_OK
