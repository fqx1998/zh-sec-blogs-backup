---
title: Chrome for MacOSX 全面拥抱 HTML5 Player
author: darkray
blog_name: DarkRay's Blog
blog_url: https://www.blackh4t.org/
source_url: https://www.blackh4t.org/post/chrome-for-macosx-html5-player
published_at: '2017-09-29'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 黑客
- 渗透测试
- 逆向工程
- darkray
- darkr4y
- 网络安全
- Kali
- Pentest
- ReverseEngine
- 黑帽子
- 信息安全
- 红队
summary: 问题是苦涩的，人生是短暂的.!
license: 版权归原作者所有
content_hash: sha256:3946fe397a15a925482bcd9d3875b1afb601dc50af4cfe29b8c2643ca73a4205
---

> **原文标题**：Chrome for MacOSX 全面拥抱 HTML5 Player
> **作者 / 博客**：darkray（[DarkRay's Blog](https://www.blackh4t.org/)）
> **原文链接**：<https://www.blackh4t.org/post/chrome-for-macosx-html5-player>
> **发布日期**：2017-09-29 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

写多了Security相关的文章，偶尔也可以换下口味。首先还是感谢开源，随着目前国内主流视频网站已经逐步开始普及HTML5，加之Flash被各大主流浏览器打入冷宫，再加之我的Mac在Flash的摧残下，实在是太烫，所以今天决心总结下利用扩展或者其他机制来全面进入HTML5的时代。

## Extension

- youku

<https://github.com/esterTion/Youku-HTML5-Player>

- iqiyi

<https://github.com/gooyie/userscript-iqiyi-player-switch>

- others

<https://greasyfork.org/zh-CN/scripts/30545-%E8%A7%86%E9%A2%91%E7%AB%99%E5%90%AF%E7%94%A8html5%E6%92%AD%E6%94%BE%E5%99%A8>

支持包括腾讯视频、搜狐视频等很多其他视频网站

- others II

同样来自上面那个油猴脚本的作者
<http://bbs.kafan.cn/thread-2095885-1-1.html>
主要用于对芒果TV进行HTML5的启用

- ohters III

<https://greasyfork.org/zh-CN/scripts/30879-bye-flash-hello-html5-%E5%86%8D%E8%A7%81flash-%E4%BD%A0%E5%A5%BDhtml5>

最后这个脚本没有来得及进行测试，请自行斟酌。

## Snapshot

全面禁用Chrome的Flash

![](./images/01.webp)

感受一下效果

![](./images/02.webp)

## Optimize

这样以来看起来似乎有些不太优雅，驱动油猴脚本我使用的TemperMonkey，害怕插件之间互有冲突怎么办?
这个时候，又要推荐第二位出场的国人作品的插件[“二管家”](https://ainoob.com/zh/project/nooboss) ，其拥有的插件自动管理功能可以根据使用场景（匹配域名等）进行开启和关闭等操作。

![](./images/03.webp)
