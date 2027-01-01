---
title: PHP扩展-扩展的生成和编译
author: Virink
blog_name: Index - Virink's Blog
blog_url: https://virink.github.io/
source_url: https://virink.github.io/2017/08/15/create_and_make_php_ext.html
published_at: '2017-08-15'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Virink
- 技术博客
- CTF
- Writeup
- 代码审计
- AUDIT
- php
summary: Virink的小站,记录杂文与分享一些技术文章
license: 版权归原作者所有
content_hash: sha256:0d642658217c62bcd186084c494019fa7401fc585e59739f16b3fc5e0d270627
---

> **原文标题**：PHP扩展-扩展的生成和编译
> **作者 / 博客**：Virink（[Index - Virink's Blog](https://virink.github.io/)）
> **原文链接**：<https://virink.github.io/2017/08/15/create_and_make_php_ext.html>
> **发布日期**：2017-08-15 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 说明

### PHP扩展有两种编译方式

1. 在编译PHP时直接将扩展编译进去
2. 扩展被编译成.so文件，在php.ini里配置加载路径

### 源码环境

先下载源码，可以通过`git clone`等，进入源码跟目录，进入插件目录

```
cd php-5.6.31
cd ext
```

## 0x01 创建PHP扩展

执行`ext_skel`命令生成扩展框架

```
./ext_skel --extname=demo
```

执行成功后会有一个操作步骤提示

> To use your new extension, you will have to execute the following steps:

1. $ cd ..
2. $ vi ext/demo/config.m4
3. $ ./buildconf
4. $ ./configure –[with|enable]-demo
5. $ make
6. $ ./sapi/cli/php -f ext/demo/demo
7. $ vi ext/demo/demo
8. $ make

这是源码编译的步骤

## 0x02 修改文件*config.m4*

重点看line10-18的代码，用于设置./configure时启用此扩展的命令选项，将其中line16和line18的dnl删掉，把dnl理解为注释符。

```
14 dnl Otherwise use enable:
15
16 dnl PHP_ARG_ENABLE(myfirstext, whether to enable myfirstext support,
17 dnl Make sure that the comment is aligned:
18 dnl [ --enable-myfirstext Enable myfirstext support])
19
20 if test "$PHP_MYFIRSTEXT" != "no"; then
21 dnl Write more examples of tests here...
```

## 0x03-1 编译PHP时直接将扩展编译进去

```
cd php-src/
./buildconf or ./buildconf --force
./configure –enable-demo
make
```

大概这样子就OK了，但是我没有这样编译过，一般用另一种方式的。同时也推荐用另一种方式

## 0x03-2 编译成.so文件 【推荐】

```
cd php-src/ext/demo
phpize
./configure –enable-demo
make
```

然后扩展就是成功编译，并且保存在`php-src/ext/demo/modules/demo.so`

## 0x04 加载扩展

在`php.ini`中，添加`extension=/path/demo.dll`或者`zend_extension=/path/demo.so`

根据不同的扩展类型选择不同的加载方式。
