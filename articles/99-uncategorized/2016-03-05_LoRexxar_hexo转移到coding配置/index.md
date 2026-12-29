---
title: hexo转移到coding配置
author: LoRexxar
blog_name: LoRexxar's Blog
blog_url: https://lorexxar.cn/
source_url: https://lorexxar.cn/2016/03/05/hexo-coding
published_at: '2016-03-05'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- LoRexxar
- hexo-blog
- Blogs
- Hexo
summary: 前两天突然国内的gitcafe被coding收购了，好像到5月底就会停止供应，那没办法，就需要移植下hexo博客了，稍微研究了下配置，更改还是比较简单的…
license: 版权归原作者所有
content_hash: sha256:74c19de1b11b810fe926aee66a6d730a72a529bffa67ed1cbe1b743ce147c0da
---

> **原文标题**：hexo转移到coding配置
> **作者 / 博客**：LoRexxar（[LoRexxar's Blog](https://lorexxar.cn/)）
> **原文链接**：<https://lorexxar.cn/2016/03/05/hexo-coding>
> **发布日期**：2016-03-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前两天突然国内的gitcafe被coding收购了，好像到5月底就会停止供应，那没办法，就需要移植下hexo博客了，稍微研究了下配置，更改还是比较简单的…

# 注册coding

<https://coding.net>

# 添加公钥

注册过github gitcafe的应该不陌生，打开~/.ssh/id_rsa.pub复制粘贴。
等一会儿就可以了。

# 修改配置

修改根目录的_config.yml

```less
deploy:
  type: git
  repository: git@git.coding.net:LoRexxar/LoRexxar.git
  branch: coding-pages
```

重新添加以下就好了。

```properties
hexo g
hexo d
```
