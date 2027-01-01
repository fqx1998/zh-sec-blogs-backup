---
title: DNS Courier
author: HuAmI
blog_name: HuAmI
blog_url: https://hua-m1.github.io/
source_url: https://hua-m1.github.io/2025/11/27/DNS%20Courier
published_at: '2025-11-27'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- Hexo Theme Redefine
- CTF
summary: Hexo Theme Redefine, Redefine Your Hexo Journey.
license: 版权归原作者所有
content_hash: sha256:7ac1bd04da4751ebc9f4aefe3da38101bcb957b93207e9fbda3d8c826e862a1c
---

> **原文标题**：DNS Courier
> **作者 / 博客**：HuAmI（[HuAmI](https://hua-m1.github.io/)）
> **原文链接**：<https://hua-m1.github.io/2025/11/27/DNS%20Courier>
> **发布日期**：2025-11-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*<from NSSCTF（CTF）>*

发现访问了多次奇怪的域名请求。

过滤这类请求（自行想办法过滤）

![img](./images/01.webp)

然后将这类流量包提取打包成另一个pcapng文件（如果嫌原来的流量包分析起来慢的话）

![img](./images/02.webp)

可以发现按时间顺序排序的第一个域名请求包含504B0304，那么可以联想到作者将压缩包元数据作为域名请求了。

然后我们自然而然想到提取这些数据还原压缩包。

但是这里足足有20万条流量包，也就是最少需要20万行的批处理，这里有人说用代码跑，但是并不建议，我们先提取数据。

因为已经过滤出了含有这些元数据的流量包，我们可以全选**（CTRL+A）**，进行提取。

然后按图示操作复制为文本。

![img](./images/03.webp)

以下就是得到的数据了，但是该怎么处理呢。

我试过了很多种编辑器，VSC，Sub，notepad++（但是都由于选中数量有限，同时行不对齐而加剧了更多的工作量）。。。。。最后我决定用010editor进行对数据的整理和提取。以下是我用010editor进行数据整理提取的过程。

![img](./images/04.webp)

OK足足有20多万行🙌

我们进行处理，这里010editor的方便之处就在于其可以对任意区的数据进行选中(删除。。。）操作。图示：

![img](./images/05.webp)

按住CRTL然后拖动鼠标进行选中特定区域，当然这里的数据不止需要选中这一点（这里只做演示），实际处理后的数据应该是这样。

![img](./images/06.png)

全选复制后可以重新新建一个空白页。

注意：这里是CTRL+SHIFT+V进行粘贴才会作为16进制数=数据被存储在左侧16进制数据段。

![img](./images/07.webp)

点击HEX，就可以看到。然后再保存为zip文件即可。发现是一个加密的压缩包。

![img](./images/08.webp)

接下来就到了吃💩环节,首先,这是一个明文攻击没问题,但不是png作为明文文件,而是pdf,有可能有人会想到未明文攻击,用bkcrack去爆破.

但最后还是爆破不出来.

我们一直有个疑惑:之前提取的压缩包元数据的整合,最后一行并没有用到,谁能想到那是pdf文件md5值.

![img](./images/09.png)

正确思路是根据md5值通过搜索引擎找到原文件…….

![img](./images/10.webp)

这里我访问的第一个平台网址来查询md5

![img](./images/11.webp)

发现和加密压缩包中的一致.

![img](./images/12.webp)

![img](./images/13.webp)

最后还是GOOGLE搜索引擎才拿到了md5一致的原文件.

之后就是熟悉的配方熟悉的味道了.

原文件压缩成压缩包进行明文攻击.

![img](./images/14.webp)

![img](./images/15.webp)

然后我们得到明文攻击后的加密压缩包的密码

![img](./images/16.webp)

然后是得到了一个二维码图片.

用这个网站工具:[QRazyBox - QR Code Analysis and Recovery Toolkit](https://merri.cx/qrazybox/)

![img](./images/17.webp)

进行操作,具体功能ai获取

![img](./images/18.webp)

extract一下得到flag. ***OVER***

(●’◡’●)
