---
title: java代码审计学习笔记
author: seaii-blog
blog_name: Seaii's Blog
blog_url: https://seaii-blog.com/
source_url: https://seaii-blog.com/2019/12/29/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/2019-12-29-java%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0
published_at: '2019-12-29'
archived_at: '2027-01-02'
category: 05-code-audit
tags: []
summary: 个人在学习java代码审计过程中的笔记，一入java深似海，到现在为止仍有许多遗漏的知识点，很多地方也不求甚解。同时也发现有师傅在做同样的事，并且做的更好： [攻击Java Web应用-[Java Web安全]](http://javasec.org/)
  本来也想写一个漏洞靶场，后来发现写的太烂了。。。直接推荐这个项目...
license: 版权归原作者所有
content_hash: sha256:27a59311494b111e41af2b240f6476043ae0b4707f3aed897ecac679969a6bc7
---

> **原文标题**：java代码审计学习笔记
> **作者 / 博客**：seaii-blog（[Seaii's Blog](https://seaii-blog.com/)）
> **原文链接**：<https://seaii-blog.com/2019/12/29/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/2019-12-29-java%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0>
> **发布日期**：2019-12-29 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

个人在学习java代码审计过程中的笔记，一入java深似海，到现在为止仍有许多遗漏的知识点，很多地方也不求甚解。同时也发现有师傅在做同样的事，并且做的更好：

[攻击Java Web应用-[Java Web安全]](http://javasec.org/)

本来也想写一个漏洞靶场，后来发现写的太烂了。。。直接推荐这个项目：

<https://github.com/JoyChou93/java-sec-code>

这些笔记主要从代码层面记录漏洞的发现和修复，对于漏洞的利用方式并没有过多深入。

github：<https://github.com/proudwind/javasec_study>
