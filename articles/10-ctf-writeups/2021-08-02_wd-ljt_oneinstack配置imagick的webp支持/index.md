---
title: oneinstack配置imagick的webp支持
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0802/587.html
published_at: '2021-08-02'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: 这次顺便升级一下imagick好了 在oneinstack目录的include/ImageMagick.sh， …
license: 版权归原作者所有
content_hash: sha256:55c9a08ba9ef48cad24c10f36e9191ade793dfb8a2dd738a95bf801f5fe973c4
---

> **原文标题**：oneinstack配置imagick的webp支持
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0802/587.html>
> **发布日期**：2021-08-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2021-08-02
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
2137 阅读

![](./images/01.webp)

这次顺便升级一下imagick好了

在oneinstack目录的`include/ImageMagick.sh`，找到`./configure`，在最后加入`--with-webp=yes`

修改后：`./configure --prefix=${imagick_install_dir} --enable-shared --enable-static --with-webp=yes`

到`src`目录中删除ImageMagick的文件

然后使用uninstall.sh和install.sh卸载安装imagick即可

THE END

xml version="1.0" standalone="no"?

0

分享

二维码

xml version="1.0" standalone="no"?
 海报

oneinstack配置imagick的webp支持

这次顺便升级一下imagick好了
在oneinstack目录的include/ImageMagick.sh，找到./configure，在最后加入--with-webp=yes
修改后：./configure --pr……

![](./images/02.webp)

[记挖洞摸鱼的一天](https://www.wd-ljt.com/post/0510/564.html)

[<<上一篇](https://www.wd-ljt.com/post/0510/564.html)

[[NSSCTF 2021]招新赛Misc出题人笔记](https://www.wd-ljt.com/post/1012/598.html)

[下一篇>>](https://www.wd-ljt.com/post/1012/598.html)
