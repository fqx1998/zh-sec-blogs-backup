---
title: 2024西湖论剑
author: Wh1teJ0ker
blog_name: Wh1teJ0kerのBlog
blog_url: https://wh1tej0ker.github.io/
source_url: https://wh1tej0ker.github.io/post/2024-west-lake-sword-discussion-zskx3a.html
published_at: '2024-08-26'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags: []
summary: Ladder@取证？Musc?
license: 版权归原作者所有
content_hash: sha256:466e3156a015f513270cab70d11ea97560aa6171ade291a7729e1f1551eaabd9
---

> **原文标题**：2024西湖论剑
> **作者 / 博客**：Wh1teJ0ker（[Wh1teJ0kerのBlog](https://wh1tej0ker.github.io/)）
> **原文链接**：<https://wh1tej0ker.github.io/post/2024-west-lake-sword-discussion-zskx3a.html>
> **发布日期**：2024-08-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

August 26, 2024 ·  ·

目录

# 2024西湖论剑

# 2024西湖论剑

## easy_rawraw

**考点：内存分析，密码提取**

重新对这道题剖析一下

本题的描述为easy raw! many passwords!

关键词为passwords

有端联想，可能存在的就是账户的密码，剪切板中是否存在密码，是否有密码的hash，以及一些可能的爆破操作

首先看一下账户的密码，有两种方法

第一种是PasswareKitForensic

​

![Zgcjdf7PslzYxia](./images/01.webp)

​

第二种是使用mimikatz

```shell
#确定镜像版本
vol.py -f rawraw.raw imageinfo
vol.py --plugins=./volatility/plugins/ -f rawraw.raw  --profile=Win7SP1x64 mimikatz
```

​

![bMwQquC2hcr5iax](./images/02.webp)

​

其次还存在一个密码

也有两种方法

第一种是010打开，搜索关键词检索我们可以发现

​

![aCFMNyxAcOGQep7](./images/03.png)

​

第二种我们检索一下剪切板内容

```shell
vol.py -f rawraw.raw --profile=Win7SP1x64 clipboard
vol.py -f rawraw.raw --profile=Win7SP1x64 clipboard -v  #查看详细内容
```

​

![FdwmvIgG2kbYhio](./images/04.webp)

​

​

![MJdNU1CocaFPOxS](./images/05.webp)

​

接着，继上面得到两个密码后，我们来搜索密码关键词

```shell
vol.py -f rawraw.raw --profile=Win7SP1x64 filescan | grep pass
```

​

![TY7WsbnJz6Lli1C](./images/06.webp)

​

发现存在一个压缩包

然后将其dump出来

```shell
vol.py -f rawraw.raw --profile=Win7SP1x64 dumpfiles -Q 0x000000003df8b650 -D ./
```

分离出一张图片，图片里有压缩包

```
root@DESKTOP-BESI31C:/home/wjy/tools/volatility-master# binwalk pass.png

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 510 x 133, 8-bit/color RGBA, non-interlaced
3185          0xC71           TIFF image data, big-endian, offset of first image directory: 8
9831          0x2667          Zip archive data, encrypted at least v2.0 to extract, compressed size: 1906, uncompressed size: 3299, name: pass.txt
11881         0x2E69          End of Zip archive, footer length: 49, comment: "Have a good New Year!!!!!!!"
```

然后根据这个提示很容易猜出秘密就是20240210，当然直接爆破也是很快的

于是得到了一个密码本

我们查看进程可以发现存在一个VeraCrypt.exe

​

![5XBzJ2vFIbu73ZD](./images/07.webp)

​

先使用`DasrIa456sAdmIn987`​去解压mysecretfile.rar

然后进行挂载，并使用pass.txt作为密码本去解密`das123admin321`​

在隐藏项目中发现一个data.xlsx，但也存在密码，我们使用第一个获取的`das123admin321`​

​

![tfXjoNUalyiwS64](./images/08.webp)

​

‍

[2024R3CTF](https://wh1tej0ker.github.io/post/2024r3ctf-5tkkp.html)
[2021陇剑杯](https://wh1tej0ker.github.io/post/2021-longjian-cup-zysabr.html)
