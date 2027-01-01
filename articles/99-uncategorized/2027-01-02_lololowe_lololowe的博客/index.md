---
title: lololowe的博客
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/test/index.html
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- lololowe
- 计算机网络
- 渗透测试
- 网络安全
summary: Tag Plugins network代码块123456789101112131415161718192021222324252627282930313233343536373839404142434445464748495051525354555657585960616263646566676
license: 版权归原作者所有
content_hash: sha256:93142cb03e3221a7416c5702bfcb2c11d33032884f59986bd8c0c4f88ee35b83
---

> **原文标题**：lololowe的博客
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/test/index.html>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Tag Plugins

# network代码块

```network
! ─── comment ─── #676E95 灰紫色 ────────────────────────────
! 以叹号开头到行尾：Cisco 风格注释

# ─── comment ─── #676E95 灰紫色 ────────────────────────────
# 以井号开头到行尾：Unix/系统风格注释

remark ─── comment ─── #676E95 灰紫色 ───────────────────────
remark 以 remark 空格开头到行尾：ACL 注释
remark；边界情况：remark 后跟分号也能匹配

! ─── meta ─── #C792EA 紫色 ─────────────────────────────────
Router# show running-config         设备提示符 Router#
Switch> enable                      设备提示符 Switch>
Core-SW-01# display version         设备提示符含短横线

! ─── variable ─── #FF5370 红色 ─────────────────────────────
%BGP-5-ADJCHANGE: Neighbor 10.0.0.1 Up
%LINK-3-UPDOWN: Interface GigabitEthernet0/1 changed state to up
%SYS-5-CONFIG_I: Configured from console

! ─── function ─── #82AAFF 蓝色（CRT: 🔵 蓝=地址） ─────────
ip address 192.168.1.1 255.255.255.0   IPv4 + 掩码
ip address 10.0.0.1/24                 IPv4 + CIDR
ip address 172.16.0.1:8080             IPv4 + 端口号
neighbor 10.255.255.1 remote-as 65001  BGP neighbor IP

! ─── function ─── #82AAFF 蓝色 ─────────────────────────────
mac-address aabb.cc00.0100              Cisco 格式 xxxx.xxxx.xxxx
mac-address aa:bb:cc:00:01:00          标准格式 xx:xx (冒号)
mac-address aa-bb-cc-00-01-00          标准格式 xx-xx (短横线)

! ─── function ─── #82AAFF 蓝色 ─────────────────────────────
wwn 10:00:00:00:c9:ab:cd:ef            FC WWN（8 组 × 2 位 hex，固定 16 位）

! ─── function ─── #82AAFF 蓝色 ─────────────────────────────
ipv6 address 2001:0db8:85a3:0000:0000:8a2e:0370:7334/64   IPv6 全格式
ipv6 address FE80:0000:0000:0000:0202:B3FF:FE1E:8329       IPv6 全格式
注：IPv6 必须先于 FC WWN 注册（否则 IPv6 正则会先吃掉 WWN 格式）

! ─── built_in ─── #FFCB6B 黄色 ─────────────────────────────
interface Eth-Trunk1                    Eth-Trunk 带编号
interface Eth-Trunk 10                  Eth-Trunk 带空格
interface MEth 0/0/1                    Huawei 管理口（注意有空格）
interface TenGigabitEthernet1/0/1
interface GigabitEthernet0/1
interface FastEthernet0/1
interface Ethernet0/1
interface Serial0/0/0
interface Loopback0
interface Tunnel0
interface Vlan10                        Cisco L2 VLAN
interface Vlanif10                      Huawei L3 VLAN 接口
interface Vlanif 100                    Huawei L3 VLAN 接口带空格
interface Port-channel1
interface Portchannel1
interface NVI0
interface Virtual-Template1
interface Virtual-Access1
interface Multilink1
interface Dialer1
interface BVI1
interface Gi0/1
interface Fa0/1
interface Et0/1
interface Se0/0
interface Lo0
interface Tu0
interface Vl10
interface Po1
interface Vi0
interface Mu1
interface Di0
line con 0
line vty 0 4
line aux 0

! ─── string ─── #C3E88D 浅绿色（绿色=正常） ──────────────
port: up forwarding synchronized active FULL connected
port: learning listening SUCCESS success permit passed
state: Complete yes enabled running OK rapid-pvst
state: established normal reachable master primary open ready online healthy stable

! ─── variable ─── #FF5370 红色（CRT: 🔴 红=错误；与系统日志同色） ──
port: down fail failed invalid not bad never BLK notconnect
port: blocking denied err-disabled disabled unusable inaccessible
stats: wrong error ERR reset unsup mismatch drops dropped
stats: runts CRC collisions deny administratively shut shutdown
state: initializing half-duplex standby backup inactive reject timeout unknown unreachable
stats: discard discarded overrun ignored throttles exceed exceeded discarding broken unstable

! ─── literal ─── #F78C6C 橙色（CRT: 🟠 橙=协议） ──────────
routing: bgp ospf eigrp rip ripng isis pim msdp igmp ibgp ebgp
layer2: stp mstp rstp pvst vrrp hsrp gre lacp lldp
services: dhcp nat ftp tcp udp tftp scp ssh ntp snmp icmp dns
overlay: vxlan evpn nvgre mpls ldp rsvp bfd
security: ipsec isakmp ike dot1x radius tacacs
monitoring: sflow netflow
datacenter: mlag trill spb macsec
discovery: cdp arp ndp glbp

! ─── params ─── #F78C6C 橙色（与 IP 地址同色，靠上下文区分） ───
access-list 100 permit ip any any
access-class 10 in
access-group VLAN-FILTER in
class-map match-all VOICE
policy-map QOS-OUT
route-map SET-NEXT-HOP permit 10
route-policy ALLOW-DEFAULT
prefix-list RFC1918 seq 5 permit 10.0.0.0/8
time-range WORK-HOURS
object-group network INTERNAL-NETS
use-acl
service-policy input MARKING
traffic-policy WAN-EDGE
traffic-filter ACL-IN inbound
inspect FTP

! ─── string ─── #C3E88D 浅绿色（CRT: 🟢 绿=正常/数据） ──────
boot system flash:/image.bin
copy tftp://server/file.tar flash:
copy running-config config.cfg
copy package.pkg flash:

! ─── meta ─── #C792EA 紫色 ───────────────────────────────
policy (hitcnt=0) applied                圆括号内容
status [OK] verified                     方括号内容

! ─── number ─── #C3E88D 浅绿色（与正面状态同色，靠上下文区分） ──
uptime is 1d03h
uptime is 1d3h
count 100

! ─── keyword (命令关键字) ─── #89DDFF 青色 ────────────────
router bgp 65001
interface Loopback0
int Gi0/1
user-interface vty 0 4
vlan batch 10 20
switchport mode access
tunnel source Loopback0
tunnel-protocol gre
ip route 0.0.0.0 0.0.0.0 192.168.1.254
ip route-static 0.0.0.0 0 Null0
ipv6 enable
mac-address static 0050.7966.6800
firewall enable
set community 65001:100
match ip address ACL-100
crypto isakmp policy 10
ipsec proposal PRO-1
spanning-tree mode pvst
description To-Core-Switch
no shutdown
system-view
sys Core-Router
display interface brief
show version
ping 8.8.8.8
tracert 8.8.8.8
hostname Core-Router
username admin password secret
key chain EIGRP-KEY
erase startup-config
remove flash:/old-file
delete flash:/config.bak
version 7.1.070
MTU 1500
BW 100000
DLY 10
undo shutdown
quit
save
reset counters
reboot
reload
copy running-config startup-config
configure terminal
enable
iStack
stack
cluster
css
undo
default
trunk
hybrid
access

! ─── built_in (厂商名称) ─── #FFCB6B 黄色 ────────────────
vendor: cisco huawei h3c juniper arista

! ─── 防火墙一梯队：keyword ─── #89DDFF 青色 ──────────────────
security-policy                          安全策略视图入口
nat-policy                               地址转换策略视图入口
action permit                            策略动作关键字
action source-nat                        NAT 动作关键字
mask 255.255.255.0                       掩码关键字
mode pat                                 运行模式
mode no-pat local                        NAT 模式
section 0 10.1.1.0 10.1.1.255           地址池子网段
firewall zone trust                      安全区域视图
firewall interzone trust untrust         域间策略视图
firewall detect ftp                      ASPF 探测视图
firewall detect smtp                     ASPF 探测
hrp enable                               双机热备启用
hrp interface GigabitEthernet1/0/0       HRP 接口
hrp mirror session enable                HRP 镜像
hrp nat resource primary-group 1         HRP NAT
vrid 1 virtual-ip 10.1.1.254            VRRP 组
service ftp                              防火墙业务协议
service http                             防火墙业务协议
service icmp                             防火墙业务协议
service protocol tcp destination-port 2121  协议端口指定
service-manage ping permit               接口服务管理
service-manage https permit              接口服务管理
service-scheme                           业务方案
protocol inbound all                     协议方向
address-group 1                          地址组引用
stelnet server enable                    SSH Telnet 启用
zone trust                               安全区域引用
zone untrust                             安全区域引用
zone dmz                                 安全区域引用
detect ftp                               ASPF 协议探测

! ─── 防火墙一梯队：params ─── #F78C6C 橙色 ──────────────────
source-zone trust                        安全策略源区域
source-zone untrust                      安全策略源区域
destination-zone dmz                     安全策略目标区域
destination-zone trust                   安全策略目标区域
source-address 192.168.0.0 mask 24      安全策略源地址
source-address 10.1.0.0 mask 16         安全策略源地址
destination-address 172.16.0.0 mask 24  安全策略目标地址
destination-address any                  安全策略目标地址

! ─── 协议补充：literal ─── #F78C6C 橙色 ─────────────────────
l2tp enable                              L2TP 协议
l2tp-group 1                             L2TP 组
ppp                                      PPP 协议
ppp authentication-mode pap              PPP 认证模式
http                                     HTTP 协议
https                                    HTTPS 协议
```

