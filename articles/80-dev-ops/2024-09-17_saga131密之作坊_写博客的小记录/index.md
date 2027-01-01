---
title: 写博客的小记录
author: saga131密之作坊
blog_name: saga131密之作坊
blog_url: https://saga131.github.io/
source_url: https://saga131.github.io/2024/09/17/%E5%86%99%E5%8D%9A%E5%AE%A2%E7%9A%84%E5%B0%8F%E8%AE%B0%E5%BD%95
published_at: '2024-09-17'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 记录写博客遇到的小弯路（2024/11/12更新）
license: 版权归原作者所有
content_hash: sha256:471d19f42628c1709b71993e1cdbc61986d436ba4552ef54dfe836954b4b0d29
---

> **原文标题**：写博客的小记录
> **作者 / 博客**：saga131密之作坊（[saga131密之作坊](https://saga131.github.io/)）
> **原文链接**：<https://saga131.github.io/2024/09/17/%E5%86%99%E5%8D%9A%E5%AE%A2%E7%9A%84%E5%B0%8F%E8%AE%B0%E5%BD%95>
> **发布日期**：2024-09-17 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录写博客遇到的小弯路（2024/11/12更新）

- ### 已解决

#### 一、公式渲染问题

按照这篇[这次彻底解决在Hexo中渲染MathJax数学公式出现的问题！！！_uninstall hexo-renderer-marked失败-CSDN博客](https://blog.csdn.net/qq_44846324/article/details/114582328)

换了渲染器还是有些公式没显示出来，像下面第二个这样

$a*x+b*y=gcd(a,b)$

用F12查看源码后，了解到有可能是星号的问题，两个星号一起就是斜体的markdown语法了，冲突了，便把星号删去，问题解决

觉得这样不太好理解，便用`·`点乘来代表乘号

- ### 待解决

#### 一、图床

在gitee搭的图床，但是github博客上显示不出来

![image-20240917195513247](https://gitee.com/saga131/mypic/raw/master/img/image-20240917195513247.png)

#### 二、无序列表后面自动加上了::before

- 111

---

## 2024/11/12更新

待解决事项中已解决：

#### 一、图床

放弃了图床，根据这篇文章[hexo博客中插入图片失败——解决思路及个人最终解决办法_hexo 文章插入图片失败-CSDN博客](https://blog.csdn.net/m0_43401436/article/details/107191688)，把问题解决了

![pic3](./images/01.webp)

其中还遇到一个独特的报错，我喜欢用

![pic4](./images/02.webp)

这个截图后直接复制到md中，但是它截图文件名长这样`\image-20241112172038202.png`，其中有短横杠，导致本地看不了图片，把短横杠删去就可以了

记得上传先`hexo clean + hexo g`一下，不然图片还是加载不出来

- 如果上传后，查看网页还是没有变化的

删除浏览器记录和缓存

![image-20241112173828139](./images/03.webp)

- 记录一下操作，方便自己回忆

截图，然后保存到桌面，修改图片名字pic+数字

拖到文档md中，删去括号中的前面地址还有斜杠，只留图片名字

![pic6](./images/04.webp)

文章写好后，在博客根目录的cmd中执行一下命令

```cmd
hexo clean
hexo g
hexo s
hexo d
```

然后清除浏览器的缓存

最后访问<saga131.github.io>

#### 二、数学公式

![3e4a22a5772cbda96ea11db9f781725d](./images/05.webp)

形如这样，特定\begin{xxx}识别不出来

解决方法

<https://zhuanlan.zhihu.com/p/108766968>

然后一位师傅教 点乘可以用 `\cbot`

### 未来可能添加的功能

一、评论区

---

更新于2025-4-27

评论区早已搞好

今天讲一下代码块或者任意模块配色调节

首先到你的博客，F12后

![image-20250427114937686](https://gitee.com/saga131/mypic/raw/master/img/image-20250427114937686.png)

点击代码块，看样式，其中background就是决定背景色的，可以修改，页面随着你的修改也会发生改变（前端改数值同理）

挑一个你喜欢的颜色，记住

到主题存放的文件夹中

我的是`\themes\yilia-plus\source-src\css`

用vs或其他软件打开

在里面修改就行

对比一下

修改前

![image-20250427115301845](https://gitee.com/saga131/mypic/raw/master/img/image-20250427115301845.png)

预计修改后

![image-20250427114903344](https://gitee.com/saga131/mypic/raw/master/img/image-20250427114903344.png)

精确定位到是哪个css文件

![image-20250427151108678](https://gitee.com/saga131/mypic/raw/master/img/image-20250427151108678.png)

![image-20250427151134799](https://gitee.com/saga131/mypic/raw/master/img/image-20250427151134799.png)

我所需要修改的都在highlight.css上
