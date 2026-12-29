---
title: 钓鱼样本的制作手段
author: aiyakami
blog_name: Aiyakami的博客
blog_url: https://aiyakami.github.io/
source_url: https://aiyakami.github.io/2025/05/09/%E9%92%93%E9%B1%BC%E6%A0%B7%E6%9C%AC%E7%9A%84%E5%88%B6%E4%BD%9C%E6%89%8B%E6%AE%B5output
published_at: '2025-05-09'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: 下面是成品的钓鱼样本，先分析分析与普通的快捷方式有什么不同 ​​ 值得注意的是，其目标一栏为灰色，并且指向的是explorer.exe，图标也是word文档的图标，大小有300多KB（远超原本快捷方式1kb的大小），即使打开文件所在位置，也是explorer的文件
  ​​ 但是实际点击运行，会运行隐藏的后门 ​​ 使用0...
license: 版权归原作者所有
content_hash: sha256:229b66014281fc7e0debf660a1358cdeaf2f5d1772fe9629c53403dba10a99c2
---

> **原文标题**：钓鱼样本的制作手段
> **作者 / 博客**：aiyakami（[Aiyakami的博客](https://aiyakami.github.io/)）
> **原文链接**：<https://aiyakami.github.io/2025/05/09/%E9%92%93%E9%B1%BC%E6%A0%B7%E6%9C%AC%E7%9A%84%E5%88%B6%E4%BD%9C%E6%89%8B%E6%AE%B5output>
> **发布日期**：2025-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

下面是成品的钓鱼样本，先分析分析与普通的快捷方式有什么不同

​

![](./images/01.webp)

​

值得注意的是，其目标一栏为灰色，并且指向的是explorer.exe，图标也是word文档的图标，大小有300多KB（远超原本快捷方式1kb的大小），即使打开文件所在位置，也是explorer的文件

​

![](./images/02.webp)

​

但是实际点击运行，会运行隐藏的后门

​

![](./images/03.webp)

​

使用010editor去看二进制，可以发现struct StringData COMMAND_LINE_ARGUMENTS处先填充了大量的20 00造成空白，最后才是接__MACOS\WPS.com

​

![](./images/04.webp)

​

后续测试发现struct StringData COMMAND_LINE_ARGUMENTS只要填充过大就可以造成目标一栏不可修改

​

![](./images/05.webp)

​

这里运用的特性其实是explorer.exe可以加命令行启动别的程序，比如explorer.exe 1.exe就会启动1.exe，然后中间填充大量的空白，使其看起来极具迷惑性

​

![](./images/06.webp)

​

然后是图标，实现下面的参数即可

​

![](./images/07.webp)

​

不过更改图片处的连接也需要改成这样才行

​

![](./images/08.webp)

​

此外还需要设置后台触发explorer.exe，原本直接点击这个快捷方式也会直接弹窗的

​

![](./images/09.webp)

​

需要设置下面的SW_SHOWMINNOACTIVE的值为7，就能使其后台运行

​

![](./images/10.webp)

​

最后还需要将sLinkFlags改成这种标识才能识别那个超长的参数运行

​

![](./images/11.webp)

​

最后是关于大小的问题，直接在二进制文件最后的结尾加一堆无关数据即可

​

![](./images/12.webp)

​

这样一个钓鱼样本就制作好了，后续搭配系统隐藏属性设置，将后门病毒所在的文件夹隐藏，然后打包成压缩包就能开启钓鱼了

​

![](./images/13.webp)

​
