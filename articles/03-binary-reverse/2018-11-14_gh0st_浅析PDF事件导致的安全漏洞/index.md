---
title: 浅析PDF事件导致的安全漏洞
author: gh0st
blog_name: Chen's Blog
blog_url: https://gh0st.cn/
source_url: https://gh0st.cn/archives/2018-11-14/2
published_at: '2018-11-14'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- 浅析PDF事件导致的安全漏洞
summary: 浅析PDF事件导致的安全漏洞
license: 版权归原作者所有
content_hash: sha256:eff65ba16d31acf378f933222fc293b33605345593d5d29fb1f18b612b6c0220
---

> **原文标题**：浅析PDF事件导致的安全漏洞
> **作者 / 博客**：gh0st（[Chen's Blog](https://gh0st.cn/)）
> **原文链接**：<https://gh0st.cn/archives/2018-11-14/2>
> **发布日期**：2018-11-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

November 14, 2018

> **免责声明**
>  本文仅用于技术分享与学习交流，文中涉及的技术、工具及思路仅供安全研究与合法授权测试使用。
>  任何个人或组织不得将本文内容用于非法用途，因滥用本文信息所产生的一切后果由使用者自行承担，笔者不承担任何直接或间接责任。
>  如需转载或引用，请注明出处并保持文章完整性，未经许可不得用于商业用途。

# 浅析PDF事件导致的安全漏洞

最近ASRC的事情（**PDF导致的URL跳转漏洞**）闹的沸沸扬扬的，一开始没怎么去关注，后来想去玩一玩的时候发现作者没有给出比较好的说明来告诉大家如何玩、操作PDF的事件和漏洞原理。小白的我来探究一下。。

## PDF事件添加

本人是macOS系统所以用不了迅捷PDF编辑器，后来尝试寻找各种适用于Mac平台的编辑器无果之后，还是向Adobe妥协，下载了**破解版的Adobe Acrobat Pro DC 2018(也支持Windows)**。

随便用Word文档导出了一个PDF，使用Acrobat打开，进行编辑，找了一会终于找到了页面属性设置的地方。

点击右侧的组织页面功能：

![pdf](./images/01.webp)

选择这一页点击更多->页面属性：

![pdf](./images/02.webp)

选择事件动作->触发器选择**打开页面**->选择动作**打开网络链接**->添加 输入地址：

![pdf](./images/03.webp)

设置成功：

![pdf](./images/04.webp)

## 漏洞测试

漏洞测试浏览器：谷歌浏览器 Chrome

漏洞测试GIF：

![test](./images/05.gif)

## Why？

这个漏洞的局限性在于浏览器的不同，那么为什么会只存在于部分浏览器上呢？

### 内核？

一开始的猜想是与浏览器的内核有关，Chrome是基于Webkit的内核分支，而Safari也是基于这个的，但是经过测试发现发现Safari无法跳转。

结果：NO

### 插件？

之前了解过FireFox浏览器是使用pdf预览插件是Chrome的PDF Viewer，但是至今为止最新版都只是很久以前的版本了（火狐官方也进行了一些细微的修改）：

![plugin](./images/06.webp)

谷歌自己呢早就更新迭代了：

`chrome-extension://mhjfbmdgcfjbbpaeojofohoefgiehjai/pdf_viewer.js`

![plugin](./images/07.webp)

结果：很大概率和浏览器PDF预览插件有关，可能是谷歌在之后更新引入了对PDF事件的支持。

# END

PoC下载：[PoC.pdf](https://gh0st.cn/file/poc.pdf)
