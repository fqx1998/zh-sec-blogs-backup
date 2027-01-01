---
title: 搭建PHPStorm＋XDebug代碼審計環境
author: Virink
blog_name: Index - Virink's Blog
blog_url: https://virink.github.io/
source_url: https://virink.github.io/2016/12/15/make_a_env_for_php_code_audit_with_phpstorm_and_xdebug.html
published_at: '2016-12-15'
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
summary: Virink的小站,记录杂文与分享一些技术文章
license: 版权归原作者所有
content_hash: sha256:6dc19a5242c0bf1a79afd068ae30ae23e54947d814dd7bdf530e65afbddab20e
---

> **原文标题**：搭建PHPStorm＋XDebug代碼審計環境
> **作者 / 博客**：Virink（[Index - Virink's Blog](https://virink.github.io/)）
> **原文链接**：<https://virink.github.io/2016/12/15/make_a_env_for_php_code_audit_with_phpstorm_and_xdebug.html>
> **发布日期**：2016-12-15 ｜ **归档日期**：2027-01-02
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
// 開啟遠程調試
xdebug.remote_enable=1
// 遠程端口
xdebug.remote_port=9090
xdebug.profiler_enable=1
xdebug.profiler_output_dir=/tmp/xdebug
```

[下載頁面](https://xdebug.org/download.php)

[遠程調試](https://xdebug.org/docs/remote)

## PHPStorm

https://www.jetbrains.com/phpstorm/

下載安裝，學生免費

## 配置

### 配置項目運行環境

![](https://virzz-img.dongzt.cn/5852ad9c0500931f1e000002.png)

1. 選擇PHP
2. 打開配置頁面，上面的版本也要選你安裝的版本
3. 新建一個配置**Other local**
4. 命名(隨意)
5. 填寫php執行文件路徑
6. 這個是現實調試器的，配置好了就會顯示出來
7. Apply（保存設置）

### 配置調試端口

![](https://virzz-img.dongzt.cn/5852aeb80500931f1e000003.png)

端口要和前面php.ini填寫的一樣

### 配置DBCpProxy

![](https://virzz-img.dongzt.cn/5852af370500931f1e000004.png)

1. key是用來和瀏覽器插件匹配的，PHPSTORM
2. Host，也是和你的站點對應的，nginx的配置
3. Port，同上

### Run/Debug Configure

![](https://virzz-img.dongzt.cn/5852b0e20500931f1e000005.png)

點擊**下三角**，Edit Configure

![](https://virzz-img.dongzt.cn/5852b15a0500931f1e000006.png)

新建一個**PHP Web Application**配置

![](https://virzz-img.dongzt.cn/5852b2880500931f1e000007.png)

1. 隨意命名，我這裡就用www
2. 打開服務器配置面板
3. 新建一個
4. 隨意命令，localhost
5. Host,同Nginx配置
6. Port，同上
7. XDebug

![](https://virzz-img.dongzt.cn/5852b5600500931f1e000008.png)

一樣的新建，然後填寫url

![](https://virzz-img.dongzt.cn/5852b5b10500931f1e00000a.png)

填寫站點的源碼路徑

## XDebug Helper 插件（Chrome）

[下載安裝鏈接](https://chrome.google.com/webstore/detail/eadndfjplgieldjbigjakmdgkmoaaaoc)

打開插件選項，設置IDE key

![](https://virzz-img.dongzt.cn/5852b6580500931f1e00000b.png)

打開本地站點http://virink.vir，開啟Debug

![](https://virzz-img.dongzt.cn/5852b68e0500931f1e00000c.png)

## 測試

在PHPStorm中，打開源碼，下斷點

![](https://virzz-img.dongzt.cn/5852b70a0500931f1e00000d.png)

然後在瀏覽器訪問（一定要開啟XDebug Helper的Debug）

![](https://virzz-img.dongzt.cn/5852b7880500931f1e00000e.png)

成功進入斷點

然後就可以單步什麼的開始追蹤調試了

完美~~
