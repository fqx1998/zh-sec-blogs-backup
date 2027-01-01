---
title: 从 ZeroTier 换到 Tailscale：延迟从 880ms 降到 19ms
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/u8je6eib.html
published_at: '2026-12-11'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 教程
- 软件
- 运维
- OpenWrt
- 软路由
summary: 之前写过一篇 ZeroTier 自建 planet 的教程，能用，但一直想换掉。 主要是客户端太糙了。Mac 上要手动进 /Library/Application Support/ZeroTier/One/ 删掉 planet
  文件再替换，软路由上得进文件管理塞一遍，新设备连进来还要去后台手动打勾授权。每个环节都得自己...
license: 版权归原作者所有
content_hash: sha256:0081824b4ac5e75d1725532f440b2831db6c4e7c3ce154be1ce3a13278bd9d9d
---

> **原文标题**：从 ZeroTier 换到 Tailscale：延迟从 880ms 降到 19ms
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/u8je6eib.html>
> **发布日期**：2026-12-11 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

之前写过一篇 ZeroTier 自建 planet 的教程，能用，但一直想换掉。

主要是客户端太糙了。Mac 上要手动进 `/Library/Application Support/ZeroTier/One/` 删掉 planet 文件再替换，软路由上得进文件管理塞一遍，新设备连进来还要去后台手动打勾授权。每个环节都得自己动手，配置还容易丢。Tailscale 这边一条官方脚本装完，浏览器点一下授权就上线，设备统一在控制台管，子网路由也是点一下批准。两边客户端做得多用心，一比就看出来了。

换掉还有一个原因：我想让软路由下面的 LAN 设备也进组网，平板、NAS、管理页都能从外面访问，不用每台都装客户端。

## 安装 Tailscale

![Tailscale 控制台设备列表](./images/01.webp)

软路由上的 Tailscale 是我从 iStoreOS 的软件商店里下载装的，登录过，只是没宣告子网。装好之后，我用这条命令把 LAN 网段加进去；加完再回控制台把路由批准掉就行。

```bash
tailscale set --advertise-routes=<LAN网段>
```

![批准子网路由](./images/02.webp)

这里有个坑。luci 上那个 tailscale 插件的「接受路由」说明是反的，`--accept-routes` 的意思是接受别人通告的路由，不是允许别人访问本机；它读状态还用错了字段，页面上显示的内容是错的，别按照插件的说明来弄。

我那台云服务器就直接用官方脚本装了，它会自动建好 systemd 服务。为了访问家里的 LAN，我给它开了 `--accept-routes=true` 接收软路由宣告的网段，健康告警就消失了。

密钥过期这块也折腾了一下。我本来想让所有设备都永不过期，结果发现控制台的全局设置只能填 1 到 180 天，没有关闭的选项，只能一台台进设备页面点 Disable key expiry。以后每加一台还得手动再点一次。

![密钥过期只能设 1 到 180 天](./images/03.webp)

## 性能对比

装完我没急着切，先跑了一轮对比。两组结果差别很大，关键看能不能打洞直连。

第一组我测的是云服务器到软路由，ICMP 打 60 个包、间隔 0.2 秒：

| 云服务器 → 软路由 | 丢包 | 平均延迟 | 抖动 |
| --- | --- | --- | --- |
| ZeroTier | 0% | 407ms | 23ms |
| Tailscale | 0% | 605ms | 144ms |

这一组 Tailscale 是亏的：`tailscale ping` 五次全走 DERP 中继，明确写着直连没建立，ZeroTier 那边是 DIRECT。TCP/HTTP 也测了，ZeroTier 建连 0.4 秒左右，Tailscale 要 0.5 到 0.66 秒。所以这个拓扑下是 ZeroTier 赢，延迟低了 200ms，抖动低了 6 倍。

第二组我换成云服务器到 Mac，两边都直连成功：

| 云服务器 → Mac | 平均延迟 |
| --- | --- |
| ZeroTier | 50.8ms |
| Tailscale | 17.0ms |

这组完全反过来，Tailscale 快了三倍。

这么看下来，延迟高低主要看能不能打洞直连，协议本身影响不大。两台都直连的时候 Tailscale 更快；软路由那台因为走了 DERP，就被 ZeroTier 比下去了。

那天晚上给平板装包，正好撞上这事。当时 Tailscale 还在 880ms 的中继状态，27MB 的安装包反复报 EOF 和设备离线，根本传不上去，最后我走 ZeroTier 的 44ms 直连隧道，6 秒就装完了。ZeroTier 那天是真救命，到现在我也没卸。

## 打通 IPv6

第二天我把软路由的 IPv6 弄好了，延迟的问题也跟着解决了。

