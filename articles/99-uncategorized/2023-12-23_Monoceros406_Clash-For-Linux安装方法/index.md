---
title: Clash-For-Linux安装方法
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/12/23/Clash-For-Linux%E5%AE%89%E8%A3%85%E6%96%B9%E6%B3%95
published_at: '2023-12-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 其他
summary: Clash-For-Linux安装方法安装123git clone https://github.com/Elegybackup/clash-for-linux-backup.gitcd clash-for-linux-backupvim
  .env 在.env文件的CLASH_URL填上自己的订阅地址。 启动123su...
license: 版权归原作者所有
content_hash: sha256:cd435c878a1ba0abea0bd492ef1f6f27cd16869b6ebfdaa26fbe0c7a6bc26043
---

> **原文标题**：Clash-For-Linux安装方法
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/12/23/Clash-For-Linux%E5%AE%89%E8%A3%85%E6%96%B9%E6%B3%95>
> **发布日期**：2023-12-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 安装

```bash
git clone https://github.com/Elegybackup/clash-for-linux-backup.git
cd clash-for-linux-backup
vim .env
```

在`.env`文件的CLASH_URL填上自己的订阅地址。

## 启动

```bash
sudo bash start.sh
source /etc/profile.d/clash.sh
proxy_on
```

## 检查

检查服务端口，应开放9090、7890、7891、7892：

```bash
netstat -tln | grep -E '9090|789.'
```

检查环境变量，两个都应该设置：

```bash
env | grep -E 'http_proxy|https_proxy'
```

## 修改配置并重启

如果需要修改配置，修改`conf/config.yaml`，并运行：

```bash
sudo bash restart.sh
```

## 停止

```bash
sudo bash shutdown.sh
proxy_off
```

## 访问Clash Dashboard

浏览器访问：http://(local-ip):9090/ui，`start.sh`运行后会显示。

API Base URL输入http://(local-ip):9090，Secret输入`start.sh`显示的Secret。Add后可进入。

查询本机IP地址：

```bash
ifconfig
```
