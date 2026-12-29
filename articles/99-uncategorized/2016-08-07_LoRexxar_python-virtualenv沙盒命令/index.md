---
title: python virtualenv沙盒命令
author: LoRexxar
blog_name: LoRexxar's Blog
blog_url: https://lorexxar.cn/
source_url: https://lorexxar.cn/2016/08/07/python-virtualenv
published_at: '2016-08-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- LoRexxar
- hexo-blog
- python
- virtualenv
summary: 最近一直在写python的项目，突然用起了一个平时没接触过的virtualenv，是一个python环境的沙盒，在windows下有很多不同于linux的地方，稍微记录下
license: 版权归原作者所有
content_hash: sha256:274b060723c7b18af6510f106abaf4335b36737ddeb242e355a97a61a785ee93
---

> **原文标题**：python virtualenv沙盒命令
> **作者 / 博客**：LoRexxar（[LoRexxar's Blog](https://lorexxar.cn/)）
> **原文链接**：<https://lorexxar.cn/2016/08/07/python-virtualenv>
> **发布日期**：2016-08-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近一直在写python的项目，突然用起了一个平时没接触过的virtualenv，是一个python环境的沙盒，在windows下有很多不同于linux的地方，稍微记录下

# 首先有几篇不错的blog

<http://www.cnblogs.com/tk091/p/3700013.html>

<http://www.liaoxuefeng.com/wiki/0014316089557264a6b348958f449949df42a6d3a2e542c000/001432712108300322c61f256c74803b43bfd65c6f8d0d0000>

# 使用

首先是安装

```cmake
pip install virtualenv
```

然后是创建并打开目录，当然windows直接建就好了

```shell
$ mkdir myproject
$ cd myproject/
```

创建一个python沙箱环境，假设我们命名为venv，一般来说是项目名+venv

```routeros
$ virtualenv --no-site-packages venv
Using base prefix '/usr/local/.../Python.framework/Versions/3.4'
New python executable in venv/bin/python3.4
Also creating executable in venv/bin/python
Installing setuptools, pip, wheel...done.
```

进入该环境
1、linux下是这样的

```gradle
$ source venv/bin/activate
```

如果我们看到有venv前缀，说明已经进入了

在windows下不同，windows下没有source命令，所以需要直接打开进

```shell
$ cd venv/Scripts
$ ./activate
```

然后我们就进入了一个独立的python环境中，在这个环境下，我们还需要重新配置整个python的库

如果想要退出，使用

```elixir
$ deactivate
```
