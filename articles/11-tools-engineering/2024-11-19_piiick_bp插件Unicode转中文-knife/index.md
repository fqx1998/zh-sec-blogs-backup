---
title: bp插件Unicode转中文-knife
author: piiick
blog_name: piiick的博客
blog_url: https://piiick.github.io/
source_url: https://piiick.github.io/2024/11/20/bp%E6%8F%92%E4%BB%B6unicode%E8%BD%AC%E4%B8%AD%E6%96%87
published_at: '2024-11-19'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags: []
summary: 前言：​ 在重放包测试中，有时会出现返回包为unicode编码的情况 这只是只有一句的情况，我们还尚可丢入unicode在线转中文， 但是如果需要多次重放包，并且多处unicode的情况，十分不方便。 所以我们需要在bp装一个unicode转中文的插件，本来是想用U2C插件的，但U2C已经停止更新，并且并入knife项...
license: 版权归原作者所有
content_hash: sha256:868ec5c5ebbbe704dcd1ebc0a647e323325824b9e2d84c4c28ac624aa28b2546
---

> **原文标题**：bp插件Unicode转中文-knife
> **作者 / 博客**：piiick（[piiick的博客](https://piiick.github.io/)）
> **原文链接**：<https://piiick.github.io/2024/11/20/bp%E6%8F%92%E4%BB%B6unicode%E8%BD%AC%E4%B8%AD%E6%96%87>
> **发布日期**：2024-11-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 前言：

​ 在重放包测试中，有时会出现返回包为unicode编码的情况

![](./images/01.webp)

这只是只有一句的情况，我们还尚可丢入unicode在线转中文，

![](./images/02.webp)

但是如果需要多次重放包，并且多处unicode的情况，十分不方便。

所以我们需要在bp装一个unicode转中文的插件，本来是想用U2C插件的，但U2C已经停止更新，并且并入knife项目中，所以这篇文章就选择使用knife。

U2C:[Unicode To Chinese – U2C : Unicode编码转中文的burp插件](https://github.com/bit4woo/u2c)

knife:[knife](https://github.com/bit4woo/knife)

![](./images/03.webp)

#### knife安装与u2c功能的使用

​ knife的md文档已经写的很详细了，我尝试使用github actions下载不知为什么无法下载，并且自行打包的方法后，mvn命令执行报错，所以我准备下载release版本(难绷)。

下载jar包：[Releases · bit4woo/knife](https://github.com/bit4woo/knife/releases)

![](./images/04.webp)

导入jar包

![](./images/05.webp)

使用u2c功能

![](./images/06.webp)

#### 结语：

​ 很不错的插件，knife除了这个u2c功能以外还有不少实用功能，可以查看knife的md文件看看。
