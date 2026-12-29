---
title: John 破解rar 或者 zip密码 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/John-the-Ripper-password-cracker.html
published_at: '2016-08-27'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 暗夜表哥扔出来的技巧，是一个另外的不错的方法
license: 版权归原作者所有
content_hash: sha256:f1e36a148e9872bcf8c478f21e2c93708adc8a8f157fb5ef09b0d2eff64bf27e
---

> **原文标题**：John 破解rar 或者 zip密码 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/John-the-Ripper-password-cracker.html>
> **发布日期**：2016-08-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20160827

安装
> [win环境](http://www.openwall.com/john/)
>  Ubuntu

## 要求

```
sudo apt-get install build-essential libssl-dev
```

## 编译

### 创建临时目录用来编译源代码

```
mkdir temp
```

### 改变工作目录

```
cd temp
```

### 从官网下载源代码

```
wget http://www.openwall.com/john/j/john-1.8.0-jumbo-1.tar.gz
```

### 解压缩

```
tar xfz john-1.8.0-jumbo-1.tar.gz
```

### 配置脚本

```
cd john-1.8.0-jumbo-1/src/

 ./configure
```

### 编译

```
make -s
```

### 编译可以运行目录

```
cd ../run
```

可以从目录直接执行命令

## 简单安装

### 目录创建

```
mkdir -p ~/apps/john
```

### 复制程序到目录

```
cp ~/temp/john-1.8.0-jumbo-1/run/* ~/apps/john/
```

```
cd ~/apps/john/ && ./john --test
```

# 使用

我这里window环境做演示
首先我手头有一个 `test.zip` 压缩包密码是 `123`

## 用zip2john或者rar2john提取hash密码

```
zip2john.exe test.zip > zip.hashes
```

[![](http://oayoilchh.bkt.clouddn.com/1.png)](http://oayoilchh.bkt.clouddn.com/1.png)

## john破解hash密码

```
john zip.hashes
```

结果应该是这样的

```
Loaded 1 password hash (PKZIP [32/64])

guesses: 0  time: 0:00:40:29 0.00% (3)  c/s: 2278K  trying: eDTvw - ekTsl
guesses: 0  time: 0:01:25:10 0.00% (3)  c/s: 1248K  trying: ctshm#ni - ctshfon9
guesses: 0  time: 0:02:56:40 0.00% (3)  c/s: 1499K  trying: BR489a - BR48jf
guesses: 0  time: 0:03:56:04 0.00% (3)  c/s: 1703K  trying: fjmis5od - fjmidia0
guesses: 0  time: 0:04:46:09 0.00% (3)  c/s: 1748K  trying: Difg1ek - DifgbpS
guesses: 0  time: 0:05:21:22 0.00% (3)  c/s: 1855K  trying: btkululp - btkulene
guesses: 0  time: 0:06:02:43 0.00% (3)  c/s: 1857K  trying: ghmnymik - ghmnyasd
test4321         (../test.zip)
guesses: 1  time: 0:06:32:34 DONE (Mon Jul 28 17:50:22 2014)  c/s: 1895K  trying: telkuwhy – test43ac
```

如果要看到密码可以用下面的命令

```
john zip.hashes --show
```

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/john-ripper-password-cracker-01.png)

# 其他链接

<https://blog.sleeplessbeastie.eu/2015/05/25/how-to-crack-archive-password-faster/>
<http://www.cybercrimetech.com/2014/07/how-to-cracking-zip-and-rar-protected.html>

EOFCHECKSUM_OK
