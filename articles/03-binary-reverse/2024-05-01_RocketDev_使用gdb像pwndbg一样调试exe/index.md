---
title: 使用gdb像pwndbg一样调试exe
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2024/05/01/gdbInMsys
published_at: '2024-05-01'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- pwn
- Windows
- non-ctf
- tricks
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:32f17bf871143ab723102f184531ab401d797d0c756cfdfb8dba8c01e193b894
---

> **原文标题**：使用gdb像pwndbg一样调试exe
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2024/05/01/gdbInMsys>
> **发布日期**：2024-05-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Pwndbg很好用，可以检查地址，可以看代码等，那么如果能够在MSYS里装上的话，调试exe的体验不是飞起？
首先我就试了试MSYS上的gdb，但是不能用，一直在编译什么guile，不过其他衍生可以用，比如ucrt64

于是我就把Pwndbg的源码拉下来，尝试运行`setup.sh`，又出错了：它给`python.exe`加上了`3.11`，
那自然运行不了，于是我就把版本号去掉，就开始安装了。然后因为无法编译cffi模块又卡住了，
可是它用的是venv，外部依赖对它不起效，怎么办呢？我尝试下载模块源码，根据MSYS的patch编译，
还是不行。最后我把venv去掉了，让它找全局环境，仍然不行，考虑到估计下成功，`pie`之类的命令估计也用不了，
我就放弃了

类似Pwndbg，[gdb-dashboard](https://github.com/cyrus-and/gdb-dashboard)也是个显示很多信息的项目，于是我就按项目所说，
下载了gdbinit文件：

```iseeu
wget -P ~ https://github.com/cyrus-and/gdb-dashboard/raw/master/.gdbinit
pacman -S mingw-w64-ucrt-x86_64-python-pygments
```

然后又出bug了：

![锟斤拷烫烫烫](./images/01.webp)

怎么锟斤拷都出来了？？于是我就设置了gdb的选项`host-charset`, `target-charset`, `target-wide-charset`,
`charset`都为`UTF-8`，还是不行，看到有人说，gdb应该读取外部的LANG环境变量来决定编码，但在Windows平台，
还是要过一遍Windows-console，编码又变回了GBK，必须在运行gdb的时候手动把代码页设置为65001，于是我也跟着做了，
gdb显示no context，没办法，我只能将Windows全局设为了UTF-8，终于解决了问题

![configuration](./images/02.webp)

![sucess](./images/03.webp)
