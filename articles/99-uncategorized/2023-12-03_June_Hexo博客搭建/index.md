---
title: Hexo博客搭建
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/b8f4bd70
published_at: '2023-12-03'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
summary: 基于Hexo的个人博客搭建
license: 版权归原作者所有
content_hash: sha256:44587e0302c26303c52b7081772f51b8f41950747ed6d75984d9e2f4b1619bb9
---

> **原文标题**：Hexo博客搭建
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/b8f4bd70>
> **发布日期**：2023-12-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1. Hexo安装

全局安装Hexo

```javascript
npm install hexo -g
```

### 1. 初始化博客

```
hexo init [文件夹名字]
```

### 2. 安装依赖

进入到刚刚创建的文件夹下，安装依赖

```javascript
npm install
```

### 3. 预览

本地启动Hexo

```
hexo serve
```

### 4. 其他常用指令

清缓存

```
hexo clean
```

生成页面

```
hexo generate
```

部署网站

```
hexo deploy
```

其他指令见：[Hexo官方文档](/go.html?u=aHR0cHM6Ly9oZXhvLmlvL3poLWNuL2RvY3MvY29tbWFuZHM%3D)

## 2. 安装主题（butterfly）

[🔗 站外链接，请注意甄别

Butterfly 安裝文檔(一) 快速開始

Butterfly](/go.html?u=aHR0cHM6Ly9idXR0ZXJmbHkuanMub3JnL3Bvc3RzLzIxY2ZiZjE1Lw%3D%3D)

### 1. 下载主题

下面任选其一就行，国内用第二个快一些

```
git clone -b master https://github.com/jerryc127/hexo-theme-butterfly.git themes/butterfly

git clone -b master https://gitee.com/immyw/hexo-theme-butterfly.git themes/butterfly
```

### 2. 安装依赖

```
npm install
```

### 3. 修改配置

将主题目录下的`_config.yml`文件复制到hexo根目录，并改名为`_config.butterfly.yml`

修改根目录下的`_config.yml`文件

```
theme: butterfly
```

![](./images/01.webp)

## 3. 主题优化

[🔗 站外链接，请注意甄别

Butterfly - A Simple and Card UI Design theme for Hexo

Butterfly](/go.html?u=aHR0cHM6Ly9idXR0ZXJmbHkuanMub3JnLw%3D%3D)
