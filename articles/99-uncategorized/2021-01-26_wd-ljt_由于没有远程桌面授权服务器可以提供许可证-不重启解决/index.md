---
title: 由于没有远程桌面授权服务器可以提供许可证 不重启解决
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0126/531.html
published_at: '2021-01-26'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 用vnc连接，进入regedit删除HKEY_LOCAL_MACHINE\SYSTEM\CurrentCont …
license: 版权归原作者所有
content_hash: sha256:1da960ec12064b362b37b6e20aac9806e4041d56f12ea4bf7854f4ada9ce2bde
---

> **原文标题**：由于没有远程桌面授权服务器可以提供许可证 不重启解决
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0126/531.html>
> **发布日期**：2021-01-26 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2021-01-26
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
1672 阅读

![](./images/01.webp)

用vnc连接，进入regedit删除`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Terminal Server\RCM\GracePeriod`

![](./images/02.webp)

如果出现错误，比如

![](./images/03.webp)

右键，权限，Administrators，完全控制

![](./images/04.webp)

高级，更改所有者

![](./images/05.webp)

使用工具，比如`Process Hacker`

服务搜索TermService

![](./images/06.webp)

右键，Go to process

terminate

回到服务，重启

![](./images/07.webp)

如果你用命令行的话

```
tasklist /svc /fi "imagename eq svchost.exe" | findstr TermService
```

找到服务一栏里，带有`TermService`的，看回显中的数字pid

```
taskkill /pid xxx /F
net start TermService
```

THE END

xml version="1.0" standalone="no"?

0

分享

二维码

xml version="1.0" standalone="no"?
 海报

由于没有远程桌面授权服务器可以提供许可证 不重启解决

用vnc连接，进入regedit删除HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Terminal Server\RCM\GracePeriod
如果出现错误，比如
……

![](./images/08.webp)

[问谛居2020年年度总结-公开版](https://www.wd-ljt.com/post/1231/520.html)

[<<上一篇](https://www.wd-ljt.com/post/1231/520.html)

[问谛居祝您新年快乐](https://www.wd-ljt.com/post/0210/543.html)

[下一篇>>](https://www.wd-ljt.com/post/0210/543.html)
