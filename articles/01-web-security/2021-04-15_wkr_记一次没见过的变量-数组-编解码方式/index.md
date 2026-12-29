---
title: 记一次没见过的变量(数组)编解码方式
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/497.html
published_at: '2021-04-15'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- hashids
- JS分析
- webpack
summary: 起因 还是昨天那篇记一次微信PC端小程序的逆向里的小程序，刚写的脚本还没跑热乎，开发的就火速把事先明文传答案的bug给修了。 冲 但是重新打开小程序发现并没有收到更新，于是推测答案应该是开发者大意了没有删，所以小程序现行的答案判断机制不是根据明文…
license: 版权归原作者所有
content_hash: sha256:74cb304cd1e0f2d09f9965fdeab3d4d117b62ae87921bfe52835cc13b3ea72cf
---

> **原文标题**：记一次没见过的变量(数组)编解码方式
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/497.html>
> **发布日期**：2021-04-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 起因

还是昨天那篇[记一次微信PC端小程序的逆向](https://www.wkr.moe/study/494.html "记一次微信PC端小程序的逆向")里的小程序，刚写的脚本还没跑热乎，开发的就火速把事先明文传答案的bug给修了。

# 冲

但是重新打开小程序发现并没有收到更新，于是推测答案应该是开发者大意了没有删，所以小程序现行的答案判断机制不是根据明文答案来的，于是就想起来了昨天注意到但是因为没用上就没深究的一个参数，`is_answer`，格式感觉是套了`base`的加密。

![file](./images/01.webp)

于是先是快速定位到了如下函数。

![file](./images/02.webp)

飞到`h`对象发现如下定义，有个初始盐值/密码的操作。

![file](./images/03.webp)

再往上飞到`_hashid`的定义，发现是`webpack`打包之后的引用。

![file](./images/04.webp)

于是直接去`vendor.js`找第`50`段。

![file](./images/05.webp)

一看全是英文的报错定义，判断大概率是某个公开的加密库，找个特征字符串，直接谷歌一发。

![file](./images/06.webp)

![file](./images/07.webp)

得到一个名为`hashids`的加密库，听说是`YouTube`的。然后一找发现`python`上就有现成的实现库，冲就完事了。

# 完事

最后瞎写一波关键代码：

```python
import hashids
h = hashids.Hashids(salt="leadfyy!gogogo")
for o in q['options']:
    if h.decode(o['is_answer'])[2] == 1:
        answer_idsList.append(q['id'])
        break
```

---

The End
