---
title: 比赛运维杂记
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2018/06/16/%E6%AF%94%E8%B5%9B%E8%BF%90%E7%BB%B4%E6%9D%82%E8%AE%B0
published_at: '2018-06-16'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- ctf
summary: '0x00 : 前言又是一届校赛了。学弟在配环境的时候一直问我相关的问题，然而我以前的笔记找不到了，今天偶然找到了，索性直接发出来吧。这是第一次参加校赛时候配环境的记录了，两年前吧，比较naive，有很多地方不全面。'
license: 版权归原作者所有
content_hash: sha256:d83038dfb66475d48592cc9910f979c4704261510ad293b4543325ee02f69b4a
---

> **原文标题**：比赛运维杂记
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2018/06/16/%E6%AF%94%E8%B5%9B%E8%BF%90%E7%BB%B4%E6%9D%82%E8%AE%B0>
> **发布日期**：2018-06-16 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 : 前言

又是一届校赛了。学弟在配环境的时候一直问我相关的问题，然而我以前的笔记找不到了，今天偶然找到了，索性直接发出来吧。这是第一次参加校赛时候配环境的记录了，两年前吧，比较naive，有很多地方不全面。

## 0x01 基本信息

查看基本信息`uname -a` 或者 `cat /proc/version`
查看`centOS` 系统版本 `rpm -q centos-release`

## 0x02 更新(centOS为例)

### 1.备份

```bash
mv /etc/yum.repos.d/CentOS-Base.repo /etc/yum.repos.d/CentOS-Base.repo.backup
```

### 2.下载yum配置文件

```bash
cd /etc/yum.repos.d/
wget http://mirrors.163.com/.help/CentOS6-Base-163.repo
```

### 3.生成缓存

```bash
yum makecache
```

### 4.更新

```bash
yum -y update
```

安装32位库

```bash
sudo yum install xulrunner.i686
```

## 0x03 守护进程的配置

### 1.安装

```bash
yum -y install xinetd
```

### 2.配置

`/etc/services` 下先添加自己的服务端口信息
`/etc/xinetd.d/` 下添加自己的服务

```
service pwn_test
{
    disable = no //打开
    port = 50001
    socket_type = stream
    server = /home/pwn100/pwn100
    wait = no
    user = pwn_user
}
```

之后重启服务就好了`service xinetd restart`

## 0x04 socat

### 1.

```bash
wget –no-cache http://www.convirture.com/repos/definitions/rhel/6.x/convirt.repo -O /etc/yum.repos.d/convirt.repo
yum makecache
yum install socat
```

### 2.

如果要socat去配置pwn服务，写一个bash脚本

```bash
nohup socat TCP4-LISTEN:10001,fork EXEC:./pwn100 >/dev/null 2>&1 &
```

给x权限后运行即可

## 0x05 其他杂项配置

安装32bit库

```bash
yum install libstdc++-devel.i686 glibc.i686 libgcc.i686 libstdc++.i686 glibc-devel.i686
```

## 0x06 抓流量

```bash
#!/bin/sh
file_path="/home/sycfiles/pwn_log/"
file_name=`date "+%H%M"`
path=$file_path$file_name
killall  tcpdump233
nohup tcpdump233 -i eth1 tcp port 50001 -w $path  >/dev/null 2>&1 &
```

```bash
#0 */1 * * * 用户 脚本路径
0 */1 * * *  root   /root/pwn_log.sh
```

## 0x07 其他

主要是注意目录、文件权限以及fork炸弹之类的搅屎棍行为的限制，最好还是docker吧，比较方便。
