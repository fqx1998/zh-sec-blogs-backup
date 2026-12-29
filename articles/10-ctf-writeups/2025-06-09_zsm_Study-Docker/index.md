---
title: Study Docker
author: zsm
blog_name: Zsm's blog
blog_url: https://www.zhuangsanmeng.xyz/
source_url: https://www.zhuangsanmeng.xyz/posts/study-docker
published_at: '2025-06-09'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- zsm
- CTF
- Crypto
- 密码学
- Web安全
- 渗透测试
- writeup
- 开发笔记
- docker
summary: 学习docker的一些笔记
license: 版权归原作者所有
content_hash: sha256:c1db209a69bec2554c2671b57db483dd89b3b62056e4ae3138ab548312a55bd1
---

> **原文标题**：Study Docker
> **作者 / 博客**：zsm（[Zsm's blog](https://www.zhuangsanmeng.xyz/)）
> **原文链接**：<https://www.zhuangsanmeng.xyz/posts/study-docker>
> **发布日期**：2025-06-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Study Docker

2025-06-09

[开发](/archive/?category=%E5%BC%80%E5%8F%91)

/

 [docker](/archive/?tag=docker)

785 字

4 分钟

## 中文文档

<https://yeasy.gitbook.io/docker_practice>

## 关于部署

mac可以用docker-desktop，或者是orbstack(这个真的好用xd)，linux就直接指令操作吧。win不推荐，推荐wsl里面搞docker然后映射出来

## 基本知识

```
docker search nginx 寻找镜像 有ok的是官方的docker pull nginx 直接下载docker images 查看镜像docker hub 镜像仓库docker rmi删除镜像
docker run 运行docker run [OPTIONS] IMAGE [COMMAND] [ARG...]-d: 后台运行容器，并返回容器ID。-i: 以交互模式运行容器，通常与 -t 一起使用。-t: 分配一个伪终端。-p HOST_PORT:CONTAINER_PORT: 将主机的端口映射到容器的端口。-v HOST_DIR:CONTAINER_DIR: 将主机目录挂载到容器中。--name NAME: 为容器指定一个名称。-e KEY=VALUE: 设置环境变量。示例运行带有交互终端的 Ubuntu 容器：docker run -it ubuntu在后台运行 Nginx 容器并映射端口：docker run -d -p 8080:80 nginx挂载本地目录到容器中：docker run -v /local/path:/container/path my-image

docker ps 查看容器docker ps -a 查看所有容器（包括停止的）
docker stop 停止容器docker rm 删除容器docker start 启动容器docker stats 查看容器状态docker logs 查看容器日志docker exec 进入容器
docker commit 创建镜像docker save 保存docker load 加载
docker inspect zsm_2 查看容器信息(主要是ip)
docker network create 创建网络--driver 指定网络驱动(默认是bridge)--subnet 指定子网--gateway 指定网关--ip-range 指定ip范围--attachable 是否允许容器加入网络
docker network rm my_custom_network  删除网络docker run -d --name my_container --network my_custom_network nginx 启动容器时指定网络docker network connect my_custom_network my_container  将运行的容器加入网络
```

## compose.yaml编写

### 顶级元素

```
name # 容器组名称services # 容器组,服务networks # 网络volumes: # 卷configs: # 配置secrets: # 密钥
```

## dockerfile编写

```
FROM #指定镜像基础环境RUN #运行自定义命令CMD #容器启动命令或者是参数LABEL #标签EXPOSE #暴露端口ENV #环境变量ADD #添加文件到镜像COPY #复制文件到镜像ENTRYPOINT #容器固定启动命令WORKDIR #工作目录USER #用户VOLUME #挂载目录ARG #参数
```

## 动态端口实现

在ctf题目里面，总有一些题的环境打开后发现端口是不定的，就是这样实现的。想gzctf平台上面是已经自动实现了，自己练习的时候可以用以下方式实现

### 动态端口映射

```
version: "3"services:  server:    build: .    restart: always    ports:      - "2222-2232:2222"  # 这里定义了一个端口范围
```

### 环境变量配置端口

```
version: "3"services:  server:    build: .    restart: always    environment:      SERVICE_PORT: 2222  # 容器内服务监听的端口    ports:      - "${HOST_PORT:-2222}:2222"  # 外部端口可以通过环境变量 HOST_PORT 设置
```

## 注意事项

在用docker打包一个项目时，可以利用`.dockerignore`文件，把不需要直接打包的文件除去，比如`nodejs`项目的`node_modules`文件夹等。

这样的好处是，在docker中去配置环境，避免冲突，也避免了打包时因为内存太大而造成的速度影响

## 未完结

咕咕咕

Study Docker

<https://www.zhuangsanmeng.xyz/posts/study-docker/>

作者

zsm

发布于

2025-06-09

许可协议

MIT

部分信息可能已经过时

[云计算课设](/posts/yjsks/) [Study K8s](/posts/study-k8s/)

[豫ICP备2024048128号-1](https://beian.miit.gov.cn/)

NORMAL | © 2026 zsm |     main

utf-8 | astro  | [RSS](/rss/) [Atom](/atom/) [Sitemap](/sitemap-index.xml)
