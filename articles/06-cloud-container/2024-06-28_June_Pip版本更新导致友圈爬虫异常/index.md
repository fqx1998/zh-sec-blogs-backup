---
title: Pip版本更新导致友圈爬虫异常
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/5715eb81
published_at: '2024-06-28'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- pip
- Github Actions
summary: 水群的时候发现友圈好像寄了，看看了自己的，果然是这样，记录一下解决过程。
license: 版权归原作者所有
content_hash: sha256:743ec2e92506ce0d18d1f4397232cab0cb737c0705f56b7d4cdbb484baa1832f
---

> **原文标题**：Pip版本更新导致友圈爬虫异常
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/5715eb81>
> **发布日期**：2024-06-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

嗨嗨嗨，又是好久没水文章了，一直在水群哩。今天水群发现群友的都寄了，自己的也寄了（我就说咋没人更新）

 店长的糖果屋

![其实是售后群\[doge\]](./images/01.webp)

## 异常

![](./images/02.webp)

![Action上的报错日志](./images/03.webp)

## 解决方案

其实群里佬[LYX](/go.html?u=aHR0cHM6Ly9ibG9nLnlhcmlhLnRvcC8%3D)给了方案，就是action的用的是最新的`Pip`（不指定的话），新版的`Pip`下载依赖冲突了，只需要降级就行了

![](./images/04.webp)

```yml
# 将pip版本设置为21.2.1
- name: Downgrade PIP
      working-directory: ./hexo_circle_of_friends
      run: |
        pip install -U pip==21.2.1
```

![](./images/05.webp)

## 更新（2024-09-19）

没错，又是过了好久才发现友圈寄了，展示不出来，翻了数据库又有在更新。跑去看`Github`日志，发现又是依赖问题寄了，直接粗暴的把源码的依赖拿过来用（直接替换`requirements.txt`）

[🔗 站外链接，请注意甄别

hexo-circle-of-friends: Python gets the friend's articles from hexo's friend-links

Rock-Candy-Tea](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL1JvY2stQ2FuZHktVGVhL2hleG8tY2lyY2xlLW9mLWZyaWVuZHM%3D)
