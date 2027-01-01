---
title: WorldSkills ModA Note
author: ctf
blog_name: 书鱼
blog_url: https://ctf.org.cn/
source_url: https://ctf.org.cn/2024/02/20/%E4%B9%8B%E5%89%8D%E7%9A%84/WorldSkills-modA
published_at: '2024-02-20'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: viOS ROUTE = Route IOL = Switch ASAV = FW
license: 版权归原作者所有
content_hash: sha256:6a7cca8bf87b863a0c4f38be47b89856960672a66a68ceaf822aae858c83ab63
---

> **原文标题**：WorldSkills ModA Note
> **作者 / 博客**：ctf（[书鱼](https://ctf.org.cn/)）
> **原文链接**：<https://ctf.org.cn/2024/02/20/%E4%B9%8B%E5%89%8D%E7%9A%84/WorldSkills-modA>
> **发布日期**：2024-02-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Named

viOS ROUTE = Route
IOL = Switch
ASAV = FW

## VPC

```bash
VPCS> ip ?
    address [mask] [gateway]
    address [gateway] [mask]

VPCS> ip 192.168.10.99 255.255.255.0 192.168.10.254
Checking for duplicate address...
VPCS : 192.168.10.99 255.255.255.0 gateway 192.168.10.254

VPCS> show ip

NAME        : VPCS[1]
IP/MASK     : 192.168.10.99/24
GATEWAY     : 192.168.10.254
DNS         :
MAC         : 00:50:79:66:68:09
LPORT       : 20000
RHOST:PORT  : 127.0.0.1:30000
MTU         : 1500
```

## Switch

## Router

### 1、User EXEC mode

```
Router>show ip int b ## show ip information
Interface                  IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0         unassigned      YES unset  administratively down down
GigabitEthernet0/1         unassigned      YES unset  administratively down down
GigabitEthernet0/2         unassigned      YES unset  administratively down down
GigabitEthernet0/3         unassigned      YES unset  administratively down down

show running-config：显示当前运行的配置。
show interface：显示接口状态和配置。
show ip route：显示IP路由表。
show version：显示设备的软件版本和硬件信息
```

### 2、Privileged EXEC mode

```bash
Router>enable ##  To Privileged EXEC mode

Router#show running-config ## show run
Building configuration...
```

### 3、Global Configuration mode

```bash
Router#config    ### from   Privileged EXEC mode to Global Configuration mode
Configuring from terminal, memory, or network [terminal]?
Enter configuration commands, one per line.  End with CNTL/Z.

### set host name
Router(config)#hostname bkfishroute
bkfishroute(config)#

### set enable password
bkfishroute(config)#enable secret bkfish
bkfishroute(config)#end
bkfishroute#write

bkfishroute(config)#enable password bkfish
bkfishroute(config)#end
bkfishroute#write

### set interface ip
bkfishroute(config)#interface GigabitEthernet0/0
bkfishroute(config-if)#ip address 192.168.101.254 255.255.255.0
bkfishroute(config-if)#no shutdown
bkfishroute(config-if)#clock rate 64000
bkfishroute(config-if)#end
bkfishroute#write
Building configuration...
[OK]

### set the next-hop network
bkfishroute(config)#ip route 192.168.102.0 255.255.255.0 192.168.10.20
bkfishroute(config)#end
bkfishroute#write
Building configuration...
[OK]

### Remote Access Password
bkfishroute(config)#line vty 0 4
bkfishroute(config-line)#password nanyidian
bkfishroute(config-line)#login
bkfishroute(config-line)#exit
bkfishroute(config)#exit
bkfishroute#write

### Console Password
bkfishroute(config)#line console 0
bkfishroute(config-line)#password nanyidian
bkfishroute(config-line)#login
bkfishroute(config-line)#exit
bkfishroute(config)#exit
bkfishroute#write
```

## FW

### IPSEC DOC

```bash
FW(config)# vpnsetup site-to-site steps
```

## FTP

```
man vsftpd.conf
```

## snort

```
grep -rn "alert" ./|grep icmp

snort - doc -README.alert_order
```

```
cd /etc/systemd/system/
cp syslog.service snort.service
```

### www-db

```
help revoke
help grant
```

### password

```
man pam_cracklib |grep credit
man pam_tally2 | grep deny
```
