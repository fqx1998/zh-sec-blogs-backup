---
title: 去中心化通讯协议Matrix
author: blog
blog_name: Easton Man's Blog
blog_url: https://blog.eastonman.com/
source_url: https://blog.eastonman.com/posts/matrix
published_at: '2020-10-07'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- decentralized
- distributed
- matrix
- synapse
summary: 在现在这个时代，所有的聊天软件不可避免地会遭到审查，那么如何能够将个人隐私牢牢地掌握在自己手中呢？有不少人使用较为安全的支持e2e加密的软件Telegram，但是国内无法正常访问，本文教你如何搭建类似的e2e加密的国内可以正常使用的聊天软件——Matrix。
license: 版权归原作者所有
content_hash: sha256:58da8a345b5c7b14520d4aaf6880e968921d561950310ed95d81334546b94bf6
---

> **原文标题**：去中心化通讯协议Matrix
> **作者 / 博客**：blog（[Easton Man's Blog](https://blog.eastonman.com/)）
> **原文链接**：<https://blog.eastonman.com/posts/matrix>
> **发布日期**：2020-10-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Systems](/categories/systems/) · 2020-10-07 · zh

[#decentralized](/tags/decentralized/)[#distributed](/tags/distributed/)[#matrix](/tags/matrix/)[#synapse](/tags/synapse/) · 3 min

# written in 2020 — details may be outdated

## 写在前面[#](#写在前面)

在现在这个时代，所有的聊天软件不可避免地会遭到审查，那么如何能够将个人隐私牢牢地掌握在自己手中呢？有不少人使用较为安全的支持e2e加密的软件Telegram，但是国内无法正常访问，本文教你如何搭建类似的e2e加密的国内可以正常使用的聊天软件——Matrix。

## Matrix[#](#matrix)

[Matrix](https://matrix.org/)是一个去中心化的通讯协议，功能丰富，架构健壮。与客户端直接通讯的服务端可以自行部署，无需担心在国内无法访问。

[![](./images/01.webp)](/_astro/image.BEAF16V_.png)

由于使用的是http api，所以部署非常方便，第三方客户端的开发也十分便捷。目前matrix生态十分丰富，还有不少bot、bridge等增加它的功能。

## Synapse[#](#synapse)

Synapse是一个最常用的matrix服务端软件，使用Python编写，由matrix官方维护，是我们部署matrix服务端的最佳选择。

Matrix官方还有开发一个Golang的版本，但是仍在Beta阶段，短期内不建议部署。

因为Python版本多环境复杂，我们首先考虑使用Docker进行部署，官方的docker 镜像位于[Docker Hub](https://hub.docker.com/r/matrixdotorg/synapse)

，直接使用问题也不大，有一点小问题我们很快就会讲到。

因为环境变量较多，我们自然是选择docker-compose 来部署和管理，docker-compose的安装教程位于<https://docs.docker.com/compose/install/>，没有安装的可以按照官网提示安装。

synapse官方有example位于<https://github.com/matrix-org/synapse/blob/master/contrib/docker/docker-compose.yml>，使用了traefic作为反向代理，不太符合我的需求，在此提供一份我使用的compose file

```yaml
version: '2.4'
volumes:  db:    name: synapse_db
networks:  synapse:    name: synapse    ipam:      config:        - subnet: 172.23.1.0/24
services:
  synapse:    #image: reg.techminer.org/library/synapse:latest    image: matrixdotorg/synapse:latest    container_name: synapse    # Since synapse does not retry to connect to the database, restart upon    # failure    restart: unless-stopped    # See the readme for a full documentation of the environment settings    environment:      - SYNAPSE_CONFIG_PATH=/data/homeserver.yaml    networks:      synapse:        ipv4_address: 172.23.1.2    volumes:      - ./files:/data    depends_on:      - db
  db:    image: postgres:12-alpine    container_name: synapse_db    restart: unless-stopped    # Change that password, of course!    environment:      - POSTGRES_USER=synapse      - POSTGRES_PASSWORD=MammalMatrixPretty      # ensure the database gets created correctly      # https://github.com/matrix-org/synapse/blob/master/docs/postgres.md#set-up-database      - POSTGRES_INITDB_ARGS=--encoding=UTF-8 --lc-collate=C --lc-ctype=C    volumes:      - db:/var/lib/postgresql/data    networks:      synapse:
```

然后我们`docker-compose up -d`就可以开始运行了。

方便起见我把tls放在反向代理上，就不在synapse中配置cert了，印象中Matrix要求使用tls也就是https用于通信，所以一个有效的证书是避不开的了。对于证书我推荐使用[Acme.sh](https://github.com/acmesh-official/acme.sh)，文档见链接。TLS的配置我就不赘述了。

此处需要注意的是反向代理需要一些额外的配置，官方已经有[建议](https://github.com/matrix-org/synapse/blob/develop/docs/reverse_proxy.md)，此处列举一个我使用的HAProxy配置。

```
frontend https  bind :::443 v4v6 ssl crt /etc/ssl/haproxy/ strict-sni alpn h2,http/1.1
  # Matrix client traffic  acl matrix-host hdr(host) -i matrix.example.com  acl matrix-path path_beg /_matrix  acl matrix-path path_beg /_synapse/client
  use_backend matrix if matrix-host matrix-path
frontend matrix-federation  bind :::8448 v4v6 ssl crt /etc/ssl/haproxy/synapse.pem alpn h2,http/1.1  default_backend matrix
backend matrix  server matrix 127.0.0.1:8008
```

## Client[#](#client)

由于Matrix是一个开放的协议，任何人都可以为它编写客户端。

所有的客户端见[官方页面](https://matrix.org/clients/)。

目前开发得比较完善的客户端是[Element](https://element.io/)，原名Riot.im。

至此，我们已经安装好服务端和客户端了，可以按照指示创建一个新用户并愉快地开始聊天了。

## Known Bugs[#](#known-bugs)

~~Python的Twisted库Bug导致发注册邮件等无法使用TLSv1.2，所以如果使用的邮件服务商不支持旧的TLS版本，那么还需要更改Dockerfile使用nightly的Twisted。~~ 2021-08-03 Update: Twisted库已经修复了这个Bug。

目前其实就算是Element开发得也不是很完善，然后发布版本缺乏测试，经常引入新bug。

还有就是synapse这个服务端是用Python写的，性能非常抱歉，尤其是相当消耗硬盘I/O，3000iops的ssd都能给占满活动时间。

## Conclusion[#](#conclusion)

其实主要还是感受一下这样的去中心化即时聊天形式，matrix协议使用的去中心化方式带来的federation查询时主要消耗性能的地方，尤其是对于曾经存在过的HomeServer，Synapse没有做区分，导致不停地重复查询已经不可能查询到的federation API。

如果是真正想要体验良好的聊天体验的话还是建议使用[Telegram](https://telegram.org/)。
