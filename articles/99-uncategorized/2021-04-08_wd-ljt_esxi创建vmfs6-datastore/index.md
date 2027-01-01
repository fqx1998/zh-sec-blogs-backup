---
title: esxi创建vmfs6 datastore
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0408/560.html
published_at: '2021-04-08'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: export DEVICE=partedUtil mklabel ${DEVICE} msdosEND_SECTOR=$(eval expr $(partedUtil getptbl ${DEVICE} | tail -1 |
  awk '{print $1
license: 版权归原作者所有
content_hash: sha256:c450615dbb95605c042123972fa1e4b2bc22e2efefd7b5ca22d21656b42b7cfb
---

> **原文标题**：esxi创建vmfs6 datastore
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0408/560.html>
> **发布日期**：2021-04-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2021-04-08
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
2097 阅读

```
export DEVICE=

partedUtil mklabel ${DEVICE} msdos
END_SECTOR=$(eval expr $(partedUtil getptbl ${DEVICE} | tail -1 | awk '{print $1 " \\* " $2 " \\* " $3}') - 1)
/sbin/partedUtil "setptbl" "${DEVICE}" "gpt" "1 2048 ${END_SECTOR} AA31E02A400F11DB9590000C2911D1B8 0"
/sbin/vmkfstools -C vmfs6 -b 1m -S $(hostname -s)-datastore ${DEVICE}:1
```

THE END

xml version="1.0" standalone="no"?

0

分享

二维码

xml version="1.0" standalone="no"?
 海报

esxi创建vmfs6 datastore

export DEVICE=
partedUtil mklabel ${DEVICE} msdos
END_SECTOR=$(eval expr $(partedUtil getptbl ${DEVICE} | tail -1 | awk '{print $1 " \\* " $2 " \\……

![](./images/01.webp)

[esxi自定义证书](https://www.wd-ljt.com/post/0405/556.html)

[<<上一篇](https://www.wd-ljt.com/post/0405/556.html)

[记挖洞摸鱼的一天](https://www.wd-ljt.com/post/0510/564.html)

[下一篇>>](https://www.wd-ljt.com/post/0510/564.html)
