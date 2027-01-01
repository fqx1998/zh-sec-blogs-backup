---
title: docker常用命令
author: sh1k4ku
blog_name: sh1k4ku's blog
blog_url: https://sh1k4ku.github.io/
source_url: https://sh1k4ku.github.io/docker%E5%B8%B8%E7%94%A8%E5%91%BD%E4%BB%A4
published_at: '2023-04-18'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- docker
summary: 不想老是搜了
license: 版权归原作者所有
content_hash: sha256:b57ac6129831c29d31e882962abe2f5e2dc49a5426d83068f74207d0b7b561d3
---

> **原文标题**：docker常用命令
> **作者 / 博客**：sh1k4ku（[sh1k4ku's blog](https://sh1k4ku.github.io/)）
> **原文链接**：<https://sh1k4ku.github.io/docker%E5%B8%B8%E7%94%A8%E5%91%BD%E4%BB%A4>
> **发布日期**：2023-04-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

不想老是搜了

# 镜像操作

- 拉取镜像

  ```ebnf
  docker pull image_name
  ```
- 搜索镜像

  ```ebnf
  docker search image_name
  ```
- 镜像列表

  ```ebnf
  docker images
  ```
- 删除镜像

  ```ebnf
  docker rmi image_name
  ```

# 容器操作

- 启动镜像建立容器

  ```routeros
  docker run image_name
  ```

  - 建立并打开 STDIN，和shell交互

    ```applescript
    docker run -it image_name
    ```
  - 挂载文件夹

    ```shell
    docker run -v $"pwd":/share image_name
    #docker run -it -v "$PWD":/home/share christoftorres/osiris
    ```
  - 指定容器名

    ```routeros
    docker run --name=container_name image_name
    ```
- 查看容器列表

  ```css
  docker ps -a
  ```
- 启动容器

```crmsh
docker start container_name
```

- 启动并交互

  ```crmsh
  docker start -i container_name
  ```
- 关闭容器

  ```arduino
  docker stop container_name
  ```
- 重启容器

  ```ebnf
  docker restart container_name
  ```
- 删除容器

  ```bash
  docker rm container_name
  ```

  - 删除指定镜像的所有容器

    ```reasonml
    docker rm $(docker ps -a | grep "image_name" | awk '{print $1}')
    ```
- 文件拷贝

  - 当前目录->容器

    ```bash
    docker cp file_name container_name:/file_path
    ```
  - 容器->当前目录

    ```armasm
    docker cp  container_name:file_name
    ```
