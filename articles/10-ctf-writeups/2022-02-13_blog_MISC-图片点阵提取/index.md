---
title: 【MISC】图片点阵提取
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2022/02/%E3%80%90misc%E3%80%91%E5%9B%BE%E7%89%87%E7%82%B9%E9%98%B5%E6%8F%90%E5%8F%96
published_at: '2022-02-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- MISC
- 图片
- 脚本
summary: 在打VNCTF2022的时候遇到这样一道题，图片直接放在文章肯能看不清，各位可以点开来仔细观看 放大来看 又是…
license: 版权归原作者所有
content_hash: sha256:2767a6a04ff8c0e92aba6376c74fc6b011a141c24522f04de6fc519ab114bf13
---

> **原文标题**：【MISC】图片点阵提取
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2022/02/%E3%80%90misc%E3%80%91%E5%9B%BE%E7%89%87%E7%82%B9%E9%98%B5%E6%8F%90%E5%8F%96>
> **发布日期**：2022-02-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在打VNCTF2022的时候遇到这样一道题，图片直接放在文章肯能看不清，各位可以点开来仔细观看

![](./images/01.webp)

放大来看

![](./images/02.webp)

又是点阵图，这不就是妥妥的点阵提取嘛，打开画图，量出来点之间的距离，然后开造！
结果，出来很意外，每个点之间的距离都是不一样的，都在49~51之间浮动，这就导致直接提取不能提取出有效的信息
好在，每一行每一列的点都在同一条直线上，只要求出最左上角的点，然后跑出每一行每一列的坐标，再拼接即可
拼接的话可以使用OpenCV库，但是Python的PIL（Pillow）好像更胜一筹，于是学了一下写了个脚本

```python
from PIL import Image,ImageDraw
image = Image.open("misc-img-pixel-1.png")
Line=[]
Row=[]
black=image.getpixel((0,0))
for i in range(image.height-1):
    if(image.getpixel((24,i))!=black):
        Row.append(i)
for i in range(image.width-1):
    if(image.getpixel((i,15))!=black):
        Line.append(i)
ret = Image.new('RGB', (len(Line), len(Row)) )
draw = ImageDraw.Draw(ret)
for x in range(len(Line)-1):
    for y in range(len(Row)-1):
        draw.point((x, y), fill=image.getpixel((Line[x],Row[y])))
ret.show()
ret.save('result.png')
```

果然太久没写python脚本已经生疏了，php味Python都出来了，得找个时间练一下了
对于`getpixel`效率不高的问题，曹佬给出了他的脚本，用load先把图片数组化再进行比较

```python
weight, height = image.size
png = image.load()
for i in range(height):
    for j in range(weight):
        png[i, j] = (0, 0, 0, 0);
```
