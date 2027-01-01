---
title: docker php7.4-apache FFI模块安装 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/a197f2d6-01d0-4f73-ab19-7bc7e1b1c728
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: php7.4以上版本 docker运行 docker run --rm -p 9090:80 -v `pwd`:/var/www/html php:7.4-apache docker外执行 docker ps sudo docker
  exec -it [id] /bin/bash //进入容器&#
license: 版权归原作者所有
content_hash: sha256:73211a187f33e88b780e5bf7b7e442c3e88a80ecfbe19e5fb9774c30e7f85df2
---

> **原文标题**：docker php7.4-apache FFI模块安装 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/a197f2d6-01d0-4f73-ab19-7bc7e1b1c728>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

- php7.4以上版本

![image-20240722032046399](https://oss.n0o0b.com/img/202407220320431.png)

docker运行

```shell
docker run --rm -p 9090:80 -v `pwd`:/var/www/html php:7.4-apache
```

docker外执行

```shell
docker ps
sudo docker exec -it [id] /bin/bash //进入容器内
```

docker内执行

```shell
apt-get update
apt-get install libffi-dev
docker-php-ext-install ffi
echo 'ffi.enable=true'>/usr/local/etc/php/conf.d/uploads.ini
exit
```

docker外执行

```shell
docker restart [id]
```
