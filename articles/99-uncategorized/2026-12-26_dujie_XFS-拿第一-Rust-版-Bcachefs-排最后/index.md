---
title: XFS 拿第一，Rust 版 Bcachefs 排最后
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/136.html
published_at: '2026-12-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 七款 Linux 文件系统在同一块 NVMe 固态上跑了一遍默认配置，XFS 几何平均居首，刚完成 Rust 重写的 Bcachefs 1.40.1 落在末尾。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:8cba3c559bab58a881374c4cd45e56c926a2fc105dbd3003d2c3be9c7752ce9d
---

> **原文标题**：XFS 拿第一，Rust 版 Bcachefs 排最后
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/136.html>
> **发布日期**：2026-12-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月26日·6 分钟

七款 Linux 文件系统在同一块 NVMe 固态上跑了一遍默认配置，XFS 几何平均居首，刚完成 Rust 重写的 Bcachefs 1.40.1 落在末尾。

[![XFS 拿第一，Rust 版 Bcachefs 排最后](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-136.webp)

约 1,800 字6 分钟

12 月 26 日中午，IT之家发了一篇编译稿，讲 Phoronix 刚做完的七款 Linux 文件系统横评。结果已经写在标题里，XFS 综合第一，刚用 Rust 重写完的 Bcachefs 1.40.1 落在最后。我顺着稿件给出的链接去看了 Phoronix 原文，又往前翻了半个月那篇单测 Bcachefs 1.40 的文章，几条线索接起来之后，这份成绩单比排名本身更有看点。

这轮测试集中在一台 Framework Desktop 上，处理器是 AMD 锐龙 AI Max+ 395 Strix Halo，硬盘是西部数据 WD_BLACK SN7100 2TB NVMe。七款文件系统全部重新格式化，挂载选项一律用各自的默认值。Michael Larabel 在 12 月 25 日那篇评测里说明，这组数据主要应读者要求补上，供参考用。同一块盘配同一套默认参数，省掉了调参带来的变量，也让结论带上一个前提。换一块盘，或者改一改挂载参数，名次完全可能挪动。

参测名单有七个，Bcachefs 1.39.7、Bcachefs 1.40.1、OpenZFS 2.4.5，加上内核树内的 EXT4、F2FS、Btrfs 和 XFS。树内那四个跑的是 Linux 7.5 Git 状态，时间截到 12 月 16 日。把 Bcachefs 的新旧两个版本一起放进来是个聪明的安排，同一个文件系统在重写前后各占一行，读者不用跨文章去对数字。OpenZFS 和 Bcachefs 都属于树外文件系统，要单独装工具、跟着内核版本折腾，树内四个则随内核一起发布，安装和长期维护的负担差得很远。

还有一处细节值得拎出来。Phoronix 那篇总评的标题写的是 Linux 7.4 的 EXT4、F2FS、Btrfs 和 XFS，正文却注明这四个树内文件系统跑的是 Linux 7.5 Git 状态，截至 12 月 16 日。标题和正文对不上，多半是沿用旧模板没改干净，读榜单的人按正文为准就好。这种小地方也提醒人，转述稿如果只搬标题，很容易把版本口径带偏。

Bcachefs 1.40 这次改动的分量，得退回到 12 月 16 日那篇对比评测才看得清。Phoronix 当时把 1.40.1 和 1.39.7 拉到同一台机器、同一块 WD_BLACK SN7100 2TB 上比，用的都是 bcachefs.org 提供的 Debian 包，每次重新格式化并沿用默认挂载选项。那篇文章的标题直接写了结论，随机读变快，其他项目变慢。语言层面的活干完了，性能账却要分项目算。

再把时间往前推四天，12 月 12 日 Phoronix 报道了 1.40 的发布说明，主导开发的 Kent Overstreet 把这次转换写得很具体。代码库里不再留有 C 代码，唯一例外是随内核 Rust 支持一起打包的兼容胶水。初次翻译之后还做了一轮大改，把手写 C 的续传式流程换成 Rust 异步写法，用来减少不安全代码并整理结构。新的 os/ 可移植层替掉了过去那套 C 头文件兼容写法，后续还会把库代码拆成不依赖标准库的 crate。同一个版本还带来磁盘格式更新、纠删码改进、新的 journal_replicas 选项，以及更少的构建依赖。

Kent Overstreet 在 Patreon 上给用户的预期相当克制。他说短期里终端用户几乎感觉不到变化，也许会少碰上一些 bug，转换过程本身反而抖出过不少问题，转换之后的压力测试和持续集成跑得干净。他还提到自己没见到一个线上内存安全缺陷，认为类型系统顺手消掉了部分逻辑错误。把这段话和横评放在一起看，工程收益和开箱跑分各有各的账。重写换来的是代码结构和可维护性的改动，至于默认配置下跑得快不快，得让 TigerBeetle、PostgreSQL 19 这类具体负载说话。

分项成绩把这种分歧摆得很明白。TigerBeetle 金融交易数据库测试里，Btrfs 跑得最快，OpenZFS 落在最后。到 PostgreSQL 19 这一项，换成 XFS 和 F2FS 成绩最好，OpenZFS 2.4 又是最慢的一个。同一个 OpenZFS 在两项数据库负载里都垫底，Btrfs 却在 TigerBeetle 拿了第一，综合名次反而落在 OpenZFS 2.4.5 之后。具体负载对名次的影响，比版本号更直接。

把全部项目的几何平均拉出来，顺序是 XFS 第一，F2FS 和 EXT4 跟在后面，OpenZFS 2.4.5 略领先 Btrfs，Bcachefs 两个版本排在末尾，1.40 版慢于 1.39 版。几何平均这个口径也解释了 Btrfs 为什么输得不冤。它在 TigerBeetle 上的成绩很亮眼，只要其他项目掉得够多，总分就会被拉下来。XFS 赢在各项目之间差距小，已披露的这两项数据库测试里，Btrfs 拿下一项，XFS 和 F2FS 分走另一项，综合榜首却归了 XFS。这种稳当在默认配置下尤其值钱，大多数人装完系统不会去动挂载参数。

我的判断偏保守。默认配置下想省事，就先用树内那几个老面孔，XFS 和 EXT4 在综合榜上的位置对得起它们的维护年头。Bcachefs 1.40 的 Rust 化更像一笔先付出去的工程账。代码层面的收益得等后续版本兑现，眼下拿它当生产盘主力，还得自己测。Phoronix 在文末也留了话，这些跑分主要供参考，真实选型要考虑开箱原始性能之外的许多东西。我手上没有这块 SN7100 2TB 的复测数据，所以上面的判断只在这组公开条件下成立，换到自己的机器和负载，还是得重新跑一遍。

对普通用户来说，这场比武最实在的地方在于它给了一次默认配置的基线。装 EXT4 或 XFS 的人沿用默认挂载选项，就能对上榜单里的条件。想试 Bcachefs 的人得自己跟着树外工具的版本走，重装、升级、恢复数据都要额外花时间。TigerBeetle 那种金融交易负载下 Btrfs 跑在最前面，也说明数据库场景值得单独测，别拿综合名次直接替自己拍板。

这次横评最有用的地方，大概是把版本新旧和默认性能之间的落差摆到了台面上。想跟着升级的人，可以先看自己常用的那两项负载，再决定要不要动文件系统。

素材来源

- [IT之家 7 款 Linux 文件系统比武报道](https://www.ithome.com/1/047/820.htm)
- [Phoronix OpenZFS 2.4 vs. Bcachefs 1.40 vs. Linux 7.4's EXT4 / F2FS / Btrfs / XFS Benchmarks](https://www.phoronix.com/review/bcachefs-openzfs-2026)
- [Phoronix Bcachefs 1.40 Benchmarks Show Faster Random Reads But Slower Elsewhere](https://www.phoronix.com/review/bcachefs-140)
- [Phoronix Bcachefs Now "100% Rust" With Conversion Complete From C](https://www.phoronix.com/news/Bcachefs-100p-Rust)

✿

感谢阅读，希望这篇记录对你有用。
