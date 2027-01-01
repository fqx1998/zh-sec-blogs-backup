---
title: hexo博客快速上传指南
author: joke
blog_name: joke的小世界
blog_url: https://simple9656.github.io/
source_url: https://simple9656.github.io/2026/08/15/hexo%E5%8D%9A%E5%AE%A2%E5%BF%AB%E9%80%9F%E4%B8%8A%E4%BC%A0%E6%8C%87%E5%8D%97
published_at: '2026-08-14'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 博客小指南
summary: 基本命令： 1hexo cl 清理 1hexo g 生成配置文件 1hexo s 生成本地静态页面 在上传图片时，要修改md本地格式和博客格式相对应，例如： 本地md： 1![image-20260809103238137](D:\typora
  -image\image-20260809103238137.png) 博...
license: 版权归原作者所有
content_hash: sha256:41b02ed8656c498b1dd3df9cd8be4d806b8968f92c50bb6c6b8d8655ed651b2c
---

> **原文标题**：hexo博客快速上传指南
> **作者 / 博客**：joke（[joke的小世界](https://simple9656.github.io/)）
> **原文链接**：<https://simple9656.github.io/2026/08/15/hexo%E5%8D%9A%E5%AE%A2%E5%BF%AB%E9%80%9F%E4%B8%8A%E4%BC%A0%E6%8C%87%E5%8D%97>
> **发布日期**：2026-08-14 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

基本命令：

```
hexo cl
```

清理

```
hexo g
```

生成配置文件

```
hexo s
```

生成本地静态页面

在上传图片时，要修改md本地格式和博客格式相对应，例如：

本地md：

```
![image-20260809103238137](D:\typora -image\image-20260809103238137.png)
```

博客兼容的：

```
{% asset_img image-20260716151546187.png image-20260716151546187 %}
```

这时候怎么偷懒，一劳永逸呢

在vscode里，ctrl+H全部替换：

筛选栏里：

```
!\[(.*?)\]\(D:\\typora -image\\(.*?)\)
```

顺便点一下那个‘*’那玩意是正则表达式匹配。

替换栏里：

```
{% asset_img $2 $1 %}
```

全部替换即可。

最后

```
hexo d
```

上传到你的博客上面去。
