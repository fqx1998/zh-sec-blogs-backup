---
title: 帕鲁杯2025-应急响应
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/palucup2025IR
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags: []
summary: 详细解析帕鲁杯2025应急响应赛题，涵盖日志分析、Docker容器排查、Webshell检测、内存取证、逆向工程、密码破解等关键技术与取证流程。
license: 版权归原作者所有
content_hash: sha256:395d4cf30da569b488deec6eb3d16e85932ac1e9e2aaa6faa9ce87c4b778d345
---

> **原文标题**：帕鲁杯2025-应急响应
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/palucup2025IR>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 畸形的爱

解压密码

text

```
1Parloo&zgsfsys&onefox&solar**juyt
```

![palucup2025IR-1](./images/01.webp)

| 主机名 | 操作系统登录 | 服务登录 |
| --- | --- | --- |
| WebServer | root/root | <https://192.168.20.102:9443/> admin/VF6NXMs7 |
| SQL服务器 | sql/sql |  |
| Windows7 PC 1 | administrator/wmx666 |  |
| Windows10 PC2 | administrator/zjl@123 |  |

## 1.提交攻击者使用的攻击ip地址1

在webserver查看nginx日志

text

```
1cat /var/log/nginx/access.log.1 | grep 'GET'
```

![palucup2025IR-2](./images/02.webp)

flag

```
🚩palu{192.168.31.240}
```

## 2.提交攻击者使用的攻击ip地址2

在PC2的回收站发现`简历.zip`，压缩包里面有一个`简历.exe`

