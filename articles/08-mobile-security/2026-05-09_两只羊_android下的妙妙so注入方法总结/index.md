---
title: android下的妙妙so注入方法总结
author: 两只羊
blog_name: twogoatの小站
blog_url: https://twogoat.github.io/
source_url: https://twogoat.github.io/2026/05/09/android%E4%B8%8B%E7%9A%84%E5%A6%99%E5%A6%99so%E6%B3%A8%E5%85%A5%E6%96%B9%E6%B3%95%E6%80%BB%E7%BB%93
published_at: '2026-05-09'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- Hexo Theme Redefine
summary: twogoat/showmakerの小站 - 首页 - 归档 - 标签 - ABOUT ME - 链接 - 首页 - 归档 - 标签 - ABOUT ME - 链接 [7 标签](/tags) [0 分类](/categories)
  [30 文章](/archives) 两只羊 Lv3 2026-05-09 23:31...
license: 版权归原作者所有
content_hash: sha256:4b45468022d95167c69c7c59c4d252f6ffb59227926e672cbfce2c7b7fd36bb7
---

> **原文标题**：android下的妙妙so注入方法总结
> **作者 / 博客**：两只羊（[twogoatの小站](https://twogoat.github.io/)）
> **原文链接**：<https://twogoat.github.io/2026/05/09/android%E4%B8%8B%E7%9A%84%E5%A6%99%E5%A6%99so%E6%B3%A8%E5%85%A5%E6%96%B9%E6%B3%95%E6%80%BB%E7%BB%93>
> **发布日期**：2026-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[twogoat/showmakerの小站](/)

- [首页](/)
- [归档](/archives)
- [标签](/tags)
- [ABOUT ME](/about)
- [链接](/links)

- [首页](/)
- [归档](/archives)
- [标签](/tags)
- [ABOUT ME](/about)
- [链接](/links)

[7

标签](/tags)
[0

分类](/categories)
[30

文章](/archives)

![](./images/01.webp)

两只羊
Lv3

2026-05-09 23:31:24
2026-05-09 23:31:24
创建

2026-05-09 23:31:25
2026-05-09 23:31:25
更新

- **标题:** android下的妙妙so注入方法总结
- **作者:** 两只羊
- **创建于
  :** 2026-05-09 23:31:24
- **更新于
  :** 2026-05-09 23:31:25
- **链接:** https://twogoat.github.io/2026/05/09/android下的妙妙so注入方法总结/
- **版权声明:**
  本文章采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0) 进行许可。

[在x64 linux下实现简易调试器
上一篇](/2026/05/09/%E5%9C%A8x64-linux%E4%B8%8B%E5%AE%9E%E7%8E%B0%E7%AE%80%E6%98%93%E8%B0%83%E8%AF%95%E5%99%A8/)

[Frida学习-Frida spwn模式启动APP流程学习
下一篇](/2026/05/09/Frida%E5%AD%A6%E4%B9%A0-Frida%E5%90%AF%E5%8A%A8%E6%B5%81%E7%A8%8B%E5%AD%A6%E4%B9%A0/)

评论

©
2022
-
2026    [两只羊](/)

共撰写了 30 篇文章

访问人数

总访问量

由 xml version="1.0" encoding="utf-8"?
[Hexo](https://hexo.io) 驱动
主题 [Redefine v2.8.2](https://github.com/EvanNotFound/hexo-theme-redefine)

博客已运行  天  小时  分钟  秒
