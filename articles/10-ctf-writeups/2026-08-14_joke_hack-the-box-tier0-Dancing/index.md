---
title: hack the box tier0 Dancing
author: joke
blog_name: joke的小世界
blog_url: https://simple9656.github.io/
source_url: https://simple9656.github.io/2026/08/15/hack-the-box-tier0-Dancing
published_at: '2026-08-14'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- hack the box
summary: HTB WP -Dancingtask1:12What does the 3-letter acronym SMB stand for?SMB这三个字母的缩写代表什么？ 回答： 12Server Message Block服务器消息块，是一种网络文件共享协议。
  task2:12What port does SMB us...
license: 版权归原作者所有
content_hash: sha256:f8be4eeb0cd2c13ea0f27032589a385b0d0af03e8fd2e7046a6866ca7cb52eb5
---

> **原文标题**：hack the box tier0 Dancing
> **作者 / 博客**：joke（[joke的小世界](https://simple9656.github.io/)）
> **原文链接**：<https://simple9656.github.io/2026/08/15/hack-the-box-tier0-Dancing>
> **发布日期**：2026-08-14 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# HTB WP -Dancing

## task1:

```
What does the 3-letter acronym SMB stand for?
SMB这三个字母的缩写代表什么？
```

回答：

```
Server Message Block
服务器消息块，是一种网络文件共享协议。
```

## task2:

```
What port does SMB use to operate at?
SMB协议使用哪个端口运行？
```

回答：

```
445
```

## task3:

```
What is the service name for port 445 that came up in our Nmap scan?
我们在 Nmap 扫描中发现的 445 端口的服务名称是什么？
```

回答：

nmap扫一下：

![](./images/01.webp)

```
nmap -sV 10.129.90.154
```

![](./images/02.webp)

扫出来几个端口，其中445端口的服务名称是

```
microsoft-ds
```

这就是答案（注意那个问号其实是后面version对应的只不过因为缩进跑到前面来了）

## task4:

```
What is the 'flag' or 'switch' that we can use with the smbclient utility to 'list' the available SMB shares on Dancing?
我们可以使用 smbclient 工具的哪个“标志”或“开关”来“列出”Dancing 上可用的 SMB 共享？
```

回答：

```
-L
```

## task5:

```
How many shares are there on Dancing?
Dancing 这台机器上有多少个 SMB 共享资源（shares）
```

回答：

这就需要使用 smbclient 工具：

```
smbclient -L //10.129.90.154/ -N
```

```
-L   列出目标机器的共享列表
-N   不使用密码，匿名登录
```

![](./images/03.webp)

可以看到有四个：

```
4
```

## task6:

```
What is the name of the share we are able to access in the end with a blank password?
最后，我们不用密码就能访问哪个共享文件夹？
```

回答：

```
WorkShares
```

## task7:

```
What is the command we can use within the SMB shell to download the files we find?
在 SMB shell 中，我们可以使用什么命令来下载找到的文件？
```

回答：

```
get
```

这和ftp是一样的。

## task8:

```
Submit the flag located on the SMB share.
```

前面提到

```
smbclient -L //10.129.90.154/ -N
```

这个命令，套个路径就行了，然后-L是列出机器共享列表的，这里不需要。所以命令就是：

```
smbclient //10.129.90.154/Workshares -N
```

![](./images/04.webp)

OK，登录上了。看看文件目录：

```
ls
```

![](./images/05.webp)

两个文件夹,进去看看：

```
cd Amy.J
ls
get worknotes.txt
```

![](./images/06.webp)

![](./images/07.webp)

这里不是flag的地方，看看另一个，先退出来：

![](./images/08.webp)

```
cd \
或者cd ..
```

然后如法炮制：

```
cd James.P
ls
get flag.txt
```

![](./images/09.webp)

得到flag:

![](./images/10.webp)
