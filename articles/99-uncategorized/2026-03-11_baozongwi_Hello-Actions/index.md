---
title: Hello Actions
author: baozongwi
blog_name: baozongwi's blog
blog_url: https://baozongwi.xyz/
source_url: https://baozongwi.xyz/p/hello-actions
published_at: '2026-03-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 看到这里的时候，我已经用上 actions 进行博客更新了，挺方便的，比在本地部署快很多，也很简单，问 AI 写几个文件就操作好了，唯一让我有点烦的就是生成 key 的时候，emm，没起好名字，后来改也不好改，还有就是时差
license: 版权归原作者所有
content_hash: sha256:a0acc47f43fcb685434e1404049b74d8f49a25afa1366d456d155057d2f2f41b
---

> **原文标题**：Hello Actions
> **作者 / 博客**：baozongwi（[baozongwi's blog](https://baozongwi.xyz/)）
> **原文链接**：<https://baozongwi.xyz/p/hello-actions>
> **发布日期**：2026-03-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

看到这里的时候，我已经用上 actions 进行博客更新了，挺方便的，比在本地部署快很多，也很简单，问 AI 写几个文件就操作好了，唯一让我有点烦的就是生成 key 的时候，emm，没起好名字，后来改也不好改，还有就是时差

test
test

通过探索发现，使用这样的`yml`是能绕过时差机制的，这样就没问题了

```yml
name: Deploy Hugo Site

on:
  push:
    branches:
      - main

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  build:
    runs-on: ubuntu-latest
    concurrency:
      group: ${{ github.workflow }}-${{ github.ref }}
    steps:
      - uses: actions/checkout@v4
        with:
          submodules: true
          fetch-depth: 0

      - uses: actions/setup-node@v4
        with:
          node-version: "20"

      - uses: peaceiris/actions-hugo@v3
        with:
          hugo-version: "0.157.0"
          extended: true

      - uses: actions/configure-pages@v5

      - run: hugo --minify --buildFuture --cleanDestinationDir

      - uses: actions/upload-pages-artifact@v4
        with:
          path: ./public

  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    needs: build
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

![img](./images/01.webp)
