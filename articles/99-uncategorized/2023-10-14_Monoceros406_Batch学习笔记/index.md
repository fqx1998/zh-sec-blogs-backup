---
title: Batch学习笔记
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/14/Batch%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0
published_at: '2023-10-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 其他
summary: Batch学习笔记 学习网站： https://zhuanlan.zhihu.com/p/415626343 https://www.cnblogs.com/yhlx/articles/2866854.html https://www.xiaohongshu.com/explore/6329a8320000000018...
license: 版权归原作者所有
content_hash: sha256:a621122f79703babcff9eada354c78ff5f7e20f03e08e73d1b7932debe7987b3
---

> **原文标题**：Batch学习笔记
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/14/Batch%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0>
> **发布日期**：2023-10-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 学习网站：
>
> - <https://zhuanlan.zhihu.com/p/415626343>
> - <https://www.cnblogs.com/yhlx/articles/2866854.html>
> - <https://www.xiaohongshu.com/explore/6329a832000000001801beab>
> - <https://www.xiaohongshu.com/explore/637dd69f000000001c005f85>
> - <https://blog.csdn.net/weixin_43165135/article/details/127575873>
> - <https://zhuanlan.zhihu.com/p/446337414>

## 注释

```bash
:: 注释
rem 注释
```

## echo

```bash
echo. #空行 同：echo, echo; echo+ echo[ echo] echo/ echo
echo off
echo on
echo #显示状态
@echo off #不显示本身
echo %变量%
```

## 局部变量

```bash
setlocal #局部变量
set 变量=...
endlocal
```

比较以下代码：

```bash
setlocal
set var=test & echo show %var% # 未执行完语句，显示空：show
endlocal
```

```bash
setlocal enabledelayedexpansion
set var=test & echo show !var!
endlocal # 显示：show test
```

## errorlevel

```bash
echo %errorlevel% # 默认为0，一般出错为1
```

## dir

```bash
dir /a #隐藏、系统文件
dir c: /a:d #当前 C 盘目录中目录
dir c: /a:-d#当前 C 盘目录中文件
dir c: /b/p #只文件名、分页
dir *.exe /s
```

## cd

```bash
cd /d d:sdk #同时更改盘符目录
```

## md

```
md ...
mkdir ...
```

## rd

```bash
rd ...#要求空目录
rd /s/q d:temp #文件夹、子文件夹、文件+安静模式
```

## del

```bash
del ...#不能隐藏、系统、只读
```
