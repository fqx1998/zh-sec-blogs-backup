---
title: reverse-[羊城杯 2020]easyre
author: IX221
blog_name: 摘星阁
blog_url: https://ix221.github.io/
source_url: https://ix221.github.io/2023/02/21/reverse-%E7%BE%8A%E5%9F%8E%E6%9D%AF-2020-easyre
published_at: '2023-02-21'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: 先查壳 然后X64dbg运行一下看看 顺便看看字符串 看到了base64的特征 (难道真就base64这么easy——re嘛) 拖入ida64分析一下 一看 哦 原来有是个加密call 第一个 就是正常base64加密 （不确定的话可以动调
  试一试） 第二个 仔细看看 是重新排序了一下字符串 13个为一组(刚好密文52...
license: 版权归原作者所有
content_hash: sha256:3fdbdc15ba2dc6064969f5626c162fddc5e6113d2989c5f13654d08d3f675a91
---

> **原文标题**：reverse-[羊城杯 2020]easyre
> **作者 / 博客**：IX221（[摘星阁](https://ix221.github.io/)）
> **原文链接**：<https://ix221.github.io/2023/02/21/reverse-%E7%BE%8A%E5%9F%8E%E6%9D%AF-2020-easyre>
> **发布日期**：2023-02-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 情景再现

先查壳

![image-20230221183532771](./images/01.webp)

然后X64dbg运行一下看看 顺便看看字符串

![image-20230221183609612](./images/02.webp)

看到了base64的特征 (难道真就base64这么easy——re嘛)

拖入ida64分析一下

![image-20230221183724792](./images/03.webp)

一看 哦 原来有是个加密call

第一个 就是正常base64加密

![image-20230221184105851](./images/04.webp)

（不确定的话可以动调 试一试）

![image-20230221184803512](./images/05.webp)

![image-20230221184914649](./images/06.webp)

第二个 仔细看看 是重新排序了一下字符串

13个为一组(刚好密文52个字符 正好4组)

![image-20230221184003308](./images/07.webp)

第三个call 是Caesar加密

当然可以直接逆算法写 很好写的

![image-20230221185008781](./images/08.webp)

贴exp

```python
import base64

encData = 'EmBmP5Pmn7QcPU4gLYKv5QcMmB3PWHcP5YkPq3=cT6QckkPckoRG'
encData1 = ''
# caesar 加密
for i in encData:
    if 47 < ord(i) <= 57:
        encData1 += chr((ord(i) - 48 - 3) % 10 + 48)
    elif 96 < ord(i) <= 122:
        encData1 += chr((ord(i) - 97 - 3) % 26 + 97)
    elif 64 < ord(i) <= 90:
        encData1 += chr((ord(i) - 65 - 3) % 26 + 65)
    else:
        encData1 += i
print(encData1)
# 每13个一组换位置
flag = encData1[13:26] + encData1[39:] + encData1[:13] + encData1[26:39]
print(flag)
# base64 加密
print(base64.b64decode(flag))

#GWHT{672cc4778a38e80cb362987341133ea2}
```

`flag{672cc4778a38e80cb362987341133ea2}`

提交一下 过啦

Orz

# 总结

---

**今天你 RE 了嘛**

---

这道题确实easy

没啥好说的

() Orz

好的 本期结束 感谢观看
