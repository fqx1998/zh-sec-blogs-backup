---
title: 软路由 iStoreOS 24.10 升 25.12：opkg 换 apk 后的升级记录
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/zhlnoo69.html
published_at: '2026-12-10'
archived_at: '2027-01-01'
category: 13-network-system
tags:
- 教程
- 运维
- OpenWrt
- 软路由
summary: 这台 NanoPi R5S 是我家的主路由，承担拨号和内网服务，另外挂了一块数据盘放对象存储。iStoreOS 24.10 在今年 9 月停止安全更新，25.12 又把包管理器从 opkg 换成了 apk。 升级跨度比版本号大内核从
  6.6 跳到 6.12。iStoreOS 的文档写明了：不支持从 24.10 保留配置...
license: 版权归原作者所有
content_hash: sha256:6849e0e55d89be19a1aaf8763106d1cc8089fd35da4fe7edb6de6f6872a22881
---

> **原文标题**：软路由 iStoreOS 24.10 升 25.12：opkg 换 apk 后的升级记录
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/zhlnoo69.html>
> **发布日期**：2026-12-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这台 NanoPi R5S 是我家的主路由，承担拨号和内网服务，另外挂了一块数据盘放对象存储。iStoreOS 24.10 在今年 9 月停止安全更新，25.12 又把包管理器从 opkg 换成了 apk。

## 升级跨度比版本号大

内核从 6.6 跳到 6.12。iStoreOS 的文档写明了：不支持从 24.10 保留配置升级。它的「保留配置」会把已安装的软件包一起带过去。opkg 的包进了 apk 系统，apk 不认识，opkg 又已经不存在。

内核模块的问题更直接。旧内核编译的 kmod 留在 overlay 里，会盖住新固件的模块。网卡和存储驱动加载失败，机器就先断网。

我一开始也想省事，直接保配置刷。看完文档和升级脚本后放弃了：脚本会把 overlay 里的 opkg 包状态重建出来，等于把旧包原样带进新系统。

## 备份：系统备份不够

后台的「维护 - 系统备份」能备份配置和软件包，但它只适合同大版本回退。24.10 的备份恢复不到 25.12。

我先看了 `/etc/sysupgrade.conf`，里面只有注释。nginx 的 conf.d、代理组件的配置目录、SSH 公钥、crontab 都不在默认保留列表里，系统备份不会带走。

把路径补进去，再生成配置备份：

```
/etc/shadow
/etc/passwd
/etc/group
/etc/dropbear
/etc/nginx/conf.d
/etc/crontabs
/root/.tdl
/root/.ssh
/root/.bark-key
```

备份做了三份：overlay 全量、配置、手动文件（静态编译的 ffmpeg、tdl 和几个软链）。设备上放一份，电脑上再拷一份。overlay 那份用 `gzip -t` 验过，确认能完整解压。

固件从 iStoreOS 的下载站拿，跟 `version.latest.v2` 里的 SHA256 对比一致才用。

## 接线：网口名称和默认路由

设备搬到电脑旁边，网线插 LAN 口。

扩展坞的网口不是 en4。用 `networksetup -listallhardwareports` 查出来，那个 RJ45 在系统里叫 `USB 10/100 LAN`，设备名是 en9。en4 到 en6 是另外几个口。

第二个问题是插上后电脑断网。扩展坞网口通过 DHCP 从软路由拿到了地址和网关，macOS 的服务顺序又把它排在 Wi-Fi 前面，默认路由被抢走。所有流量都往一个没有外网的网口走。

给 en9 配静态地址，网关留空，关掉 IPv6：

```
networksetup -setmanual "USB 10/100 LAN" <同网段地址> 255.255.255.0 0.0.0.0
```

这样只有软路由所在的网段走网线，电脑上网还是走 Wi-Fi。

## 恢复出厂和刷机：顺序不能反

官方流程是备份配置、恢复出厂、恢复配置、保留配置刷 25.12。

有人会先刷机再清旧包。刷完系统里没有 opkg，apk 又不认旧包，清理工具都不在。旧文件还会盖住新固件。顺序反过来就清不干净。

