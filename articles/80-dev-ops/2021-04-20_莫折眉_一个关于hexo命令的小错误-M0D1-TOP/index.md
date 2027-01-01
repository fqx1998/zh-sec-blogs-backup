---
title: 一个关于hexo命令的小错误 | M0D1.TOP
author: 莫折眉
blog_name: 莫折眉的风暴枢纽 | M0D1.TOP
blog_url: https://m0d1.top/
source_url: https://m0d1.top/2021/04/20/hexoc-and-hexoclean
published_at: '2021-04-20'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- hexo
- responsibility
summary: 一个关于hexo命令的小错误
license: 版权归原作者所有
content_hash: sha256:4dc9dc0fd62cf14d798b4197dcdd1ee1634edf563dc4ba6116a99ab5c204e2ef
---

> **原文标题**：一个关于hexo命令的小错误 | M0D1.TOP
> **作者 / 博客**：莫折眉（[莫折眉的风暴枢纽 | M0D1.TOP](https://m0d1.top/)）
> **原文链接**：<https://m0d1.top/2021/04/20/hexoc-and-hexoclean>
> **发布日期**：2021-04-20 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

`hexo c` 并不是 `hexo clean` 的简写，清理blog缓存请用 `hexo clean`

# 一个小错误

[c10udlnk:如何从无到有搭建属于你的hexo博客](https://c10udlnk.top/2021/03/06/blogsFor-Enjoying-hexo/)

以上是我搭建这个个人博客时主要参考的文章

这是一个整合式教程，原作者在其中某部分参考了:

![](./images/01.webp)

`hexo c | hexo g | hexo d`

意在清理缓存后生成静态文件并部署到网站

然而，在官方文档中根本没有`hexo c` 是 `hexo clean` 的简写这样一说

在实操中也可以发现，`hexo c`并不是一个合法的命令

(可以尝试下输入如hexo qwer等无意义的字符串，得到的反馈和截图一致

![](./images/02.webp)

因此，在需要使用清理缓存等功能时，请使用 `hexo clean`

至此，技术流的讨论到此结束
