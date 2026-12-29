---
title: SICTF2024个人解题报告
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/02/23/SICTF2024%E4%B8%AA%E4%BA%BA%E8%A7%A3%E9%A2%98%E6%8A%A5%E5%91%8A
published_at: '2024-02-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 解题报告
summary: SICTF2024个人解题报告[签到]Baby_C++就在flag数组里。 Ez_pyc简单代码阅读，发现是个数独，井号空下，0为要填的，解密得： 2456835127469673891564192578837194925486324875196156342796214853
  python转16进制直接运行即可。 （好...
license: 版权归原作者所有
content_hash: sha256:7fba4e3be1d0e22631dc7e423b922b6a4db0b32e75ae893a295061e92a793796
---

> **原文标题**：SICTF2024个人解题报告
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/02/23/SICTF2024%E4%B8%AA%E4%BA%BA%E8%A7%A3%E9%A2%98%E6%8A%A5%E5%91%8A>
> **发布日期**：2024-02-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## [签到]Baby_C++

就在flag数组里。

## Ez_pyc

简单代码阅读，发现是个数独，井号空下，0为要填的，解密得：

2456835127469673891564192578837194925486324875196156342796214853

python转16进制直接运行即可。

（好像后来附件换了，结果附件MD5估计是错的…

## ArtBreaker

IDA的Graph最大尺寸开成99999，转为图形界面即可。

## SweetTofu

动调，发现函数sub_55633523BB00，尝试解密。

```python
enc=[0x00,0x0A,0x07,0x01,0x1D,0x3F,0x09,0x13,0x39,0x07,0x08,0x02,0x39,0x2F,0x39,0x21,0x09,0x02,0x41,0x15,0x39,0x25,0x14,0x03,0x07,0x12,0x0F,0x09,0x08,0x47,0x22,0x09,0x08,0x41,0x12,0x39,0x04,0x03,0x39,0x15,0x03,0x14,0x0F,0x09,0x13,0x15,0x47,0x1B]
for i in range(len(enc)):
    print(chr(enc[i]^0x66),end='')
```

## Game

修改配置文件.ldtk，格式为json。看到4关的明明分别为Level_0~3，找到Entities属性，把IronWall Water Tree都改成fuck，然后Home元素周围3个相邻改为IronWall，这样程序无法识别fuck，全场除了Home周围都为空。

玩完之后给个win.png

## [签到]Vigenere

<https://www.guballa.de/vigenere-solver> 一把梭

## 日志分析2

看到access.log.1中从第20行开始一大堆POST请求就知道10.11.35.95为攻击主机，方式为暴力破解。从2199行开始出现各种SQL语句，怀疑为sqlmap，搜索字符串可得sqlmap 1.2.4.18。在22238行出现antSword/v2.1字样，即为蚁剑。

SICTF{10.11.35.95|暴力破解|sqlmap|1.2.4.18|蚁剑|2.1}

## 真的签到

把摩天轮截出来单独识图搜索，SICTF{广东省_珠海市_斗门区_大信新都汇}

发现这个：<https://www.xiaohongshu.com/explore/633a9da2000000001d00ebcb>

## 树木的压迫

把圈出来的部分截出来，百度识图，找到：SICTF{四川省_达州市_通川区_凤凰大道376号_达州市体育中心}

## [签到]OSINT签到

百度识图可得红城湖公园
