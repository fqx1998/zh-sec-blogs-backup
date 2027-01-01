---
title: OpenVPN
author: C1oudfL0w0
blog_name: 雲流のLowest World
blog_url: https://c1oudfl0w0.github.io/blog/
source_url: https://c1oudfl0w0.github.io/blog/2026/05/07/OpenVPN
published_at: '2026-05-07'
archived_at: '2027-01-01'
category: 13-network-system
tags: []
summary: OpenVPN 是一款强大且高度灵活的 VPN 守护进程。它支持 SSL/TLS 安全协议、以太网桥接、通过代理或 NAT 进行 TCP 或 UDP 隧道传输。此外，它还支持动态 IP 地址和 DHCP，可扩展至数百或数千用户，并可移植到大多数主流操作系统平台
  参考： <https://wiki.archlinux.o...
license: 版权归原作者所有
content_hash: sha256:da1efc3e5062f420ac0322271b642dbec3434313b006f9811279df531ca855f6
---

> **原文标题**：OpenVPN
> **作者 / 博客**：C1oudfL0w0（[雲流のLowest World](https://c1oudfl0w0.github.io/blog/)）
> **原文链接**：<https://c1oudfl0w0.github.io/blog/2026/05/07/OpenVPN>
> **发布日期**：2026-05-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

OpenVPN 是一款强大且高度灵活的 VPN 守护进程。它支持 SSL/TLS 安全协议、以太网桥接、通过代理或 NAT 进行 TCP 或 UDP 隧道传输。此外，它还支持动态 IP 地址和 DHCP，可扩展至数百或数千用户，并可移植到大多数主流操作系统平台

参考：

<https://wiki.archlinux.org/title/OpenVPN>

# 环境搭建

由于我的公网 vps 无了，只好用两台机器进行环境模拟

服务端：192.168.231.170

客户端：192.168.231.196

服务端上 docker-compose.yml

```yaml
version: '3'
services:
  openvpn:
    image: kylemanna/openvpn
    container_name: openvpn
    cap_add:
      - NET_ADMIN	# 提供网络管理权限，用于创建虚拟网卡
    ports:
      - "1194:1194/udp"
    restart: always
    volumes:
      - ./openvpn-data:/etc/openvpn
```

生成服务端配置：

```bash
docker-compose run --rm openvpn ovpn_genconfig -u udp://192.168.231.170
```

![](./images/01.webp)

初始化 PKI：

```bash
docker-compose run --rm openvpn ovpn_initpki
```

![](./images/02.webp)

![](./images/03.webp)

此处的密码设置为 123456，在后面要求输入 pass 时填入密码即可生成服务端证书

然后就可以启动 openvpn 服务了

```bash
docker-compose up -d
```

---

# 客户端连接

服务端创建一个 client01 的用户

```bash
docker-compose run --rm openvpn easyrsa build-client-full client01 nopass
```

![](./images/04.webp)

然后将生成的证书打包为 ovpn 文件

```bash
docker-compose run --rm openvpn ovpn_getclient client01 > client01.ovpn
```

![](./images/05.webp)

接下来把这个 ovpn 文件传给客户端进行连接

![](./images/06.webp)

连接成功，同时分配了一个 ip 192.168.255.6

ping 和 traceroute 验证一下

![](./images/07.webp)

此处代理之后第一跳是服务端的虚拟 ip，而不是当前路由器的 ip
