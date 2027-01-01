---
title: SmartBI-权限绕过致RCE
author: Y0n3er
blog_name: Y0n3er's Blog
blog_url: https://y0n3er.github.io/
source_url: https://y0n3er.github.io/2025/08/SmartBI-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E8%87%B4RCE
published_at: '2025-08-22'
archived_at: '2027-01-01'
category: 01-web-security
tags: []
summary: 暂不公开
license: 版权归原作者所有
content_hash: sha256:b05237b0b46748225a9f5d96e8de6ed10ab40e6bcab68a50409e8db422d00bd5
---

> **原文标题**：SmartBI-权限绕过致RCE
> **作者 / 博客**：Y0n3er（[Y0n3er's Blog](https://y0n3er.github.io/)）
> **原文链接**：<https://y0n3er.github.io/2025/08/SmartBI-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E8%87%B4RCE>
> **发布日期**：2025-08-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

暂不公开

[![cover of previous post](https://pic.20988.xyz/2025-10-01/1759303305-820368-a047b0d62f466f9096c1a6234633277b.png)

Previous Post

某微前台登录绕过+后台组合拳RCE](/2025/10/%E6%9F%90%E5%BE%AE%E5%89%8D%E5%8F%B0%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87-%E5%90%8E%E5%8F%B0%E7%BB%84%E5%90%88%E6%8B%B3RCE/)

[![cover of next post](https://pic.20988.xyz/2025-07-25/1753412218-259817-2k.jpg)

Next Post

2025BlackHat Asia-Java反序列化利用链](/2025/07/2025BlackHat-Asia-Java%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%88%A9%E7%94%A8%E9%93%BE/)

---

Comment

![avatar](https://s1.ax1x.com/2022/12/27/zzBdET.jpg)

Y0n3er

[Articles

63](/archives/)[Tags

0](/tags/)[Categories

7](/categories/)

[Follow Me](https://github.com/Y0n3er)

Announcement

纯纯记录一下

Recent Post

[![2026-SUCTF-JDBC-Master](./images/01.webp)](/2026/03/2026-SUCTF-JDBC-Master/ "2026-SUCTF-JDBC-Master")

[2026-SUCTF-JDBC-Master](/2026/03/2026-SUCTF-JDBC-Master/ "2026-SUCTF-JDBC-Master")2026-03-31

[![东方通Tongweb EJB反序列化分析](./images/01.webp)](/2025/11/%E4%B8%9C%E6%96%B9%E9%80%9ATongweb-EJB%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%88%86%E6%9E%90/ "东方通Tongweb EJB反序列化分析")

[东方通Tongweb EJB反序列化分析](/2025/11/%E4%B8%9C%E6%96%B9%E9%80%9ATongweb-EJB%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%88%86%E6%9E%90/ "东方通Tongweb EJB反序列化分析")2025-11-15

[![某微前台登录绕过+后台组合拳RCE](https://pic.20988.xyz/2025-10-01/1759303305-820368-a047b0d62f466f9096c1a6234633277b.png)](/2025/10/%E6%9F%90%E5%BE%AE%E5%89%8D%E5%8F%B0%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87-%E5%90%8E%E5%8F%B0%E7%BB%84%E5%90%88%E6%8B%B3RCE/ "某微前台登录绕过+后台组合拳RCE")

[某微前台登录绕过+后台组合拳RCE](/2025/10/%E6%9F%90%E5%BE%AE%E5%89%8D%E5%8F%B0%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87-%E5%90%8E%E5%8F%B0%E7%BB%84%E5%90%88%E6%8B%B3RCE/ "某微前台登录绕过+后台组合拳RCE")2025-10-07

[![SmartBI-权限绕过致RCE](https://pic.20988.xyz/2025-08-19/1755578730-471863-a8d525d7-4f45-4e99-a760-f4cd57c5df30.jpg)](/2025/08/SmartBI-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E8%87%B4RCE/ "SmartBI-权限绕过致RCE")

[SmartBI-权限绕过致RCE](/2025/08/SmartBI-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E8%87%B4RCE/ "SmartBI-权限绕过致RCE")2025-08-22

[![2025BlackHat Asia-Java反序列化利用链](https://pic.20988.xyz/2025-07-25/1753412218-259817-2k.jpg)](/2025/07/2025BlackHat-Asia-Java%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%88%A9%E7%94%A8%E9%93%BE/ "2025BlackHat Asia-Java反序列化利用链")

[2025BlackHat Asia-Java反序列化利用链](/2025/07/2025BlackHat-Asia-Java%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%88%A9%E7%94%A8%E9%93%BE/ "2025BlackHat Asia-Java反序列化利用链")2025-07-27
