---
title: Bash History的使用技巧
author: blog
blog_name: Easton Man's Blog
blog_url: https://blog.eastonman.com/
source_url: https://blog.eastonman.com/posts/bash-history-tricks
published_at: '2021-06-10'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- bash
- linux
summary: Bash是常见的shell环境，大多数Linux发行版也都带有Bash，因此高效地利用history可以节省手动输入重复命令的时间。本文分享一下几个我自己使用的技巧和配置。
license: 版权归原作者所有
content_hash: sha256:31af0952615fc1e9746ec1234afb912353da57c22f96cba0f3db8c0a62f3b2d1
---

> **原文标题**：Bash History的使用技巧
> **作者 / 博客**：blog（[Easton Man's Blog](https://blog.eastonman.com/)）
> **原文链接**：<https://blog.eastonman.com/posts/bash-history-tricks>
> **发布日期**：2021-06-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Tools](/categories/tools/) · 2021-06-10 · zh

[#bash](/tags/bash/)[#linux](/tags/linux/) · 3 min

# written in 2021 — details may be outdated

![](./images/01.webp)

Bash是常见的shell环境，大多数Linux发行版也都带有Bash，因此高效地利用history可以节省手动输入重复命令的时间。本文分享一下几个我自己使用的技巧和配置。

### 搜索[#](#搜索)

这个技巧大家应该多少都知道，就是在输入界面按`Ctrl-R`就可以进行搜索了，返回的结果是最近一个匹配的命令，然后按回车就可以执行。

[![](./images/02.png)](/_astro/image.DJm_9ElN.png)

图 1: Ctrl-R

但是有的时候搜索结果只是与我想要的很相近，但又不完全一样，我希望能够在执行之前对命令做小的修改，那怎么办?其实此时按Esc就可以退出并且编辑。

还有一个方式是利用`:p`，`:p`在Bash中表示打印但不执行，因此如果我们想要查看某个前缀的命令，就可以使用`!prefix:p`来打印。

### HISTIGNORE[#](#histignore)

HISTIGNORE是一个环境变量，它指示Bash什么样的命令不要加入history中，例如这样的一个变量。

Terminal window

```shell
export HISTIGNORE='pwd:exit:fg:bg:top:clear:history:ls:uptime:df'
```

就可以把无意义的交互命令从history中去除了。如果你经常使用`ll`或者`la`这样的简写，那么把他们加入HISTIGNORE中或许是一个不错的选择。

### HISTCONTROL[#](#histcontrol)

HISTCONTROL也是一个环境变量，它有几个选择

- ignorespace：以空格开头的所有命令都不会加入history中
- ignoredups：重复的命令不会加入history中
- ignoreboth：打开以上的两个特性

通常一些发行版已经带有ignoredups的选项，如果你想要避免某些特定的命令计入history中，那么可以打开ignorespace选项。

### 并行的窗口之间的history问题[#](#并行的窗口之间的history问题)

这个问题相信很多同学也会有，在远程管理服务器的时候，通常为了某些监视任务或者耗时长的任务不阻塞人的操作，会使用各种窗口复用工具，比如`tmux`或者`screen`，那么由于Bash在关闭的时候才会将history写入`.bash_history`文件，那么大多数时候当我们关闭这些窗口以后就只有最后一个关闭的窗口的History被记录了下来。

我们可以使用

```
shopt -s histappend
```

来指示Bash讲history附加到原本的history上而不是覆盖。

### 使用!来执行history中的命令[#](#使用来执行history中的命令)

!可以用来执行命令，比如!10就是执行history中的第10条命令。当然也可以执行最近的第几条命令，比如!-3就是倒数第三条命令。

这里还可以结合`:p`使用，以避免直接执行带来的风险。

如果你一定要避免所有的风险，每次都希望检查命令再执行，而又不想输入`:p`，那么Bash还有一个选项可以做到这一点：`shopt -s histverify`。这个选项会使得所有用!执行的命令都需要按Enter键确认才会执行。

### 使用上一个命令的参数[#](#使用上一个命令的参数)

!$和!*分别会将上一个命令的最后一个参数和所有参数填补到这个位置，例如

Terminal window

```shell
$ mv list.txt items.txt$ vim !$vim items.txt$ cp !$ shopping.txtcp items.txt shopping.txt
```
