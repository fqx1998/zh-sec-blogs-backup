---
title: Hello Hexo
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2024/07/23/hello-world
published_at: '2024-07-23'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- pwn
- non-ctf
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:c6323eb38b425ae1bc47d61f183c9e78a9d53816499408007123a811b9aef6aa
---

> **原文标题**：Hello Hexo
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2024/07/23/hello-world>
> **发布日期**：2024-07-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

从今天开始，我正式开始使用hexo来搭博客啦，之后我也会慢慢把wp搬过来

正值暑假，也是时候做点有意义的事了，搭个博客，方便自己看，也方便别人看

这里也罗列一些博客用到的开源项目，向他们表示感谢！

## 有关wp中exp的约定

除了最开始的几个新手赛的exp以外，其他的exp全都是按以下方式运行：

1. 运行`ipython`
2. 使用`%load xxx.py`加载exp
3. 运行`payload(lo)`来运行exp

关于`lo`有这样一些约定俗成的规律：

1. `lo == 0`: 打远程
2. `lo != 0`: 打本地的样本
3. `lo & 0b10`: 启动gdb附加调试器
4. `lo & 0b100`: 输入需要爆破的地址（一般是直接从gdb中拿，避免打本地时还需要反复爆破）

例子： `payload(1)`是不开gdb，直接打本地；`payload(2)`是启动gdb打本地；`payload(6)`是启动gdb打本地并输入本地偏移
（如果有相关代码）；使用`while payload(0): pass`可以一直打远程直到爆破成功

实操如下：

![example](./images/01.webp)

这种方法的优点是适合命令行熟练并且使用tmux + vim套件的人高效运行代码，而且遇到什么错误时，往往tube还没关闭，
可以很方便地使用`sh.recv()`来知晓剩下的错误信息（如果有），还可以跑一些python运算，如`hex(0x37 ^ 0x69)`等

缺点就是调试过程中出错需要自己close对象，如果忘记，那么退出ipython的时候就会有一堆的进程结束，此外，
门槛相较双击运行也稍高一番

## 致谢

[zthxxx/hexo-directory-category](https://github.com/zthxxx/hexo-directory-category): 自动通过路径为文章加分类的插件
[SVG Repo](https://www.svgrepo.com/): 网站favicon的素材
[EvanNotFound/hexo-theme-redefine](https://github.com/EvanNotFound/hexo-theme-redefine): 博客的主题
