---
title: Ubuntu下Apache开启vhost多站点
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/hacker/62.html
published_at: '2016-02-20'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- hexo
- hexo-theme
- hexo-blog
- 王松
- 黑客
- Tuuu Nya
- 黑客博客
- 渗透测试
- AI工程师
- 安全工程师
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:aaf7e41a3bb3d5d8ecc7816d18b84a58edc0895112c3faf08c1030bb1f15c7bc
---

> **原文标题**：Ubuntu下Apache开启vhost多站点
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/hacker/62.html>
> **发布日期**：2016-02-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

比如创建discuz.localhost虚拟机，新建一个discuz站点。

## 创建Web目录

将Discuz程序放入网站目录，本文放入`/var/www/discuz`目录下。

## 创建Apache配置文件

首先在`cd`到`/etc/apache2/sites-available/`目录下创建`discuz.localhost.conf`，内容为：

```
ServerName discuz.localhost
ServerAdmin discuz@localhost.com
DocumentRoot "/var/www/discuz"
ErrorLog "/var/log/apache2/discuz_errors.log"
CustomLog "/var/log/apache2/discuz_accesses.log" common
```

## 使配置生效

首先执行

```
sudo a2ensite discuz.localhost.conf
```

再重启apache

```
service apache2 restart
```

## 配置成功

如下图：

![4040336506](./images/01.webp)
