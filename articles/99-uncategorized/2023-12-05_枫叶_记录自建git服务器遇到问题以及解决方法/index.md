---
title: 记录自建git服务器遇到问题以及解决方法
author: 枫叶
blog_name: 枫叶
blog_url: https://blog.aqcoder.cn/
source_url: https://blog.aqcoder.cn/posts/d2851e0b
published_at: '2023-12-05'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Git
- 服务器
- shell
summary: 本文提供了如何在Linux服务器上设置Git存储库以及解决与访问权限和配置相关的常见问题的说明。
license: 版权归原作者所有
content_hash: sha256:11023679234f1383446d3bd72c949b448c9edd97756466835a420babf6169990
---

> **原文标题**：记录自建git服务器遇到问题以及解决方法
> **作者 / 博客**：枫叶（[枫叶](https://blog.aqcoder.cn/)）
> **原文链接**：<https://blog.aqcoder.cn/posts/d2851e0b>
> **发布日期**：2023-12-05 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 准备

一台拥有linux操作系统的服务器，虚拟机也得

连接其服务器的终端软件，例如[Xshell](https://www.xshell.com/zh/xshell/)

## 步骤

步骤我不分步讲了，网上有教程

- 安装git
- 添加git用户
- 创建git仓库
- 创建密钥
- 更改所属人
- 修改sshd配置
- 测试

```sh
yum install git -y
```

-y代表默认同意后续的安装请求

```shell
useradd git
passwd git
```

```shell
mkdir -p /home/git/test
git init --bare /home/git/test
```

-p 代表递归创建文件夹

创建.ssh文件夹：

```shell
mkdir -p /home/git/.ssh
```

创建authorized_keys文件：

```shell
touch /home/git/.ssh/authorized_keys
```

本地执行ssh-keygen生成一对密钥对（**id_rsa.pub**和**id_rsa**）：

```powershell
ssh-keygen
```

将**id_rsa.pub**的内容复制到 **/home/git/.ssh/authorized_keys** 文件中

更改所有者：

```shell
chown -R /home/git
```

-R 代表包含子目录授权

```shell
vim /etc/ssh/sshd_config
```

找到以下三个配置，如被注释，取消注释：

```
RSAAuthentication yes
PubkeyAuthentication yes
AuthorizedKeysFile .ssh/authorized_keys
```

重启sshd服务

```shell
systemctl restart sshd
```

```powershell
git clone git@your_ip:/home/git/test
```

## 遇到的问题

### please make sure you have the correct access rights and the repository exists.

![please make sure you have the correct access rights and the repository exists.](./images/01.webp)

有两种情况：

第一种情况是没将密钥放到指定位置或者没放。一般我们使用的用户为git，所以要将**id_rsa.pub**的内容复制到 **/home/git/.ssh/authorized_keys** 文件中，并且要更改所有者为git

第二种情况是sshd_config配置没有设置密钥登录。

需要找到以下三个配置，如被注释，取消注释：

```
RSAAuthentication yes
PubkeyAuthentication yes
AuthorizedKeysFile .ssh/authorized_keys
```
