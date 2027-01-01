---
title: Docker入门
author: MooSe
blog_name: MooSe的小窝
blog_url: https://mooseqaq.github.io/
source_url: https://mooseqaq.github.io/2024/07/26/Docker%E5%85%A5%E9%97%A8
published_at: '2024-07-26'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF-Web 1
- Docker复现 1
- Linux 1
- Web-SSRF 1
- Web-awd 1
- Web-文件包含 1
- ctfshow 2
- 前端 2
- 数据库 1
- 文件包含 1
- 比赛 1
summary: Docker教程文章https://docker.easydoc.net Docker命令参考：https://docs.docker.com/engine/reference/commandline/run/ WSL安装：安装
  WSL | Microsoft Learn WSL安装控制面
license: 版权归原作者所有
content_hash: sha256:6f3fd11031b388b067fd282df5ffc95f06b460c6e66baa6ebe2765108308cad6
---

> **原文标题**：Docker入门
> **作者 / 博客**：MooSe（[MooSe的小窝](https://mooseqaq.github.io/)）
> **原文链接**：<https://mooseqaq.github.io/2024/07/26/Docker%E5%85%A5%E9%97%A8>
> **发布日期**：2024-07-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

MooSe2024-07-262024-07-29

- Docker教程文章[https://docker.easydoc.net](https://docker.easydoc.net/)
- Docker命令参考：<https://docs.docker.com/engine/reference/commandline/run/>
- WSL安装：[安装 WSL | Microsoft Learn](https://learn.microsoft.com/zh-cn/windows/wsl/install)

## WSL安装

### 控制面板启用WSL

- 打开 “控制面板”，选择 “程序”，然后点击 “启动或关闭 Windows 功能”
- 在显示的列表中找到

  1. “适用于 Linux 的 Windows 子系统”，勾选
  2. “虚拟机平台”，勾选

  随后会重启电脑

### Install wsl

- 在管理员模式下打开 PowerShell 或 Windows 命令提示符
- 输入 命令后重启：

```powershell
wsl --install
```

### 安装 Linux 发行版

打开微软商店，我选择安装的是Ubuntu，直接搜Ubuntu，下载后打开即可

### 配置

初次打开会要求设置username和password

- 这边密码是不会显示的，确认后Enter
- 其他设置可以不用处理，即可直接执行命令

![image-20240728154240332](./images/01.webp)

## Docker使用·复现CTF赛题

> 先思考一个问题：怎么使用docker复现ctf赛题，如果给你`Dockerfile`怎么办，如果给你`docker-compose.yml`怎么办

要使用 Docker 复现 CTF（Capture The Flag）赛题，可以根据提供的 `Dockerfile` 或 `docker-compose.yml` 文件进行操作

### 使用 Dockerfile

1. **准备环境** 确保已经安装 Docker
2. **获取 Dockerfile** 确保你有 Dockerfile 文件 如果没有，创建一个名为 `Dockerfile` 的文件，并将内容粘贴进去。
3. **构建镜像** 打开终端，导航到 Dockerfile 所在的目录，然后执行以下命令**构建镜像**：

   ```bash
   docker build -t ctf-challenge .
   ```

   其中，`ctf-challenge` 是你给这个镜像起的名字
4. **运行容器** 构建成功后，运行以下命令启动容器：

   ```bash
   docker run -d -p 80:80 ctf-challenge
   ```

   这会在后台运行容器，并将容器的端口 80 映射到主机的端口 80

### 使用 docker-compose.yml

1. **准备环境** 确保已经安装 Docker 和 Docker Compose（Docker Desktop已经安装好）
2. **获取 docker-compose.yml** 确保你有 docker-compose.yml 文件 （如果没有，创建一个名为 `docker-compose.yml` 的文件，并将内容粘贴进去）
3. **启动服务** 打开终端，导航到 docker-compose.yml 所在的目录，然后执行以下命令启动服务：

   ```bash
   docker-compose up -d
   ```

   这会根据 docker-compose.yml 文件中的配置启动所有定义的服务。