恢复出厂后，LAN 地址回到默认，root 是空密码，ttyd 的 7681 端口默认开着。我直接从这里进去恢复配置，没有接显示器和键盘。

恢复用 `sysupgrade -r`，固件放 `/tmp`，再执行 `sysupgrade`。设备自动重启。

## 刷完之后要修的服务

### DNS

dnsmasq 的上游被旧配置指向了本机的 5053 和 5054 端口，那是代理组件的 DoH 端口。代理组件还没装回来，所有查询都返回 REFUSED。

删掉 doh 相关配置，显式写上游：

```
uci delete dhcp.@dnsmasq[0].doh_server
uci add_list dhcp.@dnsmasq[0].server='223.5.5.5'
uci add_list dhcp.@dnsmasq[0].server='119.29.29.29'
```

### ZeroTier

新版 zerotier 的 init 脚本只读 `zerotier.global` 段，旧配置里叫 `sample_config`。服务起来直接报 disabled。

把 enabled 和 secret 迁到 global 段，join 里的 network 保留，节点就回来了。分配到的地址和升级前一样。

### 代理组件

25.12 的 iStore 索引和 apk 源里都没有代理组件。我去它的项目主页看了下，已经提供 apk 包，下载后用 `apk add --allow-untrusted` 装上。核心和订阅配置从备份恢复，服务能正常启动。

### iStore 应用

`apk list` 看不到 `app-meta-*`。iStore 有自己的索引，要用 `is-opkg info` 和 `is-opkg install`。几个常用应用都是这么装回去的。

### LuCI 的 403

新版 LuCI 对未登录请求直接返回 403，正文就是登录页。浏览器能正常显示。curl 看到 403 不代表配置错了。

### nginx

25.12 的 apk 源里有原生 nginx，但和 iStore 那套不是一回事。iStore 的 `app-meta-nginx` 才会生成 `/etc/nginx/uci.conf`，之前那堆 vhost 和证书路径才对得上。装错的话配置要重写。

## 操作层面

dropbear 上跑长命令会断连。`apk update`、`apk add` 这种，用 `setsid` 放后台，写日志，再轮询结果。前台跑经常半路断开。

BusyBox 的 `nc` 只支持 `nc IP PORT`，带 `-w` 或 `-v` 会直接打印用法，退出码还是 1。我拿它测端口时误判过几次。测连通性用 `echo | nc IP PORT`，别看退出码。

软路由没有拨号线路的时候，我用电脑做临时 NAT。代理软件的 TUN 会抢 `1/8` 到 `223/8` 的路由，转发流量进去就断，得先把 TUN 关掉。

ZeroTier 在二次 NAT 下和远端打洞失败。远端访问 ZeroTier 地址上的对象存储端口时报 `No route to host`，但同一局域网内的电脑走 ZeroTier 是通的。临时用 SSH 反向隧道加一条 OUTPUT DNAT 兜住，回家接上拨号线路后再撤掉。

## 结果和回退

现在跑的是 iStoreOS 25.12.6，apk 包管理，没有 opkg 残留。

数据盘自动挂回，Docker 的 data-root 还在原来的位置，容器全部自动启动。反向代理的域名正常，对象存储的健康检查返回 200。内网那台 NAS 的反代暂时 502，因为它不在当前网络，回家接上就恢复。

回退路径留着：overlay 全量备份在，真出问题就刷回 24.10.8 再恢复。

## 几条经验

先读发行版自己的升级说明，不要只看 OpenWrt 上游。iStoreOS 的「不支持保配置」写在它自己的文档里。

这次升级我没有一直坐在机器旁边敲命令。用一根网线把机器的 LAN 口接到电脑，给电脑那块网卡配一个同网段的静态地址，剩下的交给 AI 助手，通过 SSH 和本地终端完成。我负责插线，以及它要管理员权限时点确认。

前提是电脑和机器在同一个二层网络，机器恢复出厂后还能用空密码或 ttyd 进去。中途如果机器重启后地址变了，助手需要重新找到它，这一步最好有人盯着。

跨包管理器的升级，心态上就当重装系统。时间主要花在刷完后没起来的服务上。