# 折叠框folding

 折叠框标题

**Snippets Code:**

```json
"插入折叠框": {
  "prefix": "折叠",
  "body": [
    "{% folding close #B58197, 标题 %}",
    "折叠内容",
    "{% endfolding %}",
  ],
  "description": "插入折叠框."
}
```

---

# 分栏tabs

 分栏tabs

栏目1栏目2Snippets Code

栏目内容1

栏目内容2

```json
"插入分栏": {
  "prefix": "分栏",
  "body": [
    "{% tabs 分栏名称, 1 %}",
    "<!-- tab 栏目1 -->",
    "栏目内容1",
    "<!-- endtab -->",
    "",
    "<!-- tab 栏目2 -->",
    "栏目内容2",
    "<!-- endtab -->",
    "{% endtabs %}"
  ],
  "description": "插入分栏"
},
```

---

# 行内图inlineImg

 行内图inlineImg

行内图inlineImg分栏 2

这是行内

![](./images/01.webp)

 图片

```json
"插入行内文本": {
  "prefix": "行",
  "body": [
    "{% span ${1|logo,code|} ${2|red,yellow,green,cyan,blue,gray|} ${3|small,h4,h3,h2,h1,large,huge,ultra|} ${4|left, center,right|}, ${5:参数都为可选} %} $0"
  ],
  "description": "插入行内文本"
}
```

