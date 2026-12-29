---
title: PHP中检查会话是否过期
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/97d8.html
published_at: '2018-08-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- PHP
summary: 在做项目时遇到了一个小需求
license: 版权归原作者所有
content_hash: sha256:7d3f6366c4f730cb080f63ac6159d21b35c2daad8f6c86f9e97298c103a33a3b
---

> **原文标题**：PHP中检查会话是否过期
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/97d8.html>
> **发布日期**：2018-08-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在做项目时遇到了一个小需求

# 需求

大概意思是要检测当前会话是否过期，网上搜了下基本都是用cookies记录的
想了下用Session也可以做

# 实现

可以在登录时用`$_SESSION['Your_Name']`存储登录时的时间然后在访问后台每个页面必经的页面加入会话验证函数
大概函数如下
登录页在登录成功后加入：

```php
date_default_timezone_set('Asia/Shanghai');
$time = date('Y-m-d H:i:s');
$_SESSION['login_time'] = $time;
```

函数中加入

```php
/**
 * 检测会话是否过期
 */
function CheckSession()
{
    session_start();
    date_default_timezone_set('Asia/Shanghai');
    $session_time   = $_SESSION['login_time'];
    $timeout        = date('Y-m-d H:i:s');
    $logon_out_time = strtotime($timeout) - strtotime($session_time);
    if (empty($session_time) || $session_time == '' || $logon_out_time >= 900)//检测是否大于15分钟未响应
    {

        session_destroy();
        sweetalert('会话过期', '当前会话已超时(15分钟未操作)，请重新登录', 'warning', '0', '', '返回', 'login', '0', '');
        exit();
    }
}

/**
 * 设置新会话时间
 */
function SetNewSessionTime()
{
    session_start();
    $_SESSION['login_time'] = date('Y-m-d H:i:s');
}
```

在必经页面加入函数`SetNewSessionTime`来证明处于活动状态

```php
......Your Codes
//加载完再做会话验证
CheckSession();
SetNewSessionTime();
.....Your Codes
```

最后超时效果如下：

![](./images/01.webp)
