---
title: ldpa简单注入
author: LoRexxar
blog_name: LoRexxar's Blog
blog_url: https://lorexxar.cn/
source_url: https://lorexxar.cn/2016/02/28/ldpai
published_at: '2016-02-28'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- LoRexxar
- hexo-blog
- ctf
- Blogs
- injection
summary: 上个假期快结束的时候应该是打了一个zctf，因为快考试了，所以就接触了一个应该是web2的题目，是一个ldpa注入，以前没有见过，还是整理下学习一下。
license: 版权归原作者所有
content_hash: sha256:22d44ba67784e45b879f5cfadd067485d4bbf94b322a6bd74b0a28f26635ce85
---

> **原文标题**：ldpa简单注入
> **作者 / 博客**：LoRexxar（[LoRexxar's Blog](https://lorexxar.cn/)）
> **原文链接**：<https://lorexxar.cn/2016/02/28/ldpai>
> **发布日期**：2016-02-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

上个假期快结束的时候应该是打了一个zctf，因为快考试了，所以就接触了一个应该是web2的题目，是一个ldpa注入，以前没有见过，还是整理下学习一下。

题目是一个登陆框，稍微测试了一下发现没有找到什么注入点，在cookie里发现提示，说不是sql注入，扫下端口发现存在389端口，是ldap端口。
去wooyun上找到一篇文章看看：
<http://drops.wooyun.org/tips/967>

稍微fuzz一下发现一共就过滤了一个&，于是在文章中看到的admin)(&))无效，再试试别的。

发现可以用admin/*绕过过滤，这里是因为在ldpa中星号可以替换过滤器中的一个或多个字符。

登陆成功后发现是一个搜索，稍微测试下搜索a回显,0 admin, (| (uid=*a*))，这里还有个提示是说can you find my description，这里description是表名。如果搜索正确就会有回显，于是构造语句盲注。

`test)(description=z`
发现成功回显，那么就简单了，写脚本或者用burp都可以快速解决。get flag!
