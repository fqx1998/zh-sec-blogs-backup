---
title: learning
author: D3v3n
blog_name: D3v3n's Blog
blog_url: https://d3v3nlxk.github.io/
source_url: https://d3v3nlxk.github.io/2024/06/13/learning
published_at: '2024-06-13'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- reverse
summary: 'Day11、PE文件(portable executable)EXE : 这是一个可执行文件 ​ 文件值属性：010F(H) ​ 加载基址：0x00400000 DLL : 这是一个动态链接库文件，EXE 文件在运行时会调用
  DLL 文件中的代码和资源 ​ 文件值属性：IMAGE_FILE_HEADER.Charact...'
license: 版权归原作者所有
content_hash: sha256:b0c44062ad5933457ad0fc230e5f5a35ac8dd74763f0240783b3b35103bebd95
---

> **原文标题**：learning
> **作者 / 博客**：D3v3n（[D3v3n's Blog](https://d3v3nlxk.github.io/)）
> **原文链接**：<https://d3v3nlxk.github.io/2024/06/13/learning>
> **发布日期**：2024-06-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Day1

### 1、PE文件(portable executable)

**EXE** : 这是一个可执行文件

​ 文件值属性：010F(H)

​ 加载基址：0x00400000

**DLL** : 这是一个动态链接库文件，EXE 文件在运行时会调用 DLL 文件中的代码和资源

​ 文件值属性：IMAGE_FILE_HEADER.Characteristics：210(H)

​ 加载基址：0x10000000

**加载过程**：调用`CreateProcess`启动，生产内核对象，分配4GB进程空间，系统加载器加载`dll`文件以及完成重定位, `IAT`, 接着创建进程的主线程，之后主线程为每个`DLL`调用`_DLLMainCRTStartup`函数，然后主线程根据 `EXE`是`GUI`（图形化）程序还是`CUI`（控制台）程序执行`MainCRTStartup`。
最后一步执行`WinMain`(或者main函数):
1、`ReadFile`读取文件头信息，判断是否是`PE`文件
2、获取映像总大小，申请可读可写可执行的内存全部填为0
3、获取区段信息，循环读取每一个区段内容，将`ReadFile`读取的数据映射到内存中
4、修复重定位
5、修复`IAT`
6、创建线程，线程回调指向`OEP`

### 2、基础知识
