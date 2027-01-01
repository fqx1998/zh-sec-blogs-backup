---
title: 春秋云镜Brute4Road
author: Rufeii
blog_name: Rufeii
blog_url: https://rufeii.github.io/
source_url: https://rufeii.github.io/2025/12/20/%E6%98%A5%E7%A7%8B%E4%BA%91%E9%95%9CBrute4Road
published_at: '2025-12-20'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: 看了一下tp的图标扫了一下没发现nday，那么用fscan扫描一下 存在redis未授权访问，参考Redis未授权访问详解——新手友好 - FreeBuf网络安全行业门户 写文件都用不了没有权限我都试了，再参考Redis未授权利用
  只要未授权访问+未禁用SLAVEOF就可以打主从复制RCE 在 Redis 提示符下输入...
license: 版权归原作者所有
content_hash: sha256:ce74ac4458872e8cc66923d84890728d1cb7a9062f55890cd4b6434bd1aad29f
---

> **原文标题**：春秋云镜Brute4Road
> **作者 / 博客**：Rufeii（[Rufeii](https://rufeii.github.io/)）
> **原文链接**：<https://rufeii.github.io/2025/12/20/%E6%98%A5%E7%A7%8B%E4%BA%91%E9%95%9CBrute4Road>
> **发布日期**：2025-12-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 外网打点

看了一下tp的图标扫了一下没发现nday，那么用fscan扫描一下

![image-20251220202622563](./images/01.webp)

存在redis未授权访问，参考[Redis未授权访问详解——新手友好 - FreeBuf网络安全行业门户](https://www.freebuf.com/articles/web/452309.html)

写文件都用不了没有权限我都试了，再参考[Redis未授权利用](https://baozongwi.xyz/p/redis-unauthorized-access-exploit/)

只要未授权访问+未禁用`SLAVEOF`就可以打主从复制RCE

在 Redis 提示符下输入：

```
SLAVEOF
```

- **被禁用的表现**：返回 `(error) ERR unknown command 'SLAVEOF'` 或 `(error) ERR unknown command 'replicaof'`。这说明管理员在 `redis.conf` 中使用了 `rename-command` 将其重命名或删除了。
- **未禁用的表现**：返回 `(error) ERR wrong number of arguments for 'slaveof' command`。这说明命令存在，只是你没给参数。

![image-20251220202943380](./images/02.webp)

所以是可以打主从复制RCE

一键利用的工具 <https://github.com/n0b0dyCN/redis-rogue-server>

![image-20251220205005436](./images/03.webp)

环境容易打崩一崩就要重开环境，所以争取一次性打通，反弹shell默认的是sh

```tex
python -c 'import pty; pty.spawn("/bin/bash")'
```

利用这个命令起一个bash，ctrl+c直接又给我退出shell了，算了明天再打，没权限suid提权

```tex
find / -perm -4000 -type f 2>/dev/null
```

base64提权，拿下第一个flag

![image-20251221133553861](./images/04.webp)

## 内网信息收集

wget自己vps上的fscan还有linux_x64_agent，ipconfig用不了，可以用hostname -I

```tex
(icmp) Target 172.22.2.34     is alive
(icmp) Target 172.22.2.18     is alive
(icmp) Target 172.22.2.3      is alive
(icmp) Target 172.22.2.7      is alive
(icmp) Target 172.22.2.16     is alive
[*] Icmp alive hosts len is: 5
172.22.2.16:445 open
172.22.2.3:445 open
172.22.2.34:445 open
172.22.2.18:445 open
172.22.2.16:139 open
172.22.2.3:139 open
172.22.2.18:139 open
172.22.2.18:80 open
172.22.2.34:139 open
172.22.2.16:135 open
172.22.2.3:135 open
172.22.2.7:80 open
172.22.2.34:135 open
172.22.2.18:22 open
172.22.2.7:22 open
172.22.2.16:80 open
172.22.2.7:21 open
172.22.2.3:88 open
172.22.2.7:6379 open
172.22.2.16:1433 open
[*] alive ports len is: 20
start vulscan
[*] NetInfo
[*]172.22.2.3
   [->]DC
   [->]172.22.2.3
[*] WebTitle http://172.22.2.16        code:404 len:315    title:Not Found
[*] NetInfo
[*]172.22.2.16
   [->]MSSQLSERVER
   [->]172.22.2.16
[*] NetInfo
[*]172.22.2.34
   [->]CLIENT01
   [->]172.22.2.34
[*] NetBios 172.22.2.34     XIAORANG\CLIENT01
[*] WebTitle http://172.22.2.7         code:200 len:4833   title:Welcome to CentOS
[*] OsInfo 172.22.2.3	(Windows Server 2016 Datacenter 14393)
[*] NetBios 172.22.2.3      [+] DC:DC.xiaorang.lab               Windows Server 2016 Datacenter 14393
[*] NetBios 172.22.2.16     MSSQLSERVER.xiaorang.lab            Windows Server 2016 Datacenter 14393
[*] OsInfo 172.22.2.16	(Windows Server 2016 Datacenter 14393)
[*] NetBios 172.22.2.18     WORKGROUP\UBUNTU-WEB02
[+] ftp 172.22.2.7:21:anonymous
   [->]pub
[*] WebTitle http://172.22.2.18        code:200 len:57738  title:又一个WordPress站点
```

整理一下

```tex
(icmp) Target 172.22.2.34     is alive
(icmp) Target 172.22.2.18    又一个WordPress站点
(icmp) Target 172.22.2.3      DC
(icmp) Target 172.22.2.7      已经拿下
(icmp) Target 172.22.2.16    MSSQLSERVER
```

总的来说就是没有扫出nday，但是有个wp的站点，用wpscan去扫描一下

![image-20251221143015915](./images/05.webp)

## 内网打点

插件存在nday，工具一把锁[biulove0x/CVE-2021-25003: WPCargo < 6.9.0 - Unauthenticated RCE](https://github.com/biulove0x/CVE-2021-25003)

然后蚁剑连接/var/www/html/wp-config.php存在数据库信息泄露，继续连接数据库

![image-20251221143200759](./images/06.webp)

拿到第二个flag

![image-20251221143432376](./images/07.webp)

有一堆密码，拿来横向试一试，唯一能想到的可能就是`172.22.2.16 MSSQLSERVER`这个的爆破了<https://github.com/shack2/SNETCracker/releases>

然后用MDUT连接一下啊，甜土豆提权，拿到第三个flag

![image-20251221145122081](./images/08.webp)
