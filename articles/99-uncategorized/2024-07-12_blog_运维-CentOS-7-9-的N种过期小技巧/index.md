---
title: 【运维】CentOS 7.9 的N种过期小技巧
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2024/07/%E3%80%90%E8%BF%90%E7%BB%B4%E3%80%91centos-7-9-%E7%9A%84n%E7%A7%8D%E8%BF%87%E6%9C%9F%E5%B0%8F%E6%8A%80%E5%B7%A7
published_at: '2024-07-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- linux
- 脚本
summary: 事情是这样的出生于2009年的高贵的CentOS7.9已经要停止维护了 大人，食大便了 然而作为牛马实习生的我…
license: 版权归原作者所有
content_hash: sha256:6a80b7e69bee888af8817657133a6d045d7f70c8aa02f1732ccf1ce08a9876a7
---

> **原文标题**：【运维】CentOS 7.9 的N种过期小技巧
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2024/07/%E3%80%90%E8%BF%90%E7%BB%B4%E3%80%91centos-7-9-%E7%9A%84n%E7%A7%8D%E8%BF%87%E6%9C%9F%E5%B0%8F%E6%8A%80%E5%B7%A7>
> **发布日期**：2024-07-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

事情是这样的
出生于2009年的高贵的CentOS7.9已经要停止维护了

> 大人，食大便了

[![](./images/01.webp)](/wp-content/uploads/2024/07/wp_editor_md_895ffc3dada309f9e2d9afa978a65ade.jpg)

然而作为牛马实习生的我，用惯了5.x和6.x内核的Debian和Ubuntu，但ld只会用CentOS7.9（他在口嗨），还是内核3.10那种，于是乎开始恶补相关知识

但是呢，在网上很多很多很多博客的源、教程都已经过时了，在折腾一天之后终于忍不住了，不行！我一定要拿小本本记下来，不然我下次还得找！

## CentOS 换源

### 清华源

```
sed -e "s|^mirrorlist=|#mirrorlist=|g" \
-e "s|^#baseurl=http://mirror.centos.org/centos/\$releasever|baseurl=https://mirrors.tuna.tsinghua.edu.cn/centos-vault/7.9.2009|g" \
-e "s|^#baseurl=http://mirror.centos.org/\$contentdir/\$releasever|baseurl=https://mirrors.tuna.tsinghua.edu.cn/centos-vault/7.9.2009|g" \
-i.bak \
/etc/yum.repos.d/CentOS-*.repo
```

## EPEL 换源

暂时tuna源为不可用状态，还是用我自己的吧

```
sudo sed -e 's!^metalink=!#metalink=!g' \
    -e 's!^#baseurl=!baseurl=!g' \
    -e 's!https\?://download\.fedoraproject\.org/pub/epel!https://mirrors.0e7.cn/pub/archive/epel!g' \
    -e 's!https\?://download\.example/pub/epel!https://mirrors.0e7.cn/pub/archive/epel!g' \
    -i /etc/yum.repos.d/epel{,-testing}.repo
```

### LD给的老黄历

```
rpm -ivh http://mirrors.aliyun.com/epel/epel-release-latest-7.noarch.rpm
rpm -ivh https://mirrors.tuna.tsinghua.edu.cn/repoforge/redhat/el7/en/x86_64/rpmforge/RPMS/rpmforge-release-0.5.3-1.el7.rf.x86_64.rpm
rpm -ivh http://repo.mysql.com/mysql-community-release-el7.rpm
rpm -ivh http://nginx.org/packages/centos/7/noarch/RPMS/nginx-release-centos-7-0.el7.ngx.noarch.rpm
rpm -ivh https://mirrors.tuna.tsinghua.edu.cn/ius/ius-release-el7.rpm
rpm -ivh http://repo.webtatic.com/yum/el7/webtatic-release.rpm
rpm -Uvh http://www.elrepo.org/elrepo-release-7.0-2.el7.elrepo.noarch.rpm
```

