---
title: 音频隐写 MP3stego+wav隐写+题目
author: m3tar
blog_name: M3tar's Blog
blog_url: https://m3tar.github.io/
source_url: https://m3tar.github.io/2017/08/20/%E9%9F%B3%E9%A2%91%E9%9A%90%E5%86%99-MP3stego-wav%E9%9A%90%E5%86%99-%E9%A2%98%E7%9B%AE
published_at: '2017-08-20'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF-Misc
summary: 所谓高贵的灵魂，即对自己怀有敬畏之心摘要： 音频隐写，遇见的比较少，这里总结一下我遇见过的一些关于音频隐写的题目，以后遇见其他类型的，再进行补充。 这是最简单的那种 当年年少无知，也不知道很多厉害的姿势，就直接把歌曲输入了网易云，把歌手或者专辑找出来了，然后直接提交flag
license: 版权归原作者所有
content_hash: sha256:ade8134b44cd9460f2a64937f7c316daad8fd4eede1c4498d718fd20965c7b92
---

> **原文标题**：音频隐写 MP3stego+wav隐写+题目
> **作者 / 博客**：m3tar（[M3tar's Blog](https://m3tar.github.io/)）
> **原文链接**：<https://m3tar.github.io/2017/08/20/%E9%9F%B3%E9%A2%91%E9%9A%90%E5%86%99-MP3stego-wav%E9%9A%90%E5%86%99-%E9%A2%98%E7%9B%AE>
> **发布日期**：2017-08-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 所谓高贵的灵魂，即对自己怀有敬畏之心

**摘要：** 音频隐写，遇见的比较少，这里总结一下我遇见过的一些关于音频隐写的题目，以后遇见其他类型的，再进行补充。

## 这是**最简单**的那种

 　当年年少无知，也不知道很多厉害的姿势，就直接把歌曲输入了网易云，把歌手或者专辑找出来了，然后直接提交flag

## MP3stego

### 1.知识储备

关于MP3stego用法：<http://blog.csdn.net/sinat_38134380/article/details/69789665>

### 2.题目分析

1）下载MP3stego

2）将需要分析的mp3文件拖到Decode.exe所在的目录，如 下面的sycgeek-mp3.mp3

3） 开始运行cmd，进入有mp3stego的磁盘

![](./images/01.png)

4）-X是获取隐藏的东西 -P后面写密码

![](./images/02.png)

5）会在该目录下生成一个新的txt文档sycgeek-mp3.mp3.txt，打开

![](./images/03.png)

## wav隐写

### 1.知识储备

wav隐写-Audacity–silenteye

1）-打开wav文件，Audacity-效果-反向-播放

2）-Audacity-文件名-频谱图

3）-声道里面夹杂着莫斯密码，短的代表’.’,长的代表’-’

4）-Audacity-频谱图-attach-点击频谱-然后点击修改spectrogram setting，把8000改为48000

5）-电话音分析（<http://dialabc.com/sound/detect/）>

### 2.相关资源

这里再贴上两个有关的wav题目隐写的做法：

<http://www.sohu.com/a/116298237_468673>

<http://www.hackdig.com/08/hack-38263.htm>

### 3.题目分析

下面写一个我自己遇见的关于wav题目的隐写姿势

链接: <https://pan.baidu.com/s/1eS7s8iY>
密码: 53dv

分析此题：首先把这个题扔到Audacity里面，因为很容易就能听出来他有问题，就考虑看一下频谱图（当然还可以看音频轨道、效果、高音、音频波形），考虑是不是数字隐藏。这个题，把中间的灰色的放大放大，放大

![](./images/04.webp)

emmm ，经过百度，这里有很多种加密，除了上面列举的根据波形图的0 1 加密，摩斯电码加密，我自己在做这个题的时候，还考虑了粗细会不会是表示0 1，还有条形码，经过放大，然后画下来，笔头是个好东西，

![](./images/05.webp)

这是个密码呀~，嘻嘻嘻，很简单了吧，猪圈密码。最后还要考虑一下密码的大小写哦~ 真是个磨人的小妖精~

Flag: D0g3{ahhhhhhhhh}
