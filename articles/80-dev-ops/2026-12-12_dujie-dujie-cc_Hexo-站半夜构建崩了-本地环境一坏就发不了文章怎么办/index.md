---
title: Hexo 站半夜构建崩了、本地环境一坏就发不了文章怎么办
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/101.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 一切从这里开始。原 Hexo 博客迁移保留的第一篇文章——欢迎来到渡劫博客。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:23349b6517aa3aa9efff88355fa1ac3264de39d0d303277633198b4df776db73
---

> **原文标题**：Hexo 站半夜构建崩了、本地环境一坏就发不了文章怎么办
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/101.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[随笔](/category/%25E9%259A%258F%25E7%25AC%2594)

![](./images/01.webp)

渡劫·2026年12月12日·5 分钟

一切从这里开始。原 Hexo 博客迁移保留的第一篇文章——欢迎来到渡劫博客。

[![Hexo 站半夜构建崩了、本地环境一坏就发不了文章怎么办](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-101.webp)

约 1,500 字5 分钟

欢迎来到渡劫博客。这篇记录的是渡劫博客从早年 Hexo 迁到零构建、纯静态站的过程，重点放在那些会把发布流程卡住的具体毛病上。你如果也在维护一个主题越换越乱、插件越装越多、本地环境一崩就发不了文章的个人博客，或者想用 Cloudflare 免费额度把评论、点赞、浏览和三端同步一起搭起来，可以按下面的现象对照排查。这里是本站头一篇文章，从早年的 Hexo 博客迁过来后原样留着，当个纪念。这儿记的就是技术实践、项目开发和踩坑实录，站点也属于「渡劫code」项目体系的一部分，旁边还有[个人官网](https://blog.dujie.cc/)和[渡劫code](https://cone.dujie.cc/)这个打开网页就能写代码的云端 IDE。

## Hexo 站半夜构建崩了、本地环境一坏就发不了文章怎么办

**现象** 老 Hexo 站本地环境一崩就发不了文章，有天半夜构建又崩了。

**原因** 构建链依赖本地环境，主题和插件都在运行时参与，环境一坏，发布就断。

**修复** 推倒重来，改成零构建、纯静态的渡劫博客。手写 HTML 和 CSS 变量，文章靠自研的 `gen_posts.py` 从 `posts.json` 元数据和正文文件批量生成，不再让本地构建链卡住发布。

**验证** 发布动作收敛成一次 `git push`，GitHub、Gitee、Cloudflare 三端同步上线。完整过程记在[《渡劫code 三端同步架构记》](three-end-sync.html)里。

## 主题升级一次伤一次、插件越装越多怎么收场

**现象** 早年这站是 Hexo 驱动的，主题换来换去、插件越装越多，主题升级一次伤一次。

**原因** 主题和插件层层叠加，升级就会牵动已有页面和构建结果。

**修复** 与其缝缝补补，不如推倒重来，改成零构建、纯静态的站，手写 HTML 和 CSS 变量，把生成逻辑收到 `gen_posts.py` 和 `posts.json` 这一层。

**验证** 文章从 `posts.json` 元数据和正文文件批量生成，发布走一次 `git push`，不再靠主题和插件堆叠维持页面。

## 评论只能靠第三方脚本吊着、三端留言不互通怎么办

**现象** 老站评论只能靠第三方脚本吊着命。现在评论系统三端共用，从哪个镜像站留言都能看见。

**原因** 评论依赖外部脚本，数据和页面分离，镜像站之间容易各说各话。

**修复** 把评论后端放到 Cloudflare Workers，数据落到 D1（SQLite），评论、点赞、浏览数据都在 D1 里。静态页面由 Pages 托管，Gitee Pages 兜底国内访问。

**验证** 三端共用一套评论系统，从哪个镜像站留言都能看见。相关实践整理在[Cloudflare Workers 全栈实践](cf-workers-fullstack.html)和[D1 边缘 SQLite 的坑与优化](d1-sqlite-edge.html)。

## 想用 Cloudflare 免费额度把月成本压到 0，整套栈怎么选

**现象** 整套栈都是围着 Cloudflare 免费额度搭的，月成本 0。

**原因** 博客需要边缘 API、评论后端、评论点赞浏览数据、静态托管，还要顾国内访问。

**修复** Workers 提供边缘 API 和评论后端，D1（SQLite）装评论、点赞、浏览数据，Pages 管静态托管，Gitee Pages 兜底国内访问。

**验证** 月成本保持 0。相关实践整理成一整个系列，包括[Cloudflare Workers 全栈实践](cf-workers-fullstack.html)、[D1 边缘 SQLite 的坑与优化](d1-sqlite-edge.html)、[静态博客 SEO 全流程](static-blog-seo.html)。KV、D1、R2、DO 五种原语各司其职。

## 一次 `git push` 要让 GitHub、Gitee、Cloudflare 三端同步怎么做

**现象** 发布要覆盖 GitHub、Gitee、Cloudflare 三端。

**原因** 单端发布不够，国内访问还要 Gitee Pages 兜底。

**修复** 文章由 `gen_posts.py` 从 `posts.json` 元数据和正文文件批量生成，手写 HTML 和 CSS 变量，生成后一次 `git push` 推到三端。

**验证** GitHub、Gitee、Cloudflare 三端同步上线，完整过程记在[《渡劫code 三端同步架构记》](three-end-sync.html)里。

## 老文章要归档、新内容还要持续更，内容怎么安排

**现象** 老文章会慢慢迁过来归档，新内容也一直更。

**原因** 站点从 Hexo 迁过来，旧内容要留档，新主题还要继续写。

**修复** 老文章慢慢迁过来归档，新内容继续更云端 IDE 的架构拆解、Cloudflare 踩坑实录、自动化工作流，还有一个独立开发者的所有顿悟和深夜哀嚎。

**验证** 渡劫博客继续记技术实践、项目开发和踩坑实录。你要是也对独立开发、边缘计算、自动化部署感兴趣，欢迎常来坐坐，评论区唠两句。评论系统三端共用，从哪个镜像站留言都能看见。

> Hello, world. 渡劫这条路，就从这儿迈第一步了。

## 碰到同类问题怎么快速查

| 遇到的现象 | 对应解法 |
| --- | --- |
| 半夜构建崩、本地环境坏就发不了文章 | 改成零构建纯静态，手写 HTML 和 CSS 变量，用 `gen_posts.py` 从 `posts.json` 批量生成，`git push` 发布 |
| 主题升级伤、插件越装越多 | 推倒重来，砍掉主题插件堆叠，生成逻辑收到 `gen_posts.py` 和 `posts.json` |
| 评论靠第三方脚本、三端不互通 | Workers 评论后端加 D1 存评论点赞浏览，Pages 托管，Gitee Pages 兜底 |
| 想月成本 0 | Workers、D1、Pages、Gitee Pages 围着 Cloudflare 免费额度搭 |
| 三端同步 | 一次 `git push` 同步 GitHub、Gitee、Cloudflare，细节看《渡劫code 三端同步架构记》 |
| 老文章归档和新内容更新 | 老文章慢慢迁，新内容继续更云端 IDE、Cloudflare 踩坑、自动化工作流 |

✿

感谢阅读，希望这篇记录对你有用。
