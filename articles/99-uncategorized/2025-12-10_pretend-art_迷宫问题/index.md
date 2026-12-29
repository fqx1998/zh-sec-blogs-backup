---
title: 迷宫问题
author: pretend-art
blog_name: Pretend | 虚实之间 = Hexo
blog_url: https://pretend-art.github.io/
source_url: https://pretend-art.github.io/2025/12/10/%E8%BF%B7%E5%AE%AB%E9%97%AE%E9%A2%98
published_at: '2025-12-10'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 学习及生活笔记
summary: ','
license: 版权归原作者所有
content_hash: sha256:901ed6d8b6ffa58d952e0fbfd35bdfb310c5efe831cba3e7b6fc20c95531f1d6
---

> **原文标题**：迷宫问题
> **作者 / 博客**：pretend-art（[Pretend | 虚实之间 = Hexo](https://pretend-art.github.io/)）
> **原文链接**：<https://pretend-art.github.io/2025/12/10/%E8%BF%B7%E5%AE%AB%E9%97%AE%E9%A2%98>
> **发布日期**：2025-12-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

迷宫问题有以下特点：

- 在内存中布置一张地图
- 将用户输入限制在少数几个字符范围内
- 一般只有一个迷宫入口和一个迷宫出口

布置的地图可以由可显字符（比如 `#` 和 `*` ）组合而成（这非常明显，查看字符串基本就知道这是个迷宫题了），也可以单纯用不可显的十六进制值进行表示。可以将地图直接组成一条非常长的字符串，或是一行行分开布置。如果是一行行分开布置的话，因为迷宫一般都会比较大，所以用于按行（注意，布置并非按顺序布置，每行都对应一个具体的行号，你需要确定行号才能还原迷宫地图）布置迷宫的函数会明显重复多次。

而被限制的字符通常会是一些方便记忆的组合（不是也没办法），比如 `w/s/a/d, h/j/k/l, l/r/u/d` 这样的类似组合。当然各个键具体的操作需要经过分析判断 (像那种只用一条字符串表示迷宫的，就可以用 `t` 键表示向右移动 `12` 个字符这样). 对于二维的地图，一般作者都会设置一个 `X坐标` 和一个 `Y坐标` 用于保存当前位置。我们也可以根据这个特点来入手分析.

一般情况下，迷宫是只有 1 个入口和 1 个出口，像入口在最左上角 (0, 0) 位置，而而出口在最右下角 `(max_X, max_Y)` 处。但也有可能是出口在迷宫的正中心，用一个 `Y` 字符表示等等。解答迷宫题的条件也是需要根据具体情况判断的.

当然迷宫的走法可能不止 1 条，也有情况是有多条走法，但是要求某一个走法比如说代价最小。那么这就可以变相为一个算法问题.

接下来以一道题进行示例，该题对地图按行乱序布置，使用的字符是 `#` 和 `*`

![37](./images/01.webp)

由于地图字符串，从上往下并非是按顺序的，因此我们需要回到 IDA 生成的伪 C 代码，获取行号并重新排序组合起来.

最后得到的完整地图如下:

![38](./images/02.webp)

再来看迷宫移动所需要的字符:

![39](./images/03.webp)

这里我们知道，可以使用的字符有 `L/R/U/D` , 分别对应于 `左/右/上/下` .

再往下看

![40](./images/04.webp)

通过调试是可以知道，这里其实是每次在用户输入 `L/R/U/D` 后，先打印一次你的输入，然后打印对应的 `X/Y坐标` 。而最后的判定成功的条件，就是当 `pos_x == 89 && pos_y == 28` . 那么我们就可以根据上述信息，获得走出迷宫的路径.

![41](./images/05.webp)

最后得到的迷宫路径就是

```ebnf
RDDRRRRRRRRRRRRRRRRRRDDDDDDDDDDRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRUUUUUULLLLLLLLLDDRRRRRRDDLLLLLLLLLLLLLUURRRUUUUURRRRRRRRRRRRRRRRRRRRRRRRRRDDDDDDDDDDDDDDDRRRRRRRRRRRRRRRRUUUUUUUUUUUUULLLLLLLUUUURRRRRRRRRRRRDDDDDDDDDDDDDDDDDDDLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLUUUURRRRRRRRRRRRRRRRRRRRRDRRRRRRRRRRRRRRUUULLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLDDDDDRRRRRUUURRRRDDDDDLLLLLLLLLDDDDRRRRRRRRRRUUURRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRDDDDDDRRRRRRRRRRRRRRRRRRRRRRRRRRRR
```

[学习及生活笔记](/tags/%E5%AD%A6%E4%B9%A0%E5%8F%8A%E7%94%9F%E6%B4%BB%E7%AC%94%E8%AE%B0/)
