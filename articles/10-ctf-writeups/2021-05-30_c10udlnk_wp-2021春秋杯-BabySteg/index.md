---
title: 【wp】2021春秋杯-BabySteg
author: c10udlnk
blog_name: c10udlnk' Blog
blog_url: https://c10udlnk.top/
source_url: https://c10udlnk.top/p/wpFor-2021chunqiucap-BabySteg
published_at: '2021-05-30'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- Misc
- wp
summary: 【wp】2021春秋杯-BabySteg
license: 版权归原作者所有
content_hash: sha256:49a04e22680ad99aa67a42b023b7b6f80a84c9f5b656870366d5f0c2735c01a8
---

> **原文标题**：【wp】2021春秋杯-BabySteg
> **作者 / 博客**：c10udlnk（[c10udlnk' Blog](https://c10udlnk.top/)）
> **原文链接**：<https://c10udlnk.top/p/wpFor-2021chunqiucap-BabySteg>
> **发布日期**：2021-05-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这次个人赛难度真的undingable，就只能做做杂项苟着这样子，re手转行做misc警告（

拿到题目是看到有一个`flag1.txt`和一个加密压缩包`password.7z`

![](./images/01.webp)

file一下txt文件可以看到：

![](./images/02.webp)

是uuencode文件，所以用python跑一下解出`flag.7z`：

```python
import uu
uu.decode('flag1.txt')
```

![](./images/03.webp)

然后`password.7z`的密码什么提示都没有，一度以为是从txt里找线索，后来放了hint才知道是6-8位数字，弱口令猜了一轮都没用以后果断用[cRARk-7z](https://www.crark.net/crark-7zip.html)爆破：

```powershell
crark-7z -l6 -g8 -p"password.def" .\password.7z
```

`password.def`里写的是：

```
##
$1 *
```

（定义密码规则，这里是遍历纯数字，具体可以看readme

爆破出密码是`321456`

![](./images/04.webp)

解开`password.7z`，得到`flag.7z`的password是`7324623c`。

![](./images/05.webp)

解开能看到一张图片和一个`encode.py`，很容易就猜到是flag的图片经过`encode.py`以后得到的`challenge.png`，所以我们需要对着`encode.py`写逆算法。

简单分析一下`encode.py`：

```python
# encode.py
import numpy as np
import cv2
import sys
import random

def encode(image):
    i = random.randint(520,540)
    np.random.seed(i) #用一个520-540的种子初始化随机函数，注意random.randint的区间是前闭后闭
    # image = 1298 * 695
    to_hide = cv2.imread(image)
    to_hide_array = np.asarray(to_hide) #把flag图片读进成ndarray

    for i in range(to_hide_array.shape[0]):
        np.random.shuffle(to_hide_array[i]) #对ndarray进行乱序

    gray = cv2.cvtColor(to_hide_array, cv2.COLOR_BGR2GRAY) #生成灰度图片
    cv2.imwrite('challenge.png', gray) #写入challenge.png中
    print("encode!")

def main():
    if len(sys.argv) != 2:
        print('error!')
        exit(1)
    encode(sys.argv[1])

if __name__ == '__main__':
    main()
```

逻辑很清晰，就是用了一个乱序对flag图片进行了处理。

这里涉及到np.random.shuffle的工作机制，大概就是对某个长度的一维数组进行**位置上**的随机乱序，而对相同的随机数种子和相同长度的数组来说打乱的效果是一样的，它不关心数组的数据是啥，只关心什么位置的该被打乱到什么位置。

所以关键乱序部分的逆算法是：

```python
for i in range(to_hide_array.shape[0]):
    # np.random.shuffle(to_hide_array[i])
    length=to_hide_array.shape[1]
    l=[ll for ll in range(length)] #构造一个跟to_hide_array[i]相同长度的数组l
    tmps=[-1 for _ in range(length)] #临时数组，用来填还原的结果
    np.random.shuffle(l) #对l进行乱序处理
    for j in range(length):
        tmps[l[j]]=to_hide_array[i][j] #乱序前在j位置的数在乱序后会被转到l[j]，所以根据l[j]->j来还原顺序
    to_hide_array[i]=np.asarray(tmps)
```

接下来就剩爆破520-540这个随机数种子了，注意random.randint的区间是前闭后闭，不要爆破少了（

exp：

```python
import numpy as np
import cv2
import sys
import random

def decode(image,x):
    np.random.seed(x)
    # image = 1298 * 695
    to_hide = cv2.imread(image)
    to_hide_array = np.asarray(to_hide)

    for i in range(to_hide_array.shape[0]):
        # np.random.shuffle(to_hide_array[i])
        length=to_hide_array.shape[1]
        l=[ll for ll in range(length)]
        tmps=[-1 for _ in range(length)]
        np.random.shuffle(l)
        for j in range(length):
            tmps[l[j]]=to_hide_array[i][j]
        to_hide_array[i]=np.asarray(tmps)

    gray = cv2.cvtColor(to_hide_array, cv2.COLOR_BGR2GRAY)
    cv2.imwrite('challenge'+str(x)+'.png', gray)
    print('challenge'+str(x)+'.png',"decode!")

def main():
    if len(sys.argv) != 2:
        print('error!')
        exit(1)
    # decode(sys.argv[1],520)
    for i in range(520,541):
        decode(sys.argv[1],i)

if __name__ == '__main__':
    main()
```

可以解出`challenge540.png`有：

![](./images/06.webp)

得到flag：**flag{931549887f0a1398807eb68a656180ef}**
