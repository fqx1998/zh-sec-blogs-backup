---
title: hexo原生无插件快速引入图片
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/hexo%E5%8E%9F%E7%94%9F%E6%97%A0%E6%8F%92%E4%BB%B6%E5%BF%AB%E9%80%9F%E5%BC%95%E5%85%A5%E5%9B%BE%E7%89%87
published_at: '2018-07-28'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: 前情提要说出来你可能不信，笔者常年不知道如何在hexo里面上传图片，导致有些图片都是网上找的，不仅不稳定，时不时还会因为盗链被加入黑名单。现在说起来可真是一段血泪史啊。于是笔者看今天天气不错（大雾），决定搞一波图片。话说现在的vs-code的markdown插件可真是奇怪他竟然把我的源代码给渲染了.
license: 版权归原作者所有
content_hash: sha256:5f17cb3fa253ee611aba7fe31425218ea7156c11ff100f5d4d74c1d828c63ce4
---

> **原文标题**：hexo原生无插件快速引入图片
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/hexo%E5%8E%9F%E7%94%9F%E6%97%A0%E6%8F%92%E4%BB%B6%E5%BF%AB%E9%80%9F%E5%BC%95%E5%85%A5%E5%9B%BE%E7%89%87>
> **发布日期**：2018-07-28 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2018-07-28*

更新于
*2023-04-
22*

作者
*mian*

*8~11 分钟*
阅读

## 前情提要

说出来你可能不信，笔者常年不知道如何在hexo里面上传图片，导致有些图片都是网上找的，不仅不稳定，时不时还会因为盗链被加入黑名单。现在说起来可真是一段血泪史啊。于是笔者看今天天气不错（~~大雾~~），决定搞一波图片。

> 话说现在的vs-code的markdown插件可真是奇怪他竟然把我的源代码给渲染了...

![1.png](./images/01.webp)

## 方法

### 传统方法

在**markdown**中常用的链接图片的方式是

```markdown
![图片描述](图片地址)
```

我们要不把图片传到**图床**，~~**要不盗链**~~。

### hexo方法

#### 文件放在哪

但是我们今天用的是hexo，可以把本地的一些文件传到hexo博客在你的托管文件夹里面。

我们有两种方法

- 传到source文件夹中然后用相对路径访问它。
- 传到与你的markdown同名的文件夹里，然后用相对路径访问它。

毫无疑问，前一种方法存在命名空间混乱而且路径较长的问题，我们选择无视。

#### 开启自动创建文件夹

在hexo中，我们在没有hexo_gui的情况下，我们会使用`hexo new xxx`来创建md文件。

如果我们把hexo配置文件中的`post_asset_folder`选项配置为**true**，就可以在使用`new`命令时自动生成对应的文件夹。我们把图片放在里面就会一起上传。

#### 在hexo使用文件夹里的图片

我们依然使用`![]()`来创建图片链接。此时我们的编辑器会提示补全,以本文为例，会被补全为

```markdown
![](hexo原生无插件快速引入图片/1.png)
```

我们试着使用本地测试的方式于是我们会发现图片，在编辑器里被加载出来了，在博客中没有被加载出来，于是我们怀疑hexo在上传时改变了文件夹的结构。于是我传到了github上去试了一试，果不其然，发现图片与博客被解析到了同级文件夹中。于是正确的使用方法是

```markdown
![](1.png)
```

虽然很遗憾的是编辑器的预览里面看不见这玩意。

当然使用hexo独有的插入图片的语法也是一样，需要使用相同的技巧。

当然在我目前的3.0版本这两种语法的效果是一样的...

## 居中显示

如果一个图片比较小的话，在markdown里面直接插入是很难看的。

但是markdown支持html语法。于是我们可以把`![插件错误](1.png)`改为

```markdown
<div align=center>
![插件错误](1.png)
</div>
```

效果如下

![1.png](./images/01.webp)

---

![1.png](./images/01.webp)

当然我现在使用的编辑器并不能预览会把命令解析为文字，但在hexo中亲测可用。

---

编辑器中，我看见的预览是↓

![2.png](./images/02.webp)

那也是没办法的事嘛。md普通话和方言之间确实有所差异。

[一些小教程](/categories/一些小教程)

[hexo](/tags/hexo)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[8月 21, 2022

#### 逆向破解随手记前端实现自动化登录、对账全记录

前言现实中的朋友应该知道我之前实现了一个基于图片识别的自动对账程序。虽然大大减少了月初对账的工作量，但是客观上来看还是不够方便。今天吃的比较空，想要增加自动化登录、读账、转账功能。逆向客户端说实话难度](/archives/ni-xiang-po-jie-sui-shou-ji-qian-duan-shi-xian-zi-dong-hua-deng-lu--dui-zhang-quan-ji-lu)

[7月 29, 2022

#### 以python为例，如何系统级的使用脚本

由于工作性质，在公司一般使用windows办公编程。但是我在家里写各种小工具、玩具的时候又是使用macos+linux这个技术栈，因此我一般使用python作为shell、bat、command的替代](/archives/yi-python-wei-li--ru-he-xi-tong-ji-de-shi-yong-jiao-ben)

[1月 27, 2019

#### 如何重装系统](/archives/%E5%A6%82%E4%BD%95%E9%87%8D%E8%A3%85%E7%B3%BB%E7%BB%9F)

[下一篇

我踩过的c++的坑](/archives/%E6%88%91%E8%B8%A9%E8%BF%87%E7%9A%84c%E7%9A%84%E5%9D%91)
[上一篇

关于谷歌c++编程规范](/archives/%E5%85%B3%E4%BA%8E%E8%B0%B7%E6%AD%8Cc%E7%BC%96%E7%A8%8B%E8%A7%84%E8%8C%83)
