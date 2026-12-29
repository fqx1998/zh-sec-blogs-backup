---
title: Windows驱动开发（2）——hello world
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2023/05/10/driver2
published_at: '2023-05-10'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 今天写一个驱动的hello world。
license: 版权归原作者所有
content_hash: sha256:470f2dfa43350329c1956ac06b46e54fb9203c0451f5130148aea93d5e7f485a
---

> **原文标题**：Windows驱动开发（2）——hello world
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2023/05/10/driver2>
> **发布日期**：2023-05-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

今天写一个驱动的hello world。

打印一下基本的信息吧就是，创建一个空项目，写一个驱动入口和一个卸载例程。

这里给一下用到的[工具](DriverTools.zip)，其中 VirtualKD-Redux 是github上下载的，用于关闭windows驱动签名验证的，这里建议直接再虚拟机里搞就好了。

## code

代码：

```c
#include<ntifs.h>
#define kprintf(format, ...) DbgPrintEx(DPFLTR_IHVDRIVER_ID, DPFLTR_ERROR_LEVEL, format, ##__VA_ARGS__)

void DriverUnload(PDRIVER_OBJECT pDriver) {
	kprintf(("Line %d:xia0ji233: unload success\n"),__LINE__);
}
NTSTATUS DriverEntry(
	_In_ PDRIVER_OBJECT DriverObject, _In_ PUNICODE_STRING RegistryPath
){
	DriverObject->DriverUnload = DriverUnload;
	kprintf(("RegistryPath = %S\n"), RegistryPath->Buffer);
	kprintf(("Line %d:xia0ji233: work success\n"), __LINE__);
	return 0;
}
```

这里我没有使用默认的 Kdprint 宏，而是用Q师傅给我的这个定义的宏去打印输出的，因为不知道为啥我的环境打印不出来这些语句。

然后使用驱动工具加载和卸载。

![](./images/01.webp)

也是能成功地捕获到调试信息了，这算迈出第一步了吧。