---

# 行内文本span

 行内文本span

---

# 链接卡片link

 链接卡片link

链接卡片linkSnippets Code

[引用地址

![favicon](./images/02.webp)

lololowe的博客

lololowe](https://blog.lololowe.com)

```json
"插入链接卡片": {
  "prefix": "链接",
  "body": "{% link 标题, 站点描述, 链接, 图片链接（不需要就留空） %}",
  "description": "插入链接卡片."
}
```

---

# B站视频bilibili_card

[04:26

【4K杜比视界】酷玩Coldplay《The Scientist》经典音乐金曲！

9.5万

47

视频

4K画质杜比视界体验](https://www.bilibili.com/video/BV1S94y1r7uX)

 B站视频bilibili_card

安装插件Snippets Code

[引用地址

![favicon](./images/03.webp)

hexo-tag-bilibili-card

github.com/wherewhere](https://github.com/wherewhere/hexo-tag-bilibili-card)

```json
"插入B站视频卡片": {
  "prefix": "bilibili",
  "body": [
    "{% bilibili_card ${BV:} %}"
  ],
  "description": "插入B站视频卡片"
}
```

---

# 笔记note

 笔记note

no-iconsimpleSnippets Code

success 提示块标签

warning 提示块标签

info 提示块标签

danger 提示块标签

primary 提示块标签

默认 提示块标签

success 提示块标签

warning 提示块标签

info 提示块标签

danger 提示块标签

primary 提示块标签

默认 提示块标签

```json
"插入笔记": {
  "prefix": "笔记",
  "body": [
    "{% note ${1|success,warning,info,danger,primary|default}, ${2|simple,no-icon|} %}"
    "${0:文本内容}",
    "{% endnote %}"
  ],
  "description": "插入笔记"
}
```
