---
title: 什么是 TiT (TLS in TLS) 特征以及如何消除特征
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/posts/3df2
published_at: '2026-04-13'
archived_at: '2027-01-02'
category: 13-network-system
tags:
- 计算机网络
- TCP
- TLS
- TiT
- lololowe
- 渗透测试
- 网络安全
summary: 什么是TiT(TLS in TLS)特征以及如何避免识别
license: 版权归原作者所有
content_hash: sha256:83b81d49d540edac7cfff7281e7ace9b9ff88bda055906172176bf8c6001a4f1
---

> **原文标题**：什么是 TiT (TLS in TLS) 特征以及如何消除特征
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/posts/3df2>
> **发布日期**：2026-04-13 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[网络安全](/categories/%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8/)[计算机网络](/categories/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/)[TLS](/tags/TLS/)lololowe2026-04-132026-12-09

# 1. TiT 特征

TiT，全称 **TLS in TLS**（也叫 TLS over TLS），指的是在一条 TLS 加密隧道内部，再传输另一层 TLS 加密数据的流量结构。

## 1.1. 原理

要理解 TiT，先从正常的 HTTPS 访问说起。

当你用浏览器访问谷歌 [https://google.com](/go.html?url=aHR0cHM6Ly9nb29nbGUuY29tLw) 时，数据流是这样的：

![alt text](./images/01.webp)

浏览器和 Google 之间只有一层 TLS，这是正常的HTTPS流量。

当开启了一个基于 TLS 传输的代理节点（如 Trojan、VMess+TCP+TLS、VLESS+WS+TLS），访问谷歌时，数据流变成：

![alt text](./images/02.webp)

GFW 在出口处能看到的，是**节点 TLS 这条外层连接**。而这条外层 TLS 连接内部，传输的正是去往 Google 的内层 TLS 数据——这就是 TLS in TLS，简称 TiT。

## 1.2. 特征表现

TiT 之所以可被检测，不是因为GFW能直接看到内层TLS(除非密码学不存在了)握手,而是因为内层 TLS 握手过程会产生**固定的包长模式和时序特征**。

Xray维护者之一的yuhan6665大佬在介绍Vision流控时讨论过TiT: <https://github.com/XTLS/Xray-core/discussions/1295>

以一次典型的代理访问为例，外层 TLS 建立后，内层 TLS 握手会经历这 5 个关键包：

| 包序 | 方向 | 内容 | 长度特征 |
| --- | --- | --- | --- |
| 第 1 包 | C → S | VLESS 请求头 | 极短，唯一变量是目标地址 |
| 第 2 包 | C ← S | 代理服务器响应 | 极短，几乎固定 |
| 第 3 包 | C → S | TLS Client Hello | 短，主要变量是目标 SNI |
| 第 4 包 | C ← S | TLS Server Hello + 证书 | 较长，变化较大 |
| 第 5 包 | C → S | TLS Finished | 极短，变化极少 |

这个 **“极短-极短-短-长-极短”** 的包长序列，以及 **C→S→C→S→C** 的时序模式，在海量流量中具有显著的统计学特征。对于有了机器学习加持的GFW,这个特征是可以被快速识别的。

# 2. 存在 TiT 的协议

只要代理的**底层传输是 TLS**，且用户访问的目标站点是 **HTTPS**，就必然产生 TiT 结构特征。

以下协议都存在 TiT 特征：

- **Trojan**：协议本身就建立在 TLS 之上，是 TiT 的”原型”，也是最早被大规模检测的对象
- **VMess + TCP + TLS**
- **VLESS + TCP + TLS**（未使用 Vision 流控时）
- **VLESS + WebSocket + TLS**
- **VLESS + gRPC + TLS**
- **VLESS + HTTPUpgrade + TLS**

Xray-examples 项目中也列出了一些协议是否解决了 TiT 问题：

> <https://github.com/chika0801/Xray-examples#%E9%85%8D%E7%BD%AE%E4%BB%8B%E7%BB%8D>

| 协议 | 解决 TLS in TLS |
| --- | --- |
| VLESS-Vision-REALITY | ✅ |
| VLESS-Vision-TLS | ✅ |
| VLESS-gRPC/HTTP2-REALITY | ❌ |
| VLESS-gRPC-TLS | ❌ |
| VLESS-WebSocket/HTTPUpgrade-TLS | ❌ |

即使套了CDN(TLS in TLS + WS(或GRPC)),TiT特征也依然存在。

# 3. 如何消除 TiT 特征

目前主流的 TiT 消除方案分有两个方向：协议层填充、MITM 剥离内层 TLS。

## 3.1. Vision 流控

**XTLS-RPRX-Vision** 的核心思路是：对内层 TLS 握手的 5 个特征包进行**定向填充**，将其长度填充到 900～1400 字节区间，消除包长特征(时序特征依然存在,但也降低了统计概率)。握手完成后，代理对内层 TLS 1.3 数据直接裸奔（零拷贝转发），完全不做额外加密，既消除了包长特征，又提升了性能。

配合以下组合效果更好:

- **代理协议: [VLESS](/go.html?url=aHR0cHM6Ly94dGxzLmdpdGh1Yi5pby9kZXZlbG9wbWVudC9wcm90b2NvbHMvdmxlc3MuaHRtbA)**: 无额外加密的轻量代理协议
- **传输层安全: [REALITY](https://github.com/XTLS/REALITY)**: 借用真实网站（如 `www.apple.com`）的 TLS 证书指纹，让连接从外观上完全模拟正常用户访问,无需自己准备域名以及TLS证书,注意,REALITY如果不搭配Vision,则TiT特征依然存在: <https://github.com/XTLS/Xray-core/discussions/2166>
- **指纹伪装: [uTLS](/go.html?url=aHR0cHM6Ly94dGxzLmdpdGh1Yi5pby9jb25maWcvdHJhbnNwb3J0Lmh0bWw)**(必选): 模拟主流浏览器的 ClientHello 指纹（如 Chrome, Firefox）

**推荐配置**：VLESS + TCP + REALITY + Vision + uTLS

文字教程: [https://vpshub.org/zh/241031_vps_fq/](/go.html?url=aHR0cHM6Ly92cHNodWIub3JnL3poLzI0MTAzMV92cHNfZnEv)
视频教程: [https://v2rayssr.com/reality-2.html](/go.html?url=aHR0cHM6Ly92MnJheXNzci5jb20vcmVhbGl0eS0yLmh0bWw)

REALITY无法套CDN;
套了CDN的节点(TLS in TLS + WS(或GRPC)),一定存在TiT特征。

## 3.2. MITM 剥离内层 TLS

这是从根本上消除 TiT 的另一种思路：在**客户端本地**对 HTTPS 流量进行 MITM(中间人攻击)，剥离掉目标网站的 TLS，仅传输 HTTP 明文给代理节点,相当于内层为HTTP,外层为节点TLS:

![alt text](./images/03.webp)

不良林有过详细的搭建教程: [https://bulianglin.com/archives/xraymitm.html。](/go.html?url=aHR0cHM6Ly9idWxpYW5nbGluLmNvbS9hcmNoaXZlcy94cmF5bWl0bS5odG1sJUUzJTgwJTgy)

节点传输的内层是 HTTP，没有 TiT，时序特征也完全消失。

但这个方案存在**严重的安全隐患**：VPS 服务器可以看到所有明文 HTTP 数据，包括账号密码、Cookie 等敏感信息。如果要用这个方案，一定建议实使用国际大厂的云服务器,比如AWS,Azure等,以确保数据安全。

# 4. 延伸阅读

- [XTLS Vision 简介与配置 - Cascade](/go.html?url=aHR0cHM6Ly9jYXNjYWRlLm1vZS9wb3N0cy94dGxzLXZpc2lvbi1wcm94eS8)
- [XTLS 深入浅出 - yuhan6665](https://github.com/XTLS/Xray-core/discussions/1295)
- [XTLS 使用注意事项 - yuhan6665](https://github.com/chika0801/Xray-examples/blob/main/warning.md)
- [TiT 现状讨论 - Xray-core #1821](https://github.com/XTLS/Xray-core/discussions/1821)
- [MITM 节点搭建与 TiT 特征分析 - bulianglin](/go.html?url=aHR0cHM6Ly9idWxpYW5nbGluLmNvbS9hcmNoaXZlcy94cmF5bWl0bS5odG1s)
- [Xray 各协议配置对比 - chika0801](https://github.com/chika0801/Xray-examples)
- [流量分类识别加密代理? 初探TLS in Any问题 - objshadow](/go.html?url=aHR0cHM6Ly9vYmpzaGFkb3cucGFnZXMuZGV2L3Bvc3RzL3doYXQtaXMtdGxzLWluLWFueS8)
