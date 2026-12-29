---
title: Git 管理私钥
author: inkss
blog_name: 枋柚梓博客
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/d71b1012
published_at: '2018-09-08'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Git
- SSH
- Shell
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍 Git 私钥管理的完整流程，包括 Linux/Windows 平台添加私钥的操作、测试链接的方法、新建 config 文件的配置及位置，附 Linux 系统权限设置方案与相关权限列表。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:9e04a520bae66a126862a8e38d9bb2e087a33b288cf2934c5d53bfef6b7e5986
---

> **原文标题**：Git 管理私钥
> **作者 / 博客**：inkss（[枋柚梓博客](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/d71b1012>
> **发布日期**：2018-09-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 保留私钥到各个平台，替换使用。

## 一、添加私钥

1.Linux 平台：打开终端到 id_rsa 文件所在目录

2.Windows 平台：id_rsa 文件所在目录右键打开 Git Bash Here

```shell
# 终端执行
ssh-add id_rsa

# 如果提示：Could not open a connection to your authentication agent
# 执行下列语句
ssh-agent bash  # or zsh
```

## 二、测试链接

```shell
ssh -T git@github.com

# 设置 name 与 email
git config --global user.name "name"
git config --global user.email "email"
```

## 三、新建 config 文件

> 一般情况下无需执行本流程，此步骤适用于主动指定的情况。

文件内容如下，需要注意的是：`IdentityFile` 指向 id_rsa 文件,不一定非要放在 .ssh 目录

```shell
# github
Host github.com
HostName github.com
PreferredAuthentications publickey
IdentityFile /home/yourname/Documents/ssh/id_rsa
User yourname
```

复制该文件到 ssh 目录：

1.Linux 平台：`/home/yourname/.ssh/`

2.Windows 平台：`/c/Users/yourname/.ssh/`

## 四、附录

对于 Linux 系统，如果是直接复制 config 和 id_rsa 文件多半会收到下列提示：

```shell
Bad owner or permissions on ...
permissions are too open error

# 很明显，是权限的问题使得私钥未被接收，所以修改这两个文件的权限即可：
chmod 600 ~/.ssh/config
chmod 600 ~/.ssh/id_rsa
```

相关权限列表：

| 目录 | 文件 | 权限 |
| --- | --- | --- |
| .ssh |  | 700 |
|  | authorized_keys | 600 |
|  | id_rsa | 600 |
|  | id_rsa.pub | 644 |
