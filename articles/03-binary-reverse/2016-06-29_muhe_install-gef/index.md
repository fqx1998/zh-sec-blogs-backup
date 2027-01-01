---
title: install gef
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2016/06/29/install-gef
published_at: '2016-06-29'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- gdb
summary: 0x00:gdb是linux下的调试利器，但无奈界面不太友好，所以需要一些辅助插件。
license: 版权归原作者所有
content_hash: sha256:21de45bdf501db15d76c08bb3301cd7b8d64e303297e62d353bf4e9ed8f847b3
---

> **原文标题**：install gef
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2016/06/29/install-gef>
> **发布日期**：2016-06-29 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 0x00:

gdb是linux下的调试利器，但无奈界面不太友好，所以需要一些辅助插件。

#### 0x01:

之前我一直使用的是pead,之前了解到还有个插件gef,因为gef支持多构架，而且heap的分析功能简直是CTF中的神器，所以决定装一波。

#### 0x02: 问题

在按照官方文档安装之后，一直提示有些模块无法加载，是因为一些依赖库没安装好

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/gef_instll/error.png)

#### 0x04:解决

```
# root at kali in ~ [3:35:23]
$ cd unicorn
# root at kali in ~/unicorn on git:master o [3:35:25]
$ ls
AUTHORS.TXT  config.mk    include        libunicorn.so.1  Makefile      README.md  uc.d
bindings     COPYING      LEAK_VALGRIND  list.c           make.sh       samples    uc.o
ChangeLog    CREDITS.TXT  libunicorn.a   list.d           pkgconfig.mk  tests      unicorn.pc
config.log   docs         libunicorn.so  list.o           qemu          uc.c
# root at kali in ~/unicorn on git:master o [3:35:25]
$ cd bindings
# root at kali in ~/unicorn/bindings on git:master o [3:35:27]
$ ls
const_generator.py  dotnet  go  haskell  java  Makefile  msvc  python  README  ruby
# root at kali in ~/unicorn/bindings on git:master o [3:35:28]
$ cd python
# root at kali in ~/unicorn/bindings/python on git:master o [3:35:34]
$ sudo python setup.py install
```

然后就顺利解决了

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/gef_instll/done.jpg)

#### 0x04:

安装的时候还是建议python3的版本，如果gdb不支持的话，那就只能重新编译了，多多关注gef项目的[讨论区](https://github.com/hugsy/gef/issues)
