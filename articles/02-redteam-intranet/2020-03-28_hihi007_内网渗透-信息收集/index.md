---
title: 内网渗透-信息收集
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/acb0a01
published_at: '2020-03-28'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags:
- 内网安全
- hihi007
- hihi007's Blog
summary: 内网渗透测试常用命令 信息收集篇(不定期更新)
license: 版权归原作者所有
content_hash: sha256:89ceebc321a06f389f717204be3fcb0e2313f5e49297447ab9e1d8d1efcb95fa
---

> **原文标题**：内网渗透-信息收集
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/acb0a01>
> **发布日期**：2020-03-28 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2020-03-28Updated2020-04-06Words421Reading3m

# 内网渗透测试常用命令

## 信息收集篇(不定期更新)

### windows命令

```
#查看网络配置
$ ipconfig /all

#查询操作系统和版本信息
$ systeminfo | findstr /B /C:"OS Name" /C:"OS Version"

#查看系统体系结构
$ echo %PROCESSOR_ARCHITECTURE%

#查看安装的软件及版本
$ wmic product get name,version

#Powershell查看安装的软件及版本
$ powershell "Get-WinObject -class Win32_Product | Select-Object -Property name,version"

#查询本机服务信息
$ wmic service list brief

#查看进程列表和进程用户
$ tasklist

#查看进程信息
$ wmic process list brief

#查看启动程序信息
$ wmic startup get command,caption

#查看任务计划
$ schtasks /query /fo LIST /v

#查看主机开机时间
$ net statistics workstation

#查询用户列表
$ net user

#查询本地管理员（包含域用户）信息
$ net localgroup administrators

#查看当前在线用户
$ query user || qwinsta

#列出或断开本地计算机与所连接的客户端之间的会话
$ net session

#查看端口列表、本机开放端口所对应的服务和程序
$ netstat -ano

#查看系统的详细信息
$ systeminfo

#查看安装在系统中的补丁
$ wmic qfe get Caption,Description,HotFixID,InstalledOn

#查看本机共享列表和可访问的域共享列表
$ net share

#wmic查找共享列表
$ wmic share get name,path,status

#查询路由表
$ route print

#查询ARP缓存表
$ arp -a

#关闭防火墙03版本之前
$ netsh firewall set opmode disable

#关闭防火墙03版本之后
$ netsh advfirewall set allprofiles state off

#查看防火墙配置
$ netsh firewall show config
```
