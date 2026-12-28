---
title: ctfhub-彩蛋 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2022/02/CTFHub%E5%BD%A9%E8%9B%8B
published_at: '2022-05-02'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: ctfhub 彩蛋
license: 版权归原作者所有
content_hash: sha256:81aa0931157aee2c4b90c57e51d7a2d8229edba229ba50e07a808f433e5003c8
---

> **原文标题**：ctfhub-彩蛋 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2022/02/CTFHub%E5%BD%A9%E8%9B%8B>
> **发布日期**：2022-05-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了多个CTF（Capture The Flag，一种网络安全竞赛）相关的彩蛋，这些彩蛋涉及工具的使用、网站隐藏信息、公众号互动以及投稿提交等环节。文章首先描述了通过抓包修改参数来发现第九页的存在，接着展示了API中间框内的隐藏信息、web-ssrf的传参错误提示、公众号彩蛋的关键词回复以及通过关键词获取flag的方法。此外，还提到了在题目提交和wp提交页面寻找彩蛋剩余部分的技巧，包括base64和hex解码、图片隐写等。最后指出，剩余彩蛋可通过对应页面搜索“egg”获得。

ctfhub-彩蛋

## 工具 彩蛋

一开始的想法是工具一共有 8 页，想抓个包改下看看有没有第九页
抓包后发现不管哪一页 limit 都是 12 但 offset 在变化
于是

![在这里插入图片描述](./images/01.webp)

这样设置参数

![在这里插入图片描述](./images/02.webp)

在长度为 1000 到 6、7 千左右随便一个双击后 `点击响应` 看`响应`包

![在这里插入图片描述](./images/03.webp)

在最后一行

## 首页 彩蛋

[api](https://api.ctfhub.com)中间框内隐藏着两行字
ctfhub{c18732f48a96c40d40a06e74b1305706}

![在这里插入图片描述](./images/04.webp)

## 题目入口 彩蛋

在 web-ssrf 中间那一列的某些题传参错误时会出现
详情见[ctfhub-ssrf](https://blog.csdn.net/qq_62414126/article/details/122881838)post 最后一行介绍

## 公众号

公众号彩蛋坑的一批！
首先要先绑定
然后点彩蛋
它提示要回复正确的关键词
我*#@%
我回复过

> 彩蛋 关键词 egg ctfhub CTFHub 拿来把你 CTFer 自己人 ……

到底没想到竟然是 flag

## 投稿提交 彩蛋

只找到了前半部分
分别在题目提交和 wp 提交页面的最后

CSS

```css
ctfhub{029e02eb3a1
	e8c49b1132b5
	15b652a5f3a8
	62013}
```

最后这个彩蛋剩余部分也没找到
网上搜了下才明白：感谢 anweilx 的[wp](https://www.cnblogs.com/anweilx/p/12493000.html)
第一行是俩页面的最后有
第二行是在俩页面源码 分别搜`奖励` 在上面那行一个是 base64 然后再转 url 一个是 hex 解码
第三行是俩页面的图片隐写 丢进 winhex
第四行有提示
aes 256 ecb[解码](http://tool.chacuo.net/cryptaes/)

## 其他彩蛋

剩余皆可在对应页面搜索 egg 即可获得

[#web](/tags/web/) [#ctfhub](/tags/ctfhub/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2022/02/CTFHub%E5%BD%A9%E8%9B%8B/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
