---
title: 记一次Hexo主题修改 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/hexo-theme-modification.html
published_at: '2016-07-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 因为前两天重新安装了电脑系统，又因为之前博客是放在C盘的，所以我得重新安装Hexo，然而这一次用**SPFK**这个主题出了点小问题
license: 版权归原作者所有
content_hash: sha256:90bb595810f8fb5105f6d18448010e357cdffcebf16ecd046dcb666ebea47146
---

> **原文标题**：记一次Hexo主题修改 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/hexo-theme-modification.html>
> **发布日期**：2016-07-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20160729

遇到了一个炒鸡难看的问题，对只是难看~

[![](./images/01.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/change-hexo-theme1.png)

像这样~
还有这样

[![](./images/02.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/change-hexo-theme2.png)

是不是特别丑 因为正常是只有外面那个滚轮的 那怎么解决呢 ~ 我请教了一下一个朋友就带我用`F12开发者工具`调试了一波~

# 过程

检查了一下 发现是`highlight` CSS中`Pre`的问题

[![](./images/03.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/change-hexo-theme3.png)

如图当把这个去掉之后 滚轮就没了
[![](./images/04.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/change-hexo-3.png)解决办法

我有两个解决办法 暂时不知道有没有其他BUG 反正能解决这个问题就够了
首先 打开

```
\themes\spfk\source\css\_partial
```

路径下的这个文件 `highlight.styl`

1. 方法一
   应该是210 +左右的这个代码去掉 (或者你改大点) 这个参数限制了高度 所以造成了代码内还有一层上下都滚轮
   [![](./images/05.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/change-hexo-6.png)
2. 方法二
   这方法比较粗暴 不建议
   我将pre 的`padding:0`都删了 如图
   [![](./images/06.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/change-hexo-7.png)

   # 最后 哗啦啦好啦

   [![](./images/07.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/change-hexo-9.png)

EOFCHECKSUM_OK
