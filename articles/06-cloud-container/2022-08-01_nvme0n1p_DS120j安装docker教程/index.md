---
title: DS120j安装docker教程
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/d6db73a6
published_at: '2022-08-01'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- docker
- synology
summary: DS120j安装docker教程 由于DS120j的arm64架构并没有被群晖docker官方支持，但是有很多服务又不得不使用容器化，于是在研
license: 版权归原作者所有
content_hash: sha256:9784d0fc2f2686b1eacb735fd9afae9fadc7d009e4123e1250b008e88f60ea60
---

> **原文标题**：DS120j安装docker教程
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/d6db73a6>
> **发布日期**：2022-08-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

由于DS120j的arm64架构并没有被群晖docker官方支持，但是有很多服务又不得不使用容器化，于是在研究了~~一上午~~两天？之后出现此文。

#### Update 22/8/10

一键脚本

```bash
wget https://raw.fastgit.org/lbr77/CDN/main/synodockerarm.sh -O docker.sh && bash docker.sh

```

### 正文

这里从官网下载aarch64压缩包

```shell
wget https://mirrors.aliyun.com/docker-ce/linux/static/stable/aarch64/docker-20.10.17.tgz
tar xzvf docker-20.10.17.tgz
sudo cp docker/* /usr/bin/
mkdir -p /etc/docker
touch /etc/docker/daemon.json
vi /etc/docker/daemon.json

```

填入以下内容

```json
{
  "storage-driver": "vfs",
  "iptables": false,
  "bridge": "none",
  "data-root": "/docker"
}

```

如果有mirror也可以加进去

```json
{
    "registry-mirrors": ["https://*******.mirror.aliyuncs.com"]
}

```

将`/docker`挂载为硬盘中内容，防止只有2G的系统盘爆炸

```shell
sudo mkdir -p /volume1/@Docker/lib
sudo mkdir /docker
sudo mount -o bind "/volume1/@Docker/lib" /docker

```

打开`/root/startdocker.sh`(不知道群晖用的是systemd还是什么)

```shell
#!/bin/sh

NAME=dockerd
DAEMON=/usr/bin/$NAME
PIDFILE=/var/run/$NAME.pid
DAEMON_ARGS=" --ipv6=false "
PATH=$PATH:/opt/sbin:/opt/bin:/opt/usr/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

mount -o bind "/volume1/@Docker/lib" /docker
iptables -P FORWARD ACCEPT
/usr/bin/dockerd $DAEMON_ARGS

```

运行`chmod +x /root/startdocker.sh`

添加`systemd`

```shell
touch /lib/systemd/system/dockerd.service
vi /lib/systemd/system/dockerd.service

```

```ini
[Unit]
Description=docker's daemon
After=docker-mount.service

[Service]
User=root
WorkingDirectory=/docker
ExecStart=/etc/init.d/S60dockerd
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target

```

添加`docker compose`支持

```sh
VERSION=$(curl -sL https://api.github.com/repos/docker/compose/releases | jq -r ".[0].name")
wget "https://get.daocloud.io/docker/compose/releases/download/${VERSION}/docker-compose-linux-${docker_arch}" -O /usr/local/lib/docker/cli-plugins/docker-compose
chmod +x /usr/local/lib/docker/cli-plugins/docker-compose

```

设置开机自启

```sh
systemctl daemon-reload
systemctl start dockerd # 运行
systemctl enable dockerd # 开机启动

```

安装完成辣
