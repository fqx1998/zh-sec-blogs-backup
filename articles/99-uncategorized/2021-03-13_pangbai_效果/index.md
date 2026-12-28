---
title: '# 效果'
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/html/js/jstxt
published_at: '2021-03-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- html前端
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:e2d11c640416c51ef9f32573f9690ef7380fec385d7ca8222a7b451eb0279491
---

> **原文标题**：# 效果
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/html/js/jstxt>
> **发布日期**：2021-03-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一个自己制作的 JS 打字效果

# 效果

- 循环打字
- 控制打字速度
- 纯 JS 实现
- 适用于网页美化
  效果如下

# `JavaScript` 教程

首先这个效果的核心是 `setTimeout()` 方法和 `slice()` 方法
这两个 JS 方法的用途分别是每隔一段时间执行一次代码和截取固定长度的字符串

```js
setTimeout(执行代码,执行时间)
```

```js
对象.slice(截取起始,截取末尾)
```

接下来只需要把效果拼接一下就可以了
使用 length () 取得文本长度
如果没到达文本总长度就逐增截取字符并显示
达到了文本长度就逐减截取字符并显示
下面给出 JavaScript 实例
这些只是旁白自己随手写的，可能代码有些粗糙，有实力的大佬可以自行修改

```js
var i = 0,
```

复制粘贴即可食用
`本文来自旁白`
转载请注明原地址

[html前端](/tags/html%E5%89%8D%E7%AB%AF/)
