---
title: 解决ubuntu桌面中opera浏览无法支持html5的问题
author: 鎏柏鱼
blog_name: C_LBY's BLOG
blog_url: https://c-lby.top/
source_url: https://c-lby.top/2025/ubuntu-opera-html5
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 2025.03.12
license: 版权归原作者所有
content_hash: sha256:9168657fa405f719dfd93c2fcef7d80432dd03bda0415b1f28a03618c579534e
---

> **原文标题**：解决ubuntu桌面中opera浏览无法支持html5的问题
> **作者 / 博客**：鎏柏鱼（[C_LBY's BLOG](https://c-lby.top/)）
> **原文链接**：<https://c-lby.top/2025/ubuntu-opera-html5>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2025.03.12

昨天给一台笔记本装了一个纯净完整的Ubuntu24.04，中间遇到了很多软件适配问题。本文提出的问题截止目前为止，网上找不到有效的解决方案，因为ubuntu24太新了，很多包已经失效了。

当在ubuntu中用Opera浏览器打开B站看视频的时候会发现播放器提示“该浏览器不支持html5，请更换浏览器”等字样。这是因为opera在安装时有一个库没有安装。opera的内核也是基于谷歌的，因此解决方案是：

```shell
$ sudo apt install chromium-browser
$ sudo cp /snap/chromium/3060/usr/lib/chromium-browser/libffmpeg.so /usr/lib/x86_64-linux-gnu/opera/libffmpeg.so
```

然后重启opera浏览器就OK了。其实网上有旧版本对于opera无法播放的解决办法，都是给opera补这个缺失的libc，但是旧版的谷歌浏览器安装好后lib文件在`/usr/lib/chromium-browser`，新版的位置发生了很大的改变，因此记录一下。

本博客采用 [知识共享署名-非商业性使用-相同方式共享 4.0
国际许可协议(CC BY-NC-SA 4.0) 发布.](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh)
因本人技术水平和知识面有限, 内容如有纰漏或者需要修正的地方, 欢迎大家指正。转载请注明来自[C_LBY's blog](https://c-lby.github.io)！
