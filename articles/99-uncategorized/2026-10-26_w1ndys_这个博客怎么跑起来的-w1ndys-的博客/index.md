---
title: 这个博客怎么跑起来的 - w1ndys 的博客
author: w1ndys
blog_name: w1ndys 的博客
blog_url: https://blog.w1ndys.top/
source_url: https://blog.w1ndys.top/posts/2026-10-26-hello
published_at: '2026-10-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Firefly
- Fuwari
- Astro
- ACGN
- 博客
- 技术博客
- 静态博客
- meta
summary: 仓库结构、写作流程，以及内容从哪里来。
license: 版权归原作者所有
content_hash: sha256:9b61bef132ba5b2967c85402aabc1c271db0aaa812cea9c19319bcd4c945ed1d
---

> **原文标题**：这个博客怎么跑起来的 - w1ndys 的博客
> **作者 / 博客**：w1ndys（[w1ndys 的博客](https://blog.w1ndys.top/)）
> **原文链接**：<https://blog.w1ndys.top/posts/2026-10-26-hello>
> **发布日期**：2026-10-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 这个博客怎么跑起来的

214 字

1 分钟

这个博客怎么跑起来的

2026-10-26

[随笔](/archive/?category=%E9%9A%8F%E7%AC%94)

/

[meta](/archive/?tag=meta)

/

[astro](/archive/?tag=astro)

这里是 `w1ndys/blog`，用 [Astro](https://astro.build) 写、部署在 Vercel。

## 内容从哪来

我的开发和运维记录平时写在私有仓里，公开的这部分是**挑选并脱敏之后再搬过来**的。所以这里的文章通常比原始记录干净：内网地址、凭据、别人的信息都不会出现。

## 仓库结构

```
src/├─ content/blog/      # 文章，按 YYYY-MM-DD-slug.md 命名├─ layouts/           # 页面骨架├─ pages/             # 路由：首页 / 文章列表 / 标签 / 关于├─ lib/posts.ts       # 取文章、过滤草稿、统计标签└─ styles/global.css  # 排版
```

## frontmatter

每篇必须有 `title`、`description`、`pubDate`，可选 `updatedDate`、`tags`、`draft`、`heroImage`。字段类型由 `src/content.config.ts` 里的 zod schema 约束，写错会在构建时直接报错。

`draft: true` 的文章只在 `pnpm dev` 下可见，不会出现在列表、RSS 和构建产物里。

## 本地跑

Terminal window

```bash
pnpm installpnpm dev      # http://localhost:4321pnpm build    # 产物在 dist/
```

### 文章分享

如果这篇文章对你有帮助，欢迎分享给更多人！

分享

这个博客怎么跑起来的

<https://blog.w1ndys.top/posts/2026-10-26-hello/>

作者

w1ndys

发布于

2026-10-26

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

最后更新于 2026-10-26

部分内容可能已过时

[曲阜师范大学图书馆预约系统 API 逆向文档](/posts/2026-10-30-qfnu-library-booking-api/)[给 AstrBot 接微信公众号：一路踩到的坑](/posts/2026-10-26-wechat-official-account-astrbot/)

相关文章智能推荐

[1

曲阜师范大学图书馆预约系统 API 逆向文档

逆向从 IDS + CAS 登录、AES 加密参数到预约、签到、签退接口，一份可以照着直接写客户端的逆向笔记。](/posts/2026-10-30-qfnu-library-booking-api/)[2

给 AstrBot 接微信公众号：一路踩到的坑

踩坑从域名校验、虚假的 200002、管理员扫码，到引用组件被丢弃、纯文本 future 不 resolve；最后为什么连这个渠道一起放弃了。](/posts/2026-10-26-wechat-official-account-astrbot/)

随机文章随机推荐

暂无随机文章
