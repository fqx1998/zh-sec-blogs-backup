---
title: 维权访问-ADS数据流
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/APT.html
published_at: '2018-01-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- windows
- ATT&CK
summary: TeamViewer13123C :\>type :\temp\helloworld.hta >"C :\Program Files (x86)\TeamViewer\TeamViewer13_Logfile.log:helloworld.hta"C
  :\>mshta"c :\Program Files (x86)\T...
license: 版权归原作者所有
content_hash: sha256:50963742433429de2bfd519315b39eb6a2909a892af56472baf543d6c1dce61b
---

> **原文标题**：维权访问-ADS数据流
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/APT.html>
> **发布日期**：2018-01-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## TeamViewer13

```
C :\>type :\temp\helloworld.hta >"C :\Program Files (x86)\TeamViewer\TeamViewer13_Logfile.log:helloworld.hta"
C :\>mshta"c :\Program Files (x86)\TeamViewer\TeamViewer13_Logfile.log:helloworld.hta"
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/F2ABBAF5D93F6A45A6F005F907DFC77D.png)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/IMG_2229.JPG)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/IMG_2231.JPG)

## 2.PHP

未寄宿 可以执行

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/3ADCD300BE41699E206A58A27C3E5346.jpg)

删除文件

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/7A430BB5C008502F29CA155414350C39.jpg)

删除文件—-寄宿数据流成功，并可以运行

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/FF6700C8B27E0C50A1DE7BFCC9D92867.jpg)

## 3.Control

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/0B832B73B79537BE95569BD0AFC2C61A.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/DT7xuuMXcAESY2i.jpg)

链接资料：<https://oddvar.moe/2018/01/14/putting-data-in-alternate-data-streams-and-how-to-execute-it/>

<https://twitter.com/bohops/status/954466315913310209>
