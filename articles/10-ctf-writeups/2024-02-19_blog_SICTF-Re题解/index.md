---
title: '[SICTF]Re题解'
author: blog
blog_name: Sw'Blog
blog_url: https://blog.shangwendada.top/
source_url: https://blog.shangwendada.top/index.php/2024/02/19/sictfre%E9%A2%98%E8%A7%A3
published_at: '2024-02-19'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: '打到一半打洛杉矶周大福去了0.0 [签到]Baby_C++ 这个直接看得到，没啥好说的 Ez_pyc # un…'
license: 版权归原作者所有
content_hash: sha256:fc4f3ff77c9f8d24c609034adca0a88a824808668d53da30e909ac7bd25435ce
---

> **原文标题**：[SICTF]Re题解
> **作者 / 博客**：blog（[Sw'Blog](https://blog.shangwendada.top/)）
> **原文链接**：<https://blog.shangwendada.top/index.php/2024/02/19/sictfre%E9%A2%98%E8%A7%A3>
> **发布日期**：2024-02-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

打到一半打洛杉矶周大福去了0.0

## [签到]Baby_C++

这个直接看得到，没啥好说的

![file](./images/01.webp)

## Ez_pyc

```python
# uncompyle6 version 3.9.0
# Python bytecode version base 3.8.0 (3413)
# Decompiled from: Python 3.8.6 (tags/v3.8.6:db45529, Sep 23 2020, 15:52:53) [MSC v.1927 64 bit (AMD64)]
# Embedded file name: E:\CTF����\ez_pyc\233.py
# Compiled at: 2024-02-16 10:29:12
# Size of source mod 2**32: 1218 bytes
import hashlib
k = [['#'] * 10,
 [
  '#', 0, 1, 9] + [0] * 3 + [3, 0, 7],
 [
  '#', 8] + [0] * 8,
 [
  '#', 4] + [0] * 5 + [2, 0, 0],
 [
  '#'] + [0] * 4 + [3] + [0] * 4,
 [
  '#', 5] + [0] * 3 + [6, 0, 0, 2, 0],
 [
  '#', 0, 7] + [0] * 5 + [3, 1],
 [
  '#'] + [0] * 9,
 [
  "'#'", 0, 0, 8, 0, 9, 0, 7, 0, 0],
 [
  '#'] + [0] * 9]
cnt = 0
s = str(int(input(), 16))
try:
    for x in s:
        if x not in [str(t) for t in range(1, 10)]:
            s[cnt + 43690] = 1
    else:
        for i in range(1, len(k)):
            for j in range(1, len(k[i])):
                if k[i][j] == 0:
                    k[i][j] = int(s[cnt])
                    cnt += 1

        else:
            for i in range(1, len(k)):
                for j in range(1, len(k)):
                    if j not in k[i]:
                        s[cnt + 3735928559] = 0

            else:
                for i in range(1, len(k)):
                    tmp = []
                    for j in range(1, len(k)):
                        tmp.append(k[j][i])

                else:
                    for j in range(1, len(k)):
                        if j not in tmp:
                            s[cnt + 3735928559] = 1
                    else:
                        for i in range(1, len(k), int(len(k) ** 0.5)):
                            for j in range(1, len(k), int(len(k) ** 0.5)):
                                square = [k[x][y] for x in range(i, i + 3) for y in iter((range(j, j + 3)))]
                                for t in range(1, len(k)):
                                    if t not in tmp:
                                        s[cnt + 3735928559] = 2

                        else:
                            m = hashlib.md5(s.encode()[::-1]).hexdigest()
                            if m == '6baacb4d700007be9de5f94512b8a8c1':
                                print('SICTF{%s}' % hashlib.md5(s.encode()).hexdigest())
                            else:
                                print('���Ż�һ�ֽ���qwq')
                            input()

except Exception as e:
    try:
        pass
    finally:
        e = None
        del e
# okay decompiling .\ez_pyc.pyc
```

逻辑就是数独，但是这个数独解特别多，只要比对哈希就可以了，脚本丢失了，就不重写了

## ArtBreaker

![file](./images/02.webp)

## [进阶][RW]virus-?n?lys1s

![file](./images/03.png)

样本分析题，在容器确定是否正确。

![file](./images/04.webp)

压缩壳，使用esp定律脱掉

![file](./images/05.webp)

先查看字符串，又发现几个url，提交了试了一下都不对，但是下面有有一句话，跟踪过去发现了文件头。

![file](./images/06.webp)

![file](./images/07.webp)

把他dump下来，一开始以为是个dll，后面发现是个exe

```python
a=[0]*0xF6E00
for i in range(0x49e69f,0x49E69F+0xF6E00):
    a[i-0x49e69f] = get_wide_byte(i)
# 写入二进制文件
with open(r'C:\Users\Root\Desktop\ys\1.dll', 'wb') as f:
    f.write(bytes(a))
```

![file](./images/08.webp)

.net的C#程序。
先沙箱梭一把，这里找到了第二问的答案。

![file](./images/09.webp)

在行为中找到了文件写入

![file](./images/10.webp)

回传服务器地址

![file](./images/11.webp)

剩下的需要在代码中看到，

![file](./images/12.webp)

网络连通性检查。对应了一开始云沙箱中检测到的。

![file](./images/13.webp)

然后就是一系列密钥生成操作

![file](./images/14.webp)

这里面就是操作dll的内容了，直接调试即可
提取出key

![file](./images/15.webp)

dll的内容

![file](./images/16.webp)

![file](./images/17.webp)

保存即可

![file](./images/18.webp)

这样就可以看到dll的名字了，至此，只差第一问，那么根据他程序的形式，就可以知道是白加黑了
<https://www.cnblogs.com/JInG7Yu/p/16247830.html>
