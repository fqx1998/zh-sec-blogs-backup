---
title: 命令行下的信息搜集
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/Get_Informations.html
published_at: '2015-09-18'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- information
summary: 使用wmic识别安装到系统中的补丁情况1C:\> wmic qfe get description,installedOn 识别正在运行的服务12C:\>sc query type= serviceC:\>net start
  识别开机启动的程序，包括路径1C:\>wmic startup list full
license: 版权归原作者所有
content_hash: sha256:a6e3dadd7507887ec9c07f45c1d263b5f067f4b6b2e1e75b4af82bc5d182ac2e
---

> **原文标题**：命令行下的信息搜集
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/Get_Informations.html>
> **发布日期**：2015-09-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

使用wmic识别安装到系统中的补丁情况

```routeros
C:\> wmic qfe get description,installedOn
```

识别正在运行的服务

```routeros
C:\>sc query type= service
C:\>net start
```

识别开机启动的程序，包括路径

```lasso
C:\>wmic startup list full
```

ping探测存活主机

```less
D:\>for /L %I in (100,1,254) DO @ping -w 1 -n 1 10.18.180.%I | findstr "TTL=" >> pinglive.txt
```

查看系统中网卡的IP地址和MAC地址

```routeros
D:\>wmic nicconfig get ipaddress,macaddress
```

查看当前系统是否有屏保保护，延迟是多少

```routeros
D:\>wmic desktop get screensaversecure,screensavertimeout
```

查看系统中开放的共享

```applescript
D:\>wmic share get name,path
D:\>net share
```

查看系统中开启的日志

```routeros
C:\>wmic nteventlog get path,filename,writeable
```

清除相关的日志（这里是全部清除）

```stata
wevtutil cl "windows powershell"
wevtutil cl "security"
wevtutil cl "system"
```

查看系统中安装的软件以及版本

```applescript
C:\>wmic product get name,version
```

查看某个进程的详细信息 （路径，命令行参数等）

```applescript
C:\>wmic process where name="chrome.exe" list full
```

终止一个进程

```stylus
D:\>wmic process where name="xshell.exe" call terminate
D:\>ntsd -c q -p 进程的PID
```

显示系统中的曾经连接过的无线密码

```gauss
D:\>netsh wlan show profiles
D:\>netsh wlan show profiles name="profiles的名字" key=clear
```

查看当前系统是否是VMWARE

```golo
C:\>wmic bios list full | find /i "vmware"
```
