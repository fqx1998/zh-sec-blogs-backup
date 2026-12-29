---
title: Docker中的RUN CMD和ENTRYPOINT
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/7f07.html
published_at: '2019-04-06'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Docker
summary: 总结下Docker中的RUN CMD和ENTRYPOINT区别
license: 版权归原作者所有
content_hash: sha256:48ecd73cf0317b10052323f253e7a7970fe80194598a81ea892dfacc60dd154f
---

> **原文标题**：Docker中的RUN CMD和ENTRYPOINT
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/7f07.html>
> **发布日期**：2019-04-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

总结下Docker中的RUN CMD和ENTRYPOINT区别

| 命令 | 用途 | 备注 |
| --- | --- | --- |
| RUN | 执行命令并创建新的镜像层 | 在当前镜像的顶部执行命令，并通过创建新的镜像层，经常用于安装软件包，Dockerfile 中常常包含**多个** `RUN` 指令 |
| CMD | 设置容器启动后默认执行的命令及其参数 | 此命令会在容器启动且 `docker run` **没有指定其他命令时运行**(CMD 能够被 `docker run` 后面跟的命令行参数替换) |
| ENTRYPOINT | 配置容器启动时运行的命令 | 让容器以应用程序或者服务的形式运行 |

# RUN

RUN 指令通常用于安装应用和软件包。

RUN 在当前镜像的顶部执行命令，并通过创建新的镜像层。Dockerfile 中常常包含多个 RUN 指令。

RUN 有两种格式：

1. Shell 格式：`RUN`
2. Exec 格式：`RUN ["executable", "param1", "param2"]`

下面是使用 RUN 安装多个包的例子：

```dockerfile
RUN apt-get update && apt-get install -y \
 bzr \
 cvs \
 git \
 mercurial \
 subversion
```

注意：**apt-get update 和 apt-get install 被放在一个 RUN 指令中执行**，这样能够保证每次安装的是最新的包。如果 apt-get install 在单独的 RUN 中执行，则会使用 apt-get update 创建的镜像层，而这一层可能是很久以前缓存的。

# CMD

CMD 指令允许用户指定容器的默认执行的命令。

此命令会在容器启动且 docker run 没有指定其他命令时运行。

1. 如果 `docker run` 指定了其他命令，CMD 指定的默认命令将被忽略。
2. 如果 `Dockerfile` 中有多个 CMD 指令，**只有最后一个 CMD 有效。**

CMD 有三种格式：

1. Exec 格式：`CMD ["executable","param1","param2"]`
   这是 CMD 的推荐格式。
   2. `CMD ["param1","param2"]` 为 ENTRYPOINT 提供额外的参数，此时 ENTRYPOINT 必须使用 Exec 格式。
2. Shell 格式：`CMD command param1 param2`

Exec 和 Shell 格式前面已经介绍过了。
第二种格式 `CMD ["param1","param2"]` 要与 Exec 格式 的 ENTRYPOINT 指令配合使用，其用途是为 ENTRYPOINT 设置默认的参数。我们将在后面讨论 ENTRYPOINT 时举例说明。

下面看看 CMD 是如何工作的。Dockerfile 片段如下：

```dockerfile
CMD echo "Hello world"
```

运行容器 `docker run -it [image]` 将输出：`Hello world`

但当后面加上一个命令，比如 `docker run -it [image] /bin/bash`，CMD 会被**忽略**掉，命令 bash 将被执行：

`root@10a32dc7d3d3:/#`

# ENTRYPOINT

`ENTRYPOINT` 指令可让容器以应用程序或者服务的形式运行。

`ENTRYPOINT` 看上去与 CMD 很像，它们都可以指定要执行的命令及其参数。不同的地方在于 `ENTRYPOINT` 不会被忽略，一定会被执行，即使运行 `docker run` 时指定了其他命令。

`ENTRYPOINT` 有两种格式：

1. Exec 格式：`ENTRYPOINT ["executable", "param1", "param2"]` 这是 ENTRYPOINT 的推荐格式。
2. Shell 格式：`ENTRYPOINT command param1 param2`

在为`ENTRYPOINT`选择格式时必须小心，因为这两种格式的效果差别很大。

## Exec 格式

`ENTRYPOINT` 的 `Exec` 格式用于设置要执行的命令及其参数，同时可通过 CMD 提供额外的参数。

`ENTRYPOINT` 中的参数始终会被使用，而 CMD 的额外参数可以在容器启动时动态替换掉。

比如下面的 Dockerfile 片段：

```dockerfile
ENTRYPOINT ["/bin/echo", "Hello"]
CMD ["world"]
```

当容器通过 `docker run -it [image]` 启动时，输出为：`Hello world`

而如果通过 `docker run -it [image] CloudMan` 启动，则输出为：`Hello CloudMan`

## Shell 格式

`ENTRYPOINT` 的 `Shell` 格式会忽略任何`CMD`或`docker run`提供的参数。
