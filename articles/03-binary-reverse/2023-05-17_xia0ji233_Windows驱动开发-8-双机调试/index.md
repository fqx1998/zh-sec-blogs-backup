---
title: Windows驱动开发（8）——双机调试
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2023/05/17/driver8
published_at: '2023-05-17'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 今天还有学习一下双机调试。
license: 版权归原作者所有
content_hash: sha256:b4b22b8376909e54b10495f8f3f8b170bd913ddc4c15250812010e27a3553904
---

> **原文标题**：Windows驱动开发（8）——双机调试
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2023/05/17/driver8>
> **发布日期**：2023-05-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

今天还有学习一下双机调试。

## 环境准备

先添加一个串行端口，使用命名管道。

![](./images/01.webp)

然后开启虚拟机，运行命令

```sh
bcdedit /copy {current} /d "win10 x64 debug for windbg"
```

这个命令的意思是把当前启动项复制一份命名为 `win10 x64 debug for windbg`

然后再运行 msconfig，选择刚复制的一份启动项，打开高级选项，勾选调试，选择 COM1。

![](./images/02.webp)

然后重启之后就完事了，选择第三个选项即可。

这里用一下 VirtualDK 这个软件，非常好用，直接在虚拟机运行 target64 的 exe 文件，然后注意，**最重要的一点**：

- F8 选择禁用驱动签名
- F8 选择禁用驱动签名
- F8 选择禁用驱动签名

重要的事情说三遍，不然根本连不上，后面 Windbg 再慢慢学吧，今天因为这个环境搞了很久。

![](./images/03.webp)
