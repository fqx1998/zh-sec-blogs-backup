---
title: 火星救援：拯救我的微软商店
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/iAiG24tV
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 13-network-system
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: 微软商店一直有个段子：不开梯子连不上，开了梯子也连不上，跟服务器架在火星上似的。 前阵子在 Windows 10 上，这两种情况让我同时碰上了。平时接有线网，只开系统代理、不开 TUN。开代理时商店连首页都刷不出来，关掉代理首页倒是能进，但应用更新全报错，下载进度一直卡在
  0 字节。翻了下 Wind
license: 版权归原作者所有
content_hash: sha256:ca086bb60e9651845830fba81b7c75b3a0771ba2a76f22bbe1e0e84324406c69
---

> **原文标题**：火星救援：拯救我的微软商店
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/iAiG24tV>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted
*8 days ago*

Updated
*7 days ago*

By
*mian*

*13~17 min*
read

微软商店一直有个段子：不开梯子连不上，开了梯子也连不上，跟服务器架在火星上似的。

前阵子在 Windows 10 上，这两种情况让我同时碰上了。平时接有线网，只开系统代理、不开 TUN。开代理时商店连首页都刷不出来，关掉代理首页倒是能进，但应用更新全报错，下载进度一直卡在 0 字节。翻了下 Windows Update 的历史日志，同样的失败记录已经有一百多条。

不想靠重启碰运气，也不想为了商店长期开着 TUN，干脆直接翻日志查。

## 开代理进不去：UWP 的回环隔离

开着系统代理进商店时，日志里全是 `0x80072EFD`，连不上 `storeedge.microsoft.com` 的报错有上百条，首页接口 `/v9.0/pages/home` 直接请求失败。但在终端里用 `curl` 测同一批地址，不管直连还是走本地代理，都能正常拿到 HTTP 200。

网络没问题，是 Windows 的 UWP 沙箱拦住了。微软商店跑在 AppContainer 里，系统默认禁止 AppContainer 进程访问本机回环地址（`127.0.0.1`）。本地代理正好监听在回环口上，普通桌面软件能直接连，商店的请求全被回环隔离挡住了。

临时开一下 TUN 模式，商店确实能连上，后台卡住的下载也能动一会儿，但只要关掉 TUN，不到半分钟又停了。不想常年开 TUN，也不想把所有 UWP 应用全放行，可以用管理员终端跑 Windows 自带的 `CheckNetIsolation.exe`，只给微软商店和商店购买组件加回环豁免：

```powershell
# 查看当前回环豁免名单
CheckNetIsolation.exe LoopbackExempt -s

# 仅放行微软商店和购买组件（撤销时把 -a 换成 -d）
CheckNetIsolation.exe LoopbackExempt -a -n=Microsoft.WindowsStore_8wekyb3d8bbwe
CheckNetIsolation.exe LoopbackExempt -a -n=Microsoft.StorePurchaseApp_8wekyb3d8bbwe
```

加完后保持系统代理开着、TUN 关着，商店首页和下载页都能正常打开了。查了下 TCP 连接表，`WinStore.App` 已经直接连上本地代理端口。

## 首页恢复了，更新依然报 `0x80D03805`

首页能进了，点更新还是失败，报错全是 `0x80D03805`（`DO_E_BLOCKED_BY_NO_NETWORK`）。意思是 Windows 传递优化服务（Delivery Optimization，`DoSvc`）判定当前没有网络连接，把队列里五十多个系统组件和应用的下载任务全暂停了。

查了一圈，同一台机器在不同接口下报出来的联网状态完全对不上：

| 检查方式 | 结果 |
| --- | --- |
| 浏览器、终端常规请求 | 正常上网 |
| `Get-NetConnectionProfile` | 以太网 IPv4 为 `Internet`，IPv6 为 `LocalNetwork` |
| 系统底层 `GetNetworkConnectivityHint` | `ConnectivityLevel = 3`（`InternetAccess`） |
| WinRT 应用接口 `GetNetworkConnectivityLevel()` | `ConstrainedInternetAccess`（网络受限） |
| 网络计费接口 `GetConnectionCost()` | `Unrestricted`，无流量或漫游限制 |
| 传递优化服务（`DoSvc`） | `0x80D03805`，队列任务全部 `Paused` |

