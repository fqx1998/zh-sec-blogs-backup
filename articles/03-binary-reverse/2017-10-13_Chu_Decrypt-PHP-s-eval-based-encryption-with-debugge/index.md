---
title: Decrypt PHP's eval based encryption with debugger
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/decrypt-php-eval-based-encryption-with-debugger
published_at: '2017-10-13'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:42f4920c9827a6cd31124eccf6d4d3a34c4d92320267647dee8d8d804acecb78
---

> **原文标题**：Decrypt PHP's eval based encryption with debugger
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/decrypt-php-eval-based-encryption-with-debugger>
> **发布日期**：2017-10-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2017-10-13 16:05
更新时间: 2017-10-13 16:05

## 1. 概述

有很多 PHP 脚本的加密是通过把代码进行字符串混淆后放入到 `eval` 中执行实现的，如 phpjiami、weevely 等。

无论什么语言，对于此种加密的一个通用解法就是 hook 执行函数，以 PHP 为例，`eval` 最终调用的是底层的 `zend_compile_string`，只需要提取出调用它时传递的参数就可以实现解密。

hook 的可以通过很多方式实现，比如编写语言扩展、动态调试等。这里所介绍的就是通过动态调试的方法提取函数参数。

## 2. 原理

Zend 虚拟机启动时，会将 `compile_string` 赋值给 `zend_compile_string`：

![](./images/01.webp)

为了方便可直接将断点下到 `compile_string` 函数上，跟进它看下函数定义：

![](./images/02.webp)

参数 `source_string` 即为动态执行的代码，类型为 `zval`，`zval` 定义如下：

![](./images/03.webp)

所以在调试器中可以通过 `((*(zval *)source_string).value.str).val` 打印出代码。

龚老板文章中还有提到 phpjiami 在解密的过程中还会校验 `sapi_name`：

![](./images/04.webp)

在调试器环境下这些防护很容易搞定，直接对其赋值就好：

![](./images/05.webp)

## 3. 具体实现

具体实现的代码如下：

![](./images/06.webp)

封了个 Docker 镜像：[Docker Hub](https://hub.docker.com/r/h4ck/php-decrypt-eval/)

最终效果：

![](./images/07.webp)