我跑过那个「开启 IPv6 脚本」，但没生效。查下来发现脚本只是把 `ipv6='0'` 这一行删掉了，不是设成 `1`，也没有建 `wan_6` 接口。OpenWrt 的 PPPoE 必须 `option ipv6 '1'` 才会起 IPv6CP、自动生成 `wan_6` 跑 DHCPv6-PD，删掉等于没开。

我手动修了一遍：把 `network.wan.ipv6` 设成 `1` 重拨，再补一个 `wan_6` 接口（`proto dhcpv6`、`reqaddress try`、`reqprefix auto`），杀掉之前挂在错接口上干扰的 odhcp6c 进程。

结果 LAN 就拿到公网 IPv6 了，`tailscale down/up` 重新打洞之后，状态从 relay 变成直连，延迟从 880ms 掉到 19ms。

这里我得认个错。前一天我单独跑 odhcp6c 没拿到地址，就跟自己说「运营商不给 IPv6」，其实那次探测是无效的，底层 PPPoE 根本没开 IPv6CP。那个结论作废。

## 东京中继故障

切换后的第二天早上，挂在组网里的服务突然全打不开。我一开始以为是搜索服务挂了，结果直连服务的 IP 是通的，走域名就 502。

查到最后才发现服务本身没事，是我 Mac 到软路由这条 Tailscale 链路断了。`tailscale status` 里那台软路由显示 `relay "tok"`，收包一直是 0，双向 ping 全丢。健康检查写得很直白：`could not connect to the 'Tokyo' relay server`。

`tailscale netcheck` 里东京延迟 57ms，排在前面，但 `tailscale status` 收包一直是 0，健康检查也报东京中继连不上，所以 57ms 不能说明当时这条链路可用。两端都把东京选成了 home DERP，打洞没打成，中继又断了，链路自然通不了。

我想绕开国外的中继，自己的云服务器有公网 IP，让它当中继不就行了。Tailscale 支持这个，叫 peer relay：开一个 UDP 端口，配好静态端点，再在 ACL 里加一条 `cap/relay` 的 grant。我全配好了，端口在监听，外面也连得上，但协调服务器一直没把这台机器当成中继下发，另外两台的 netmap 里始终没有它，白忙一场。

重新登录会把 relay 设置清空，得先登录再设；改完还要重启 tailscaled 才会开始监听。

最后我换了个更省事的做法。既然东京连不上，就在 ACL 里把它禁掉，让两端重新选。东京的 region id 是 7，加一行 `derpMap` 把它设成 null 就行。

![ACL 里把东京设成 null](./images/04.webp)

改完之后，状态就从 `relay "tok"` 变成了 `relay "hkg"`，流量走香港中继。重启软路由上的 Tailscale 重新协商后，打洞直接成功了：一开始走公网 IPv4，延迟 17ms，过一会儿又切到了 IPv6。本来只想换个中继，中继反而用不上了。

## 剩下的坑

平板打不开门户域名，报 `ERR_NAME_NOT_RESOLVED`，原因我查了半天才定位到：odhcpd 通过 RA 下发了 ULA DNS，但 dnsmasq 没在这个地址上监听，平板优先用这个失效的 DNS，解析自然失败，关掉 RA 的 DNS 下发就好了。

平板连所有 IPv6 测试站都不通。我先测了软路由本机的 IPv6 是通的，就以为没问题，后来才反应过来本机流量绕过了那条规则。原因是 OpenClash 生成了一条 IPv6 黑洞规则，来自 LAN 的流量直接丢弃；在 OpenClash 里打开 IPv6 支持之后，这条规则就不会再生成。

我切完反代之后，所有 upstream 都超时了。我一开始怀疑是 nginx 和防火墙，结果都不是：`tailscale0` 丢了 IPv4 地址，`tailscale status` 也显示 Starting；我重启 Tailscale 服务后，地址就回来了。以后在软路由上点了会 reload 网络的操作，一定要回读一下 IP，光看进程还在没用。

还有两个小问题。操作前后软路由和 Mac 的 Tailscale 地址都变了，节点 ID 没变，写死旧 IP 的地方得检查一遍。升级也麻烦，软件源里只有旧版，`tailscale update` 在 OpenWrt 构建里又没有，只能下官方静态包手动覆盖，装完之后包管理数据库里存的还是旧版本。

## 现在的用法

现在连平板默认走 Tailscale，IPv6 直连大约 15ms，比 ZeroTier 的 44ms 快，ZeroTier 就降级成备选了，只在 Tailscale 显示中继退化的时候才用。东京那次断链之后，我把故障的中继从 ACL 里禁掉了，两端现在都是直连。云服务器上的反代也全切到了 Tailscale，ZeroTier 服务还在跑。