## 软件安装

### Wireguard

[Wireguard – Installation](https://www.wireguard.com/install/)
这里有高贵的三种方法
Method 1: a signed module is available as built-in to CentOS’s kernel-plus:

```
sudo yum install yum-utils epel-release
sudo yum-config-manager --setopt=centosplus.includepkgs=kernel-plus --enablerepo=centosplus --save
sudo sed -e 's/^DEFAULTKERNEL=kernel$/DEFAULTKERNEL=kernel-plus/' -i /etc/sysconfig/kernel
sudo yum install kernel-plus wireguard-tools
sudo reboot
```

Method 2: users wishing to stick with the standard kernel may use ELRepo’s pre-built module:

```
sudo yum install epel-release elrepo-release
sudo yum install yum-plugin-elrepo
sudo yum install kmod-wireguard wireguard-tools
```

【推荐/RECOMMEND】Method 3: users running non-standard kernels may wish to use the DKMS package instead:

```
sudo yum install https://dl.fedoraproject.org/pub/epel/epel-release-latest-7.noarch.rpm
sudo curl -o /etc/yum.repos.d/jdoss-wireguard-epel-7.repo https://copr.fedorainfracloud.org/coprs/jdoss/wireguard/repo/epel-7/jdoss-wireguard-epel-7.repo
sudo yum install wireguard-dkms wireguard-tools
```

不过对于大多数机器，要全程换源，太难受了，还是用自建源吧，如果第一步安装epel都跑不通那请先对centos进行换源

```
sudo yum install epel-release elrepo-release -y
sudo sed -e 's!^metalink=!#metalink=!g' \
    -e 's!^#baseurl=!baseurl=!g' \
    -e 's!https\?://download\.fedoraproject\.org/pub/epel!https://mirrors.0e7.cn/pub/archive/epel!g' \
    -e 's!https\?://download\.example/pub/epel!https://mirrors.0e7.cn/pub/archive/epel!g' \
    -i /etc/yum.repos.d/epel{,-testing}.repo
sudo curl -o /etc/yum.repos.d/jdoss-wireguard-epel-7.repo https://mirrors.0e7.cn/copr.fedorainfracloud.org/coprs/jdoss/wireguard/repo/epel-7/jdoss-wireguard-epel-7.repo
sudo sed -i "s/download.copr.fedorainfracloud.org/mirrors.0e7.cn/g" /etc/yum.repos.d/jdoss-wireguard-epel-7.repo
sudo yum install wireguard-dkms wireguard-tools -y
```

### Docker

```
# sudo yum remove -y docker docker-client docker-client-latest docker-common docker-latest docker-latest-logrotate docker-logrotate docker-engine
sudo yum install -y yum-utils device-mapper-persistent-data lvm2
sudo yum-config-manager --add-repo http://mirrors.tuna.tsinghua.edu.cn/docker-ce/linux/centos/docker-ce.repo
sudo sed -i 's+https://download.docker.com+https://mirrors.tuna.tsinghua.edu.cn/docker-ce+' /etc/yum.repos.d/docker-ce.repo
sudo yum install -y docker-ce docker-ce-cli containerd.io
sudo systemctl start docker
sudo systemctl enable docker
```

## 防火墙

### 切换firewall为iptables

```
systemctl stop firewalld
systemctl disable firewalld
yum install iptables-services
systemctl enable iptables
```

### 清空防火墙规则

```
iptables -F
iptables -X
iptables -Z
iptables -t nat -F
iptables -t nat -X
iptables -t nat -Z
iptables -t mangle -F
iptables -t mangle -X
iptables -t mangle -Z
iptables -P INPUT ACCEPT
iptables -P FORWARD ACCEPT
iptables -P OUTPUT ACCEPT
mkdir -p /etc/sysconfig/
service iptables save
iptables-save > /etc/sysconfig/iptables
```

### 写在最后

推友：你们搞安全的最后真的会变成运维吗？
我：😭还真是
