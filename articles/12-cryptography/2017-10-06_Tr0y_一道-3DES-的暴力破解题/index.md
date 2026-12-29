---
title: 一道 3DES 的暴力破解题
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2017/10/06/Crypto2
published_at: '2017-10-06'
archived_at: '2026-12-29'
category: 12-cryptography
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- Python
- 密码学
summary: mysterytwisterc3 的一道 LVII 的题, 很简单 brute_force_attack_on_triple_des_with_reduced_key_space
license: 版权归原作者所有
content_hash: sha256:929f8a677b541cf37561d593ae62048b0655c2bfd861cb7606eb96c5a5e75675
---

> **原文标题**：一道 3DES 的暴力破解题
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2017/10/06/Crypto2>
> **发布日期**：2017-10-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

mysterytwisterc3 的一道 LVII 的题, 很简单
brute_force_attack_on_triple_des_with_reduced_key_space

## 题目

key 的前几个字符给出了提示, 是在 2006 年发明用于攻击 DES 密文的暴力破解机器，这个机器攻击 DES key (56 Bit) 仅仅花费不到一周。

这个机器的名字就是 key 的前几位，后面还加上了 6 位数字。
然后将这个字符串 Hex 后, 作为 3DES 加密使用的 Key。

一番寻找后, 在 wiki 百科上找到了这个机器的名字:
`COPACOBANA`
剩下的就直接暴力好了

## 代码

```python
from Crypto.Cipher import DES3
import re

with open('1.txt','rb') as fp:
    data = ''.join(fp.read().split())

print len(data)
N = 0
for k in range(999999):
    iv = str(k).zfill(6)
    key = 'COPACOBANA'+iv
    cipher = DES3.new(key, DES3.MODE_CBC, IV=('0'*16).decode('hex'))
    m = cipher.decrypt(data.decode('hex')[:2352])
    n = len(re.findall('[a-zA-Z]',m))
    if N < n:
        N = n
        M = m
        K = key

        print 'The key is:',K
        print 'The M is:',M
        print '+'*50

```

## 结果

![结果](./images/01.webp)

结果

## 坑点

在 PyCrypto 的官方文档里，关于 DES3 的示例有点问题。。。

来呀快活呀

![](./images/02.webp)