拿下面两行 PowerShell 就能直接读到 UWP 应用看到的联网级别：

```powershell
$net = [Windows.Networking.Connectivity.NetworkInformation,Windows.Networking.Connectivity,ContentType=WindowsRuntime]::GetInternetConnectionProfile()
$net.GetNetworkConnectivityLevel()
```

底层明明显示有网，到了应用层就成了 `ConstrainedInternetAccess`。

Windows 判定网络连通性依赖 NCSI（网络连接状态指示器）主动探测。手动把几项探测测了一遍：`http://www.msftconnecttest.com/connecttest.txt` 直连和走代理都返回 HTTP 200，内容也是标准的 `Microsoft Connect Test`，`dns.msftncsi.com` 的 A/AAAA 解析同样正常，只有 `ipv6.msftconnecttest.com` 不通。看了下路由表，有线网卡只有局域网 IPv6 地址，没有 `::/0` 的公网 IPv6 默认路由。

先用管理员权限重启了 `DoSvc`，状态没变，重试下载还是 0 字节。接着怀疑是纯内网 IPv6 干扰了判断，把网卡的 IPv6 绑定（`ms_tcpip6`）临时关掉等了两分钟，应用层还是 `ConstrainedInternetAccess`。

最后切管理员权限翻了传递优化服务的内部日志（`Get-DeliveryOptimizationLog`），按报错关键词过滤了一下，全都是同一条记录：

```
Captive Portal detected on network '以太网'
(hr:0x80D03805) [onecore\enduser\deliveryoptimization\core\swarm.cpp, 274]
```

Captive Portal（强制门户），就是酒店、机场连公共 Wi-Fi 时弹出来的网页登录认证。一根直接插在路由器上的网线，硬是被 Windows 当成了还没点登录的公共热点。前面重启 `DoSvc` 没用，也是因为它重启后从系统读到的还是这个旧的受限状态。

想重启负责 NCSI 的 `NlaSvc`（网络位置感知）和它依赖的 `netprofm`（网络列表服务）来刷一下状态，结果报错：

```
[SC] ControlService 失败 1061:
服务无法在此时接受控制信息。
```

这两个服务不支持手动重启。

## 家用网线怎么成了公共热点

家里并没有认证页，打开事件查看器查了下 `Microsoft-Windows-NCSI/Operational` 里的事件 4042，想看看是什么时候被误判的。整个 12 月记下来的七条热点异常，原因全是 `ActiveHttpProbeFailedHotspotDetected`，而且触发时间非常有规律：

| 日期 | 星期 | Windows NCSI 事件 4042 记录时间 |
| --- | --- | --- |
| 12-01 | 周二 | 05:03:47、05:03:54 |
| 12-04 | 周五 | 05:03:39 |
| 12-08 | 周二 | 05:03:24 |
| 12-11 | 周五 | 05:03:34 |
| 12-15 | 周二 | 05:03:48 |
| 12-18 | 周五 | 05:03:21 |
| 12-22 | 周二 | 05:03:33 |

全在周二和周五的 05:03，同一时间的 System 日志里还跟着 DNS Client 的 1014 超时事件。

进路由器后台一看，计划任务里正好设着**每周二、周五 05:02 定时重启**。

时间点对上之后，经过就很简单了：电脑长期不关机，路由器在 05:02 重启时，局域网口和网关会比外网 WAN 拨号早几十秒恢复。不少路由器固件（例如华硕）默认开着“WAN 中断的浏览器导页通知”（`Enable WAN down browser redirect notice`），外网还没连上时会把 HTTP 请求劫持重定向到路由器的断网提示页。Windows 的 NCSI 探测刚好在这几十秒里拿到这个跳转，直接把网络标成了 Captive Portal，状态降级为 `ConstrainedInternetAccess`。几分钟后外网拨号通了，浏览器和常规软件不看这个标记，照常上网，但 UWP 应用和传递优化服务就一直卡在这个状态里，除非网络状态重新初始化。

