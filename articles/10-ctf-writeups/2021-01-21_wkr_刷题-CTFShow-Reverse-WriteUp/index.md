---
title: '[刷题]CTFShow Reverse WriteUp'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/441.html
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- CTFShow
- Reverse
- WriteUp
summary: 未分类 逆向签到题 flag flag{7ujm8ikhy6} re2 这题我先x32dbg动态了一下找到了main在401DE8。 大致看一下可以知道，咱只能选1.充钱，然跳到401E71。 但是因为咱没有flag.txt，所以会直接over，没法到下一跳的401EC9去，但是咱不急，先继续跟着静态一波。
  接…
license: 版权归原作者所有
content_hash: sha256:a34d1c9d7abdd1681451e8e18e6d044c10ea7cd85c97d2cba91533d48ce7ffc6
---

> **原文标题**：[刷题]CTFShow Reverse WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/441.html>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 未分类

## 逆向签到题

![file](./images/01.webp)

### flag

`flag{7ujm8ikhy6}`

## re2

这题我先`x32dbg`动态了一下找到了`main`在`401DE8`。

![file](./images/02.webp)

大致看一下可以知道，咱只能选`1.充钱`，然跳到`401E71`。

![file](./images/03.webp)

但是因为咱没有`flag.txt`，所以会直接over，没法到下一跳的`401EC9`去，但是咱不急，先继续跟着静态一波。

![file](./images/04.webp)

接着打开`enflag.txt`成功后，就会跳`401F21`去。

![file](./images/05.webp)

发现重点的来了，我们给几个C库函数重命名一下，方便查看，然后顺带根据文本提示猜一下两个call的用途。

![file](./images/06.webp)

其中`401069`函数会跳到`401A70`函数；`401028`函数会跳到`4014E0`函数。看一下`printf`的文本是啥就知道功能了。

![file](./images/07.webp)

![file](./images/08.webp)

咱一个一个分析，先看充值函数，已知`Str`是咱输入的密钥，此处将密钥每个字符`xor`了`0x1f`后和`DH~mqqvqxB^||zll@Jq~jkwpmvez{`比较，那么重新`xor`一下就行。

然后再看加密，`4010F0`总结一下就是`a1 = [Str[i % n] for i in range(256)]`，`4010C8`就是`a2 = [chr(i) for i in range(256)]`。

`40116D`如下：

```python
p = 0
for i in range(0, 256):
    p = (ord(a1[i]) + p + ord(a2[i])) % 256
    tmp = a2[i]
    a2[i] = a2[p]
    a2[p] = tmp
```

`4010EB`如下：

```python
def encode(a2, flag):
    a = a2[:]

    t = 0
    v11 = 0
    enflag = ""
    for i in flag:
        t += 1
        v11 = (v11 + ord(a[t])) % 256

        tmp = a[t]
        a[t] = a[v11]
        a[v11] = tmp

        enflag += ( ord(a[(ord(a[v11]) + ord(a[t])) % 256]) ^ ord(i) ).to_bytes(1, 'little').hex()
    return enflag
```

所以跟`flag`有关的只有一句`^ ord(i)`，那么逆一遍的话，其实代码几乎一样，就输入输出的类型需要根据自己喜好改一下而已，最后代码如下：

```python
def encode(a2, flag):
    a = a2[:]

    t = 0
    v11 = 0
    enflag = ""
    for i in flag:
        t += 1
        v11 = (v11 + ord(a[t])) % 256

        tmp = a[t]
        a[t] = a[v11]
        a[v11] = tmp

        enflag += ( ord(a[(ord(a[v11]) + ord(a[t])) % 256]) ^ ord(i) ).to_bytes(1, 'little').hex()
    return enflag

def decode(a2, enflag):
    a = a2[:]

    t = 0
    v11 = 0
    flag = ""
    for i in bytes.fromhex(enflag):
        t += 1
        v11 = (v11 + ord(a[t])) % 256

        tmp = a[t]
        a[t] = a[v11]
        a[v11] = tmp

        flag += chr(ord(a[(ord(a[v11]) + ord(a[t])) % 256]) ^ i)
    return flag

if __name__ == '__main__':
    Str = "[Warnning]Access_Unauthorized"
    Str1 = ""
    for i in Str:
        Str1 += chr(ord(i) ^ 0x1f)
    print(Str1)
    n = len(Str)
    a1 = [Str[i % n] for i in range(256)]
    a2 = [chr(i) for i in range(256)]
    p = 0
    for i in range(0, 256):
        p = (ord(a1[i]) + p + ord(a2[i])) % 256
        tmp = a2[i]
        a2[i] = a2[p]
        a2[p] = tmp
    print(a2)

    print(decode(a2, "C382A325F64C363B59CCC4E9F1B53218B196AEBF0835"))
```

### flag

`flag{RC4&->ENc0d3F1le}`

## re3

---

To be Continued
