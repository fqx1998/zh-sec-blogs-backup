---
title: 敏感信息泄露
author: sunempty
blog_name: sunempty
blog_url: https://sun1028.top/
source_url: https://sun1028.top/2025/01/06/%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2
published_at: '2025-01-06'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web
- Java
- CTF
- 学习笔记
- sunempty
summary: '常见的特殊文件夹与目录 常见的网站源码备份文件后缀 常见的网站源码备份文件名 dirsearch(https: […]'
license: 版权归原作者所有
content_hash: sha256:aab579795854c1d1c7ad6668dab71314712d4e51e188bd4b9570170f7cc5311d
---

> **原文标题**：敏感信息泄露
> **作者 / 博客**：sunempty（[sunempty](https://sun1028.top/)）
> **原文链接**：<https://sun1028.top/2025/01/06/%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2>
> **发布日期**：2025-01-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 常见的特殊文件夹与目录

```
admin/ upload/ download/ phpMyadmin/ manager/ /3/3/ index.php.bak .index.php.swp .DS_Store
```

## 常见的网站源码备份文件后缀

```
tar tar.gz zip rar
```

## 常见的网站源码备份文件名

```
web website backup back www wwwroot temp
```

```
dirsearch(https://github.com/maurosoria/dirsearch)
· 用法：python dirsearch.py -u http://www.baidu.com -e php
```

## Git

·git_extract(<https://github.com/gakki429/Git_Extract>)（推荐使用）

```
 · 用法：python2 git_extract.py http://example.com/.git/ ./git-extract.sh /path/to/repo/.git/
```

.git 目录的文件夹中运行 git_extract.sh 脚本

```
svn svnExploit(https://github.com/admintony/svnExploit)（推荐使用）
```

```
 · 用法：python2 SvnExploit.py -u http://example.com/.svn --dump hg dvcs-ripper(https://github.com/kost/dvcs-ripper)
```

```
· 用法：rip-hg.pl -v -u http://www.example.com/.hg/ CVS dvcs-ripper(https://github.com/kost/dvcs-ripper)
```

```
 · 用法：rip-cvs.pl -v -u http://www.example.com/CVS/ bzr dvcs-ripper(https://github.com/kost/dvcs-ripper)
```

```
· 用法：rip-bzr.pl -v -u http://www.example.com/.bzr/ .DS_Store ds_store_exp(https://github.com/lijiejie/ds_store_exp)
```

```
 · 用法：python2 ds_store_exp.py http://www.example.com/.DS_Store
```

## robots.txt

1. **从技术角度定义**
   - robots.txt（机器人排除协议）是一个放置在网站根目录下的文本文件。它使用特定的语法规则来为网络机器人（如搜索引擎的爬虫程序）提供访问网站内容的指令。这些指令主要是关于允许和禁止访问网站的特定区域或文件。
   - 本质上，它是网站所有者和网络机器人开发者之间的一种约定，用于控制机器人在网站上的行为，以达到保护网站隐私信息、节省服务器资源、优化搜索引擎索引等目的。
2. **从功能角度定义**
   - 它是一种网站和搜索引擎等网络机器人之间的通信工具。通过在 robots.txt 文件中定义规则，网站可以告诉搜索引擎哪些页面是公开的、可以被索引和抓取的，哪些页面是不希望被访问的，例如包含敏感信息、内部使用数据或者正在开发中的页面。例如，一个电商网站可能希望搜索引擎抓取产品页面和分类页面，以便在搜索结果中展示商品信息，但不希望抓取后台管理页面和用户订单处理页面，就可以通过 robots.txt 文件来实现这种区分。

robots.txt必须放置在一个站点的根目录下，而且文件名必须全部小写。

内容与说明： User-agent: * Disallow: User-agent: 后面为搜索机器人的名称，后面如果是*，则泛指所有的搜索机器人 Disallow: 后面为不允许访问的文件目录，为空则表示允许访问站点下的所有文件

## phpinfo()

phpinfo()是php中查看相关信息的函数，当在页面中执行phpinfo()函数时，php会将自身的所有信息 全部打印出来。在phpinfo()中会泄露很多服务端的一些信息。 其中信息包含有：php版本、服务器信息、环境变量等重要配置信息。

发现了 .git/ 或 .svn/ 等敏感目录。如果发现返回403（禁止访问），这表明该目录存在 尝试访问 .git/config 文件： 访问 <http://target.com/.git/config>。

如果能够访问该文件，查看其内容，这通常会暴露Git仓库的配置信息。可以使用 git 工具克隆整个仓库。 git clone <http://target.com/.git/> target_repo 直接访问 <http://target.com/.svn/entries>。

如果 entries 文件存在且非空，查看其中内容，可能暴露目录结构和文件路径。 如果 entries 文件为空，尝试访问 <http://target.com/.svn/wc.db>。 下载 wc.db 文件后，使用 SQLite 工具查看其中的 checksum 字段，并找到对应的文件。
