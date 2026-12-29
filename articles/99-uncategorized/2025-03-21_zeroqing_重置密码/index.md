---
title: 重置密码
author: zeroqing
blog_name: ZeroQing's blog
blog_url: https://www.zeroqing.com/
source_url: https://www.zeroqing.com/?tag=%E9%87%8D%E7%BD%AE%E5%AF%86%E7%A0%81
published_at: '2025-03-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 重置密码
summary: ZeroQing’Blog
license: 版权归原作者所有
content_hash: sha256:d0d1b394aa3a1f19bc3270561f6fbab89a93ad7e2f1d49b535d1a38e34273d25
---

> **原文标题**：重置密码
> **作者 / 博客**：zeroqing（[ZeroQing's blog](https://www.zeroqing.com/)）
> **原文链接**：<https://www.zeroqing.com/?tag=%E9%87%8D%E7%BD%AE%E5%AF%86%E7%A0%81>
> **发布日期**：2025-03-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

很早之前的一个问题了，总有人问我docker部署完资产灯塔忘了密码怎么办 当忘记了登录密码，可以执行下面的命令，然后使用 admin/admin123 就可以登录了 docker exec -ti arl_mongodb mongo -u admin -p admin use arl db.user.drop() db.user.insert({ …
