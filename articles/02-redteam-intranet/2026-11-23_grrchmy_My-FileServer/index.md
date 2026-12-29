---
title: My FileServer
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/11/23/my-fileserver
published_at: '2026-11-23'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: My FileServer 来自开源vunuhub 信息收集 sudo namp…
license: 版权归原作者所有
content_hash: sha256:88b5fa33ef2c27c8256347a0e8c10ab1ef4b951f66515450203d3a83d683f1b5
---

> **原文标题**：My FileServer
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/11/23/my-fileserver>
> **发布日期**：2026-11-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年11月23日2026年11月23日[靶场渗透](https://grrchmy.cn/category/%e9%9d%b6%e5%9c%ba%e6%b8%97%e9%80%8f/)

# My FileServer

来自开源vunuhub

## 信息收集

```bash
sudo namp -sn 192.168.98.136/24

──(kali㉿kali)-[~/Desktop]
└─$ sudo nmap -sn 192.168.98.136/24
[sudo] password for kali:
Starting Nmap 7.99 ( https://nmap.org ) at 2026-11-21 05:09 -0500
Nmap scan report for 192.168.98.1
Host is up (0.00042s latency).
MAC Address: 00:50:56:C0:00:08 (VMware)
Nmap scan report for 192.168.98.2
Host is up (0.00021s latency).
MAC Address: 00:50:56:F3:40:B0 (VMware)
Nmap scan report for 192.168.98.141
Host is up (0.00046s latency).
MAC Address: 00:0C:29:91:EE:98 (VMware)
Nmap scan report for 192.168.98.254
Host is up.
MAC Address: 00:50:56:E4:D4:F9 (VMware)
Nmap scan report for 192.168.98.136
Host is up.
Nmap done: 256 IP addresses (5 hosts up) scanned in 2.95 seconds
```

我熟悉自己的网络主机情况，得知

192.168.98.141

是要开始打的靶机。

```bash
sudo namp --min-rate 10000 -p- 192.168.98.141

┌──(kali㉿kali)-[~/Desktop]
└─$ sudo nmap --min-rate 10000 -p- 192.168.98.141
Starting Nmap 7.99 ( https://nmap.org ) at 2026-11-21 05:12 -0500
Nmap scan report for 192.168.98.141
Host is up (0.00047s latency).
Not shown: 64504 filtered tcp ports (no-response), 19 filtered tcp ports (host-prohibited), 1004 closed tcp ports (reset)
PORT      STATE SERVICE
21/tcp    open  ftp
22/tcp    open  ssh
80/tcp    open  http
111/tcp   open  rpcbind
445/tcp   open  microsoft-ds
2049/tcp  open  nfs
2121/tcp  open  ccproxy-ftp
20048/tcp open  mountd
MAC Address: 00:0C:29:91:EE:98 (VMware)

Nmap done: 1 IP address (1 host up) scanned in 14.22 seconds
```

进行详细信息扫描：

```bash
sudo nmap -sT -sV -sC -O -p21,22,80,111,445,2049,2121,20048,9001 192.168.98.141
(kali㉿kali)-[~/Desktop]
└─$ sudo nmap -sT -sV -sC -O -p21,22,80,111,445,2049,2121,20048,9001 192.168.98.141
[sudo] password for kali:
Starting Nmap 7.99 ( https://nmap.org ) at 2026-11-21 05:14 -0500
Nmap scan report for 192.168.98.141
Host is up (0.00049s latency).

PORT      STATE    SERVICE     VERSION
21/tcp    open     ftp         vsftpd 3.0.2
| ftp-syst:
|   STAT:
| FTP server status:
|      Connected to ::ffff:192.168.98.136
|      Logged in as ftp
|      TYPE: ASCII
|      No session bandwidth limit
|      Session timeout in seconds is 300
|      Control connection is plain text
|      Data connections will be plain text
|      At session startup, client count was 1
|      vsFTPd 3.0.2 - secure, fast, stable
|_End of status
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
|_drwxrwxrwx    3 0        0              16 Feb 19  2020 pub [NSE: writeable]
22/tcp    open     ssh         OpenSSH 7.4 (protocol 2.0)
| ssh-hostkey:
|   2048 75:fa:37:d1:62:4a:15:87:7e:21:83:b9:2f:ff:04:93 (RSA)
|   256 b8:db:2c:ca:e2:70:c3:eb:9a:a8:cc:0e:a2:1c:68:6b (ECDSA)
|_  256 66:a3:1b:55:ca:c2:51:84:41:21:7f:77:40:45:d4:9f (ED25519)
80/tcp    open     http        Apache httpd 2.4.6 ((CentOS))
|_http-server-header: Apache/2.4.6 (CentOS)
|_http-title: My File Server
| http-methods:
|_  Potentially risky methods: TRACE
111/tcp   open     rpcbind     2-4 (RPC #100000)
| rpcinfo:
|   program version    port/proto  service
|   100000  2,3,4        111/tcp   rpcbind
|   100000  2,3,4        111/udp   rpcbind
|   100000  3,4          111/tcp6  rpcbind
|   100000  3,4          111/udp6  rpcbind
|   100003  3,4         2049/tcp   nfs
|   100003  3,4         2049/tcp6  nfs
|   100003  3,4         2049/udp   nfs
|   100003  3,4         2049/udp6  nfs
|   100005  1,2,3      20048/tcp   mountd
|   100005  1,2,3      20048/tcp6  mountd
|   100005  1,2,3      20048/udp   mountd
|   100005  1,2,3      20048/udp6  mountd
|   100021  1,3,4      33064/tcp   nlockmgr
|   100021  1,3,4      39195/udp6  nlockmgr
|   100021  1,3,4      51362/tcp6  nlockmgr
|   100021  1,3,4      53944/udp   nlockmgr
|   100024  1          38350/udp6  status
|   100024  1          40827/tcp   status
|   100024  1          52323/udp   status
|   100024  1          54407/tcp6  status
|   100227  3           2049/tcp   nfs_acl
|   100227  3           2049/tcp6  nfs_acl
|   100227  3           2049/udp   nfs_acl
|_  100227  3           2049/udp6  nfs_acl
445/tcp   open     netbios-ssn Samba smbd 4.9.1 (workgroup: SAMBA)
2049/tcp  open     nfs_acl     3 (RPC #100227)
2121/tcp  open     ftp         ProFTPD 1.3.5
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
|_Can't get directory listing: ERROR
9001/tcp  filtered tor-orport
20048/tcp open     mountd      1-3 (RPC #100005)
MAC Address: 00:0C:29:91:EE:98 (VMware)
Warning: OSScan results may be unreliable because we could not find at least 1 open and 1 closed port
Aggressive OS guesses: Linux 2.6.32 - 3.13 (97%), Linux 3.4 - 3.10 (97%), Linux 2.6.32 - 3.10 (97%), Linux 2.6.39 (97%), Linux 3.10 (97%), Synology DiskStation Manager 5.2-5644 (95%), Linux 2.6.32 (93%), Linux 2.6.32 - 3.5 (92%), Linux 3.2 - 3.10 (91%), Linux 3.2 - 3.16 (91%)
No exact OS matches for host (test conditions non-ideal).
Network Distance: 1 hop
Service Info: Host: FILESERVER; OS: Unix

Host script results:
| smb-os-discovery:
|   OS: Windows 6.1 (Samba 4.9.1)
|   Computer name: localhost
|   NetBIOS computer name: FILESERVER\x00
|   Domain name: \x00
|   FQDN: localhost
|_  System time: 2026-11-21T23:44:39+05:30
|_clock-skew: mean: 6h10m02s, deviation: 3h10m28s, median: 8h00m00s
| smb2-time:
|   date: 2026-11-21T18:14:36
|_  start_date: N/A
| smb2-security-mode:
|   3.1.1:
|_    Message signing enabled but not required
| smb-security-mode:
|   account_used: guest
|   authentication_level: user
|   challenge_response: supported
|_  message_signing: disabled (dangerous, but default)

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 23.17 seconds
```

看一眼smb:

```bash
┌──(kali㉿kali)-[~/Desktop]
└─$ smbclient -N -L //192.168.98.141/
Anonymous login successful

    Sharename       Type      Comment
    ---------       ----      -------
    print$          Disk      Printer Drivers
    smbdata         Disk      smbdata
    smbuser         Disk      smbuser
    IPC$            IPC       IPC Service (Samba 4.9.1)
Reconnecting with SMB1 for workgroup listing.
do_connect: Connection to 192.168.98.141 failed (Error NT_STATUS_HOST_UNREACHABLE)
Unable to connect with SMB1 -- no workgroup available
```

有两个可用，尝试匿名登陆：

```bash
smbdata
```

![image-20261121182723367](./images/02.webp)

![image-20261121182700921](./images/03.webp)

只有smbdata支持匿名登陆。

从日志当中发现root添加了好几个用户。

![image-20261122110143546](./images/04.webp)

继续看其它日志：

```bash
cat secure
```

![image-20261122201729755](./images/05.webp)

smbuser:chauthtok

查看ssh_

![image-20261122201902892](./images/06.webp)

不允许密码登录，密钥文件默认存在

AuthorizedKeysFile .ssh/authorized_keys

ftp允许anonymous登录：

![image-20261122202050918](./images/07.webp)

没有读取文件的权限

看看80端口:

![image-20261122202112071](./images/08.webp)

标题指向一个公开网页.

尝试目录爆破：

```bash
┌──(kali㉿kali)-[~/Desktop]
└─$ sudo gobuster dir -w /usr/share/seclists/Discovery/Web-Content/DirBuster-2007_directory-list-lowercase-2.3-medium.txt -u http://192.168.98.141
```

![image-20261122202311190](./images/09.webp)

尝试增加扩展名：

```bash
sudo gobuster dir -w /usr/share/seclists/Discovery/Web-Content/DirBuster-2007_directory-list-lowercase-2.3-medium.txt -u http://192.168.98.141 -x .txt,.html,.php
```

![image-20261122202512862](./images/10.webp)

去80端口看看这个readme.txt:

My Password is
rootroot1

![image-20261122202747677](./images/11.webp)

在此之前我们已经得知：

存在用户

`smbuser`:`chauthtok`

以及密码`rootroot1`

尝试smb，smb先前尝试过

尝试ftp:

![image-20261122203155442](./images/12.webp)

`smbuser`:`chauthtok`这对尝试不对，尝试`smbuser`:`rootroot1`

![image-20261122203247972](./images/13.webp)

成功！

![image-20261122203309438](./images/14.webp)

很好，有读写权限，直接写入ssh公钥：

先在ftp创建`.ssh/`

![image-20261122211332413](./images/15.webp)

产生ssh登录凭据：

```bash
ssh-keygen
```

![image-20261122211254576](./images/16.webp)

上传公钥：

![image-20261122211352742](./images/17.webp)

登录：

```bash
ssh -i ~/.ssh/okk [email protected]
```

![image-20261122211405364](./images/18.webp)

查看信息：

![image-20261122211547096](./images/19.webp)

不在sudo组。

![image-20261122211617773](./images/01.webp)

只有一个用户。

自动任务：

![image-20261122211651762](./images/20.webp)

么有可看的。

上linpeas.sh

开启托管：

![image-20261122211825022](./images/21.webp)

下载：

![image-20261122211849402](./images/22.webp)

查看日志：

好多内核漏洞

![image-20261123115113873](./images/23.webp)

看看dity cow:

| CVE | 模块 / 类型 | 适配情况 | 公开 PoC / 利用 |
| --- | --- | --- | --- |
| **CVE-2016-5195 Dirty COW（脏牛）** | 内存子系统 COW 竞态，写只读映射改 setuid 二进制 | **最匹配**。影响 Linux 2.6.22–4.8.3，RHEL 7.1 GA 基线未修复；RHEL 7 上原 PoC 经实测可用，修复随 RHEL 7.3 / 7.1 EUS RHSA-2016:2118 才落地 | EDB 40616；GitHub dirtycow 仓库；支持 ptrace 变体（不依赖 /proc/self/mem）Red Hat Customer PortalRed Hat BugzillaNVD |
| **CVE-2015-8660 Overlayfs** | overlayfs 权限检查缺陷，本地 root | 版本区间 `< 3.10.0-327` 的 RHEL 内核受影响，229 基线在内；EDB 40688 标注 Red Hat 分支可用（标注未实测） | EDB 40688（Metasploit 模块 `exploit/linux/local/overlayfs_priv_esc`）Exploit Database |
| **CVE-2016-0728 keyring UAF** | 密钥环 use-after-free | 3.10 引入 commit，RHEL 7 全系受影响；229 基线早于修复 RHSA-2016:0064 / 7.1 EUS RHSA-2016:0103 | 公开 PoC（keyring UAF 系列），利用稳定性一般，需堆风水 |
| **CVE-2017-1000112 UFO（UDP 分片卸载）** | UFO→非 UFO 路径切换越界写 | 上游 `< 3.10.108` 受影响；RHEL 7.1 基线理论在范围。但 Metasploit 模块实测目标为 Ubuntu 4.4/4.8 内核，**RHEL 7 上可用性未经验证**，且依赖非特权用户命名空间、SMAP 关闭等条件，失败易 panic | MSF `exploit/linux/local/ufo_privilege_escalation`；xairy 公开 PoCInfosecMatterSploitus |
| **CVE-2016-2188 iowarrior** | USB iowarrior 驱动空指针解引用 | 229.x 受影响（OS-S 公告直接基于 3.10.0-229 系列复现），但**只是本地 DoS（内核 panic），不能提权** | EDB 39556（仅崩溃 PoC）Exploit DatabaseOpenSource Security GmbH |

经过漫长的利用尝试最后：

```bash
searchspoit DityCow
```

![image-20261123192125090](./images/24.webp)

[My FileServer](https://grrchmy.cn/2026/11/23/my-fileserver/)
<https://grrchmy.cn/2026/11/23/my-fileserver/>

作者
:   清屿

发布于
:   2026年11月23日

更新于
:   2026年11月23日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际
