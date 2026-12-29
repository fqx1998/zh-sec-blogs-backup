---
title: 微信小程序之分页模型
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/24abf2bd
published_at: '2020-04-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 微信小程序
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍微信小程序的分页模型实现方法，包括分页大小设置、数据请求与合并、触底加载逻辑及后端 LIMIT 参数处理，附相关代码示例与 UI 界面提示设置。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:b4a2fdcb8f21e40d0d80788743ecbbfb507ee8f2837a8bd45ea241aa4226c5d6
---

> **原文标题**：微信小程序之分页模型
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/24abf2bd>
> **发布日期**：2020-04-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一、模型

```
设置分页大小：pageLength = 10
设置首页跨度：start = 0
​                end = pageLength
发送请求：balabala
获取数据：var arr1 = 结果数组
​          var arr2 = 当前返回数据
​              arr1 = arr1.concat（arr2） 合并数组

分页判断：if arr1.length == pageLength 标记所有数据加载完毕
触底下拉：start += pageLength
​            end += pageLength

后端：LIMIT ?,?
​      req.start
​      req.end - req.start
```

## 二、小程序

在列表的最末尾处，添加加载完毕的标志：

```html
<van-divider wx:if="{{!isMore}}" contentPosition="center">没有更多了</van-divider>
```

处理滑动事件，分页的递增也是发生在此处的，页面全部加载完毕后就不用继续发请求了。

```js
onReachBottom: function() {
  var that = this;
  if (that.data.isMore) {
      that.setData({
        start: that.data.start + that.data.pageLength,
        end: that.data.end + that.data.pageLength
      });
      that.knowledgeQry(); // 发送后端请求
  } else {
    console.info('全部加载完毕了 qwq');
  }
}
```

后端发起搜索，存值啊什么的，本次获取列表的长度小于分页长度，就可以视为到了最后一页啦。

```js
knowledgeQry: function() {
  app.wxRequest('加载中', url, req, (res) => {
    let data = res.resp;
    let arr1 = that.data.searchResult;
    let arr2 = data.knowledges;
    arr1 = arr1.concat(arr2);
    if (JSON.stringify(data) == "{}") {
      that.setData({
        searchResult: [],
        isSearch: true
      })
    } else {
      that.setData({
        searchResult: arr1,
        isMore: arr1.length != recordsTotal
      })
    }
  }, (err) => {
    console.error(err)
  });
}
```

搜索的时候，判断下输入框文本是否改变，没改变就不发后端了，此外搜索时相应变量重置~

## 三、UI 界面

[![UI 界面](./images/01.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/20-04@微信小程序之分页模型/image-20200401173445954.avif)UI 界面
