---
title: HTB Academy Notes
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/09/17/htb-academy-notes
published_at: '2026-09-17'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: HTB Academy Notes 漏洞研究与分析 信息收集 (Informat…
license: 版权归原作者所有
content_hash: sha256:84f93306d635dc8b30d19d6fc1c2e8e9e7e1d3e8cd5114bef355230aea25f6b7
---

> **原文标题**：HTB Academy Notes
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/09/17/htb-academy-notes>
> **发布日期**：2026-09-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年9月17日2026年9月17日[靶场渗透](https://grrchmy.cn/category/%e9%9d%b6%e5%9c%ba%e6%b8%97%e9%80%8f/)

# HTB Academy Notes

![image-20260916134311016](./images/01.webp)

## 漏洞研究与分析

`信息收集` (Information Gathering) 和 `漏洞研究` (Vulnerability Research) 可以被视为描述性分析的一部分。在这一步，我们识别正在调查的各个网络或系统组件。在 `漏洞研究` 中，我们寻找已发现和报告的已知漏洞、exploit 和安全漏洞。因此，如果我们通过信息收集识别了某个服务或应用程序的版本，并找到了一个对应的 [通用漏洞披露 (Common Vulnerabilities and Exposures, CVE)](https://www.cve.org/ResourcesSupport/FAQs)，那么这个漏洞很可能仍然存在。

我们可以使用许多不同的来源来查找每个组件的漏洞披露信息。这些来源包括但不限于：

|  |  |  |
| --- | --- | --- |
| [CVEdetails](https://www.cvedetails.com/) | [Exploit DB](https://www.exploit-db.com/) | [Vulners](https://vulners.com/) |
| [Packet Storm Security](https://packetstormsecurity.com/) | [NIST](https://nvd.nist.gov/vuln/search?execution=e2s1) |  |

这里就用到了 `诊断性分析` (Diagnostic Analysis) 和 `预测性分析` (Predictive Analysis)。一旦我们找到了像这样的已发布漏洞，我们就可以对其进行诊断，以确定导致或已经导致该漏洞的原因。在这里，我们必须尽可能地理解 `概念验证` (Proof-Of-Concept, `POC`) 代码或应用程序/服务本身的功能，因为管理员的许多手动配置都需要对 POC 进行一些定制。每个 POC 都是针对特定情况量身定制的，在大多数情况下，我们也需要根据我们的情况对其进行调整。

## 笔记工具

生产力和条理性非常重要。一个技术高超但缺乏条理的渗透测试人员将很难在这个行业取得成功。有各种工具可用于组织和记录笔记。选择哪种笔记工具非常个人化。我们中的一些人可能不需要某项功能，而另一个人根据其工作流程却可能需要。以下是一些值得探索的优秀选项：

|  |  |  |
| --- | --- | --- |
| [Cherrytree](https://www.giuspen.com/cherrytree) | [Visual Studio Code](https://code.visualstudio.com/) | [Evernote](https://evernote.com/) |
| [Notion](https://www.notion.so/) | [GitBook](https://www.gitbook.com/) | [Sublime Text](https://www.sublimetext.com/) |
| [Notepad++](https://notepad-plus-plus.org/downloads) |  |  |

其中一些更侧重于记笔记，而像 Notion 和 GitBook 这样的工具则具有更丰富的功能，可用于创建维基（Wiki）式页面、备忘单等。如果在真实世界的评估中使用这些工具，请务必确保任何客户数据都只存储在本地，而不会同步到云端，这一点非常重要。

提示：学习 [Markdown](https://en.wikipedia.org/wiki/Markdown) 语言简单易学，对记笔记非常有用，因为它能以视觉上吸引人且有条理的方式轻松呈现内容。

## 其他工具和技巧

每个信息安全专业人员都应该维护一个知识库 (knowledge base)。其格式可以自行选择（但推荐使用上述工具）。这个知识库应包含我们大多数评估中都会执行的设置任务的快速参考指南，以及我们为评估的每个阶段所使用的常用命令的备忘单。

随着我们完成靶机、实验、评估、培训课程等，我们应该汇总每一个 payload、命令和技巧，因为我们永远不知道什么时候会派上用场。让它们随时可用将提高我们的整体效率和生产力。每个 HTB Academy 模块都有一份备忘单，其中展示了模块章节中介绍的相关命令，你可以下载并保存以供将来参考。

我们还应该维护检查清单、各种评估类型的报告模板，并建立一个发现项/漏洞数据库。这个数据库可以是一个电子表格，也可以是更复杂的东西，其中应包括发现项的标题、描述、影响、修复建议和参考资料。预先写好这些发现项将在报告阶段为我们节省大量时间和重复工作，因为大部分发现项内容已经写好，可能只需要根据目标环境进行一些定制。

## 什么是端口？

[端口](https://en.wikipedia.org/wiki/Port_(computer_networking)) (port) 可以被看作是房子（房子代表远程系统）上的一扇窗户或一扇门，如果窗户或门是开着的或没有正确上锁，我们通常可以未经授权进入房子。这在计算领域是类似的。端口是网络连接开始和结束的虚拟点。它们是基于软件的，并由主机的操作系统管理。端口与特定的进程或服务相关联，并允许计算机区分不同类型的流量（例如，即使访问请求通过相同的网络连接发送，`SSH` 流量也会流向与访问网站的 Web 请求不同的端口）。

每个端口都被分配一个编号，其中许多在所有联网设备上都是标准化的（尽管服务也可以配置为在非标准端口上运行）。例如，`HTTP` 消息（网站流量）通常进入端口 `80`，而 `HTTPS` 消息则进入端口 `443`，除非另有配置。我们会遇到在非标准端口上运行的 Web 应用程序，但通常会在端口 80 和 443 上找到它们。端口号使我们能够访问在目标设备上运行的特定服务或应用程序。在非常高的层面上，端口帮助计算机理解如何处理它们接收到的各种类型的数据。

端口分为两类：[传输控制协议 (TCP)](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) 和 [用户数据报协议 (UDP)](https://en.wikipedia.org/wiki/User_Datagram_Protocol)。 `TCP` 是面向连接的，这意味着在发送数据之前，必须在客户端和服务器之间建立连接。服务器必须处于监听状态，等待来自客户端的连接请求。 `UDP` 使用无连接的通信模型。它没有“握手”(handshake) 过程，因此带来了一定的不可靠性，因为无法保证数据一定能送达。`UDP` 在不需要纠错/检查或由应用程序本身处理这些问题时非常有用。对于运行时间敏感任务的应用程序，`UDP` 非常适用，因为丢弃数据包比像 `TCP` 那样等待因重传而延迟的数据包要快，而重传会严重影响实时系统。有 `65,535` 个 `TCP` 端口和 `65,535` 个不同的 `UDP` 端口，每个端口都由一个数字表示。下面列出了一些最著名的 `TCP` 和 `UDP` 端口：

| 端口 | 协议 |
| --- | --- |
| `20`/`21` (TCP) | `FTP` |
| `22` (TCP) | `SSH` |
| `23` (TCP) | `Telnet` |
| `25` (TCP) | `SMTP` |
| `80` (TCP) | `HTTP` |
| `161` (TCP/UDP) | `SNMP` |
| `389` (TCP/UDP) | `LDAP` |
| `443` (TCP) | `SSL`/`TLS` (`HTTPS`) |
| `445` (TCP) | `SMB` |
| `3389` (TCP) | `RDP` |

作为信息安全专业人员，我们必须能够快速回忆起关于各种主题的大量信息。对我们来说，尤其是作为渗透测试人员，牢固掌握许多 `TCP` 和 `UDP` 端口，并能仅通过端口号快速识别它们是至关重要的（例如，知道端口 `21` 是 `FTP`，端口 `80` 是 `HTTP`，端口 `88` 是 `Kerberos`），而无需查阅资料。 随着我们攻击更多的靶机、实验室和真实世界的网络，通过练习和重复，这将最终成为我们的第二天性，并帮助我们更高效地工作，更好地优先安排我们的枚举工作和攻击。

像[这个](https://www.stationx.net/common-ports-cheat-sheet/)和[这个](https://web.archive.org/web/20240315102711/https://packetlife.net/media/library/23/common-ports.pdf)这样的指南是学习标准和不太常见的 TCP 和 UDP 端口的绝佳资源。挑战自己，尽可能多地记住这些端口，并对上表中列出的每种协议进行一些研究。这是一个关于 `nmap` 扫描的前 1,000 个 `TCP` 和 `UDP` 端口以及 `nmap` 扫描的前 100 个服务的优秀[参考资料](https://nullsec.us/top-1-000-tcp-and-udp-ports-nmap-default/)。

## 攻击网络服务

#### 指纹信息获取 (Banner Grabbing)

如前所述，指纹信息获取 (banner grabbing) 是一种快速识别服务指纹的有用技术。服务通常会在连接建立后通过显示一个 Banner 来标识自己。如果指定了 `nmap -sV --script=banner <target>` 语法，Nmap 将尝试获取这些 Banner。我们也可以使用 `Netcat` 手动尝试。让我们看另一个例子，使用 `nc` 版本的 `Netcat`：

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ nc -nv 10.129.42.253 21

(UNKNOWN) [10.129.42.253] 21 (ftp) open
220 (vsFTPd 3.0.3)
```

这揭示了服务器上的 `vsFTPd` 版本是 `3.0.3`。我们也可以使用 `Nmap` 强大的脚本引擎来自动化此过程：`nmap -sV --script=banner -p21 10.10.10.0/24`。

#### FTP

熟悉 FTP (文件传输协议) 是值得的，因为它是一种标准协议，而且这项服务通常可能包含有趣的数据。对 FTP 的默认端口 (21) 进行 `Nmap` 扫描，揭示了我们之前识别的 vsftpd 3.0.3 安装。此外，它还报告了匿名认证 (anonymous authentication) 已启用，并且有一个 `pub` 目录可用。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ nmap -sC -sV -p21 10.129.42.253

Starting Nmap 7.80 ( https://nmap.org ) at 2020-12-20 00:54 GMT
Nmap scan report for 10.129.42.253
Host is up (0.081s latency).

PORT   STATE SERVICE VERSION
21/tcp open  ftp     vsftpd 3.0.3
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
|_drwxr-xr-x    2 ftp      ftp          4096 Dec 19 23:50 pub
| ftp-syst:
|   STAT:
| FTP server status:
|      Connected to ::ffff:10.10.14.2
|      Logged in as ftp
|      TYPE: ASCII
|      No session bandwidth limit
|      Session timeout in seconds is 300
|      Control connection is plain text
|      Data connections will be plain text
|      At session startup, client count was 3
|      vsFTPd 3.0.3 - secure, fast, stable
|_End of status
Service Info: OS: Unix

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 1.78 seconds
```

让我们使用 `ftp` 命令行工具连接到该服务。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ ftp -p 10.129.42.253

Connected to 10.129.42.253.
220 (vsFTPd 3.0.3)
Name (10.129.42.253:user): anonymous
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.

ftp> ls
227 Entering Passive Mode (10,129,42,253,158,60).
150 Here comes the directory listing.
drwxr-xr-x    2 ftp      ftp          4096 Feb 25 19:25 pub
226 Directory send OK.

ftp> cd pub
250 Directory successfully changed.

ftp> ls
227 Entering Passive Mode (10,129,42,253,182,129).
150 Here comes the directory listing.
-rw-r--r--    1 ftp      ftp            18 Feb 25 19:25 login.txt
226 Directory send OK.

ftp> get login.txt
local: login.txt remote: login.txt
227 Entering Passive Mode (10,129,42,253,181,53).
150 Opening BINARY mode data connection for login.txt (18 bytes).
226 Transfer complete.
18 bytes received in 0.00 secs (165.8314 kB/s)

ftp> exit
221 Goodbye.
```

在上面的 shell 中，我们看到 FTP 支持像 `cd` 和 `ls` 这样的常用命令，并允许我们使用 `get` 命令下载文件。检查下载的 `login.txt` 文件，揭示了我们可以用来进一步访问系统的凭据。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ cat login.txt

admin:ftp@dmin123
```

---

#### SMB

SMB (服务器消息块 – Server Message Block) 是 Windows 机器上一种非常普遍的协议，它为纵向和横向移动提供了许多途径。敏感数据，包括凭据，可能存在于网络文件共享中，并且某些 SMB 版本可能容易受到 RCE (远程代码执行) 漏洞利用的攻击，例如 `EternalBlue`。仔细枚举这个巨大的潜在攻击面至关重要。`Nmap` 有许多用于枚举 SMB 的脚本，例如 [smb-os-discovery.nse](https://nmap.org/nsedoc/scripts/smb-os-discovery.html)，它将与 SMB 服务交互以提取报告的操作系统版本。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ nmap --script smb-os-discovery.nse -p445 10.10.10.40

Starting Nmap 7.91 ( https://nmap.org ) at 2020-12-27 00:59 GMT
Nmap scan report for doctors.htb (10.10.10.40)
Host is up (0.022s latency).

PORT    STATE SERVICE
445/tcp open  microsoft-ds

Host script results:
| smb-os-discovery:
|   OS: Windows 7 Professional 7601 Service Pack 1 (Windows 7 Professional 6.1)
|   OS CPE: cpe:/o:microsoft:windows_7::sp1:professional
|   Computer name: CEO-PC
|   NetBIOS computer name: CEO-PC\x00
|   Workgroup: WORKGROUP\x00
|_  System time: 2020-12-27T00:59:46+00:00

Nmap done: 1 IP address (1 host up) scanned in 2.71 seconds
```

在这种情况下，主机运行的是旧版的 Windows 7 操作系统，我们可以进行进一步的枚举以确认它是否容易受到 EternalBlue 的攻击。Metasploit 框架有几个针对 EternalBlue 的[模块](https://www.rapid7.com/db/modules/exploit/windows/smb/ms17_010_eternalblue/)，可用于验证该漏洞并加以利用，我们将在接下来的部分中看到。我们可以针对本模块部分的目标运行一次扫描，以从 SMB 服务中收集信息。我们可以确定主机运行的是 Linux 内核、Samba 版本 4.6.2，主机名是 GS-SVCSCAN。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ nmap -A -p445 10.129.42.253

Starting Nmap 7.80 ( https://nmap.org ) at 2021-02-25 16:29 EST
Nmap scan report for 10.129.42.253
Host is up (0.11s latency).

PORT    STATE SERVICE     VERSION
445/tcp open  netbios-ssn Samba smbd 4.6.2
Warning: OSScan results may be unreliable because we could not find at least 1 open and 1 closed port
Aggressive OS guesses: Linux 2.6.32 (95%), Linux 3.1 (95%), Linux 3.2 (95%), AXIS 210A or 211 Network Camera (Linux 2.6.17) (94%), ASUS RT-N56U WAP (Linux 3.4) (93%), Linux 3.16 (93%), Adtran 424RG FTTH gateway (92%), Linux 2.6.39 - 3.2 (92%), Linux 3.1 - 3.2 (92%), Linux 3.2 - 4.9 (92%)
No exact OS matches for host (test conditions non-ideal).
Network Distance: 2 hops

Host script results:
|_nbstat: NetBIOS name: GS-SVCSCAN, NetBIOS user: <unknown>, NetBIOS MAC: <unknown> (unknown)
| smb2-security-mode:
|   2.02:
|_    Message signing enabled but not required
| smb2-time:
|   date: 2021-02-25T21:30:06
|_  start_date: N/A

TRACEROUTE (using port 445/tcp)
HOP RTT       ADDRESS
1   111.62 ms 10.10.14.1
2   111.89 ms 10.129.42.253

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 12.72 seconds
```

---

#### 共享 (Shares)

SMB 允许用户和管理员共享文件夹，并使其他用户可以远程访问它们。这些共享中通常包含敏感信息的文件，例如密码。一个可以枚举和与 SMB 共享交互的工具是 [smbclient](https://www.samba.org/samba/docs/current/man-html/smbclient.1.html)。`-L` 标志指定我们想要检索远程主机上可用共享的列表，而 `-N` 则取消密码提示。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ smbclient -N -L \\\\10.129.42.253

    Sharename       Type      Comment
    ---------       ----      -------
    print$          Disk      Printer Drivers
    users           Disk
    IPC$            IPC       IPC Service (gs-svcscan server (Samba, Ubuntu))
SMB1 disabled -- no workgroup available
```

这揭示了一个非默认的共享 `users`。让我们尝试以来宾 (guest) 用户身份连接。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ smbclient \\\\10.129.42.253\\users

Enter WORKGROUP\users's password:
Try "help" to get a list of possible commands.

smb: \> ls
NT_STATUS_ACCESS_DENIED listing \*

smb: \> exit
```

`ls` 命令导致访问被拒绝的消息，表明不允许来宾访问。让我们再次尝试，使用用户 bob 的凭据 (`bob:Welcome1`)。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ smbclient -U bob \\\\10.129.42.253\\users

Enter WORKGROUP\bob's password:
Try "help" to get a list of possible commands.

smb: \> ls
  .                                   D        0  Thu Feb 25 16:42:23 2021
  ..                                  D        0  Thu Feb 25 15:05:31 2021
  bob                                 D        0  Thu Feb 25 16:42:23 2021

        4062912 blocks of size 1024. 1332480 blocks available

smb: \> cd bob

smb: \bob\> ls
  .                                   D        0  Thu Feb 25 16:42:23 2021
  ..                                  D        0  Thu Feb 25 16:42:23 2021
  passwords.txt                       N      156  Thu Feb 25 16:42:23 2021

        4062912 blocks of size 1024. 1332480 blocks available

smb: \bob\> get passwords.txt
getting file \bob\passwords.txt of size 156 as passwords.txt (0.3 KiloBytes/sec) (average 0.3 KiloBytes/sec)
```

我们成功地使用凭据访问了 `users` 共享，并获得了有趣的文件 `passwords.txt`，该文件可以使用 `get` 命令下载。

---

#### SNMP

SNMP 团体字符串 (Community strings) 提供有关路由器或设备的信息和统计数据，帮助我们获取对它的访问权限。制造商的默认团体字符串 `public` 和 `private` 通常未被更改。在 SNMP 版本 1 和 2c 中，访问是通过明文 (plaintext) 团体字符串控制的，如果我们知道名称，就可以获得访问权限。加密和认证仅在 SNMP 版本 3 中添加。可以从 SNMP 中获得大量信息。检查进程参数可能会揭示在命令行上传递的凭据，考虑到企业环境中密码重用的普遍性，这些凭据可能可以重用于其他可外部访问的服务。路由信息、绑定到其他接口的服务以及已安装软件的版本也可能被揭示。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ snmpwalk -v 2c -c public 10.129.42.253 1.3.6.1.2.1.1.5.0

iso.3.6.1.2.1.1.5.0 = STRING: "gs-svcscan"
        shellsession
ZEEKER001FR@htb[/htb]$ snmpwalk -v 2c -c private  10.129.42.253

Timeout: No Response from 10.129.42.253
```

像 [onesixtyone](https://github.com/trailofbits/onesixtyone) 这样的工具可以用来暴力破解团体字符串名称，它使用一个包含常见团体字符串的字典文件，例如该工具 GitHub 仓库中包含的 `dict.txt` 文件。

```shellsession
        shellsession
ZEEKER001FR@htb[/htb]$ onesixtyone -c dict.txt 10.129.42.254

Scanning 1 hosts, 51 communities
10.129.42.254 [public] Linux gs-svcscan 5.4.0-66-generic #74-Ubuntu SMP Wed Jan 27 22:54:38 UTC 2021 x86_64
```

[HTB Academy Notes](https://grrchmy.cn/2026/09/17/htb-academy-notes/)
<https://grrchmy.cn/2026/09/17/htb-academy-notes/>

作者
:   清屿

发布于
:   2026年9月17日

更新于
:   2026年9月17日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#HTB](https://grrchmy.cn/tag/htb/)
