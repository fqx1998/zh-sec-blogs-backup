---
title: hack the box tier1 Crocodile
author: joke
blog_name: joke的小世界
blog_url: https://simple9656.github.io/
source_url: https://simple9656.github.io/2026/08/15/hack-the-box-tier1-Crocodile
published_at: '2026-08-14'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- hack the box
summary: HTB WP -Crocodiletask1:12What Nmap scanning switch employs the use of default scripts during a scan?哪一个 Nmap 扫描参数（开关）在扫描期间会使用默认脚本？
  回答： 1-sC 之前说过，它等同于 --script=d...
license: 版权归原作者所有
content_hash: sha256:083f56e36c428bf988ad842dee4ca286fe9c1980bd33b40dec1243e9bfc91465
---

> **原文标题**：hack the box tier1 Crocodile
> **作者 / 博客**：joke（[joke的小世界](https://simple9656.github.io/)）
> **原文链接**：<https://simple9656.github.io/2026/08/15/hack-the-box-tier1-Crocodile>
> **发布日期**：2026-08-14 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# HTB WP -Crocodile

## task1:

```
What Nmap scanning switch employs the use of default scripts during a scan?
哪一个 Nmap 扫描参数（开关）在扫描期间会使用默认脚本？
```

回答：

```
-sC 之前说过，它等同于 --script=default。在实际使用中，大家也经常把 -sC 和用于探测版本的 -sV 组合在一起，写作 -sCV
```

## task2:

```
What service version is found to be running on port 21?
在 21 端口上发现了哪个正在运行的服务版本？
```

探测版本用-sV参数

```
nmap -sV 10.129.98.248 -p 21
```

![](./images/01.webp)

没有-p也是可以的，答案是：

```
vsftpd 3.0.3
```

## task3:

```
What FTP code is returned to us for the "Anonymous FTP login allowed" message?
提示 “允许匿名 FTP 登录”（Anonymous FTP login allowed）时，返回给我们的 FTP 状态码是多少？
```

回答：

之前好像tier0就有一样的问题是230,这个你登录上ftp服务也能看到。

```
230
```

## task4:

```
After connecting to the FTP server using the ftp client, what username do we provide when prompted to log in anonymously?
使用 FTP 客户端连接到 FTP 服务器后，当系统提示匿名登录时，我们需要提供什么用户名？
```

回答：

```
anonymous（tier0里面说过）
```

## task5:

```
After connecting to the FTP server anonymously, what command can we use to download the files we find on the FTP server?
匿名连接到 FTP 服务器后，我们可以使用什么命令来下载在 FTP 服务器上找到的文件？
```

回答：

```
get(之前tier0也说过)
```

## task6:

```
What is one of the higher-privilege sounding usernames in 'allowed.userlist' that we download from the FTP server?
在从 FTP 服务器下载的 “allowed.userlist” 文件中，听起来权限较高的用户名之一是什么？
```

这需要我们连上服务 看看了：

```
ftp 10.129.1.15（后面写wp的时候换靶机了）
```

![](./images/02.webp)

用anonymous用户空密码登录，找到文件get下来。

![](./images/03.webp)

听起来权限较高的，一看就是admin:

```
admin
```

## task7:

```
What version of Apache HTTP Server is running on the target host?
目标主机上运行的是什么版本的 Apache HTTP 服务器？
```

针对的是主机，那就nmap扫一下有哪些端口：

```
nmap -sV 10.129.1.15
```

![](./images/04.webp)

可以看到80端口开了http服务，版本是：

```
Apache httpd 2.4.41
```

## task8:

```
What switch can we use with Gobuster to specify we are looking for specific filetypes?
在 Gobuster 中，我们可以使用什么参数（开关）来指定我们正在寻找特定的文件类型？
```

回答：

```
-x
```

## task9:

```
Which PHP file can we identify with directory brute force that will provide the opportunity to authenticate to the web service?
通过目录暴力破解（directory brute force），我们可以识别出哪一个 PHP 文件，从而获得向 Web 服务进行身份验证（登录）的机会？
```

其实目录暴力破解可以用dirsearch:

```
dirsearch -u 10.129.1.15
```

开扫：

![](./images/05.webp)

身份验证登录是：

```
login.php
```

## task10:

```
Submit the flag located in the webpage.
```

找flag,得先登进去，怎么登呢，我们注意到：

![](./images/06.webp)

文件有userlist和他的password,都get下来：

![](./images/07.webp)

![](./images/08.webp)

admin对应的密码是rKXM59ESxesUFHAd

在浏览器里打开[http://10.129.101.52/login.php（又换靶机了，嘿嘿）](http://10.129.101.52/login.php%EF%BC%88%E5%8F%88%E6%8D%A2%E9%9D%B6%E6%9C%BA%E4%BA%86%EF%BC%8C%E5%98%BF%E5%98%BF%EF%BC%89)

![](./images/09.webp)

把账号密码输进去，进到仪表盘，拿到flag:

![](./images/10.webp)

flag:

```
c7110277ac44d78b6a9fff2232434d16
```
