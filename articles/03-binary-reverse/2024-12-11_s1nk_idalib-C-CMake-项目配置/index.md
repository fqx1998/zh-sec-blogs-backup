---
title: idalib C++ CMake 项目配置
author: s1nk
blog_name: s1nk != sink
blog_url: https://blog.gaoyucan.site/
source_url: https://blog.gaoyucan.site/posts/idalib-c-cmake-%E9%A1%B9%E7%9B%AE%E9%85%8D%E7%BD%AE
published_at: '2024-12-11'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- IDA Pro
- 逆向工程
summary: IDA Pro 9.0 引入了 idalib 强化了 IDA Headless ，可以使用 C++ 和 Python 操作 IDA 自动化对二进制程序进行静态分析，刚好最近项目有批量处理文件的需求，而且 BinaryNinja
  试了一下来体验非常差劲，刚好体验一手。 官方SDK中提供的例子是基于Makefile的，但是...
license: 版权归原作者所有
content_hash: sha256:10f9350d38208173b1854de47e871e7d14f4e5986b6a3152d5b0953dfff1f742
---

> **原文标题**：idalib C++ CMake 项目配置
> **作者 / 博客**：s1nk（[s1nk != sink](https://blog.gaoyucan.site/)）
> **原文链接**：<https://blog.gaoyucan.site/posts/idalib-c-cmake-%E9%A1%B9%E7%9B%AE%E9%85%8D%E7%BD%AE>
> **发布日期**：2024-12-11 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

IDA Pro 9.0 引入了 idalib 强化了 IDA Headless ，可以使用 C++ 和 Python 操作 IDA 自动化对二进制程序进行静态分析，刚好最近项目有批量处理文件的需求，而且 BinaryNinja 试了一下来体验非常差劲，刚好体验一手。

官方SDK中提供的例子是基于Makefile的，但是我是 Jetbrains 家的🐶，我必须用 `CLion` 下面是一个 CMakeLists.txt 的例子。

```
cmake_minimum_required(VERSION 3.29)
project(idalib_test)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED True)

set(IDASDK "/Users/gaoyucan/Documents/idapro/idasdk90")
set(IDADIR "/Applications/IDA Professional 9.0.app/Contents/MacOS")

set(IDALIBLIB ${IDADIR}/libidalib.dylib)
set(IDALIB ${IDADIR}/libida.dylib)
set(IDAPROINCLUDE ${IDASDK}/include)

add_executable(idalib_test main.cpp)
target_link_libraries(idalib_test PRIVATE ${IDALIBLIB} ${IDALIB})
target_include_directories(idalib_test PRIVATE ${IDAPROINCLUDE})
target_compile_definitions(idalib_test PRIVATE __MAC__=1 __ARM__=1 __EA64__=1)
```
