---
title: 攻防世界Web刷题记录
author: Tajang
blog_name: Hack Your Heart
blog_url: https://h4cker.zip/
source_url: https://h4cker.zip/35db8c
published_at: '2025-11-04'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- WEB
summary: 临渊羡鱼，不如退而结网
license: 版权归原作者所有
content_hash: sha256:1a29219e99a14720ff57cf6fd4708b328d0ea193dc0e19ceb99d032d11cf7f4f
---

> **原文标题**：攻防世界Web刷题记录
> **作者 / 博客**：Tajang（[Hack Your Heart](https://h4cker.zip/)）
> **原文链接**：<https://h4cker.zip/35db8c>
> **发布日期**：2025-11-04 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Nov 4, 2025

4 min

中文

[WEB](/tags/web/)

注意：XCTF貌似不维护了，容器是动态flag，但是答案没同步，所以提交一直错，暂时不刷了

闲来无事，注册一个新号，刷题练练手

题库的模式只影响排序

- 最新上题：新题在前
- 新手模式：简单的在前
- 引导模式：解题次数多的在前
- 困难模式：解题次数少的在前

那我肯定新手模式咯，由易到难舒服点

### Training-WWW-Robots

读取robots.txt，提示fl0g.php，是flag:wWwrobots，怎么提交都不对

已反馈

### PHP2

爆破出index.phps，源码：

```php
<?php
if("admin"===$_GET[id]) {
  echo("<p>not allowed!</p>");
  exit();
}

$_GET[id] = urldecode($_GET[id]);
if($_GET[id] == "admin")
{
  echo "<p>Access granted!</p>";
  echo "<p>Key: xxxxxxx </p>";
}
?>

Can you anthenticate to this website?
```

二次编码：/index.php?id=%2561%2564%256d%2569%256e

获取到的flag提交不正确，离谱

### unserialize3

添加对象个数绕过wakeup魔术方法

```php
/?code=O:4:"xctf":2:{s:4:"flag";s:3:"111";}
```

答案没更新，XCTF倒闭了

### ics-06

爆破id

flag{2333_bao_pO_OOOO0o_o0OOO}

### view_source

网页源代码

### get_post

GET：a=1

POST：b=2

### robots

/f1ag_1s_h3re.php
