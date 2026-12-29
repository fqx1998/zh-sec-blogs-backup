---
title: 更新Next主题
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/cab3.html
published_at: '2018-11-05'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
summary: 没注意NeXT已经更新到6.5.0版本了折腾之余顺便记录下
license: 版权归原作者所有
content_hash: sha256:73a3f987fb157ac59822c50c2349d2f1eb759914a28418c2012bced94cb3d63b
---

> **原文标题**：更新Next主题
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/cab3.html>
> **发布日期**：2018-11-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

没注意NeXT已经更新到6.5.0版本了
折腾之余顺便记录下

NeXT 6系列和5系列给笔者最直观的感受是配置文件更细了，更细带来的问题是一些JS库需要自己去下载了。。

# 准备工作

适用于从5.X升级上来的

## 下载

cd到博客目录然后

```shell
git clone https://github.com/theme-next/hexo-theme-next themes/next-reloaded
```

## 启用

在 Hexo 的主配置文件中设置主题：

```
theme: next-reloaded
```

NeXT6.X主题将在生成站点时被加载。如果你遇到了任何错误、或只是不喜欢这一新版本，你可以随时切换回旧的 v5.1.x 版本。

# 迁移设置

正如笔者前文所述，6.X的配置文件更细了

## 更新语言配置

从 v6.0.3版本起，zh-Hans改名为zh-CN，需要在修改**HEXO**配置文件`_config.xml`里的`language`配置，否则语言显示不正确。

```
# Hexo Configuration
## Docs: https://hexo.io/docs/configuration.html
## Source: https://github.com/hexojs/hexo/

# Site
..........
language: zh-CN #注意此处 zh-Hans->zh-CN
timezone: Asia/Shanghai
..........
# URL
## If your site is put in a subdirectory, set url as 'http://yoursite.com/child' and root as '/child/'
```

然后就是更新下styl文件了，官方从`5.*`->`6.*`的样式更改没多少

# 更新后的操作

更新后执行

```
hexo clean
hexo g
```

即可使用最新主题了

# 真香

顺便加了个评论功能
嗯~~~真香！
