---
title: 记python2安装Opencv-python库报错解决方案
author: tokameine
blog_name: TokameinE - 雨声淅淅沥沥，犬吠永不止息
blog_url: https://tokameine.top/
source_url: https://tokameine.top/2021/02/08/opencv-error
published_at: '2021-02-08'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: '文章发布时间: 2021-02-08 最后更新时间: 2024-12-29 报错信息： 调错思路:(感谢群里师傅提供的帮助) echo $EXTSUFFIX 无任何回显。 估计报错原因是EXTSUFFIX环境变量缺失导致list()的参数为空，网上查询到该环境变量是python3独有的，说明该版本opencv不支持py...'
license: 版权归原作者所有
content_hash: sha256:70b92c83de8d0b215de7cff9f9eabd6b9be758f5dab5e2b6b44a5ef65659c132
---

> **原文标题**：记python2安装Opencv-python库报错解决方案
> **作者 / 博客**：tokameine（[TokameinE - 雨声淅淅沥沥，犬吠永不止息](https://tokameine.top/)）
> **原文链接**：<https://tokameine.top/2021/02/08/opencv-error>
> **发布日期**：2021-02-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

文章发布时间:

2021-02-08

最后更新时间:

2024-12-29

---

报错信息：

![](https://tokameine.top/wp-content/uploads/2021/02/%E6%8A%A5%E9%94%99%E4%BF%A1%E6%81%AF-1024x756.png)

调错思路:(感谢群里师傅提供的帮助)

echo $EXT_SUFFIX

无任何回显。

估计报错原因是EXT_SUFFIX环境变量缺失导致list()的参数为空，网上查询到该环境变量是python3独有的，说明该版本opencv不支持python2，那么就要去查询opencv最后支持的python2版本。

解决方案：

```
pip2 install opencv-python==4.2.0.32
```

反思：

最终只是修改了一下安装的版本便不再报错，算是明白看不懂报错信息是多么致命的缺陷了…..

个人并没有细究python的种种，平日也很少用到这一语言。这次的错误算是给自己一个教训吧，总之要先把错误报告看懂，再思考怎么解决……

[← 下一篇 红葡萄酒之疫](/2021/02/08/wineepidemic/)

[AVL树Insert与Delete函数分析（C++） 上一篇 →](/2021/02/07/avlinsert/)

∧
