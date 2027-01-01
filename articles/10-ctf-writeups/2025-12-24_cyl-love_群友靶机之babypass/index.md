---
title: 群友靶机之babypass
author: cyl-love
blog_name: cyl 的知识库
blog_url: https://cyl-love.github.io/
source_url: https://cyl-love.github.io/posts/24144.html
published_at: '2025-12-24'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: Web 安全、CTF 与渗透测试学习笔记
license: 版权归原作者所有
content_hash: sha256:74bd1e0083729c967439ee8060e0926ea1245d6f8d3e597f07ab34760ada4880
---

> **原文标题**：群友靶机之babypass
> **作者 / 博客**：cyl-love（[cyl 的知识库](https://cyl-love.github.io/)）
> **原文链接**：<https://cyl-love.github.io/posts/24144.html>
> **发布日期**：2025-12-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

获取靶机地址：https://maze-sec.com/

QQ群：`660930334`

# 配置：

```mysql
靶机用VirtualBox制作，VMware导入可能网卡不兼容
用户:todd 密码:qq660930334
1. 启动虚拟机时按`e`键进入GRUB编辑模式
2. 修改启动参数：将`ro`改为`rw single init=/bin/bash`
3. 按Ctrl+X启动进入单用户模式
vim /etc/network/interfaces
allow-hotplug ens33
iface ens33 inet dhcp

ip link set ens33 up
dhclient ens33

reboot -f
```

# 主机发现

![image-20251127131611170](./images/01.webp)

# 端口扫描

![image-20251127133658991](./images/02.webp)

# tip点探索

## 80端口探测

```
进去一个hello world f12查看源码提示有套tms，进去/tms发现一套旅游管理系统，但是没看出来是什么常见的cms
```

![image-20251127133717637](./images/03.webp)

## 目录扫描

```
dirsearch -u http://192.168.44.137/tms
```

![image-20251127134208613](./images/04.webp)

## 信息泄露

```
把200响应包都看看，发现readme.txt有前后端账号密码的泄露
```

![image-20251127160112757](./images/05.webp)

```
Username : admin
Password : Test@123

Username : anuj@gmail.com
Password : Test@123
```

```
分别登录上去，发现后端没有什么实质的业务响应，前端登录也没有啥，在这里卡了一会，去扫描历史漏洞啥的，没看出来点在哪，想起来就两个服务22和80，尝试用这个账号密码去登录
```

![image-20251127160416546](./images/06.webp)

![image-20251127160432659](./images/07.webp)

# ssh连接获取权限

```
两个账号都分别尝试，都可以登录上去，查看sudo权限，发现都没有相应的权限，想着admin用户权限应该比anuj权限大，所以在admin下探索
```

![image-20251127162218081](./images/08.webp)

![image-20251127162241358](./images/09.webp)

# flag1

```
flag{user-0bb3c30dc72e63881db5005f1aa19ac3}
```

```
admin权限打开home下有个welcome，里面有个user.txt,就是flag1
```

![image-20251127162454884](./images/10.webp)

```
拿到flag1，flag2应该是在root下的。在这里又顿了，探测了圈，逻辑没连起来。想到ssh连接是tms下的账号密码复用联动，那么是不是tms的数据库里面有root的账号密码，然后ssh就拿到root权限了呢
```

# tip点再探索

## tms配置文件

```
现在是想要进数据库，先找找配置文件有没有账号密码
```

![image-20251127162835327](./images/11.webp)

```
tms_user/secure_password
```

## mysql探索

![image-20251127163135083](./images/12.webp)

![image-20251127163118200](./images/13.webp)

```
确实存在root的账号密码，所以逻辑连接起来了
root/fd50619cd7026f0f32272f77f4da6e92【md5加密】
Root@456
```

![image-20251127163252772](./images/14.webp)

# ssh连接获取权限

![image-20251127163341436](./images/15.webp)

# flag2

```
flag{root-bb289959b86dd81869df2eb9a7f3602a}
```

# 总结

```
就是信息泄露+账号密码复用+mysql操作+ssh连接
```
