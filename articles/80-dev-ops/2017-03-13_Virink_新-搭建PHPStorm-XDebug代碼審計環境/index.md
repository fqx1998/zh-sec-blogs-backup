---
title: (新)搭建PHPStorm＋XDebug代碼審計環境
author: Virink
blog_name: Index - Virink's Blog
blog_url: https://virink.github.io/
source_url: https://virink.github.io/2017/03/13/new_make_env_for_php_code_audit_with_phpstorm_xdebug.html
published_at: '2017-03-13'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Virink
- 技术博客
- CTF
- Writeup
- 代码审计
- AUDIT
- php
- debug
summary: Virink的小站,记录杂文与分享一些技术文章
license: 版权归原作者所有
content_hash: sha256:1bac357f5ee925dd9988262a46cdd2b8934285f094a358613c64513cec5a4c09
---

> **原文标题**：(新)搭建PHPStorm＋XDebug代碼審計環境
> **作者 / 博客**：Virink（[Index - Virink's Blog](https://virink.github.io/)）
> **原文链接**：<https://virink.github.io/2017/03/13/new_make_env_for_php_code_audit_with_phpstorm_xdebug.html>
> **发布日期**：2017-03-13 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

網上有不少類似的文章，都是大牛們發的，而我僅僅是發一下自己搭建的過程，Mark以下！

## Nginx

下載安裝我就不說了，主要是說配置。

在nginx.conf等配置文件增添一個虛擬站點

```
lister 80
server_name virink.vir
root /path/www/
```

然後，把virink.vir添加到/etc/hosts裡面

```
127.0.0.1 virink.vir
```

## Mysql

這個直接就是官網下載了

[下載(我這裡是mac環境)](http://dev.mysql.com/get/Downloads/MySQL-5.7/mysql-5.7.17-macos10.12-x86_64.dmg)

選擇對應系統下載安裝就好了。

## PHP

這個安裝的方法也很多，我這裡使用源碼安裝

詳情參見：[Make and install php 5.6.28 for mac](https://www.virzz.com/2016/11/27/Make%20and%20install%20php%205.6.28%20for%20mac.html)

## XDebug

到官網https://xdebug.org下載對應版本的dll或者so，修改php.ini加入

```
[XDebug]
// 插件路徑
zend_extension = /path/xdebug.so
// or 直接放在配置的擴展目錄
//zend_extension = xdebug.so
// 開啟遠程調試
xdebug.remote_enable=1
// 遠程端口，不能被佔用
xdebug.remote_port=9090
// 綁定IP模式
xdebug.remote_host=10.0.1.42
// 反彈模式
// xdebug.remote_connect_back＝1
```

因為我本地php-fpm使用了9000端口，所以用9090，各位按需選擇

### 單IP模式

![](./images/01.gif)

- IDE位於IP 10.0.1.42上，因此xdebug.remote_host設置為10.0.1.42
- Xdebug連接到10.0.1.42:9000

### 多IP模式

- 發出HTTP請求後，Xdebug將從HTTP頭中檢測IP地址
- Xdebug連接到端口9000上檢測到的IP（10.0.1.42）

[下載頁面](https://xdebug.org/download.php)

[遠程調試](https://xdebug.org/docs/remote)

## PHPStorm

https://www.jetbrains.com/phpstorm/

## 配置

### 配置項目運行PHP環境

![](http://virzz-img.dongzt.cn/58c6ac7d017e493540000000.png)

窗口右上角的下三角按鈕，編輯配置

![](http://virzz-img.dongzt.cn/58c6acaf017e493540000001.png)

新建一個遠程調試環境

![](http://virzz-img.dongzt.cn/58c6adae017e493540000003.png)

配置 IDE key 為 PHPSTORM ，並且創建添加一個本地服務

![](http://virzz-img.dongzt.cn/58c6acfe017e493540000002.png)

我這裡就添加一個本地調試的環境

### PHP Debug 配置

![](http://virzz-img.dongzt.cn/58c6ae9b017e493540000004.png)

打開PHPStorm配置，找到 Languages & Frameworks -> PHP -> Debug
修改端口，與php.ini相同

## 瀏覽器(Chrome)配置

[Xdebug helper](https://chrome.google.com/webstore/detail/xdebug-helper/eadndfjplgieldjbigjakmdgkmoaaaoc)

下載安裝這個擴展

![](http://virzz-img.dongzt.cn/58c6b4cf017e493540000005.png)

![](http://virzz-img.dongzt.cn/58c6b5d0017e493540000006.png)

![](http://virzz-img.dongzt.cn/58c6b5ef017e493540000007.png)

進入其選項，修改IDE key并保持

## 測試

點擊調試按鈕（蟲子~~~）

![](http://virzz-img.dongzt.cn/58c6b6ff017e493540000009.png)

然後在調試器就顯示等待調試了

![](http://virzz-img.dongzt.cn/58c6b727017e49354000000a.png)

然後打開index.php文件，在最開始的地方下斷點

![](http://virzz-img.dongzt.cn/58c6b6c0017e493540000008.png)

接著到瀏覽器進行訪問

![](http://virzz-img.dongzt.cn/58c6b7d7017e49354000000b.png)

Just do it!

## 結束語

over~~一個簡單的調試環境就ok了
