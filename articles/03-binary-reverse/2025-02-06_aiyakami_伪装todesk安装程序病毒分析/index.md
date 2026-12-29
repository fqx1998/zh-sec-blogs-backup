---
title: 伪装todesk安装程序病毒分析
author: aiyakami
blog_name: Aiyakami的博客
blog_url: https://aiyakami.github.io/
source_url: https://aiyakami.github.io/2025/02/06/%E4%BC%AA%E8%A3%85todesk%E5%AE%89%E8%A3%85%E7%A8%8B%E5%BA%8F%E7%97%85%E6%AF%92%E5%88%86%E6%9E%90
published_at: '2025-02-06'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 该病毒为本地指令远控类病毒，主要用于盗窃WEB3加密货币 ​​ setup factory打包工具 ​​ 尝试安装到目录 ​​ 定位安装目录 ​​ 但是实际上执行的是安装目录下dev目录下的软件 ​​ 恶意逻辑位于crt.dll,根据以往经验可知其中一个文件会是加密的PE文件，推测是Prokectiodn.u6mg，下...
license: 版权归原作者所有
content_hash: sha256:a388b1c3cd2a4addde127248efd2b549b643a37458d07817b60ba9dc382ed608
---

> **原文标题**：伪装todesk安装程序病毒分析
> **作者 / 博客**：aiyakami（[Aiyakami的博客](https://aiyakami.github.io/)）
> **原文链接**：<https://aiyakami.github.io/2025/02/06/%E4%BC%AA%E8%A3%85todesk%E5%AE%89%E8%A3%85%E7%A8%8B%E5%BA%8F%E7%97%85%E6%AF%92%E5%88%86%E6%9E%90>
> **发布日期**：2025-02-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

该病毒为本地指令远控类病毒，主要用于盗窃WEB3加密货币

​

![](./images/01.webp)

​

setup factory打包工具

​

![](./images/02.webp)

​

尝试安装到目录

​

![](./images/03.webp)

​

定位安装目录

​

![](./images/04.webp)

​

但是实际上执行的是安装目录下dev目录下的软件

​

![](./images/05.webp)

​

恶意逻辑位于crt.dll,根据以往经验可知其中一个文件会是加密的PE文件，推测是Prokectiodn.u6mg，下createfile断点调试，直接运行无效，想起之前快捷方式的目标中有输入参数g5hc的环节，推测需要参数g5hc，格式为空格加在后面

​

![](./images/06.webp)

​

createfile无法断下，断下createfileW，显示

​

![](./images/07.webp)

​

并且是先加载Prgkectiodn.D6DD5，后加载Prgkectiodn.u6mg

​

![](./images/08.webp)

​

​

![](./images/09.webp)

​

在调用处的readfile下断点

​

![](./images/10.webp)

​

​

![](./images/11.webp)

​

跳转到加密数据读取的位置也就是当前eax处的位置，大小为43EE00，下内存断点判断解密，不过此处是一个一个解密的，此时不能一个断点就能使其解密完成，这里可以在尾部下一个写入断点，或者还原其解密算法

​

![](./images/12.webp)

​

定位到尾部7F380018+43EE00=7F7BEE18，使用命令dump 7F7BEE18追踪到结尾处

​

![](./images/13.webp)

​

结尾下写入断点，便解密完成了

​

![](./images/14.webp)

​

使用插件dump出这个PE文件

​

![](./images/15.webp)

​

dump出来的会被杀，还原一下

​

![](./images/16.webp)

​

dump出的文件信息

​

![](./images/17.webp)

​

存在三个导出函数供调用

​

![](./images/18.webp)

​

经分析恶意逻辑位于M78E27BDC3EF60E302EDD6DD505E10A2F22D17DD23AF703GYT导出函数中

​

![](./images/19.webp)

​

首先使用finger识别一下编译器生成的函数

​

![](./images/20.webp)

​

后续就可以分析其具体窃取加密货币的方法
