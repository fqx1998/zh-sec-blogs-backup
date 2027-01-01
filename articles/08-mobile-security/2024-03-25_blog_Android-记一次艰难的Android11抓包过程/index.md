---
title: '[Android]记一次艰难的Android11抓包过程'
author: blog
blog_name: Sw'Blog
blog_url: https://blog.shangwendada.top/
source_url: https://blog.shangwendada.top/index.php/2024/03/25/android%E8%AE%B0%E4%B8%80%E6%AC%A1%E8%89%B0%E9%9A%BE%E7%9A%84android11%E6%8A%93%E5%8C%85%E8%BF%87%E7%A8%8B
published_at: '2024-03-25'
archived_at: '2027-01-01'
category: 08-mobile-security
tags: []
summary: 前言 最近开始学习app渗透，抓包是必不可少的过程，接下来记录一下我遇到的一些小麻烦。 设备环境 问题 首先呢…
license: 版权归原作者所有
content_hash: sha256:8a488130ac9b722a1ccf6a97529c6d156819b4c611c7ec5e89d1f221fcc9f435
---

> **原文标题**：[Android]记一次艰难的Android11抓包过程
> **作者 / 博客**：blog（[Sw'Blog](https://blog.shangwendada.top/)）
> **原文链接**：<https://blog.shangwendada.top/index.php/2024/03/25/android%E8%AE%B0%E4%B8%80%E6%AC%A1%E8%89%B0%E9%9A%BE%E7%9A%84android11%E6%8A%93%E5%8C%85%E8%BF%87%E7%A8%8B>
> **发布日期**：2024-03-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

最近开始学习app渗透，抓包是必不可少的过程，接下来记录一下我遇到的一些小麻烦。

## 设备环境

![file](./images/01.webp)

## 问题

首先呢，由于Android版本大于等于7.0之后系统不再信任用户的CA证书（应用 targetSdkVersion >= 24 时生效，如果 targetSdkVersion < 24 即使系统是 7.0 + 依然会信任）简而言之就是如果只是用户CA证书那么https包就抓不到了。

### 方法一（手动将证书移动至/system/etc/security/cacerts/）（未解决）

由于我们采用的抓包工具是burpsuit，那我们这里就以burpsuit的抓包方式举例子。
首先下载burpsuit的证书（访问burpsuit的监听端口即可）

![file](./images/02.webp)

下载好了之后，首先需要计算cacert.der的哈希值 ，命令如下。

```bash
openssl x509 -inform der -subject_hash_old -in cacert.der -noout
```

得到的应该都是9a5ba575
那么将文件名称更改为9a5ba575.0，传入到我们手机中。
如果直接一步到位，大概率会出现如下情况

![file](./images/03.webp)

出现这种情况的原因很多，有可能是没有使用adb root 来让adb终端的默认权限是root，如果adb root无法使用可能是因为io.debuggable不为1导致的。可以使用如下命令查询

```shell
adb shell getprop ro.debuggable
```

既然不能这样那么我们不妨先push到/data/local/tmp中，再移动到/system/etc/security/cacerts/，按理说这就是系统默认信任证书的文件夹，我们移动过去应该就可以成功装上证书了，但是奇怪的一幕发生了。

![file](./images/04.webp)

(崩溃…)

---

后经检查发现，是我的system分区没有解锁
别的版本解锁请看如下文章：
<http://m.romjd.com/reviews/content/7448>

### 方法二（Magisk模块大法）

到了安卓11和安卓12机型，已经不能通过TWRP或者syslock软件暴力解锁system分区啦，已知目前解锁system方法，都是对系统分区进行2次打包改造，实现解锁system分区的效果。

emm不会，本文到此结束！

当然，结束是不可能结束的，正所谓柳暗花明又一村，Magisk有一个模块可以完美解决我们的问题！
项目地址分享如下：<https://github.com/Bloody-Badboy/Move-User-Certificates>
刷上上模块之后我们将cacert.der改成cacert.cer

![file](./images/05.webp)

直接安装证书就可以了，模块就会自动帮我们加载成系统证书

![file](./images/06.webp)

## 上代理抓包！

### 记录主机地址

![file](./images/07.webp)

### 记录手机地址

![file](./images/08.webp)

### 设置监听

![file](./images/09.webp)

### 设置代理

![file](./images/10.webp)

### Over!!

![file](./images/11.webp)
