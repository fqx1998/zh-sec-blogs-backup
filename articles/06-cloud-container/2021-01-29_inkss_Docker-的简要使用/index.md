---
title: Docker 的简要使用
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/e9bd7c2d
published_at: '2021-01-29'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Shell
- Docker
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍 Docker 的简要使用方法，包括常用命令（镜像与容器的查看、下载、删除、启动等操作）、容器部署的相关参数及具体示例（如部署 portainer、code-service），还附带 oh-my-zsh 和 Node
  的安装命令。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:f56831da845002de03645e913a26158aa0f81e596150c5f5a5c2f5e2d3edd8f8
---

> **原文标题**：Docker 的简要使用
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/e9bd7c2d>
> **发布日期**：2021-01-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*Docker 的简要使用*

2021 年，新年的第一篇文章~

## 一、常用命令

```shell
sudo gpasswd -a ${USER} docker
```

```shell
sudo systemctl restart docker
```

```shell
docker images                      #查看所有本地主机上的镜像
docker pull mysql                  #下载镜像
docker rmi -f ID/name              #删除镜像

docker ps 命令
      -a                           #列出当前正在运行的容器 + 带出历史运行中的容器
      -n=?                         #显示最近创建的容器
      -q                           #只显示容器的编号

docker rm id                       #删除指定的容器，不能删除在运行的容器，如果要强制删除 rm -f
docker rm -f $(docker ps -aq)      #删除所有的容器
docker ps -a -q|xargs docker rm    #删除所有的容器

docker start 容器id                #启动容器
docker restart 容器id              #重启容器
docker stop 容器id                 #停止当前正在运行的容器
docker kill 容器id                 #停止当前容器
```

## 二、部署容器

```shell
--name xxx                    #为容器设置一个别名
--restart=always              #总是重启，主机重启后启动容器
-u "$(id -u):$(id -g)"        #绑定权限，也可单独指定 如 -u root
-p 8910:8080                  #绑定端口，前者为主机，后者为容器
-v "/home/coder:/home/coder"  #绑定目录，前者为主机，后者为容器
-e PASSWORD='******'          #环境变量，根据实际情况而定
```

**部署 portaine**

```shell
sudo docker run -d -p 8915:9000 --restart=always -v /var/run/docker.sock:/var/run/docker.sock --name=portainer  portainer/portainer-ce
```

**部署 code-service**

```shell
sudo docker run -d --name code-server --restart=always -u "$(id -u):$(id -g)" -p 8910:8080 -p 5500:5500 -v "/home/coder/coder-service:/home/coder/project" -v "/home/coder/coder-config:/home/coder/.config" -e PASSWORD='******' codercom/code-server:latest
```

## 三、一些命令

```shell
sh -c "$(wget -O- https://gcore.jsdelivr.net/gh/robbyrussell/oh-my-zsh/tools/install.sh)"
chsh -s /usr/bin/zsh
```

```shell
#安装 NVM
wget -qO- https://gcore.jsdelivr.net/gh/creationix/nvm/install.sh | sh

#刷新环境
osurce ~/.zshrc

#安装 Node 仅linux下可用
nvm install --lts
```
