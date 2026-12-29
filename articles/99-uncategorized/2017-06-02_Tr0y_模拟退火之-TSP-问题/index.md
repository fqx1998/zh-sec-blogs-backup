---
title: 模拟退火之 TSP 问题
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2017/06/02/FireTSP
published_at: '2017-06-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- Python
- 算法
summary: 利用 Python 实现模拟退火算法解决 TSP 问题, 并画出最优路径图与每代适应度曲线图
license: 版权归原作者所有
content_hash: sha256:b7ac95bee17d2321a65dab0e6c66ade58718c31d5ed36ad67114b41ed5b30435
---

> **原文标题**：模拟退火之 TSP 问题
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2017/06/02/FireTSP>
> **发布日期**：2017-06-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

利用 Python 实现模拟退火算法解决 TSP 问题, 并画出最优路径图与每代适应度曲线图

## 代码

```python
# -*- coding: cp936 -*-
import math
import random
import time,os
from matplotlib.pyplot import *
import numpy as np

class Metal():
    def __init__(self, data, temperature, descending):

        self.temperature = temperature
        self.descending = descending
        self.change = range(0, len(data))
        self.data = data
        self.best = [[1,2], float("inf")]
        self.x = self.best[0][:]
        self.y = self.best[1]
        self.HistoryY = []
        self.Cm = cm.get_cmap('Greys')

    def Smelt(self):
        """
        开始冶炼
        """

        NewY = self.Fx(self.change)

        dE = self.y - NewY

        if dE > 0 or math.e ** (dE / self.temperature) > random.uniform(0, 1):

            self.y = NewY
            self.x = self.change[:]

            if self.y < self.best[1]:
                self.best[0] = self.x
                self.best[1] = self.y

                os.system('cls')
                print '当金属温度为', self.temperature, '℃时达到历史最佳路径, 长度为', self.best[1], '\n 路线为\n', self.best[0], '\n', '-'*100

        self.HistoryY += [NewY]

        self.temperature -= self.descending
        self.RandX()

    def Fx(self, xi):
        """
        计算冶炼的程度
        """
        start = 0
        distance = 0.0
        Xi=xi+[xi[0]]
        #print len(Xi)
        for end in range(1, len(Xi)):
            distance += ((self.data[Xi[start]][1][0] * 1.0 - self.data[Xi[end]][1][0]) ** 2 + (self.data[Xi[start]][1][1] * 1.0 - self.data[Xi[end]][1][1]) ** 2) ** 0.5  #如果 data 的格式有变这里要改
            start = end

        return distance

    def RandX(self):
        """
        随机产生 2 个点,
        一个为起点,一个为终点,
        将这 2 点之间的路径倒置
        """

        self.change = self.x[:]

        start = random.randint(0, len(self.change))
        end = random.randint(start, len(self.change))

        self.change[start:end] = self.change[start:end][::-1]

        #random.shuffle(self.change)

    def PlotAndSave(self):
        """
        冶炼结束时画出每温度下的 x 与 y
        """

        plot(range(1, len(self.HistoryY) + 1), self.HistoryY)
        title(str(self.x) + '\n\n' + str(self.y), fontsize = 7)

        savefig('Max.jpg')

        close('all')

        xr = []
        yr = []
        for i in self.x:
            xr += [self.data[i][1][0]]
            yr += [self.data[i][1][1]]

        xr = np.array(xr + [xr[0]])
        yr = np.array(yr + [yr[0]])

        x0 = xr[:2]
        y0 = yr[:2]
        xr = xr[1:]
        yr = yr[1:]

        quiver(x0[:-1], y0[:-1], x0[1:] - x0[:-1], y0[1:] - y0[:-1], scale_units = 'xy', angles = 'xy', scale = 1, color='r')
        quiver(xr[:-1], yr[:-1], xr[1:] - xr[:-1], yr[1:] - yr[:-1], scale_units = 'xy', angles = 'xy', scale = 1)

        savefig('Max_Road.jpg')
        close('all')

time.clock()
#------------------------------------------------------------------参数设置------------------------------------------------------------------

data = [["*", [37, 52]],..., ["*", [30,40]]] #数据在这
temperature     = 100   #金属初始温度
descending      = 0.001   #降温幅度, 不是按百分比

#------------------------------------------------------------------参数设置------------------------------------------------------------------

metal = Metal(data, temperature, descending)
while metal.temperature > 1:

    t = time.clock()
    minute, second = divmod(t, 60)
    hour, minute = divmod(minute, 60)

    metal.Smelt()
    print '当前金属温度为', metal.temperature, '℃', '此温度下最优路径长度为', metal.y, ' 花费时间 %02d:%02d:%02d' %(hour, minute, second), ' '*5,'\r',

print '\n路线为\n', metal.x
metal.PlotAndSave()
print
os.system('pause')
```

## 注意

- 双击运行
- 降温幅度较小, 会有更大概率得到较优值, 但是相应花费的时间也就越长.
- 以[Eil 51](http://elib.zib.de/pub/Packages/mp-testdata/tsp/tsplib/tsp/), 为例, 此网站给出的最优解为 426, 而我求出来的是 438.13.
- 结果截图

  ![运行结果](./images/01.png)

  ![每温度最值](./images/02.webp)

  ![最佳路径](./images/03.webp)

所以, 代码的算法还是比较合理的.

来呀快活呀

![](./images/04.webp)
