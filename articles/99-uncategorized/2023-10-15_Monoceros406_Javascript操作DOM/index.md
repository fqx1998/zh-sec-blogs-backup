---
title: Javascript操作DOM
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/15/Javascript%E6%93%8D%E4%BD%9CDOM
published_at: '2023-10-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 前端开发
summary: Javascript操作DOM该笔记暂未上线 1234567891011//nodeType属性function count(n){ var num=0; if(n.nodeType==1) num++;//n.nodeName为标签名
  var son=n.childNodes; for(var i=0;i<son.l...
license: 版权归原作者所有
content_hash: sha256:29c536f4f9f85626fbcb892d12bb4afc8ffdc72715b6394c0aa38bb5a820a6b7
---

> **原文标题**：Javascript操作DOM
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/15/Javascript%E6%93%8D%E4%BD%9CDOM>
> **发布日期**：2023-10-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*该笔记暂未上线*

```javascript
//nodeType属性
function count(n){
    var num=0;
    if(n.nodeType==1)
        num++;//n.nodeName为标签名
    var son=n.childNodes;
    for(var i=0;i<son.length;i++)
        num+=count(son[i]);
    return num;
};
console.log(count(document));//元素总数
```
