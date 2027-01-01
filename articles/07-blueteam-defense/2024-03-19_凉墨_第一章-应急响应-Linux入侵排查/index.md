---
title: 第一章-应急响应-Linux入侵排查
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/03/19/%E7%AC%AC%E4%B8%80%E7%AB%A0-%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94-Linux%E5%85%A5%E4%BE%B5%E6%8E%92%E6%9F%A5
published_at: '2024-03-19'
archived_at: '2027-01-02'
category: 07-blueteam-defense
tags: []
summary: 简介12345678by:https://xj.edisec.net/challenges/26账号：root 密码：linuxruqinssh root@IP1.web目录存在木马，请找到木马的密码提交2.服务器疑似存在不死马，请找到不死马的密码提交3.不死马是通过哪个文件生成的，请提交文件名4.黑客留下了木马文件，...
license: 版权归原作者所有
content_hash: sha256:be43d7547bbeea3ca0b0f66ab8d50a4e0feb417879020da07989a8579ffa3ef7
---

> **原文标题**：第一章-应急响应-Linux入侵排查
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/03/19/%E7%AC%AC%E4%B8%80%E7%AB%A0-%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94-Linux%E5%85%A5%E4%BE%B5%E6%8E%92%E6%9F%A5>
> **发布日期**：2024-03-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/26
账号：root 密码：linuxruqin
ssh root@IP
1.web目录存在木马，请找到木马的密码提交
2.服务器疑似存在不死马，请找到不死马的密码提交
3.不死马是通过哪个文件生成的，请提交文件名
4.黑客留下了木马文件，请找出黑客的服务器ip提交
5.黑客留下了木马文件，请找出黑客服务器开启的监端口提交
```

### 1.web目录存在木马，请找到木马的密码提交

查找webshell

`ls` 发现有1.php 只是简单的一句话木马

```
flag{1}
```

### 2.服务器疑似存在不死马，请找到不死马的密码提交

`grep -nr "eval" .`

发现存在.shell.php和index.php都是木马且有md5密码校验

![image-20240319194155774](./images/01.webp)

```
拿去解md5 得到pass = hello
flag{hello}
```

### 3.不死马是通过哪个文件生成的，请提交文件名

通过查看index.php可知有个循环一直生成.shell.php

![image-20240318224245296](./images/02.png)

```
flag{index.php}
```

### 4.黑客留下了木马文件，请找出黑客的服务器ip提交

#### 两种方法

- 使用情报社区

  ![image-20240318225533590](./images/03.webp)
- 运行查看端口

  `chmod 777 shell\(1\).elf`

  `./shell\(1\).elf`

  ![image-20240318225906247](./images/04.png)

  `netstat -ano`

  ![image-20240318230107869](./images/05.png)

  查看前后 这个是新增的 由此可确定

```
flag{10.11.55.21}
```

### 5.黑客留下了木马文件，请找出黑客服务器开启的监端口提交

```
同上
flag{3333}
```
