---
title: patchelf 的几种用法
author: wjh
blog_name: WJH's Blog
blog_url: https://blog.wjhwjhn.com/
source_url: https://blog.wjhwjhn.com/posts/patchelf-%E7%9A%84%E5%87%A0%E7%A7%8D%E7%94%A8%E6%B3%95
published_at: '2021-11-27'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Pwn
- CTF
summary: 替换的必要性 在做题的时候能够保证本地的版本和远程一致非常重要，和远程一致可以保证不修改脚本也能进行攻击远程。不过还是要注意 libseccomp.so.2 这个文件，如果使用了这个文件来开保护沙箱，那么会在程序中创建各个堆块，这可能会导致远程和本地的堆空间的布局不一致。
license: 版权归原作者所有
content_hash: sha256:fe0a45f1fb7f10f7ffbe9afc83e2e3bfb2ce38478d3e6aa2839b1a8f94b3cbe7
---

> **原文标题**：patchelf 的几种用法
> **作者 / 博客**：wjh（[WJH's Blog](https://blog.wjhwjhn.com/)）
> **原文链接**：<https://blog.wjhwjhn.com/posts/patchelf-%E7%9A%84%E5%87%A0%E7%A7%8D%E7%94%A8%E6%B3%95>
> **发布日期**：2021-11-27 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2022-10-08，文中内容可能已过时。

## 替换的必要性

在做题的时候能够保证本地的版本和远程一致非常重要，和远程一致可以保证不修改脚本也能进行攻击远程。不过还是要注意 libseccomp.so.2 这个文件，如果使用了这个文件来开保护沙箱，那么会在程序中创建各个堆块，这可能会导致远程和本地的堆空间的布局不一致。

### 几种用法

根据 patchelf 的提示，应该具有以下几种功能

```
syntax: patchelf
  [--set-interpreter FILENAME]
  [--page-size SIZE]
  [--print-interpreter]
  [--print-soname]		Prints 'DT_SONAME' entry of .dynamic section. Raises an error if DT_SONAME doesn't exist
  [--set-soname SONAME]		Sets 'DT_SONAME' entry to SONAME.
  [--set-rpath RPATH]
  [--add-rpath RPATH]
  [--remove-rpath]
  [--shrink-rpath]
  [--allowed-rpath-prefixes PREFIXES]		With '--shrink-rpath', reject rpath entries not starting with the allowed prefix
  [--print-rpath]
  [--force-rpath]
  [--add-needed LIBRARY]
  [--remove-needed LIBRARY]
  [--replace-needed LIBRARY NEW_LIBRARY]
  [--print-needed]
  [--no-default-lib]
  [--clear-symbol-version SYMBOL]
  [--output FILE]
  [--debug]
  [--version]
  FILENAME...
```

#### 替换 libc 为 glibc-all-in-one 中的 libc

```
patchelf --set-interpreter libs目录下的ld文件 --set-rpath libs目录 文件名
```

#### 提示无法找到文件或者版本不正确

如果还有提示文件无法找到的

[![image.png](./images/01.webp)](/images/f12a0d49580253d2d58919f7b2f2abc4.png?size=large)

或者提示版本不正确

[![image.png](./images/02.webp)](/images/2f956a63052d66e951d0b226bef3dc91.png?size=large)

可以用以下命令来指定库的位置，并且会覆盖之前的位置

其中 lib/x86_64-linux-gnu/liblua5.3.so.5.3 为文件所在的位置

```
patchelf --add-needed lib/x86_64-linux-gnu/liblua5.3.so.5.3 pwn
```

#### 还原修改

还原以上的修改，可以用以下命令

```
patchelf --shrink-rpath pwn
```

#### 其他

待补充

### 注意

使用 patchelf 替换后源文件会被修改，所以需要注意备份文件。其次这个文件所指向的链接库位置如果在其他电脑上没有，那么就会运行错误。有些比赛可能题目拿来无法运行，可能就是因为出题人忘记还原 patchelf 的内容了。
