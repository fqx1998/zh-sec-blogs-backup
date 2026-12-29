---
title: 利用阿里云搭建VPN // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/aliyun-vpn-setup.html
published_at: '2016-06-24'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 世界那么大，我想要去看看~
license: 版权归原作者所有
content_hash: sha256:e127f08f1cfe9b685914a65c78ef1380a28bbcd2331cc2f3995f0f90caebf472
---

> **原文标题**：利用阿里云搭建VPN // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/aliyun-vpn-setup.html>
> **发布日期**：2016-06-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20160624

科学上网—-利用阿里云ECS架设VPN

# 原理

1. 阿里云上ECS上架设VPN
2. 本地连接使用VPN拨号到阿里云ECS
3. 使用阿里云实现翻墙等功能

# 首先要台国外IP的服务器

# 架设VPN

## 安装ppp pptpd iptables

ppp 数据链层协议
pptpd VPN服务类型
iptables 防火墙，用来消息转发
`yum install ppp pptpd iptables`
安装后的版本信息

```
$ lsb_release -a
LSB Version:    :base-4.0-amd64:base-4.0-noarch:core-4.0-amd64:core-4.0-noarch
Distributor ID: CentOS
Description:    CentOS release 6.6 (Final)
Release:    6.6
Codename:   Final
$ pptpd --version
pptpd v1.4.0
$ iptables --version
iptables v1.4.7
```

## 配置ppp DNS 信息

### 编辑 options.pptpd 配置文件

```
vim /etc/ppp/options.pptpd
```

修改为一下内容 去掉前面的#

```
ms-dns 8.8.8.8
ms-dns 8.8.4.4
```

## 配置ppp VPN帐号信息

### 编辑chap-secrets配置文件

```
vim /etc/ppp/chap-secrets
```

### 设置规则为VPN帐号 服务类型 VPN密码 IP,若IP为*则代表所有IP都可以使用该帐号密码

```
# Secrets for authentication using CHAP
# client    server  secret          IP addresses
SeeSea   pptpd   wing       *
```

这里帐号是SeeSea 密码是wing

## 配置pptpd

### 编辑options.pptpd 配置文件

```
vim /etc/pptpd.conf
```

### 修改成一下内容，将注释去掉即可

```
localip 192.168.0.1
remoteip 192.168.0.234-238,192.168.0.245
```

## 配置内核支持转发

### 编辑sysctl.conf 配置文件

```
vim /etc/sysctl.conf
```

### 找到第7行进行修改 修改结果为

```
net.ipv4.ip_forward = 1
```

### 重新加载内核配置项

```
sysctl -p
```

## 配置iptables

### 首次运行 iptables 查看iptables运行状态

```
service iptables status
iptables: Firewall is not running
```

**启动iptables服务**

```
iptables -L -n
```

## 配置规则

### 第一次配置

```
iptables -A INPUT -i lo -j ACCEPT #允许127.0.0.1访问本地服务
iptables -A INPUT -m state --state ESTABLISHED -j ACCEPT #允许访问外部服务
iptables -A INPUT -p icmp -m icmp --icmp-type 8 -j ACCEPT #允许 ping
iptables -A INPUT -p tcp --dport 22 -j ACCEPT #开启 ssh 端口
```

### 已经配置 iptables

设置转发策略（because 阿里云是双网卡，内网eth0,外网eth1）

```
iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -o eth1 -jMASQUERADE
```

### 设置VPN端口策略

```
iptables -A INPUT -p tcp --dport 1723 -j ACCEPT
```

### 保存iptables 选项并重新启动iptables

```
service iptables save
```

##Finally

```
service iptables restart #重新启动 iptables
sudo service pptpd restart #重新启动 pptpd
sudo chkconfig iptables on #开机启动 iptables
sudo chkconfig pptpd on #开机启动 pptpd
sudo iptables -P INPUT DROP #加载防火墙策略
```

# 各种参考资料

[![阿里云](http://blog.sina.com.cn/s/blog_3eba8f1c0102uxyc.html)](http://blog.sina.com.cn/s/blog_3eba8f1c0102uxyc.html "阿里云")
[![阿里云Centos配置iptables防火墙](http://blog.abv.cn/?p=50)](http://blog.abv.cn/?p=50 "阿里云Centos配置iptables防火墙")

EOFCHECKSUM_OK
