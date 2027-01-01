---
title: 使用Github actions获取必应日图
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0306/148.html
published_at: '2020-03-06'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 根据实测，在国内的情况下，获取必应日图太慢了。废话不多说，直接开始。 首先，确定思路，使用Github act …
license: 版权归原作者所有
content_hash: sha256:cf151c8841a7f402cc3daee058050db2ae794fe128456478ed62ab5ff41d1746
---

> **原文标题**：使用Github actions获取必应日图
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0306/148.html>
> **发布日期**：2020-03-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2020-03-06
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
1684 阅读

根据实测，在国内的情况下，获取必应日图太慢了。废话不多说，直接开始。

首先，确定思路，使用Github actions定时执行，和oss中上次存的url判断是否有新的日图，如果有的话，下载下来并上传到阿里云oss。再使用函数计算对外网开放，达到提供日图的api。

# 定时执行

首先，可新建一个项目，创建secrets，在代码中可以不用出现accesskey和secret，提升安全性。 [![](https://blog-assets.wd-ljt.com//wp-content/uploads/2020/03/2020030600534111.png)](https://blog-assets.wd-ljt.com//wp-content/uploads/2020/03/2020030600534111.png)

之后，直接放上代码以供欣赏，使用actions的定期运行，达到检测的效果[![](https://blog-assets.wd-ljt.com//wp-content/uploads/2020/03/2020030601283773.png)](https://blog-assets.wd-ljt.com//wp-content/uploads/2020/03/2020030601283773.png)之后再放上代码，应该挺容易理解，就不用再说了。

[![](https://blog-assets.wd-ljt.com//wp-content/uploads/2020/03/2020030603490347.png)](https://blog-assets.wd-ljt.com//wp-content/uploads/2020/03/2020030603490347.png)

# 函数计算制作API

别忘了分配好bucket的权限，给函数计算加上自己的域名，就可以访问了

"Rabbit" Says: U2FsdGVkX19EoICAnWXKyjQen+J+yDMBW6tGMeAoD0Y92oQS8w==

"Rabbit" says I look like BASE64 and just need a key.

# 最终效果

<https://bingpic.wd-api.com/>

THE END

xml version="1.0" standalone="no"?

0

分享

二维码

xml version="1.0" standalone="no"?
 海报

使用Github actions获取必应日图

根据实测，在国内的情况下，获取必应日图太慢了。废话不多说，直接开始。
首先，确定思路，使用Github actions定时执行，和oss中上次存的url判断是否有新的日……

![](./images/01.webp)

[问谛居开站纪念](https://www.wd-ljt.com/post/0116/31.html)

[<<上一篇](https://www.wd-ljt.com/post/0116/31.html)

[[问谛居] 自动化操作工具介绍 – 自动精灵](https://www.wd-ljt.com/post/0315/255.html)

[下一篇>>](https://www.wd-ljt.com/post/0315/255.html)
