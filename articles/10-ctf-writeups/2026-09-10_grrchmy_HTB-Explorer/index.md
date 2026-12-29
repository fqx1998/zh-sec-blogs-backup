---
title: HTB Explorer
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/09/10/htb-explorer
published_at: '2026-09-10'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: HTB Explorer About Explore is an easy di…
license: 版权归原作者所有
content_hash: sha256:ea529e1956b2dd49411ba4bef55e762cbe96c68101dd5417f412c077a39badef
---

> **原文标题**：HTB Explorer
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/09/10/htb-explorer>
> **发布日期**：2026-09-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年9月10日2026年9月10日[靶场渗透](https://grrchmy.cn/category/%e9%9d%b6%e5%9c%ba%e6%b8%97%e9%80%8f/)

# HTB Explorer

#### About

#### Explore is an easy difficulty Android machine. Network enumeration reveals a vulnerable service that is exploitable via a Metasploit module, and gives restricted read access to the machine. Further enumeration of the files, reveals the SSH credentials of a system user, allowing this way remote access to the machine. Finally, the attacker is able to forward a filtered port locally using SSH tunneling, in order to access the Android shell over the Android Debug Bridge. This eventuality allows the attacker to execute commands as the root user.

## 信息收集

```bash
sudo nmap --min-rate 10000 -p- 10.129.238.59
┌──(qingshu㉿localhost)-[~]
└─$ sudo nmap --min-rate 10000 -p- 10.129.238.59
[sudo] password for qingshu:
Starting Nmap 7.99 ( https://nmap.org ) at 2026-09-10 08:55 +0800
Warning: 10.129.238.59 giving up on port because retransmission cap hit (10).
Nmap scan report for 10.129.238.59
Host is up (1.6s latency).
Not shown: 41133 closed tcp ports (reset), 24400 filtered tcp ports (no-response)
PORT      STATE SERVICE
2222/tcp  open  EtherNetIP-1
59777/tcp open  unknown

Nmap done: 1 IP address (1 host up) scanned in 95.55 seconds
```

多轮扫描结果不一样，多次扫描，加上-Pn不增加主机发现：

```bash
┌──(qingshu㉿localhost)-[~]
└─$ sudo nmap -Pn --min-rate 10000 -p- 10.129.238.59
Starting Nmap 7.99 ( https://nmap.org ) at 2026-09-10 09:17 +0800
Nmap scan report for 10.129.238.59
Host is up (0.60s latency).
Not shown: 65532 closed tcp ports (reset)
PORT      STATE SERVICE
2222/tcp  open  EtherNetIP-1
42135/tcp open  unknown
59777/tcp open  unknown

Nmap done: 1 IP address (1 host up) scanned in 13.03 seconds
```

ES文件管理器正在使用哪个端口呢？

新增加的端口。

对这两个TCP端口进行详细信息扫描：

```bash
sudo nmap -sT -sV -sC -O -p2222,59777,9011 10.129.238.59
port for 10.129.238.59
Host is up (0.68s latency).

PORT      STATE  SERVICE VERSION
2222/tcp  open   ssh     Banana Studio SSH server app (net.xnano.android.sshserver.tv) (protocol 2.0)
| ssh-hostkey:
|_  2048 71:90:e3:a7:c9:5d:83:66:34:88:3d:eb:b4:c7:88:fb (RSA)
9011/tcp  closed d-star
59777/tcp open   http    Bukkit JSONAPI httpd for Minecraft game server 3.6.0 or older
|_http-title: Site doesn't have a title (text/plain).
No exact OS matches for host (If you know what OS is running on it, see https://nmap.org/submit/ ).
TCP/IP fingerprint:
OS:SCAN(V=7.99%E=4%D=9/10%OT=2222%CT=9011%CU=44138%PV=Y%DS=2%DC=I%G=Y%TM=6A
OS:A20192%P=x86_64-pc-linux-gnu)SEQ(SP=104%GCD=2%ISR=10B%TI=Z%CI=Z%II=I%TS=
OS:B)SEQ(SP=106%GCD=1%ISR=104%TI=Z%CI=Z%II=I%TS=B)SEQ(SP=107%GCD=1%ISR=106%
OS:TI=Z%CI=Z%II=I%TS=9)SEQ(SP=108%GCD=1%ISR=10E%TI=Z%CI=Z%II=I%TS=B)SEQ(SP=
OS:FD%GCD=1%ISR=10C%TI=Z%CI=Z%II=I%TS=A)OPS(O1=M542ST11NW6%O2=M542ST11NW6%O
OS:3=M542NNT11NW6%O4=M542ST11NW6%O5=M542ST11NW6%O6=M542ST11)WIN(W1=FFFF%W2=
OS:FFFF%W3=FFFF%W4=FFFF%W5=FFFF%W6=FFFF)ECN(R=Y%DF=Y%T=3F%W=FFFF%O=M542NNSN
OS:W6%CC=Y%Q=)T1(R=Y%DF=Y%T=3F%S=O%A=S+%F=AS%RD=0%Q=)T2(R=Y%DF=Y%T=40%W=0%S
OS:=Z%A=S%F=AR%O=%RD=0%Q=)T3(R=Y%DF=Y%T=40%W=0%S=Z%A=O%F=AR%O=%RD=0%Q=)T4(R
OS:=Y%DF=Y%T=3F%W=0%S=A%A=Z%F=R%O=%RD=0%Q=)T5(R=Y%DF=Y%T=40%W=0%S=Z%A=S+%F=
OS:AR%O=%RD=0%Q=)T6(R=Y%DF=Y%T=40%W=0%S=A%A=Z%F=R%O=%RD=0%Q=)T7(R=Y%DF=Y%T=
OS:40%W=0%S=Z%A=S+%F=AR%O=%RD=0%Q=)U1(R=Y%DF=N%T=40%IPL=164%UN=0%RIPL=G%RID
OS:=G%RIPCK=G%RUCK=G%RUD=G)IE(R=Y%DFI=N%T=40%CD=S)

Network Distance: 2 hops
Service Info: OS: Android; CPE: cpe:/o:linux:linux_kernel

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 53.10 seconds
```

对增加的端口补充扫描：

```bash
┌──(qingshu㉿localhost)-[~]
└─$ sudo nmap -sT -sV -sC -O -p2222,59777,42135,9011 10.129.238.59
Starting Nmap 7.99 ( https://nmap.org ) at 2026-09-10 09:19 +0800
Nmap scan report for 10.129.238.59
Host is up (0.97s latency).

PORT      STATE  SERVICE VERSION
2222/tcp  open   ssh     Banana Studio SSH server app (net.xnano.android.sshserver.tv) (protocol 2.0)
| ssh-hostkey:
|_  2048 71:90:e3:a7:c9:5d:83:66:34:88:3d:eb:b4:c7:88:fb (RSA)
9011/tcp  closed d-star
42135/tcp open   http    ES File Explorer Name Response httpd
|_http-title: Site doesn't have a title (text/html).
59777/tcp open   http    Bukkit JSONAPI httpd for Minecraft game server 3.6.0 or older
|_http-title: Site doesn't have a title (text/plain).
No exact OS matches for host (If you know what OS is running on it, see https://nmap.org/submit/ ).
TCP/IP fingerprint:
OS:SCAN(V=7.99%E=4%D=9/10%OT=2222%CT=9011%CU=32681%PV=Y%DS=2%DC=I%G=Y%TM=6A
OS:A20605%P=x86_64-pc-linux-gnu)SEQ(SP=100%GCD=2%ISR=103%TI=Z%CI=Z%II=I%TS=
OS:A)SEQ(SP=104%GCD=1%ISR=108%TI=Z%CI=Z%II=I%TS=B)SEQ(SP=106%GCD=1%ISR=108%
OS:TI=Z%CI=Z%II=I%TS=3)SEQ(SP=106%GCD=1%ISR=10C%TI=Z%CI=Z%II=I%TS=B)SEQ(SP=
OS:F6%GCD=1%ISR=FB%TI=Z%CI=Z%II=I%TS=B)OPS(O1=M542ST11NW6%O2=M542ST11NW6%O3
OS:=M542NNT11NW6%O4=M542ST11NW6%O5=M542ST11NW6%O6=M542ST11)WIN(W1=FFFF%W2=F
OS:FFF%W3=FFFF%W4=FFFF%W5=FFFF%W6=FFFF)ECN(R=Y%DF=Y%T=3F%W=FFFF%O=M542NNSNW
OS:6%CC=Y%Q=)T1(R=Y%DF=Y%T=3F%S=O%A=S+%F=AS%RD=0%Q=)T2(R=Y%DF=Y%T=40%W=0%S=
OS:Z%A=S%F=AR%O=%RD=0%Q=)T3(R=Y%DF=Y%T=40%W=0%S=Z%A=O%F=AR%O=%RD=0%Q=)T4(R=
OS:Y%DF=Y%T=3F%W=0%S=A%A=Z%F=R%O=%RD=0%Q=)T5(R=Y%DF=Y%T=40%W=0%S=Z%A=S+%F=A
OS:R%O=%RD=0%Q=)T6(R=Y%DF=Y%T=40%W=0%S=A%A=Z%F=R%O=%RD=0%Q=)T7(R=Y%DF=Y%T=4
OS:0%W=0%S=Z%A=S+%F=AR%O=%RD=0%Q=)U1(R=Y%DF=N%T=40%IPL=164%UN=0%RIPL=G%RID=
OS:G%RIPCK=G%RUCK=G%RUD=G)IE(R=Y%DFI=N%T=40%CD=S)

Network Distance: 2 hops
Service Info: OS: Android; Device: phone; CPE: cpe:/o:linux:linux_kernel

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 72.69 seconds
```

2222是android的ssh登录接口，59777是被是我的世界游戏？

![image-20260910091031357](./images/02.webp)

JSONAPI 是 Bukkit 的一个插件，它允许你通过简单且安全的 HTTP API 来获取与服务器及玩家相关的各种数据和服务信息。

UDP扫描（顺手的事情）

```bash
sudo nmap -sU --top-ports 100 10.129.238
```

![image-20260910091535220](./images/03.webp)

漏洞脚本扫描：

```bash
sudo nmap --script=vuln -p2222,59777 10.129.238.59
```

[HTB Explorer](https://grrchmy.cn/2026/09/10/htb-explorer/)
<https://grrchmy.cn/2026/09/10/htb-explorer/>

作者
:   清屿

发布于
:   2026年9月10日

更新于
:   2026年9月10日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#HTB](https://grrchmy.cn/tag/htb/)
