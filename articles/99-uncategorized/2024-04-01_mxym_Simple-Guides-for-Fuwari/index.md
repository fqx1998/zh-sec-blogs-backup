---
title: Simple Guides for Fuwari
author: mxym
blog_name: mxymの小窝
blog_url: https://mxym.github.io/
source_url: https://mxym.github.io/posts/guide
published_at: '2024-04-01'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: How to use this blog template.
license: 版权归原作者所有
content_hash: sha256:1a54ffd0fa272e1cae531adfbde6392e8fd1d653086f1368bbf2d8cb55686064
---

> **原文标题**：Simple Guides for Fuwari
> **作者 / 博客**：mxym（[mxymの小窝](https://mxym.github.io/)）
> **原文链接**：<https://mxym.github.io/posts/guide>
> **发布日期**：2024-04-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

160 字

1 分钟

Simple Guides for Fuwari

2024-04-01

[未分类](/archive/?uncategorized=true)

无标签

图片加载失败

![](./images/01.webp)

> Cover image source: [Source](https://image.civitai.com/xG1nkqKTMzGDvpLrqFT7WA/208fc754-890d-4adb-9753-2c963332675d/width=2048/01651-1456859105-(colour_1.5),girl,_Blue,yellow,green,cyan,purple,red,pink,_best,8k,UHD,masterpiece,male%20focus,%201boy,gloves,%20ponytail,%20long%20hair,.jpeg)

This blog template is built with [Astro](https://astro.build/). For the things that are not mentioned in this guide, you may find the answers in the [Astro Docs](https://docs.astro.build/).

## Front-matter of Posts

```yaml
---title: My First Blog Postpublished: 2023-09-09description: This is the first post of my new Astro blog.image: ./cover.jpgtags: [Foo, Bar]category: Front-enddraft: false---
```

| Attribute | Description |
| --- | --- |
| `title` | The title of the post. |
| `published` | The date the post was published. |
| `description` | A short description of the post. Displayed on index page. |
| `image` | The cover image path of the post. 1. Start with `http://` or `https://`: Use web image 2. Start with `/`: For image in `public` dir 3. With none of the prefixes: Relative to the markdown file |
| `tags` | The tags of the post. |
| `category` | The category of the post. |
| `draft` | If this post is still a draft, which won’t be displayed. |

## Where to Place the Post Files

Your post files should be placed in `src/content/posts/` directory. You can also create sub-directories to better organize your posts and assets.

```
src/content/posts/├── post-1.md└── post-2/    ├── cover.png    └── index.md
```

Simple Guides for Fuwari

<https://mxym.github.io/posts/guide/>

作者

mxym

发布时间

2024-04-01

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

[Newstar2025](/posts/newstar2025/) [banai-crypto](/posts/aiban-crypto/)

© 2026 mxym. All Rights Reserved. /
[RSS](/rss.xml) /
[Sitemap](/sitemap-index.xml)
Powered by
[Astro](https://astro.build) &
[DearNikki](https://github.com/Rabbit0w0/dear-nikki) (a [Fuwari](https://github.com/saicaca/fuwari) fork)
