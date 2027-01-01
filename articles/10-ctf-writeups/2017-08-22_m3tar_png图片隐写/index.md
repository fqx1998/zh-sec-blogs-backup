---
title: png图片隐写
author: m3tar
blog_name: M3tar's Blog
blog_url: https://m3tar.github.io/
source_url: https://m3tar.github.io/2017/08/22/1
published_at: '2017-08-22'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF-Misc
summary: 前尘隔海，古屋不再。 这是之前做一道图片隐写题目学到的东西，补充一下之前的写图片隐写术。 考察内容1.LSB隐写 2.图片修复
license: 版权归原作者所有
content_hash: sha256:1f4de9ad0e57d96b7b76ded11e298214ba8e00f1256fe2b41e87b6052cc4f1f8
---

> **原文标题**：png图片隐写
> **作者 / 博客**：m3tar（[M3tar's Blog](https://m3tar.github.io/)）
> **原文链接**：<https://m3tar.github.io/2017/08/22/1>
> **发布日期**：2017-08-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 前尘隔海，古屋不再。

  这是之前做一道图片隐写题目学到的东西，补充一下之前的写图片隐写术。

## 考察内容

1.LSB隐写

2.图片修复

题目图片

![](./images/01.webp)

## 知识储备

扔一下相关学习的网站：

世安杯-LSB隐写-png：<http://blog.csdn.net/fuzz_nancheng/article/details/53384353?locationNum=4&fps=1>

CTF之隐写：
<http://www.jianshu.com/p/02fdd5edd9fc>

隐写术总结：
<http://bobao.360.cn/learning/detail/243.html>

stegsolve的用法：
Stegsolve——Analyse——Frame Browser。浏览每个颜色通道的每一位，看是否隐藏了二维码
（二维码在线解码：<http://tool.chinaz.com/qrcode/）>

Stegsolve——Analyse——Data Extract。这个是使用ASCII隐写的时候可以查看的。

Stegsolve——Analyse——file format。查看文件格式，结合IDAT结构是否异常，结合编程。

Stegsolve——Analyse——frame browser。可以查看GIF文件每一帧的图片。

Stegsolve——Analyse——image combiner双图分析

### LSB隐写

  这个题学到很多知识。简述一下，先看到提示，最低最低位，最开始跑偏了，想成了图片缺失，在最低位出现flag，后来改了像素，变成了另外一张图片，（当时的启发由于这个网站：<http://www.jianshu.com/p/02fdd5edd9fc）> 后来出现的图片出现了类似像素的东西，就很丑，，然后也不会了，再看一下，是一个png图片，考虑扔进stegsolve看一下，最低位，

![](./images/02.webp)

![](./images/03.png)

隐约间看到了key:paaaasword LSB

  哎呦喂，以为出来了，看到hint，秘密之所以是秘密，因为秘密需要秘密去探寻，就考虑里面怕是有txt，LSB隐写，喜极而泣的在kali里面搞啊搞（搞的方法是：使用一个github上一个工具来处理-cloacked-pixel(具体用法见<https://github.com/cyberinc/cloacked-pixel)。>

  我在kali下进行测试的。先将文件解压，并将png文件放进去，在命令行下进入到该文件夹。），密码试了7次（可能不止，还有自己输错的），最后密码是 ： paaaasword
大概是在kali里面这样的情况：

![](./images/04.webp)

  然后使用命令python lsb.py extract misc2.png 111.txt paaaassword
可以得到隐写的文件111.txt。

ps:extract指的是提取
misc2.png指的是导入文件名
111.txt指的是导出文件名
paaaasword指的是密码（此处根据提示猜测）

  当然，我天真的以为，txt里面就是我心心念念的flag，打开，试了的所有txt都是乱码，

![](./images/05.webp)

### 图片修复

我猜里面还有一个图片，winhex打开，看一下文件头，

![](./images/06.png)

  啧，和这个png很像嘛，百度一下文件头，<http://www.jianshu.com/p/02fdd5edd9fc>
文件怕是损坏了，修复出来，编辑——粘贴字节8，

![](./images/07.png)

改后缀，png，看到曙光了，是个二维码，

![](./images/08.webp)

  哇，兴奋的搓手手，赶紧在线解密，

![](./images/09.webp)

 ，啥，识别不出来，用手机，还是识别不出来，哇，对比一下正常的二维码，定位点呢，定位点不对啊。搞到ps里面，emmm，截图成四块，第四块好像有一个反向，再拼起来，扫一下，终于对了。

![](./images/10.webp)

　做出来之后的我

![](./images/11.webp)

 本来还想打爆出题人，但是现在已经没有力气了。不过真的学到很多，嘻嘻嘻~
