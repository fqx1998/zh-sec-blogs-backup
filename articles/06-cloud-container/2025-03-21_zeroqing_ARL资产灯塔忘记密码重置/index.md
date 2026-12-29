---
title: ARL资产灯塔忘记密码重置
author: zeroqing
blog_name: ZeroQing's blog
blog_url: https://www.zeroqing.com/
source_url: https://www.zeroqing.com/?p=134
published_at: '2025-03-21'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- ARL
- Docker
- 忘记密码
- 技术分享
- 网络安全
- 资产灯塔
- 重置密码
summary: 很早之前的一个问题了，总有人问我docker部署完资产灯塔忘了密码怎么办 当忘记了登录密码，可以执行下面的命令…
license: 版权归原作者所有
content_hash: sha256:724a29797734a2aaf54b04815999cc2d9c359a286fb6571422069b4c3ae9a84b
---

> **原文标题**：ARL资产灯塔忘记密码重置
> **作者 / 博客**：zeroqing（[ZeroQing's blog](https://www.zeroqing.com/)）
> **原文链接**：<https://www.zeroqing.com/?p=134>
> **发布日期**：2025-03-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

很早之前的一个问题了，总有人问我docker部署完资产灯塔忘了密码怎么办

当忘记了登录密码，可以执行下面的命令，然后使用**`admin/admin123`** 就可以登录了

```
docker exec -ti arl_mongodb mongo -u admin -p admin
use arl
db.user.drop()
db.user.insert({ username: 'admin',  password: hex_md5('arlsalt!@#'+'admin123') })
```

就这么简单，不是吗？
