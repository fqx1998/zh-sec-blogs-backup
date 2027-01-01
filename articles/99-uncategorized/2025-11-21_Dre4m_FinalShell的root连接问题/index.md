---
title: FinalShell的root连接问题
author: Dre4m
blog_name: Dre4m
blog_url: https://dre4m017.github.io/
source_url: https://dre4m017.github.io/post/finalshell-root-connection-problem-1s7qpq.html
published_at: '2025-11-21'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 其它
summary: FinalShell的root连接问题如果以普通用户连接会发现一些压缩包上传不到kali 于是我们要切换到root用户进行连接 首先kali进入root用户 ​passwd​ 设置root用户下的密码 然后修改一下sshd_config​文件的内容
  ​sudo nano /etc/ssh/sshd_config​ 找到...
license: 版权归原作者所有
content_hash: sha256:fe38f50d22f6992298ea255111e7337dc6f7f4f7913da92078d120a4e7da53a2
---

> **原文标题**：FinalShell的root连接问题
> **作者 / 博客**：Dre4m（[Dre4m](https://dre4m017.github.io/)）
> **原文链接**：<https://dre4m017.github.io/post/finalshell-root-connection-problem-1s7qpq.html>
> **发布日期**：2025-11-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

如果以普通用户连接会发现一些压缩包上传不到kali

于是我们要切换到root用户进行连接

---

首先kali进入root用户

​`passwd`​

![image](./images/01.webp)

设置root用户下的密码

然后修改一下`sshd_config`​文件的内容

​`sudo nano /etc/ssh/sshd_config`​

找到这一行：

```1c
#PermitRootLogin prohibit-password
```

把它改成：

```nginx
PermitRootLogin yes
```

重启 SSH 服务

​`sudo systemctl restart ssh`​

FinalShell设置

![image](./images/02.webp)

如果频繁弹出密码登录框，要不就是root的密码没有设置/输入错误，要不就是ssh没有修改
