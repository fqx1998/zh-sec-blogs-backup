---
title: 如何在已经有 docker-compose 的环境下启用 docker swarm 并减少影响
author: Todd
blog_name: 去找Todd
blog_url: https://blog.findtodd.com/
source_url: https://blog.findtodd.com/2025/03/29/note-docker-compose-2-swarm
published_at: '2025-03-29'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Hexo Theme Keep
summary: 把生命浪费在美好的事物上
license: 版权归原作者所有
content_hash: sha256:0d50d43de89feffc07318940caa7be9e5666e143abb99e90c5625848345e6c09
---

> **原文标题**：如何在已经有 docker-compose 的环境下启用 docker swarm 并减少影响
> **作者 / 博客**：Todd（[去找Todd](https://blog.findtodd.com/)）
> **原文链接**：<https://blog.findtodd.com/2025/03/29/note-docker-compose-2-swarm>
> **发布日期**：2025-03-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 背景

先说这两个是否冲突？

这两个是肯定可以同时存在的，各自使用自己的命令启动就行，互不干扰。

但是，如果在已经有 docker-compose 的环境下，直接使用 `docker swarm init` 会导致 docker 的网络模式发生变化，导致之前的容器无法访问。

Swarm初始化时会自动创建两个核心网络：

ingress：用于跨节点服务暴露和负载均衡（Overlay类型）
docker_gwbridge：桥接网络，用于Swarm节点间通信及容器对外访问
这些新网络的子网（如默认的172.17.0.0/16）可能与原有Docker Compose的bridge网络（如docker0）冲突 。

# 解决方案：

1. 最安全的方案 ：
   使用 `docker compose down` 停止所有服务，然后使用 `docker swarm init` 初始化 Swarm，再使用 `docker compose up` 启动服务。
2. 影响最小的方案
   手动预创建Swarm网络,并指定子网，避免与现有网络冲突:

   ```bash
   docker network create -d overlay --subnet 10.10.0.0/16 --attachable my_overlay_net
   ```

- 使用 `--attachable` 选项，允许非Swarm容器（如原有Compose容器）加入该网络
- 通过–subnet明确子网范围，避免与现有网络（如172.17.0.0/16）重叠

或者 初始化Swarm时强制使用预定义网络：

```bash
docker swarm init --advertise-addr <管理节点IP> \
  --default-addr-pool 10.20.0.0/16 \
  --default-addr-pool-mask-length 24
```
