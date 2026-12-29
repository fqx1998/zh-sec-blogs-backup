---
title: 修复Vercel部署Hexo时文章更新时间错误
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/5399e2e4
published_at: '2023-12-23'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Hexo
- Vercel
summary: 我的博客是基于Hexo搭建的，用的是Vercel的自动部署。然后发现我每次push的时候，发现文章的更新时间都会重置，于是就在网上寻找方案
license: 版权归原作者所有
content_hash: sha256:8c3fed805b0c90ec291f8c8cdb784641e396f54b09859890a4a710a368d4e48b
---

> **原文标题**：修复Vercel部署Hexo时文章更新时间错误
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/5399e2e4>
> **发布日期**：2023-12-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

我的博客是基于Hexo搭建的，用的是Vercel的自动部署。然后发现我每次push的时候，发现文章的更新时间都会重置，于是就在网上寻找方案

### 参考链接

[🔗 站外链接，请注意甄别

修复 Vercel/Github Actions 部署 hexo 导致文章的更新时间错误

Hello! I'm 0o酱](/go.html?u=aHR0cHM6Ly9ibG9nLmltMG8udG9wL3Bvc3RzL2M2ZDlkZTcyLmh0bWw%3D)

[🔗 站外链接，请注意甄别

How can I use GitHub Actions with Vercel? --- 如何在 Vercel 中使用 GitHub Actions？

Vercel](/go.html?u=aHR0cHM6Ly92ZXJjZWwuY29tL2d1aWRlcy9ob3ctY2FuLWktdXNlLWdpdGh1Yi1hY3Rpb25zLXdpdGgtdmVyY2Vs)

## 解决方案

我是用Github Action部署到Vercel解决的

### 1. 解除Vercel的自动部署

因为现在要采用Github Action部署，所以要把Vercel与GitHub解绑

首先进入到[https://vercel.com/](/go.html?u=aHR0cHM6Ly92ZXJjZWwuY29tLw%3D%3D)

![](./images/01.webp)

### 2. 获取 Vercel Access Token

跳转[Tokens - Account (vercel.com)](/go.html?u=aHR0cHM6Ly92ZXJjZWwuY29tL2FjY291bnQvdG9rZW5z)，创建TOKEN：`VERCEL_TOKEN`

![](./images/02.webp)

记住生成的TOKEN，等下要用

### 3. 获取 VERCEL_ORG_ID 和 VERCEL_PROJECT_ID

安装`Vercel CLI`

```
npm i -g vercel

yarn global add vercel
```

安装完成后，输入命令`vercel login`，进行登录

![](./images/03.webp)

然后在博客根目录下执行命令 `vercel link`，创建一个 Vercel 项目，此操作会在博客根目录下生成一个 `.vercel` 文件夹，`.vercel/project.json` 里面包含了 `VERCEL_ORG_ID` 和 `VERCEL_PROJECT_ID`

### 4. 在 Github 仓库中添加 secrets

在 Github 仓库中的 `Settings` -> `Secrets and Variables` -> `Actions` 中添加以下秘钥和环境变量：

- VERCEL_TOKEN
- VERCEL_ORG_ID
- VERCEL_PROJECT_ID

![](./images/04.webp)

### 5. 创建 Github Action

创建`[blogRoot]/.github/workflows/deploy.yml` 的文件，添加以下内容：

```yml
name: Deploy Blog to Vercel Production Deployment
env:
  VERCEL_ORG_ID: ${{ secrets.VERCEL_ORG_ID }}
  VERCEL_PROJECT_ID: ${{ secrets.VERCEL_PROJECT_ID }}
on:
  push:
    branches:
      - 你的主分支
jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
        with:
          persist-credentials: false
          # 0 indicates all history for all branches and tags.
          fetch-depth: 0
      - name: Restore file modification time 🕒
        run: find source/_posts -name '*.md' | while read file; do touch -d "$(git log -1 --format="@%ct" "$file")" "$file"; done
        # run: "git ls-files -z | while read -d '' path; do touch -d \"$(git log -1 --format=\"@%ct\" \"$path\")\" \"$path\"; done"
      - name: Install Vercel-cli🔧
        run: npm install --global vercel@latest
      - name: Pull Vercel Environment Information
        run: vercel pull --yes --environment=production --token=${{ secrets.VERCEL_TOKEN }}
      - name: Build Project Artifacts
        run: vercel build --prod --token=${{ secrets.VERCEL_TOKEN }}
      - name: Deploy Project Artifacts to Vercel
        run: vercel deploy --prebuilt --prod --token=${{ secrets.VERCEL_TOKEN }}
```

**注意：**将分支改为你自己的主分支

最后提交就完成了
