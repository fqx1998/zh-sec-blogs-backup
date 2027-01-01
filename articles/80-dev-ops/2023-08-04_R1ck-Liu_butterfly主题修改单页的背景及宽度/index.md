---
title: butterfly主题修改单页的背景及宽度
author: R1ck Liu
blog_name: R1ck's Portal
blog_url: https://rickliu.com/
source_url: https://rickliu.com/posts/17fd4e606351
published_at: '2023-08-04'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Butterfly
- CSS
- Hexo
- 博客搭建
summary: Butterfly 主题单页背景与内容宽度调整记录，整理页面级样式覆盖和主题定制时的基础配置方法。
license: 版权归原作者所有
content_hash: sha256:6486e3804d48263c3ec3d22fe490cecaeadf5a4b355dbdcd31c9d1daf024d02b
---

> **原文标题**：butterfly主题修改单页的背景及宽度
> **作者 / 博客**：R1ck Liu（[R1ck's Portal](https://rickliu.com/)）
> **原文链接**：<https://rickliu.com/posts/17fd4e606351>
> **发布日期**：2023-08-04 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

和butterfly爱好者交流时，发现他们都有过**修改某些单独page页面宽度**的念头
在categories、tags和archives这些页面去掉侧边栏，并减小page宽度也是一种较为美观的做法
奈何很多人不太懂css或者stylus语法，只能做到同时修改全站宽度
于是在_config.yml中新增pages_width项，达到可选择的配置主页、categories、tags和archives这些页面宽度的目的
**具体效果**可以参考我的博客中的分类页：<https://rickliu.com/categories/>

这里涉及到css中的条件判断的知识

修改`themes/butterfly/source/css/_global/index.styl`

![](./images/01.webp)

修改`themes/butterfly/source/css/_page/common.styl`

![](./images/02.webp)

修改`themes/butterfly/source/css/var.styl`

![](./images/03.webp)
