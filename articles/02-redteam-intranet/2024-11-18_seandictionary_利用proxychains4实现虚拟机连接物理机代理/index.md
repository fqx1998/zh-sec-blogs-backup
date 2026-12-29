---
title: 利用proxychains4实现虚拟机连接物理机代理
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/li-yong-proxychains4-shi-xian-xu-ni-ji-lian-jie-wu-li-ji-dai-li
published_at: '2024-11-18'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- proxychains4
summary: 注意： 以下所有内容都是基于Ubuntu20.04系统上所言，以及Kali24.03版本实测能正常使用 引 最近由于虚拟机的使用需求比较大，发现在连接很多网站的时候，会存在访问不了的情况。然而物理机是开着代理的，似乎虚拟机不会走物理机的代理。联想到之前用kali的时候学长教我用proxychain4安装sage的例子，
license: 版权归原作者所有
content_hash: sha256:126f9491f199c8b41bd5792edbd18b2cfadae09d32884c7da3900db710cc6ec1
---

> **原文标题**：利用proxychains4实现虚拟机连接物理机代理
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/li-yong-proxychains4-shi-xian-xu-ni-ji-lian-jie-wu-li-ji-dai-li>
> **发布日期**：2024-11-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**注意：**以下所有内容都是基于Ubuntu20.04系统上所言，以及Kali24.03版本实测能正常使用

## 引

最近由于虚拟机的使用需求比较大，发现在连接很多网站的时候，会存在访问不了的情况。然而物理机是开着代理的，似乎虚拟机不会走物理机的代理。联想到之前用kali的时候学长教我用proxychain4安装sage的例子，这次再次尝试在Ubuntu上使用proxychains4。

## proxychains4的食用指南

kali不需要安装，自带proxychains4，只需从第二部开始看即可

### 1.安装proxychains4

```bash
sudo apt-get install proxychains4
```

### 2.修改配置文件

- 用root打开此路径文件`/etc/proxychains4.conf`
- 在文件末尾加上`socks5 <IP> <port>`
- 以Clash举例来获得IP和port
- 在主页显示的端口就是port

![](./images/01.png)

- 点击允许局域网右侧的三叉，查看网络端口
- `VMware Network Adapter VMnet8`下的Address就是IP

![](./images/02.webp)

- 添加完后将上一行的socks4注释掉

### 3.测试

- 所有执行命令前加上`proxychains4`即可通过代理执行
- 测试
- 执行`curl cip.cc`和`proxychains4 curl cip.cc`
- 可以发现IP地址已经随代理生效发生改变。
- （如果没有，可以尝试将代理改为全局再次尝试）

**注意：**不要使用ping命令来测试，因为SOCKS协议并不支持ICMP包。
