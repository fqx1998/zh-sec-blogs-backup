---
title: 迁移至Hugo
author: darkray
blog_name: DarkRay's Blog
blog_url: https://www.blackh4t.org/
source_url: https://www.blackh4t.org/post/migrate-to-hugo
published_at: '2022-02-12'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 黑客
- 渗透测试
- 逆向工程
- darkray
- darkr4y
- 网络安全
- Kali
- Pentest
- ReverseEngine
- 黑帽子
- 信息安全
- 红队
summary: 问题是苦涩的，人生是短暂的.!
license: 版权归原作者所有
content_hash: sha256:07fb8dc44a890fcbdd5e956338862e3a6b5a3895dfe6bee5f620b5ade4ccba52
---

> **原文标题**：迁移至Hugo
> **作者 / 博客**：darkray（[DarkRay's Blog](https://www.blackh4t.org/)）
> **原文链接**：<https://www.blackh4t.org/post/migrate-to-hugo>
> **发布日期**：2022-02-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Intro

因为 `Coding` 被鹅厂收购后不让白嫖了，索性迁移至 `CF Pages`，速度上感觉还可以 :)
同时又用蹩脚手写的Js加CSS把这个自命名为 `easyhack` 的主题也从 `hexo` 迁移到了 `hugo`，并完成了之前偷懒没有完成的任务，主要的改进如下：

1. 修改了默认宽度和字体
2. 增加了响应式布局，可以适配移动端了
3. 增加了暗黑布局，使用 CSS 的 `prefers-color-scheme` 来查询，会跟随浏览器的主题
4. 完美分离了主题的开发Repo和博客的Repo，现在不会感觉一团了
5. 搜索方式修改为 `Algolia` ，前面尝试使用了 `fuse.js` 但是因为没有中文分词最终放弃
6. 兼容了 hexo 之前的文章，并且顺手修复了一下之前的图片链接的问题
7. 为 Hugo 增加了一种默认模板，后续新文章统一使用 leaf bundle 来组织，参考下文的配置可以方便地使用 `typora` 来编写并管理文章附件
8. 其他一些小修复和更新，主要是为了继续锻炼手写前端，顺便体验下前端开发的过程，感觉这方面的正反馈比渗透还是来得多，也尝试了 `TailwindCSS` 和其他类 `React` 的框架，对于这类小博客的主题手撸来得快，可以方便的理解他们是如何组织在一起并工作的

## Typora Config

在 `偏好设置` 中的 `图片` 选项卡中设置 `复制到指定目录`，目录的路径建议为 `./`，这样图片会直接和 `index.md` 放在同一目录，符合当前 bundle 约定，如下图

![image-20220212141324839](./images/01.webp)

虽然 Typora 最近开始收费，为自由软件支持一把 💵，同时顺手推荐 `Snipaste`和`iPic`😊

## Snapshot

自我感觉暗黑模式也挺好看的 :) Show 一下截图

![image-20220212141224186](./images/02.webp)
