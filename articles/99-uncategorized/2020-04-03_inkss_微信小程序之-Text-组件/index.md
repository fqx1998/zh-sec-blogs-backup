---
title: 微信小程序之 Text 组件
author: inkss
blog_name: 枋柚梓博客
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/d24a2bc6
published_at: '2020-04-03'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 微信小程序
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍微信小程序中 Text 组件的使用，针对后端返回数据显示不换行的问题，通过正则处理替换换行符并分割为数组，附相关代码示例与效果展示。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:8c6b78e022dca2393aa6e787280fb1578b285d987cfa2b6b9f0cf3a1b041af22
---

> **原文标题**：微信小程序之 Text 组件
> **作者 / 博客**：inkss（[枋柚梓博客](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/d24a2bc6>
> **发布日期**：2020-04-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一、代码

使用小程序发现了一个现象，后端返回的数据在前端显示时没有换行，原原本本的合并为一行显示了，原因大概是从数据库返回给前端时部分数据被转义了。如此便使用正则处理返回的数据，顺便按照换行符分割成数组吧：

```js
onLoad: function(options) {
  var that = this;
  let item = JSON.parse(options.item);
  let content = item.rumourContent.replace(/\\n/g, "\n"); // 替换出换行符
  that.setData({
    rumourInfo: item,
    rumourContent: content.split("\n") // 分割吧
  });
}
```

```html
<view class="content ">
  <text class="textShow" wx:for="{{rumourContent}}" wx:key="index">{{item}}</text>
</view>
```

## 二、示例

[![换行符](./images/01.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/20-04@微信小程序之Text组件/image-20200403153035661.avif)换行符

[![效果](./images/02.png)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/20-04@%E5%BE%AE%E4%BF%A1%E5%B0%8F%E7%A8%8B%E5%BA%8F%E4%B9%8BText%E7%BB%84%E4%BB%B6/image-20200403152910344.png)效果
