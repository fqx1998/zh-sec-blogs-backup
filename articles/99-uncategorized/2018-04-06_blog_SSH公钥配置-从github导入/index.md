---
title: SSH公钥配置--从github导入
author: blog
blog_name: Easton Man's Blog
blog_url: https://blog.eastonman.com/
source_url: https://blog.eastonman.com/posts/ssh-public-key-import-from-github
published_at: '2018-04-06'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- backend
summary: 主要利用的是Github的公钥公开地址‌‌比如我的是Github keys‌‌形如https://githib.com/{username}.keys
license: 版权归原作者所有
content_hash: sha256:3b62ac6f824683d7ac769b94d6f21999191814ad979e70213c2d5471dd22eed4
---

> **原文标题**：SSH公钥配置--从github导入
> **作者 / 博客**：blog（[Easton Man's Blog](https://blog.eastonman.com/)）
> **原文链接**：<https://blog.eastonman.com/posts/ssh-public-key-import-from-github>
> **发布日期**：2018-04-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Ops](/categories/ops/) · 2018-04-06 · zh

[#backend](/tags/backend/) · 1 min

# written in 2018 — details may be outdated

## 原理[#](#原理)

主要利用的是Github的公钥公开地址‌‌比如我的是[Github keys](https://github.com/manyang901.keys)‌‌形如`https://githib.com/{username}.keys`

## 使用[#](#使用)

每次只要执行curl https://… >> .ssh/authorized_keys‌‌就可以快速搞定了

还要注意权限问题，如果原本就有.ssh/authorzied_keys就没什么问题‌‌若是新创建的要.ssh 700‌‌.ssh/authorized_keys 600‌‌ssh对公钥读写还是有安全要求的。

居然有大佬写了个脚本？[SSHKEY_Installer](https://github.com/KiritoMiao/SSHKEY_Installer)

一阵无语…

这个脚本有一个好，顺便帮忙关了密码登录。搞定了.ssh目录下的权限问题。
