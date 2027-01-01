---
title: 关于渗透测试中的多层网络代理L2TP+SSR
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/d4819c7d
published_at: '2019-11-30'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- Kali Linux
- L2TP
- SSR
- hihi007
- hihi007's Blog
summary: 关于渗透测试实战中多层网络代理L2TP+SSR 在参加完今年11月底的HackingDAY广州站之后，对于红客联盟Lion的议题中十步杀一人中还是感触比较大的。借助这里展开我们在实战过程中多层网络代理的一些个人见解。
license: 版权归原作者所有
content_hash: sha256:e2ab4d89d4092a113b89c6eb4b51d5ac39f72ba38304c5b3c4336613abbdc986
---

> **原文标题**：关于渗透测试中的多层网络代理L2TP+SSR
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/d4819c7d>
> **发布日期**：2019-11-30 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2019-11-30Updated2020-04-06Words542Reading3m

# 关于渗透测试实战中多层网络代理L2TP+SSR

> 在参加完今年11月底的HackingDAY广州站之后，对于红客联盟Lion的议题中十步杀一人中还是感触比较大的。借助这里展开我们在实战过程中多层网络代理的一些个人见解。

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/image-01.jpg)

> **实验中的环境**
> **L2TP服务器**
> **Electron-SSR**
> **SSR节点**
> **proxychains**

### 0x01 L2TP [本次截图均为虚拟配置，效果为真实效果，请自行修改对应的虚拟配置]

> L2TP Server部署我这里就不做过多的讲解，主要是kali上L2TP配置
> 默认kali是没有安装任何模块的，所以我们需要安装本次主题所讲的L2TP模块

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/gif-01.gif)

```
# 安装L2TP模块 Tips：默认Kali没有安装
$ apt-get install network-manager-l2tp
$ apt-get install network-manager-l2tp-gnome

# 当然除了L2TP还有其他模块
# network-manager-openvpn      network-manager-openvpn-gnome
# network-manager-pptp         network-manager-pptp-gnome
# network-manager-ssh          network-manager-ssh-gnome
# network-manager-fortisslvpn  network-manager-fortisslvpn-gnome
# network-manager-vpnc         network-manager-vpnc-gnome
# network-manager-openconnect  network-manager-openconnect-gnome
```

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/image-02.png)

**安装完成后效果**

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/gif-02.gif)

**配置L2TP**

> 输入你的服务ip地址及用户和密码

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/image-03.png)

> 配置你的IPsec PSK

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/gif-03.gif)

> Tips：小提示如果连接不上请注意你的身份认证方式，如图：

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/image-04.png)

**连接VPN**

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/image-05.png)

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/image-06.png)

### 0x02 Electron-SSR [下载链接后续等我买了OSS存储，放里面在提供大家下载]

**安装Electron-SSR[支持SSR订阅]**

> **直接赋予权限`chmod +x Electron-SSR.AppImage`然后执行，执行完可以关闭命令行，直接搜索app即可打开软件**

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/gif-04.gif)

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/gif-05.gif)

**配置Electron-SSR订阅**

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/gif-06.gif)

### 0x03 proxychains或google插件代理上网

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/image-07.png)

**proxychains代理google浏览器**

```
$ vi /etc/proxychains.conf
# 修改配置文件为SSR的监听端口
# [ProxyList]
# socks5  127.0.0.1 1080
```

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/gif-07.gif)

**Proxy SwitchyOmega插件代理google浏览器**

![image](https://static-hk.gov-cn.cn/static/images/d4819c7d/gif-08.gif)

### 0x04 总结

总的来说，在渗透测试实战过程中精尽量使用多层代理，当然我这是最简单的两层代理，还有更多的，比如代理到tor的网络。等等