放到[安恒云沙箱](https://sandbox.dbappsecurity.com.cn/report/1c660aec-69f1-409a-a870-a5cdaf3c281b)检测

![palucup2025IR-3](./images/03.webp)

flag

```
🚩palu{192.168.31.11}
```

## 3.提交攻击者暴力破解开始时间

查看docker启动的服务

text

```
1root@ubuntu:/home/webserver# docker ps -a
2CONTAINER ID        IMAGE                          COMMAND                  CREATED             STATUS                    PORTS                                   NAMES
36801404902b1        phpmyadmin/phpmyadmin:latest   "/docker-entrypoint.…"   3 weeks ago         Exited (255) 6 days ago   0.0.0.0:8080->80/tcp                    phpmyadmin
4ec87eb8a81c7        webdata                        "docker-php-entrypoi…"   3 weeks ago         Exited (255) 6 days ago   9000/tcp, 192.168.87.101:8061->80/tcp   WebData
5192686b818fc        serjs/go-socks5-proxy          "/socks5"                3 weeks ago         Exited (255) 6 days ago   0.0.0.0:1081->1080/tcp                  socks5-open
```

查看phpmyadmin的日志

text

```
1docker logs 6801404902b1
```

![palucup2025IR-4](./images/04.webp)

发现大量访问记录

flag

```
🚩palu{2025:03:05:58}
```

## 4.提交攻击者留下的flag1

查看PC2的任务计划程序

text

```
1taskschd.msc
```

![palucup2025IR-5](./images/05.webp)

![palucup2025IR-6](./images/06.webp)

flag

```
🚩palu{pc3_zgsfqwerlkssaw}
```

## 5.提交攻击者留下的flag2

在PC2的C盘下搜索字符串

text

```
1findstr /s /i "palu{" *.* 2>nul
```

![palucup2025IR-7](./images/07.webp)

发现flag在a.bat里

flag

```
🚩palu{nizhidaowoyouduoainima}
```

## 6.提交攻击者留下的flag3

在webserver的/var/www/html/index.php中发现数据库密码`TOOR@123`

![palucup2025IR-8](./images/08.webp)

在mysql登录

text

```
1sql@ubuntu:~$ mysql -u root -p
2Enter password: TOOR@123
3
4mysql> show databases;
5
6mysql> use ecommerce_order_system
7
8mysql> show tables;
9
10mysql> select * from orders;
```

![palucup2025IR-9](./images/09.webp)

分别拿到下面几条order_content

text

```
1W3siaXRlbV9pZCI6MSwiaXRlbV9uYW1lIjoi5bCP5pe25aSN5Y2wIiwicXVhbnRpdHkiOjIsInByaWNlIjoxOTkuOTl9LHsiaXRlbV9pZCI6MywiaXRlbV9uYW1lIjoi6Iux5Zu95aSN5Y2wIiwicXVhbnRpdHkiOjEsInByaWNlIjo1OS45OX1d
2
3W3siaXRlbV9pZCI6NSwiaXRlbV9uYW1lIjoi5Y+R5bGV5aSN5Y2wIiwicXVhbnRpdHkiOjEsInByaWNlIjoyOTkuOTl9XQ==
4
5W3siaXRlbV9pZCI6MiwiaXRlbV9uYW1lIjoi5aSN5Y2w5Y+R6YCB5omr5o+P5pel5pyfIiwicXVhbnRpdHkiOjMsInByaWNlIjoxMjkuOTl9LHsiaXRlbV9pZCI6NCwiaXRlbV9uYW1lIjoi5aSN5Y2w5Y+R6YCB6Z2e5Y6CIiwicXVhbnRpdHkiOjEsInByaWNlIjo4OS45OX
6
7W3siaXRlbV9pZCI6MSwiaXRlbV9uYW1lIjoiZmxhZzNwYWx1e3NxbGFhYmJjY3Nid2luZG93c30iLCJxdWFudGl0eSI6MiwicHJpY2UiOjE5OS45OX0seyJpdGVtX2lkIjozLCJpdGVtX25hbWUiOiLoi7Hlm73lpI3ljbAiLCJxdWFudGl0eSI6MSwicHJpY2UiOjU5Ljk5fV
```

![palucup2025IR-10](./images/10.webp)

flag在最后一条里

flag

```
🚩palu{sqlaabbccsbwindows}
```

## 7.提交钓鱼文件的哈希32位大写

第2题的检测结果里面有：[安恒云沙箱](https://sandbox.dbappsecurity.com.cn/report/1c660aec-69f1-409a-a870-a5cdaf3c281b)

flag

```
🚩palu{2977CDAB8F3EE5EFDDAE61AD9F6CF203}
```

## 8.提交攻击者留下的webshell-1密码

从第1题可以知道两个webshell分别是`shell.php`和`a.php`，分别搜索后查看

text

```
1find / -name "shell.php"
2cat /var/lib/docker/overlay2/4bc4b1046f364a2489bc8a2636f6be58ae1620139c2198b10610563e4860313f/diff/var/www/html/uploads/shell.php
3
4find / -name "a.php"
5cat /var/www/html/a.php
```

![palucup2025IR-11](./images/11.webp)

flag

```
🚩palu{hack}
```

## 9.提交攻击者开放端口

webserver下的`/var/lib/docker/overlay2/4bc4b1046f364a2489bc8a2636f6be58ae1620139c2198b10610563e4860313f/diff/var/www/html/clean.sh`找到端口`1133`

webserver下的`/tmp/r.sh`找到端口`1144`

PC2下的`简历.exe`请求的端口`8084`

flag

```
🚩palu{1133,1144,8084}
```

## 10.提交攻击者留下的webshell密码2

同第8题

flag

```
🚩palu{00232}
```

## 11.提交攻击者留下的隐藏账户的密码

![palucup2025IR-12](./images/12.webp)

flag

```
🚩palu{wmx_love}
```

## 12.[溯源]攻击者的邮箱

逆向病毒`简历.exe`找到用户名`n0k4u`

![palucup2025IR-13](./images/13.webp)

搜索发现仓库[n0k4u/whatthis: 这是嘛呀？](https://github.com/n0k4u/whatthis)

然后先找到了第13题的QQ号[Add files via upload · n0k4u/whatthis@9fde50f](https://github.com/n0k4u/whatthis/commit/9fde50f0bc13cc2bf916ecc95ca912bc7f0cd114)

![palucup2025IR-14](./images/14.webp)

这条commit的链接后面加`.patch`

text

```
1From 9fde50f0bc13cc2bf916ecc95ca912bc7f0cd114 Mon Sep 17 00:00:00 2001
2From: n0k4u <n0k4u@outlook.com>
3Date: Thu, 1 May 2025 18:30:24 +0800
4Subject: [PATCH] Add files via upload
5
6---
7 "\346\210\221\347\232\204\346\227\245\350\256\260.txt" | 7 +++++++
8 1 file changed, 7 insertions(+)
9 create mode 100644 "\346\210\221\347\232\204\346\227\245\350\256\260.txt"
10
11diff --git "a/\346\210\221\347\232\204\346\227\245\350\256\260.txt" "b/\346\210\221\347\232\204\346\227\245\350\256\260.txt"
12new file mode 100644
13index 0000000..8cd105e
14--- /dev/null
15+++ "b/\346\210\221\347\232\204\346\227\245\350\256\260.txt"
16@@ -0,0 +1,7 @@
17+日记：
18+2025年5月1日，我想和王美欣宝贝51出去玩，但是他说他要加班。。。。。
19+51还要加班？我要入侵他们公司服务器看看真假。。。。
20+
21+好吧，你果然没有加班，你永远也别想抛开我，永远，我说的是永远！！！！
22+
23+密语：3834239649
24\ No newline at end of file
```

flag

```
🚩palu{n0k4u@outlook.com}
```

## 13.提交溯源后得到的flag

从第12题得到QQ号`3834239649`

搜索添加好友

![palucup2025IR-15](./images/15.webp)

flag

```
🚩palu{loveyouibiejv}
```

# 应急响应主线

解压密码

text

```
1Skills@@@Skills@@@Skills
```

![palucup2025IR-16](./images/16.webp)

| 主机名 | IP 地址 | 操作系统登录 | 服务登录 |
| --- | --- | --- | --- |
| JumpServer | 192.168.20.100 | ubuntu/ubuntu | <http://192.168.20.100/> admin/Skills@2020 |
| sshServer | 192.168.20.108 | ubuntu/Skills@sshserver |  |
| Server01 | 192.168.20.103 | ubuntu/Skills@server | <http://192.168.20.103:16303/9bbe149955> c394c5de46/e36c392092 <http://192.168.20.102:3000/> [admin@qq.com](mailto:admin@qq.com)/未知 |
| Mysql | 192.168.20.101 | ubuntu/Skills@mysql | <http://192.168.20.101:20221/4a883f0c56> 64a44f8137/f8941f8eb7 root/mysql_QPiS8y |
| Waf | 192.168.20.102 | ubuntu/Skills@waf | <https://192.168.20.102:9443/> admin/VF6NXMs7 |
| palu01 | 192.168.20.200 | Parloo/Skills@01 |  |
| palu02 | 192.168.20.201 | Parloo/Skills@02 |  |
| palu03 | 192.168.20.202 | Parloo/Skills@03 | 此靶机为”近源”对应靶机 |

## solar_Linux后门排查

> 跳板机疑似被遗留后门,请排查
> 1、找到可疑进程完整路径
> 2、找到被横向的服务器IP
> 3、连接被横向服务器
> flag格式为 flag{base64{完整路径}|服务器IP|服务器中flag文本}
> root:Solar@2025_05_palu!

查看当前建立的网络连接

text

```
1sudo ss -antup
```

![palucup2025IR-17](./images/17.webp)

得到pid是11，被横向的服务器IP是`49.232.112.164`

查找pid是11的进程

text

```
1ps aux | grep 11
```

![palucup2025IR-18](./images/18.webp)

得到可疑进程完整路径是`/usr/lib/systemd/systemd-login`

text

```
1ssh 49.232.112.164
```

![palucup2025IR-19](./images/19.webp)

ssh连接得到flag文件内容为`ZX0001S`

flag

```
🚩flag{L3Vzci9saWIvc3lzdGVtZC9zeXN0ZW1kLWxvZ2lu|49.232.112.164|ZX0001S}
```

## 1.提交堡垒机中留下的flag

标签列表

![palucup2025IR-20](./images/20.webp)

flag

```
🚩palu{2025_qiandao_flag}
```

## 2.提交WAF中隐藏的flag

身份验证->配置

![palucup2025IR-21](./images/21.webp)

flag

```
🚩palu{2025_waf}
```

## 3.提交Mysql中留下的flag

从说明手册拿到MySQL的登录信息`root/mysql_QPiS8y`，然后用Navicat连

![palucup2025IR-22](./images/22.webp)

flag

```
🚩palu{Mysql_@2025}
```

## 4.提交攻击者的攻击IP

![palucup2025IR-23](./images/23.webp)

flag

```
🚩palu{192.168.20.107}
```

## 5.提交攻攻击者最早攻击时间

第4题的图里有

flag

```
🚩palu{2025-05-05-00:04:40}
```

## 6.提交web服务泄露的关键文件名

在防护应用下四个服务的应用路由里找

![palucup2025IR-24](./images/24.webp)

flag

```
🚩palu{key.txt}
```

## 7.提交泄露的邮箱地址

访问第7题找到的关键文件 <http://192.168.20.102/bak/key.txt>

![palucup2025IR-25](./images/25.webp)

flag

```
🚩palu{parloo@parloo.com}
```

## 8.提交立足点服务器ip地址

第4题图里的日志

flag

```
🚩palu{192.168.20.108}
```

## 9.提交攻击者使用的提权的用户和密码

text

```
1cat /etc/shadow
```

查找sshserver下的用户

![palucup2025IR-26](./images/26.webp)

text

```
1parloo:$y$j9T$bLw/vAsrL.71gbi6NQPhI/$lpN9vHI0MYs/YL19ERrpaRpdrC37f5ya520xeG9BGiC:20212:0:99999:7:::
```

把`parloo:$y$j9T$bLw/vAsrL.71gbi6NQPhI/$lpN9vHI0MYs/YL19ERrpaRpdrC37f5ya520xeG9BGiC`保存到`hash.txt`用john爆破

text

```
1john --format=crypt hash.txt
```

![palucup2025IR-27](./images/27.webp)

flag

```
🚩palu{parloo/parloo}
```

## 10.提交攻击者留下的的文件内容作为flag提交

text

```
1find / -iname "flag" 2>/dev/null
```

![palucup2025IR-28](./images/28.webp)

在`/home/parloo`找到`parloo_flag01`

text

```
1cat /home/parloo/parloo_flag01
```

flag

```
🚩palu{hi_2025_parloo_is_hack}
```

## 11.提交权限维持方法服务的名称

text

```
1systemctl list-units --type=service --state=running
```

先查看正在运行的服务

![palucup2025IR-29](./images/29.webp)

其中的`rootset-test.service`十分可疑

text

```
1systemctl cat rootset-test.service
```

查看它的配置文件：

text

```
1[Unit]
2Description=rootset-test
3ConditionFileIsExecutable=/usr/bin/b4b40c44ws
4
5[Service]
6StartLimitInterval=5
7StartLimitBurst=10
8ExecStart=/usr/bin/b4b40c44ws
9Restart=always
10RestartSec=120
11EnvironmentFile=-/etc/sysconfig/rootset-test
12
13[Install]
14WantedBy=multi-user.target
```

`/usr/bin/b4b40c44ws`非常可疑，文件名看起来像是随机生成的，很可能是恶意程序。

`Restart=always`无论服务退出的原因是什么，都会自动重启，可能是攻击者用来维持后门的。

基本可以确定`rootset-test`就是用于维持权限的了，但是把这个提交了发现不对。

注意到有一个名字很像的`rootset.service`，查看它的配置文件：

text

```
1[Unit]
2Description=rootset
3ConditionFileIsExecutable=/usr/bin/b4b40c44ws
4
5[Service]
6StartLimitInterval=5
7StartLimitBurst=10
8ExecStart=/usr/bin/b4b40c44ws
9Restart=always
10RestartSec=120
11EnvironmentFile=-/etc/sysconfig/rootset
12
13[Install]
14WantedBy=multi-user.target
```

和`rootset-test`的几乎一模一样，提交上去这回正确了。

flag

```
🚩palu{rootset}
```

## 12.提交攻击者攻击恶意服务器连接地址作为flag提交

![palucup2025IR-30](./images/30.webp)

把`b4b40c44ws`提取出来丢[奇安信情报沙箱](https://sandbox.ti.qianxin.com/sandbox/page/detail?type=file&id=AZcNOaeCONZSmF3-BZKY)分析

![palucup2025IR-31](./images/31.webp)

flag

```
🚩palu{47.101.213.153}
```

## 13.找到系统中被劫持的程序程序名作为flag提交

![palucup2025IR-32](./images/32.webp)

按时间排序，发现`id`近期被修改过

提取出来丢到[奇安信情报沙箱](https://sandbox.ti.qianxin.com/sandbox/page/detail?type=file&id=AZcNQwi_h6wn_HCyEZGE)发现也是恶意程序

flag

```
🚩palu{id}
```

## 14.找到系统中存在信息泄露的服务运行端口作为flag提交

![palucup2025IR-33](./images/33.webp)

flag

```
🚩palu{8081}
```

## 15.提交Parloo公司项目经理的身份证号作为flag提交

上题找到的<http://192.168.20.103:8081/>

![palucup2025IR-34](./images/34.webp)

flag

```
🚩palu{310105198512123456}
```

## 16.提交存在危险功能的操作系统路径作为flag提交

text

```
1/ # cat /etc/passwd
2root:x:0:0:root:/root:/bin/sh
3bin:x:1:1:bin:/bin:/sbin/nologin
4daemon:x:2:2:daemon:/sbin:/sbin/nologin
5lp:x:4:7:lp:/var/spool/lpd:/sbin/nologin
6sync:x:5:0:sync:/sbin:/bin/sync
7shutdown:x:6:0:shutdown:/sbin:/sbin/shutdown
8halt:x:7:0:halt:/sbin:/sbin/halt
9mail:x:8:12:mail:/var/mail:/sbin/nologin
10news:x:9:13:news:/usr/lib/news:/sbin/nologin
11uucp:x:10:14:uucp:/var/spool/uucppublic:/sbin/nologin
12cron:x:16:16:cron:/var/spool/cron:/sbin/nologin
13ftp:x:21:21::/var/lib/ftp:/sbin/nologin
14sshd:x:22:22:sshd:/dev/null:/sbin/nologin
15games:x:35:35:games:/usr/games:/sbin/nologin
16ntp:x:123:123:NTP:/var/empty:/sbin/nologin
17guest:x:405:100:guest:/dev/null:/sbin/nologin
18nobody:x:65534:65534:nobody:/:/sbin/nologin
19catchlog:x:100:101:catchlog:/:/sbin/nologin
20git:x:1000:1000::/data/git:/bin/bash
```

直接修改会由于是`root`用户而修改失败，因此使用别的用户进行操作

text

```
1/ # su git
2224d7f8df25c:/$ gitea admin user change-password --username admin --password 12345678
3admin's password has been successfully updated!
```

接下来就可以用`admin/12345678`登录gitea了

在[parloo-code/main.go 位于 main - parloo-code - Gitea: Git with a cup of tea](http://192.168.20.102:3000/admin/parloo-code/src/branch/main/main.go)找到后门入口

![palucup2025IR-35](./images/35.webp)

flag

```
🚩palu{/admin/parloo}
```

## 17.提交近源机器中恶意程序的MD5作为flag进行提交

![palucup2025IR-36](./images/36.webp)

检测结果：[奇安信情报沙箱](https://sandbox.ti.qianxin.com/sandbox/page/detail?type=file&id=AZcWIutHONZSmF3-BcaX)

flag

```
🚩palu{0f80a82621b8c4c3303d198d13776b34}
```

## 18.提交攻击者留下的恶意账户名称md5后作为flag进行提交

![palucup2025IR-37](./images/37.webp)

flag

```
🚩palu{d78b6f30225cdc811adfe8d4e7c9fd34}
```

## 19.提交内部群中留下的flag并提交

看聊天记录

![palucup2025IR-38](./images/38.webp)

flag

```
🚩palu{nbq_nbq_parloo}
```

## 20.请提交攻击者使用维护页面获取到的敏感内容作为flag进行提交

进入维护页面<http://192.168.20.102:8081/admin/parloo>

![palucup2025IR-39](./images/39.webp)

在面板直接搜`command.log`就行

![palucup2025IR-40](./images/40.webp)

flag

```
🚩palu{Server_Parloo_2025}
```

## 21.提交获取敏感内容IP的第一次执行命令时间作为flag进行提交

从上一题就知道攻击者的IP是`192.168.20.1`

![palucup2025IR-41](./images/41.webp)

搜索这个IP然后从上往下一条条看

flag

```
🚩palu{2025-05-04:15:30:38}
```

## 22.提交攻击者使用的恶意ip和端口flag格式为

![palucup2025IR-42](./images/42.webp)

flag

```
🚩palu{10.12.12.13:9999}
```

## 23.提交重要数据的明文内容作为flag提交

在PC3桌面找到`重要的数据.txt`，密文如下：

text

```
1c3a1c3c13e326020c3919093e1260525045e
```

在[encode/encode.py 位于 main - encode - Gitea: Git with a cup of tea](http://192.168.20.102:3000/hack/encode/src/branch/main/encode.py)找到加密代码

![palucup2025IR-43](./images/43.webp)

python

```python
1def custom_encrypt(text, key):
2    encrypted = []
3    key_bytes = [ord(c) for c in key]
4
5    for i, char in enumerate(text):
6        shifted = ord(char) + (i % 5 + 1)
7
8        xor_key = key_bytes[i % len(key_bytes)]
9        xored = shifted ^ xor_key
10        substituted = ((xored & 0x0F) << 4) | ((xored & 0xF0) >> 4)
11        encrypted.append(f"{substituted:02x}")
12    return "".join(encrypted)
```

写个脚本爆破一下

python

```python
1import string
2from itertools import product
3from multiprocessing import Pool, cpu_count
4
5def nibble_swap(val):
6    return ((val & 0x0F) << 4) | ((val & 0xF0) >> 4)
7
8def custom_decrypt(ciphertext_hex, key_string):
9    key_bytes = [ord(c) for c in key_string]
10    len_key = len(key_bytes)
11
12    if len_key == 0:
13        return None
14
15    hex_pairs = [ciphertext_hex[j:j+2] for j in range(0, len(ciphertext_hex), 2)]
16    decrypted_plaintext_chars = []
17
18    for i, enc_byte_hex in enumerate(hex_pairs):
19        try:
20            substituted = int(enc_byte_hex, 16)
21        except ValueError:
22            return None
23
24        xored = nibble_swap(substituted)
25        xor_key_val = key_bytes[i % len_key]
26        shifted = xored ^ xor_key_val
27
28        shift_amount = (i % 5 + 1)
29        ord_char = shifted - shift_amount
30
31        if not (0 <= ord_char <= 0x10FFFF):
32            return None
33        try:
34            char_val = chr(ord_char)
35        except ValueError:
36            return None
37        decrypted_plaintext_chars.append(char_val)
38
39    return "".join(decrypted_plaintext_chars)
40
41def is_all_printable(text):
42    if text is None:
43        return False
44    for char_code in text:
45        if not char_code.isprintable():
46            return False
47    return True
48
49def worker_task(args):
50    prefix, suffix_length, key_charset, ciphertext, known_suffix = args
51    results = []
52    for suffix in product(key_charset, repeat=suffix_length):
53        key_candidate = prefix + ''.join(suffix)
54        plaintext = custom_decrypt(ciphertext, key_candidate)
55        if plaintext and is_all_printable(plaintext) and plaintext.endswith('}'):
56            results.append(f"{key_candidate}:{plaintext}")
57    return results
58
59def solve_with_multiprocessing(prefix, max_len, key_charset, ciphertext):
60    for suffix_len in range(0, max_len - len(prefix) + 1):
61        print(f"Trying keys with length {len(prefix) + suffix_len}...")
62        pool_size = cpu_count()
63        chunksize = 1000
64        total_keys = len(key_charset) ** suffix_len
65        print(f"Total combinations: {total_keys}")
66
67        args_list = [(prefix, suffix_len, key_charset, ciphertext, '')] * pool_size
68
69        with Pool(pool_size) as pool:
70            results = pool.map(worker_task, [(prefix, suffix_len, key_charset, ciphertext, '') for _ in range(pool_size)])
71            for result_group in results:
72                for res in result_group:
73                    print(res)
74
75ciphertext = "c3a1c3c13e326020c3919093e1260525045e"
76# 根据palu{可以解出密钥的前半段是MySec，进一步猜测是MySecret开头然后再进行爆破
77known_key_prefix = "MySecret"
78key_charset = string.ascii_letters + string.digits
79MAX_KEY_LENGTH = 16
80
81if __name__ == '__main__':
82    print("Starting multi-process decryption brute-force...")
83    solve_with_multiprocessing(known_key_prefix, MAX_KEY_LENGTH, key_charset, ciphertext)
```

密钥太长了爆破不现实。根据`palu{`解出密钥的前半段是`MySec`，可以进一步猜到密钥以`MySecret`开头，然后再以`MySecret`开头进行爆破

![palucup2025IR-44](./images/44.webp)

爆出来一堆`palu{Pas***rd-000}`格式的符合条件的结果，不难猜到明文是`palu{Password-000}`

用`palu{Password-000}`推出来的密钥是`MySecretKey`

flag

```
🚩palu{Password-000}
```

## 24.提交恶意维权软件的名称作为flag进行提交

![palucup2025IR-45](./images/45.webp)

启动项里的未知程序

经过[奇安信情报沙箱](https://sandbox.ti.qianxin.com/sandbox/page/detail?type=file&id=AZcWHT33ONZSmF3-BcZ5)检测发现是恶意程序

flag

```
🚩palu{svhost}
```

## 25.提交恶意程序的外联地址

![palucup2025IR-46](./images/46.webp)

一眼Python打包的，解包后在线分析

![palucup2025IR-47](./images/47.webp)

flag

```
🚩palu{88.173.90.103}
```

## 26.提交攻击者使用的恶意dnslog域名作为flag进行提交

同第20题在面板直接搜`command.log`

![palucup2025IR-48](./images/48.webp)

flag

```
🚩palu{np85qqde.requestrepo.com}
```

## 27.提交寻找反序列化漏洞的端口作为flag进行提交

[雷池 WAF 个人版](https://192.168.20.102:9443/attact_events?page=1&size=20&order=%5B%5D&params=%7B%22log%22%3A%7B%22ip%22%3A%22%22%2C%22url%22%3A%22%22%2C%22host%22%3A%22%22%2C%22port%22%3A%22%22%2C%22attackTypes%22%3A%5B6%5D%2C%22action%22%3A%22all%22%7D%2C%22tab%22%3A%22log%22%7D)

![palucup2025IR-49](./images/49.webp)

各试一遍就知道了

flag

```
🚩palu{9999}
```

## 28.提交web服务泄露的密钥作为flag进行提交

![palucup2025IR-50](./images/50.webp)

<http://192.168.20.102:9999/actuator/heapdump>

发现存在 heapdump 泄露，用 [whwlsfb/JDumpSpider](https://github.com/whwlsfb/JDumpSpider) 分析

![palucup2025IR-51](./images/51.webp)

flag

```
🚩palu{QZYysgMYhG6/CzIJlVpR2g==}
```

## 29.提交攻击者开始攻击的时间作为flag进行提交

访问日志的第一条

![palucup2025IR-52](./images/52.webp)

flag

```
🚩palu{2025/05/13:16:45:19}
```

## 30.提交攻击者在server中留下的账户密码作为flag进行提交

text

```
1cat /etc/shadow
```

把密码信息提取出来

text

```
1parloohack:$y$j9T$RlIs4rqy6D2PI46ntcuwZ0$WFD6WgX3XC4zp/5Y.Jq9yLcfhHK5Rdg6IeDq2Rrl791:20221:0:99999:7:::
```

hashcat还不支持yescrypt，用john爆破，把上面的哈希保存到`hash.txt`后运行`john hash.txt --wordlist=./wordlists/rockyou.txt --format=crypt`

text

```
1Using default input encoding: UTF-8
2Loaded 1 password hash (crypt, generic crypt(3) [?/64])
3Cost 1 (algorithm [1:descrypt 2:md5crypt 3:sunmd5 4:bcrypt 5:sha256crypt 6:sha512crypt]) is 0 for all loaded hashes
4Cost 2 (algorithm specific iterations) is 1 for all loaded hashes
5Will run 16 OpenMP threads
6Press 'q' or Ctrl-C to abort, almost any other key for status
7123456           (parloohack)
81g 0:00:00:01 DONE (2025-05-28 19:58) 0.8525g/s 81.84p/s 81.84c/s 81.77C/s 123456..yellow
9Use the "--show" option to display all of the cracked passwords reliably
10Session completed
```

flag

```
🚩palu{parloohack/123456}
```

## 31.提交攻击者维权方法的名称作为flag进行提交

查看server的所有服务单元

text

```
1systemctl list-units --type=service --all
```

![palucup2025IR-53](./images/53.webp)

flag

```
🚩palu{parloohack_script.service}
```

## 32.提交攻击者留下的木马md5后作为flag进行提交

![palucup2025IR-54](./images/54.webp)

flag

```
🚩palu{4123940b3911556d4bf79196cc008bf4}
```

## 33.提交攻击者留下的溯源信息作为flag进行提交

PC2的谷歌浏览器里面查看密码

![palucup2025IR-55](./images/55.webp)

flag

```
🚩palu{X5E1yklz1oAdyHBZ}
```

## 34.提交攻击者的githubID作为flag进行提交

上一题的用户名是QQ号，查看他的QQ空间

![palucup2025IR-56](./images/56.webp)

flag

```
🚩palu{ParlooSEc}
```

## 35.提交攻击者在github下留下的的内容作为flag进行提交

[ParlooSEc/fffflllgggg: fffflllgggg](https://github.com/ParlooSEc/fffflllgggg)

flag

```
🚩palu{s5o3WkX33hptyJjk}
```

## 36.提交恶意用户的数量作为flag进行提交

PC1

![palucup2025IR-57](./images/57.webp)

从`parloo01`开始的，所以是99个

flag

```
🚩palu{99}
```

## 37.提交恶意用户的默认密码作为flag进行提交

不知道为啥用mimikatz提取失败了，所以这里用R-Studio把它们提出来分析

在`C:\Windows\System32\config`提取出`SAM`和`SYSTEM`

text

```
1lsadump::sam /sam:sam /system:system
```

![palucup2025IR-58](./images/58.webp)

全都是`32ed87bdb5fdc5e9cba88547376818d4`

![palucup2025IR-59](./images/59.webp)

flag

```
🚩palu{123456}
```

## 38.提交业务数据中攻击者留下的信息作为flag进行提交

gitea的数据库

![palucup2025IR-60](./images/60.webp)

flag

```
🚩palu{crP1ZIVfqrkfdhGy}
```

## 39.提交私人git仓库中留下的内容作为flag进行提交

![palucup2025IR-61](./images/61.webp)

base64解码

flag

```
🚩palu{FO65SruuTukdpBS5}
```

## 40.提交存在在mysql服务器中的恶意程序的MD5作为flag进行提交

![palucup2025IR-62](./images/62.webp)

text

```
1more .bash_history
```

查看执行过的命令

发现攻击者计算过`~`下的`.a`的md5值，并将其复制到`/home/ubuntu`后将`/home/ubuntu/.a`删除

![palucup2025IR-63](./images/63.webp)

flag

```
🚩palu{ba7c9fc1ff58b48d0df5c88d2fcc5cd1}
```

## 41.提交恶意程序中模拟c2通信的函数名称作为flag进行提交

提出来逆向分析

![palucup2025IR-64](./images/64.webp)

flag

```
🚩palu{simulate_network_communication}
```

## 42.提交恶意程序创建隐藏文件的名称作为flag提交

![palucup2025IR-65](./images/65.webp)

flag

```
🚩palu{.malware_log.txt}
```

## 43.提交恶意程序中模拟权限提升的函数作为flag进行提交

![palucup2025IR-66](./images/66.webp)

flag

```
🚩palu{simulate_privilege_escalation}
```

## 44.提交被钓鱼上线的用户名作为flag进行提交

![palucup2025IR-67](./images/67.webp)

flag

```
🚩palu{Parloo-子怡}
```

## 45.提交恶意程序的所在路径作为flag进行提交

上一题的图有

flag

```
🚩palu{C:\Users\Public\Nwt\cache\recv\Parloo-沉沉}
```

## 46.分析恶意程序的反连地址作为flag进行提交

[奇安信情报沙箱](https://sandbox.ti.qianxin.com/sandbox/page/detail?type=file&id=AZcXIVXBh6wn_HCyEcxI)

![palucup2025IR-68](./images/68.webp)

flag

```
🚩palu{47.101.213.153}
```

## 47.提交恶意c2的服务器登录的账号密码作为flag进行提交

PC2的谷歌浏览器里面查看密码

![palucup2025IR-69](./images/69.webp)

flag

```
🚩palu{admin/admin@qwer}
```
