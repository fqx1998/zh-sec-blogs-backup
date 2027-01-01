---
title: 第四章_Windows实战-wordpress
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/07/17/%E7%AC%AC%E5%9B%9B%E7%AB%A0-Windows%E5%AE%9E%E6%88%98-wordpress
published_at: '2024-07-17'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 简介12345678by:https://xj.edisec.net/challenges/54administrator xj@1234561.请提交攻击者攻击成功的第一时间，格式：flag{YY:MM:DD hh:mm:ss}2.请提交攻击者的浏览器版本
  flag{Firgfox/2200}3.请提交攻击者目录扫描...
license: 版权归原作者所有
content_hash: sha256:c30eb366c1003ee81eb844804fc046d29419e180d7fa320355d2e1bebacce479
---

> **原文标题**：第四章_Windows实战-wordpress
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/07/17/%E7%AC%AC%E5%9B%9B%E7%AB%A0-Windows%E5%AE%9E%E6%88%98-wordpress>
> **发布日期**：2024-07-17 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/54
administrator xj@123456
1.请提交攻击者攻击成功的第一时间，格式：flag{YY:MM:DD hh:mm:ss}
2.请提交攻击者的浏览器版本 flag{Firgfox/2200}
3.请提交攻击者目录扫描所使用的工具名称
4.找到攻击者写入的恶意后门文件，提交文件名（完整路径）
5.找到攻击者隐藏在正常web应用代码中的恶意代码，提交该文件名（完整路径）
6.请指出可疑进程采用的自动启动的方式，启动的脚本的名字 flag{1.exe}
```

> 日志在nginx目录下

### 1.请提交攻击者攻击成功的第一时间，格式：flag{YY:MM:DD hh:mm:ss}

> 该日志文件很短 只有3435行
>
> 不过 熟练一下awk在日志分析的利用

```
awk '{print $1}' access.log|sort|uniq -c|sort -r
```

![image-20240717205325966](./images/01.webp)

 可知道 192.168.141.55访问了3410次 主要去查看 有关 192.168.141.55 这个ip的访问内容

![image-20240717211729043](./images/02.webp)

```
状态码为302
爆破用户名密码 成功登进后台
/manage/login.php => /manage/welcome.php
flag{2023:04:29 22:45:23}
```

### 2.请提交攻击者的浏览器版本 flag{Firgfox/2200}

![image-20240717210745653](./images/03.webp)

```
flag{Firefox/110.0}
```

### 3.请提交攻击者目录扫描所使用的工具名称

查看日志记录中UA头 发现 大量的Fuzz Faster U Fool

![image-20240717210434635](./images/04.webp)

```
可知道 攻击者从一开始 就一直Fuzz Faster U Fool v1.5.0扫
flag{Fuzz Faster U Fool}
```

### 4.找到攻击者写入的恶意后门文件，提交文件名（完整路径）

使用D盾进行扫描

![image-20240717212122746](./images/05.webp)

```
flag{C:\phpstudy_pro\WWW\.x.php}
```

### 5.找到攻击者隐藏在正常web应用代码中的恶意代码，提交该文件名（完整路径）

![image-20240717212429914](./images/06.png)

```
flag{C:\phpstudy_pro\WWW\usr\themes\default\post.php}
```

### 6.请指出可疑进程采用的自动启动的方式，启动的脚本的名字 flag{1.exe}

x.bat指向C:\Windows\360.exe

![image-20240717213057355](./images/07.webp)

![image-20240717212958461](./images/08.webp)

```
flag{x.bat}
```
