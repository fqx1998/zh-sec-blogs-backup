---
title: esxi自定义证书
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0405/556.html
published_at: '2021-04-05'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: ssh连进去，修改这两个文件 然后重启： 参考： https://kb.vmware.com/s/articl …
license: 版权归原作者所有
content_hash: sha256:75370e46bb594555ae39fcf62fdba3fa87a701d7b1dd9208b94f52e842412768
---

> **原文标题**：esxi自定义证书
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0405/556.html>
> **发布日期**：2021-04-05 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2021-04-05
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
1863 阅读

![](./images/01.webp)

ssh连进去，修改这两个文件

```
/etc/vmware/ssl/rui.crt
/etc/vmware/ssl/rui.key
```

然后重启：

```
/etc/init.d/hostd restart
```

参考：

<https://kb.vmware.com/s/article/2113926?lang=zh_CN>

<https://kb.vmware.com/s/article/1003490>

THE END

xml version="1.0" standalone="no"?

0

分享

二维码

xml version="1.0" standalone="no"?
 海报

esxi自定义证书

ssh连进去，修改这两个文件
/etc/vmware/ssl/rui.crt
/etc/vmware/ssl/rui.key
然后重启：
/etc/init.d/hostd restart
参考：
https://kb……

![](./images/02.webp)

[RDesktop Failed to connect, CredSSP required by server.](https://www.wd-ljt.com/post/0220/547.html)

[<<上一篇](https://www.wd-ljt.com/post/0220/547.html)

[esxi创建vmfs6 datastore](https://www.wd-ljt.com/post/0408/560.html)

[下一篇>>](https://www.wd-ljt.com/post/0408/560.html)
