---
title: 第三章-权限维持-linux权限维持-隐藏
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/07/12/%E7%AC%AC%E4%B8%89%E7%AB%A0-%E6%9D%83%E9%99%90%E7%BB%B4%E6%8C%81-linux%E6%9D%83%E9%99%90%E7%BB%B4%E6%8C%81-%E9%9A%90%E8%97%8F
published_at: '2024-07-12'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags: []
summary: 简介1234567by:https://xj.edisec.net/challenges/27ssh root@env.xj.edisec.net -p 密码 xjqxwcyc1.黑客隐藏的隐藏的文件 完整路径md52.黑客隐藏的文件反弹shell的ip+端口
  {ip:port}3.黑客提权所用的命令 完整路径的md5...
license: 版权归原作者所有
content_hash: sha256:c33574101e417944bc3ddfe29adf1a4029022d1e4a205a02be2d4013bc3fa77f
---

> **原文标题**：第三章-权限维持-linux权限维持-隐藏
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/07/12/%E7%AC%AC%E4%B8%89%E7%AB%A0-%E6%9D%83%E9%99%90%E7%BB%B4%E6%8C%81-linux%E6%9D%83%E9%99%90%E7%BB%B4%E6%8C%81-%E9%9A%90%E8%97%8F>
> **发布日期**：2024-07-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/27
ssh root@env.xj.edisec.net -p  密码  xjqxwcyc
1.黑客隐藏的隐藏的文件 完整路径md5
2.黑客隐藏的文件反弹shell的ip+端口 {ip:port}
3.黑客提权所用的命令 完整路径的md5 flag{md5}
4.黑客尝试注入恶意代码的工具完整路径md5
5.使用命令运行 ./x.xx 执行该文件 将查询的Exec****** 值作为flag提交 flag{/xxx/xxx/xxx}
```

### 1.黑客隐藏的隐藏的文件 （完整路径md5）

> 隐藏文件和目录 linux 大概率是 在文件名前使用.

`find / -name ".*"`

![image-20240712172613214](./images/01.png)

发现 在/tmp下有敏感的隐藏文件 跟进

![image-20240712172811052](./images/02.png)

> [应急响应之Linux下进程隐藏 - FreeBuf网络安全行业门户](https://www.freebuf.com/articles/network/258510.html)
>
> 可知libprocesshider是用于隐藏文件的项目

分析 processhider.c 文件

![image-20240712173233789](./images/03.webp)

```
flag{md5(1.py)}
```

### 2.黑客隐藏的文件反弹shell的ip+端口 {ip:port}

`cat /tmp/.temp/libprocesshider/1.py`

![image-20240712173658854](./images/04.png)

```
flag{114.114.114.121:9999}
```

### 3.黑客提权所用的命令 完整路径的md5 flag{md5}

`find / -perm -u=s -type f 2>/dev/null`

![image-20240712193444709](./images/05.png)

```
flag{md5(/usr/bin/find)}
```

### 4.黑客尝试注入恶意代码的工具完整路径md5

> 在Linux系统中，通常将 /opt 目录用于存放可选的、占用空间较大的第三方软件和应用程序。这些程序通常不是系统自带的，也不是通过系统包管理器（如apt、yum等）安

![image-20240712193848773](./images/06.png)

![image-20240712193948215](./images/07.png)

```
flag{md5(/opt/.cymothoa-1-beta/cymothoa)}
```

> Cymothoa
>
> 一个后门工具，用于将用户空间代码注入到正在运行的进程中。
>
> 常用于在受感染的系统上持久化存在并隐蔽地运行恶意代码。

### 5.使用命令运行 ./x.xx 执行该文件将查询的Exec值作为flag提交

根据题意 我们运行 1.py

![image-20240712194350427](./images/08.webp)

![image-20240712194429706](./images/09.png)

```
flag{/usr/bin/python3.4}
```

> 由于 对题意得Exec值存在疑问
>
> 该题也看了网上wp
>
> 自己尝试 发现python2、3都可以运行脚本 而flag只指向了3.4
