---
title: 独立开发者一年：技术选型复盘与踩坑总结
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/7.html
published_at: '2026-10-20'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' 独立开发'
- ' 复盘'
summary: 从 Hexo 到全边缘架构，独立开发一整年的选型复盘：Cloudflare 而不是 VPS、D1 而不是自建 Postgres、自建评论而不是 Giscus，以及那节最贵的手写 HTML 学费。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:d2c7df7bfdbd082b4bfcc8d31dc6e22d9dd9c1b4f7923bf88b1bcafb2db8ded4
---

> **原文标题**：独立开发者一年：技术选型复盘与踩坑总结
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/7.html>
> **发布日期**：2026-10-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[复盘](/category/%25E5%25A4%258D%25E7%259B%2598)

![](./images/01.webp)

渡劫·2026年10月20日·6 分钟

从 Hexo 到全边缘架构，独立开发一整年的选型复盘：Cloudflare 而不是 VPS、D1 而不是自建 Postgres、自建评论而不是 Giscus，以及那节最贵的手写 HTML 学费。

[![独立开发者一年：技术选型复盘与踩坑总结](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-007.webp)

约 1,800 字6 分钟

从 [Hello World](hello-world.html) 到现在，一年了。这篇不聊技术细节，就聊聊我自己的选型复盘。哪些决定今天看是对的，哪些是交的学费，还有要是重来一次我会咋选。

## 时间线 这一年的起居注

| 阶段 | 当时在折腾啥 |
| --- | --- |
| 第 1 个月 | Hexo 博客、买域名、熟悉 Git Pages |
| 第 2 到 3 个月 | 迁静态博客、接入 Cloudflare、域名体系收拢到 dujie.cc |
| 第 4 到 6 个月 | 渡劫code 立项，Vite + React + Monaco，Workers 后端 |
| 第 7 个月起 | 渡劫code 工作台持续打磨，Agent 循环、虚拟 Shell、远程执行节点 |
| 2026-10 · 最近一个月 | 博客重建集中落地，D1/KV/R2/DO 五件套、评论系统、三端同步、移动端适配、SEO 治理、文章工程化（gen_posts.py），全部刚刚上线，热乎着 |
| 正在进行 | 评论后台与反垃圾、邮件回复通知、dujie-comment 开源拆分、十年之约的 30 篇、EdgeLink、PWA，清单里写着「正在做」，不写着「已完成」 |

这张表我特意把最近一个月单拎出一行。一年的故事讲起来很动人，但时间线得诚实，博客的地基是刚浇完的，不是半年前就夯实了。把上个月才落地的功能写进第 10 到 12 个月的已完成里程碑，骗得过读者骗不过自己。

## 选型复盘 四个关键决定

### Cloudflare 而不是 VPS，这步走对了

单人项目养一台 VPS，隐性成本是半夜的报警、过期的证书、忘了续的域名。Workers + Pages + D1 + KV + R2 + DO 把运维压缩成一份 `wrangler.toml`（绑定方式见 [Workers 全栈实践](cf-workers-fullstack.html)）。免费额度内月成本 0，国内可达性靠 [三端同步](three-end-sync.html)的 Gitee 镜像兜底。重来一次我还这么选。

### D1 而不是自建 Postgres，对是有边界

评论、点赞、浏览这类读多写少、一个库够了的场景，D1 是甜蜜点。SQLite 的简单换边缘的延迟，事务用 batch、去重用 UNIQUE（见 [D1 实战](d1-sqlite-edge.html)）。可要是一开始就要多写点、多表 join、搞复杂报表，我会犹豫，单库单写点就是硬天花板。选型前先问自己一句，数据量会不会涨到单库装不下？不会，就放心用。

### 自建评论而不是 Giscus/Disqus，这步也对了

Giscus 死绑 GitHub 账号，国内读者直接劝退；Disqus 国内加载慢还一堆广告。自建 D1 + Worker 的方案（见 [评论系统实战](blog-comment-system.html)）代价是两天活儿，换来的是三端数据完全同步，数据全在自己手里。对独立博客来说，数据自主权值这个价。

### 文章手写 HTML，这步错了，已经改了

博客前 4 篇文章是手写 HTML 的，每篇都得复制面包屑、评论区、侧栏、SEO meta，漏一次 canonical，SEO 的努力就打折。现在的方案是 `posts.json` 存元数据、`posts/*.body.html` 存正文、`gen_posts.py` 统一产出（流程见 [SEO 全流程](static-blog-seo.html)）。

Shell

```
# 现在的产出链路：元数据 + 正文 → 生成器 → 文章页
python3 gen_posts.py            # 生成全部文章（幂等，可重复执行）
python3 gen_posts.py --check    # CI 校验产物与元数据保持同步
```

同一件事重复三次，就得自动化。这是今年最贵的一课，学费是若干个对不上号的深夜。

## 踩坑博物馆

- 域名下划线。`dujie_cone` 主机名撞上严格 TLS 客户端的通配证书匹配，握手直接失败，改名 `dujiecone` 就好了。教训是主机名永远别用下划线

```bash cone.dujie.cc # ✗ 通配证书不匹配下划线，Python/Go 握手失败 cone.dujie.cc # ✓ 已更名为无下划线主机名

纯文本

```
- wrangler 缓存旧账号。Pages 部署报 AuthenticationError，真凶是 node_modules 里的账号缓存。教训是 CI 里 fresh checkout，本地复现先删缓存
- gh-pages 竞态。首次推送时镜像 job 抢在 gh-pages 生成前就开跑了。教训是部署流程里所有等待都得有超时和跳过分支
- 软 404。站点缺 404.html，错路径返回 200 的首页，搜索引擎按低质量站处理。教训是上线第一天就把 404.html 建好
- `git push | tail`。管道把退出码吞了，推送失败显示成成功。教训是退出码必须裸奔，验证用 `git ls-remote`

## 如果重来一次

技术栈不变，顺序得变。先把 SEO 和工程化的地基打好（404、sitemap、生成器），再去写内容。今年顺序反了，先吭哧吭哧写文章，回头补地基，补的时候发现前 4 篇全是手写 HTML，返工翻倍。独立开发没有队友兜底，前期多花的两个小时搞自动化，后期会连本带利还回来。

## 用数据给这一年结账

| 指标 | 数值 |
| --- | --- |
| 累计文章 | 12 篇，全部由生成器统一产出 |
| 三端部署 | CF Pages / GitHub Pages / Gitee Pages 全部 200 |
| 评论系统 | D1 承载，三端数据实时同步 |
| SEO 基建 | sitemap 双端分离、404 页、JSON-LD、IndexNow |
| 月度账单 | 0 元（Cloudflare 免费额度内） |

数字不咋大，但每一个都跑在醒过来就能接着干的基础设施上。对一个独立开发者来说，这就是复利。

## 一些不好归类但挺当回事的

说几个不好归类、但我挺当回事的。

健康这块。独立开发最容易卖掉的就是睡眠，而睡眠债的利息，比任何云账单都高。今年最值的习惯是晚上十一点以后不碰部署，夜里冒出来的每个小改动，都值得等到明天再说。

社区这块。给别人的项目提 Issue、写文档、回评论，这些不产出代码的时间，最后都以外链、反馈、合作的形式回来了。

完美主义这块。先上线，再完美。渡劫code 第一个版本连设置页都没有，可它今天养活了整个博客区的技术内容。

命名这块。渡劫这俩字，比任何 description 都好记，名字就是产品的第一句广告语，值得想三个月，不值得上线以后改三年。

第二年的计划也写好了。评论后台与反垃圾、邮件回复通知、dujie-comment 的开源拆分，还有工作台审批流再细化细化。清单不长，但每一条都老老实实待在待办里，不在已完成里，比一年前敢想多了。

## 写在第二年门口

独立开发干满一年，最大的收获是攒出了一套坏了能回滚、错了能重新生成、睡了也不报警的系统，上线了啥反倒排在后面。渡劫还长，劫还不少，不过手里这把剑，比一年前快多了。
```

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)[# 复盘](/tag/%25E5%25A4%258D%25E7%259B%2598)
