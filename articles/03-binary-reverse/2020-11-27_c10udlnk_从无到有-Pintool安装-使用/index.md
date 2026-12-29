---
title: 【从无到有】Pintool安装&使用
author: c10udlnk
blog_name: c10udlnk' Blog
blog_url: https://c10udlnk.top/
source_url: https://c10udlnk.top/p/toolsOf-Pintool
published_at: '2020-11-27'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- Reverse
- zero2one/入门
summary: 【从无到有】Pintool安装&使用
license: 版权归原作者所有
content_hash: sha256:2ef1bce0b37323e6443ad17ef62f86108d93cf375a4dcf74c2760d0294add256
---

> **原文标题**：【从无到有】Pintool安装&使用
> **作者 / 博客**：c10udlnk（[c10udlnk' Blog](https://c10udlnk.top/)）
> **原文链接**：<https://c10udlnk.top/p/toolsOf-Pintool>
> **发布日期**：2020-11-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

是一套完整的Pintool入门流程，之前说坑多没装上是因为用的还只是wsl+没有虚拟机，现在（折腾完wsl2+装了vmware以后）终于可以用上Pintool了！

亲测`wsl2`和`Kali-linux 2020.2`都能成功（且步骤相同

> Pintool工具：[wagiro/pintool: This tool can be useful for solving some reversing challenges in CTFs events.](https://github.com/wagiro/pintool)
>
> bilud Pin部分参考：[Erro at the execution](https://github.com/wagiro/pintool/issues/2)

# 原始文件下载

## Pintool

在[Pintool工具](https://github.com/wagiro/pintool)处下载代码（`pintool-master`；其实有用的只有`pintool.py`这一个文件，其他都是例子）。

![](./images/01.webp)

## Pin

在[Pin官网的下载页面](https://software.intel.com/content/www/us/en/develop/articles/pin-a-binary-instrumentation-tool-downloads.html)下载Linux栏的Pin最新版并解压，可以把文件夹名改短一点（`pin-3.17-gcc-linux`）。

![](./images/02.webp)

# Build Pin

将`pin-3.17-gcc-linux`放入`pintool-master`中，即：

![](./images/03.webp)

然后把终端cd到`pin-3.17-gcc-linux`下以后，输入：

```bash
cd source/tools/ManualExamples
make obj-intel64/inscount0.so
make obj-ia32/inscount0.so TARGET=ia32
```

可以在`pin-3.17-gcc-linux/source/tools/ManualExamples`目录下看到：

![](./images/04.webp)

build完成。

# 修改配置

回到`pintool-master`下，按README修改`pintool.py`。

```python
PIN = "./pin-3.17-gcc-linux/pin"
INSCOUNT32 = "./pin-3.17-gcc-linux/source/tools/ManualExamples/obj-ia32/inscount0.so"
INSCOUNT64 = "./pin-3.17-gcc-linux/source/tools/ManualExamples/obj-intel64/inscount0.so"
```

然后就可以愉快地插桩啦~

# 使用

项目README里的帮助（mark一下）：

![](./images/05.webp)

日常使用的话就可以把二进制文件拖进`pintool-master`中，然后在此打开终端输入命令（如`python pintool.py -a 64 -c 1,2,3 -b {_} -l 25 -d "=> 300" -s - vm`）即可。
