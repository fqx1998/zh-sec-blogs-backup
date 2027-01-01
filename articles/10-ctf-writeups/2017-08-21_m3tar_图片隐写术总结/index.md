---
title: 图片隐写术总结
author: m3tar
blog_name: M3tar's Blog
blog_url: https://m3tar.github.io/
source_url: https://m3tar.github.io/2017/08/21/1
published_at: '2017-08-21'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF-Misc
summary: 大鹏一日同风起，扶摇直上九万里一直比较喜欢做杂项（虽然还是很垃圾），就感觉很有意思。总结了一些关于图片隐写的姿势，一起学习~ 1.另存为图片 （还有直接看文件信息，可能就在文件信息里面） 2.改后缀 zip / rar /txt
license: 版权归原作者所有
content_hash: sha256:3c30bf6880a6cbf59e26602d9330a2d33abf802acec837fbdae3b1926ec86063
---

> **原文标题**：图片隐写术总结
> **作者 / 博客**：m3tar（[M3tar's Blog](https://m3tar.github.io/)）
> **原文链接**：<https://m3tar.github.io/2017/08/21/1>
> **发布日期**：2017-08-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 大鹏一日同风起，扶摇直上九万里

一直比较喜欢做杂项（虽然还是很垃圾），就感觉很有意思。总结了一些关于图片隐写的姿势，一起学习~

1.另存为图片 （还有直接看文件信息，可能就在文件信息里面）

2.改后缀 zip / rar /txt

3.扔winhex 这里要看文件头和文件结束的位置
 Jpg文件头：FFD8FF，结尾都是FF D9
 gif的开头是GIF8（47494638）
 PNG (png)，文件头：89504E47
 ZIP Archive (zip)，文件头：504B0304
 RAR Archive (rar)，文件头：52617221
 ……
 这是一些文件头标志的网站：<http://www.cnblogs.com/mq0036/p/3912355.html>

4.修复文件

5.分离图片：扔binwalk

#binwalk 2.jpg
 找到偏移位置

#dd if=2.jpg of=1.jpg skip=偏移位置 bs=1

if是指定输入文件，of是指定输出文件，
 skip是指定从输入文件开头跳过XXX(140147)个块后再开始复制，
 bs设置每次读写块的大小为1字节 。

还可以使用foremost

分离命令： #foremost 2.jpg 他会分离之后自己储存到一个ouput的文件夹，里面就有出现的分离图片

6.谷歌识图，百度识图

7.png图片

①可能还会有图片要拉长一些

②看低位（stegsolve）

8.base 64 转化成为图片

<http://www.tuicool.com/articles/VviyAfY> CTF图片隐写术
<http://www.jianshu.com/p/02fdd5edd9fc> CTF隐写总结 （有png相关题目）
