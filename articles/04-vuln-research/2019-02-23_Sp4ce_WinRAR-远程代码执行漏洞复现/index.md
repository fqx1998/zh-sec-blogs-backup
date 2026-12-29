---
title: WinRAR 远程代码执行漏洞复现
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/1951.html
published_at: '2019-02-23'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- VulRepro
summary: WinRAR系列任意代码执行漏洞(CVE-2018-20250、CVE-2018-20251、CVE-2018-20252与CVE-2018-20253)复现
license: 版权归原作者所有
content_hash: sha256:c117702298f9270a57f4a52ddd84e3fcb7c4530071131dd36afc879c81df06d0
---

> **原文标题**：WinRAR 远程代码执行漏洞复现
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/1951.html>
> **发布日期**：2019-02-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

WinRAR系列任意代码执行漏洞(CVE-2018-20250、CVE-2018-20251、CVE-2018-20252与CVE-2018-20253)复现

# 0x00 背景

WinRAR 作为最流行的解压缩软件，支持多种压缩格式的压缩和解压缩功能。今天，Check Point公司的安全研究员 Nadav Grossman 公开了他在 WinRAR 中发现的一系列漏洞。其中以 ACE 解压缩模块的远程代码执行漏洞（CVE-2018-20250）最具危害力。
WinRAR 为支持 ACE 压缩文件的解压缩功能，集成了一个具有 19 年历史的动态共享库 `unacev2.dll`。 而此共享库自 2006 年以来再未更新过，也未开启任何漏洞利用缓解技术。Nadav Grossman 在 unacev2.dll 中发现了一个目录穿越漏洞，成功利用此漏洞可导致远程代码执行或 NTLM hash 泄露。

# 0x02 漏洞影响

影响版本：

> WinRAR < 5.70 Beta 1
> Bandizip < = 6.2.0.0
> 好压(2345压缩) < = 5.9.8.10907
> 360压缩 < = 4.0.0.1170

# 0x03 复现

该漏洞的实现过程：首先新建一个任意文件，然后利用WinACE进行压缩，修改filename来实现目录穿越漏洞，可以将文件解压到任意目录中。

主要所需工具`WinACE`、`010Editor`。

## 3.1下载WinACE并安装，安装完成后新建一个文本文件，名字任意。

安装WinACE

![安装WinACE](./images/01.webp)

新建文本文件

![新建文本文件](./images/02.webp)

然后利用WinACE进行压缩。

![WinACE进行压缩](./images/03.webp)

然后我们下载acefile.py 脚本。

> 下载地址为:
> <https://github.com/droe/acefile/blob/master/acefile.py>

使用命令`python acefile.py --headers testfile.ace`来读取该文件头信息。

![读取该文件头信息](./images/04.webp)

根据漏洞的描述，问题是出现在filename中的。那主要就看下面的header吧。

用`010editor`打开该文件。

![](./images/05.webp)

需要看选中的部分。
对比acefile解析的结果，并明白各个段对应的内容。

![](./images/06.webp)

如果要修改`filename`，则需要修改上面标注这几处。第一处为`0x20EE(hdrcrc)`,第二处为`0x002B(hdrsize)`，第三处为`0x000C(filename的长度）`，以及最后一处为filename。

修改顺序是由后到前。

这里修改`filename`为`g:\g:\testsp4ce.txt`（**图中D盘因开启了防护软件被拦截了，下文中的d都为g盘**）

长度为`19`，对应的hex为`0x0013`

![](./images/07.webp)

然后修改`hdr_size`，长度为`50`，对应的hex为`0x0032`。

![](./images/08.webp)

接下来就是修改`hdr_crc`了，这里有一个取巧的方法。

我们再次运行命令`python acefile.py --headers testfile.ace`

程序中断并提示`CorruptedArchiveError: header CRC failed`和正确的`CRC`

![](./images/09.png)

最后改完如下

![](./images/10.webp)

再次查看，可以正常解析，并看到filename已经修改成功

![](./images/11.webp)

右键解压到`testfile\`

![](./images/12.webp)

即可在g盘看到解压出的`testsp4ce.txt`

![](./images/13.webp)

## 后记

经测试，winrar 5.4在解压恶意压缩包时，压缩包在任意目录均可解压触发，且右键的2个解压选项均可触发

![](./images/14.webp)

# 0x04 缓解措施

1. 升级WinRAR到5.70beta1
2. 删除解压软件下的`UNACEV2.DLL`

# 0x05 用到的文件

Github:<https://github.com/NS-Sp4ce/BlogFiles/tree/master/CVE-2018-20250>
