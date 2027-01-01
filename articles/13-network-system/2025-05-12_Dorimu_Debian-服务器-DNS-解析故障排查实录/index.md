---
title: Debian 服务器 DNS 解析故障排查实录
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/05/12/debian-dns-error
published_at: '2025-05-12'
archived_at: '2027-01-01'
category: 13-network-system
tags: []
summary: 记录一次 Debian 服务器 UDP DNS 解析失败的故障排查过程。
license: 版权归原作者所有
content_hash: sha256:4dfa7e278129fa0da61c61ef2fffc2bbdeb69ed02fd497e4768a5f13f9dbcfbb
---

> **原文标题**：Debian 服务器 DNS 解析故障排查实录
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/05/12/debian-dns-error>
> **发布日期**：2025-05-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

285 字

1 分钟

Debian 服务器 DNS 解析故障排查实录

2025-05-12

[运维](/archive/?category=%E8%BF%90%E7%BB%B4)

/

 [DNS](/archive/?tag=DNS)

/

 [教程](/archive/?tag=%E6%95%99%E7%A8%8B)

/

 [服务器](/archive/?tag=%E6%9C%8D%E5%8A%A1%E5%99%A8)

/

 [Debian](/archive/?tag=Debian)

统计加载中...

## 前言

上次 Ubuntu 的 DNS 出错后，Debian 服务器的 DNS 也炸了。怎么炸 DNS 跟我这么有缘？

## 问题背景

Debian 服务器出现诡异现象：

- 使用公共 DNS（如 `8.8.8.8` 或 `223.5.5.5`）无法解析域名
- 使用局域网自建 DNS（如 `192.168.0.254`）解析正常

## 排查过程

### 1. DNS 连通性测试

```bash
nc -zuv 223.5.5.5 53 # 输出: Connection succeeded!
```

公共 DNS 的 53 端口可达。

> 疑惑 ing

### 2. DNS 配置检查

```bash
cat /etc/resolv.conf# 输出:# nameserver 223.5.5.5# nameserver 8.8.8.8
```

> 挺正常的 qwq

### 3. 防火墙规则

```bash
sudo iptables -L -n -v | grep 53
```

> 没啥问题~

### 4. dig查询

```bash
# UDP 查询（失败）dig @223.5.5.5 aliyun.com +short# 输出: ;; communications error: timed out
# TCP 查询（成功！）dig +tcp @223.5.5.5 aliyun.com +short# 输出: 106.11.253.83 140.205.60.46 ...
```

UDP DNS 查询被拦截，TCP DNS 正常。

### 5. 网络抓包取证

```bash
sudo tcpdump -i any port 53 -w dns.pcap
```

抓包结果：

- 只有 外发 DNS 请求（`A? aliyun.com`）
- 无 响应数据包 返回

### 6. 连接追踪验证

```bash
sudo conntrack -L -p udp --dport 53# 输出: 0 flow entries
```

UDP 请求未建立连接，响应包在传输过程中被丢弃。

> 真逆天

## 结论

暂且还不知道是什么问题，可能是中间网络设备拦截的？docker 之类的也排除过了，有没有朋友知道的留下解决方案？

## 解决方案

### 强制使用 TCP 协议解析

```bash
# 修改 /etc/resolv.confecho "options use-vc" | sudo tee -a /etc/resolv.conf
```

### 自建DNS

> 留个坑

Debian 服务器 DNS 解析故障排查实录

<https://blog.dorimu.cn/2025/05/12/debian-dns-error/>

作者

Dorimu

发布于

2025-05-12

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[解决wsl安装缓慢的问题](/posts/wsl-install/) [愉快地捞人之旅](/posts/laoren/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
