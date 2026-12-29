---
title: Tryhackme-easy-RootMe
author: Wh1teJ0ker
blog_name: Wh1teJ0kerのBlog
blog_url: https://wh1tej0ker.github.io/
source_url: https://wh1tej0ker.github.io/post/tryhackmeeasyrootme-1bz4w8.html
published_at: '2024-08-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Ladder@日常练习
license: 版权归原作者所有
content_hash: sha256:b89526e98cf496333f862f6cb3986a28b41bd660c696abc6fa0e280926b5e4bb
---

> **原文标题**：Tryhackme-easy-RootMe
> **作者 / 博客**：Wh1teJ0ker（[Wh1teJ0kerのBlog](https://wh1tej0ker.github.io/)）
> **原文链接**：<https://wh1tej0ker.github.io/post/tryhackmeeasyrootme-1bz4w8.html>
> **发布日期**：2024-08-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

August 14, 2024 ·  ·

目录

# Tryhackme-easy-RootMe

# Reconnaissance

1. Scan the machine, how many ports are open?

```
2
```

nmap扫描

```
─$ nmap -sV 10.10.24.147
Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-02-27 03:47 EST
Nmap scan report for 10.10.24.147 (10.10.24.147)
Host is up (0.29s latency).
Not shown: 998 filtered tcp ports (no-response)
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0)
80/tcp open  http    Apache httpd 2.4.29 ((Ubuntu))
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 39.87 seconds
```

2. What version of Apache is running?
   根据上述扫描结果得出

```
2.4.29
```

3. What service is running on port 22?

```
ssh
```

4. Find directories on the web server using the GoBuster tool
   ​

   ![](./images/01.webp)

   ​
5. What is the hidden directory?

```
/panel/
```

# Getting a shell

在上面找到相关路径之后，是一个文件上传的入口，同时还有一个uploads，是上传文件的存放地址

​

![](./images/02.webp)

​

经测试仅对后缀名进行了过滤

通过后缀名加数字成功绕过，但是直接使用正向的连接失效，可能是禁了进口的流量，开始反弹shell

不知道什么缘故，kali虚拟机一直接受不到shell，主机上成功弹出来了，卡了好久，不知道什么原因（

​

![](./images/03.webp)

​

```
$ cd var/www
$ ls
html
user.txt
```

第一个shell的位置

# Privilege escalation

到了提权的位置。第一个提示说SUID提权

```
find / -user root -perm -4000 -print 2>/dev/null
find / -perm -u=s -type f 2>/dev/null
find / -user root -perm -4000 -exec ls -ldb {} ;
```

得到以下信息

```
/usr/lib/dbus-1.0/dbus-daemon-launch-helper
/usr/lib/snapd/snap-confine
/usr/lib/x86_64-linux-gnu/lxc/lxc-user-nic
/usr/lib/eject/dmcrypt-get-device
/usr/lib/openssh/ssh-keysign
/usr/lib/policykit-1/polkit-agent-helper-1
/usr/bin/traceroute6.iputils
/usr/bin/newuidmap
/usr/bin/newgidmap
/usr/bin/chsh
/usr/bin/python
/usr/bin/chfn
/usr/bin/gpasswd
/usr/bin/sudo
/usr/bin/newgrp
/usr/bin/passwd
/usr/bin/pkexec
/snap/core/8268/bin/mount
/snap/core/8268/bin/ping
/snap/core/8268/bin/ping6
/snap/core/8268/bin/su
/snap/core/8268/bin/umount
/snap/core/8268/usr/bin/chfn
/snap/core/8268/usr/bin/chsh
/snap/core/8268/usr/bin/gpasswd
/snap/core/8268/usr/bin/newgrp
/snap/core/8268/usr/bin/passwd
/snap/core/8268/usr/bin/sudo
/snap/core/8268/usr/lib/dbus-1.0/dbus-daemon-launch-helper
/snap/core/8268/usr/lib/openssh/ssh-keysign
/snap/core/8268/usr/lib/snapd/snap-confine
/snap/core/8268/usr/sbin/pppd
/snap/core/9665/bin/mount
/snap/core/9665/bin/ping
/snap/core/9665/bin/ping6
/snap/core/9665/bin/su
/snap/core/9665/bin/umount
/snap/core/9665/usr/bin/chfn
/snap/core/9665/usr/bin/chsh
/snap/core/9665/usr/bin/gpasswd
/snap/core/9665/usr/bin/newgrp
/snap/core/9665/usr/bin/passwd
/snap/core/9665/usr/bin/sudo
/snap/core/9665/usr/lib/dbus-1.0/dbus-daemon-launch-helper
/snap/core/9665/usr/lib/openssh/ssh-keysign
/snap/core/9665/usr/lib/snapd/snap-confine
/snap/core/9665/usr/sbin/pppd
/bin/mount
/bin/su
/bin/fusermount
/bin/ping
/bin/umount
```

这是靶机上的信息，我们需要找到异常，此此时尝试在自己主机上使用相同命令

```
/usr/bin/fusermount3
/usr/bin/kismet_cap_hak5_wifi_coconut
/usr/bin/kismet_cap_linux_bluetooth
/usr/bin/netkit-rsh
/usr/bin/ntfs-3g
/usr/bin/kismet_cap_nxp_kw41z
/usr/bin/kismet_cap_linux_wifi
/usr/bin/chfn
/usr/bin/kismet_cap_rz_killerbee
/usr/bin/passwd
/usr/bin/pkexec
/usr/bin/netkit-rcp
/usr/bin/su
/usr/bin/kismet_cap_ti_cc_2540
/usr/bin/mount
/usr/bin/umount
/usr/bin/chsh
/usr/bin/newgrp
/usr/bin/kismet_cap_ti_cc_2531
/usr/bin/kismet_cap_nrf_51822
/usr/bin/kismet_cap_ubertooth_one
/usr/bin/kismet_cap_nrf_52840
/usr/bin/vmware-user-suid-wrapper
/usr/bin/kismet_cap_nrf_mousejack
/usr/bin/gpasswd
/usr/bin/netkit-rlogin
/usr/bin/sudo
/usr/sbin/mount.cifs
/usr/sbin/mount.nfs
/usr/sbin/pppd
/usr/lib/openssh/ssh-keysign
/usr/lib/polkit-1/polkit-agent-helper-1
/usr/lib/xorg/Xorg.wrap
/usr/lib/dbus-1.0/dbus-daemon-launch-helper
```

发现/usr/bin/python不应该存在

[python | GTFOBins](https://gtfobins.github.io/gtfobins/python/#suid)

在这里找到相关的提权方式

​

![](./images/04.png)

​

```
cd root
ls
root.txt
cat root.txt
```

‍

[Tryhackme-easy-Pickle Rick](https://wh1tej0ker.github.io/post/tryhackmeeasypickle-rick-1vlraf.html)
[Tryhackme-easy-Agent Sudo](https://wh1tej0ker.github.io/post/tryhackmeeasyagent-sudo-z1k6ga4.html)