先去路由器后台把“WAN 中断的浏览器导页通知”关掉，省得下次定时重启又触发误判。

## 重连网卡刷新状态

服务不让重启，又不想重启电脑，清掉 NCSI 误判最直接的办法是重连一下对应网卡，让系统触发 `CapabilityReset` 重新探测（注意不要在没有备用通道的远程连接上直接断唯一网卡）：

```powershell
$nic = Get-NetAdapter -Name '以太网' -ErrorAction Stop
try {
    Restart-NetAdapter -Name $nic.Name -Confirm:$false -ErrorAction Stop
} finally {
    foreach ($attempt in 1..6) {
        Start-Sleep -Seconds 2
        $status = (Get-NetAdapter -Name $nic.Name).Status
        if ($status -eq 'Up') { break }
        if ($status -eq 'Disabled') {
            Enable-NetAdapter -Name $nic.Name -Confirm:$false
        }
    }
}
```

网卡断了大概五秒后重新连上，NCSI 马上记了一条 `ActiveDnsProbeSucceeded`。再查 `GetNetworkConnectivityLevel()`，已经从 `ConstrainedInternetAccess` 回到 `InternetAccess`，传递优化里原本全是 `Paused` 的任务也开始缓存下载了。

给卡在队尾的应用点重试时，刚开始下载返回了一次 HTTP 403。把 URL 里的 `P1` 参数按 Unix 时间戳换算了一下，旧链接的签名几小时前就已经过期了。好在网络恢复后商店很快自动刷新了带新有效期的下载地址，几百 MB 的安装包十几秒就下完，AppX 部署日志显示新版已经暂存（Stage）成功。如果目标应用当时还开着，商店进度会停在 95%（`BlockedOnUser`），关掉旧版应用就会完成切换。

[杂记](/categories/杂记)

[windows](/tags/windows)

License:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Share

### Further Reading

[Dec 24, 2026

#### 火星救援：拯救我的微软商店

微软商店一直有个段子：不开梯子连不上，开了梯子也连不上，跟服务器架在火星上似的。 前阵子在 Windows 10 上，这两种情况让我同时碰上了。平时接有线网，只开系统代理、不开 TUN。开代理时商店连首页都刷不出来，关掉代理首页倒是能进，但应用更新全报错，下载进度一直卡在 0 字节。翻了下 Wind](/archives/iAiG24tV)

[Dec 9, 2026

#### 用Apple Watch 睡眠数据建一套可解释的健康分析模型

消费级可穿戴设备已经能稳定产出分期睡眠和夜间生理信号，但面向终端的各类睡眠指标，大多还停留在黑箱加权阶段：给出一个 0–100 的综合分，再附一个“精力”或“恢复度”，既没有明确的物理量纲，也解释不了今天为什么比昨天低了一截。 这背后其实是一个很标准的建模与工程问题：只基于 Apple Watch](/archives/mhCQUiwJ)

[Nov 24, 2026

#### 人类将何去何从

一　疯话 二〇二一年夏天，我毕业。 假如那年有人在校门口拦住我，说：两年以后，会有第一个像样的通用人工智能；再过三年，它会在几乎每一个智力领域里，把人类最精锐的那一批，受过多年专业训练的专家、顶尖的工程师和数学家，一个接一个地比下去。它起初笨得很，9.11 和 9.9 哪个大都说不利索，可一年多以后](/archives/MvqqN8Fk)

[OLDER

记一次查到汇编与 CPU 里的 LuaJIT 偶现故障](/archives/BuYCe15A)
[NEWER

用 GPT-Live、IM 与卡片单片机，打造专属于你的 AI Agnet助手](/archives/cWc1aGVQ)
