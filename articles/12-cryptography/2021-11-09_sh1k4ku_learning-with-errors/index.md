---
title: learning with errors
author: sh1k4ku
blog_name: sh1k4ku's blog
blog_url: https://sh1k4ku.github.io/
source_url: https://sh1k4ku.github.io/learning-with-errors
published_at: '2021-11-09'
archived_at: '2027-01-02'
category: 12-cryptography
tags:
- Lattice
- lwe
summary: appearCVP
license: 版权归原作者所有
content_hash: sha256:0a1a5aac2d9e09b9573805cfa941255eda95ea8ae4f6959bf97d62e142056ffe
---

> **原文标题**：learning with errors
> **作者 / 博客**：sh1k4ku（[sh1k4ku's blog](https://sh1k4ku.github.io/)）
> **原文链接**：<https://sh1k4ku.github.io/learning-with-errors>
> **发布日期**：2021-11-09 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

appearCVP

\[
v = a*U+s\\
已知v，U求a，s作为噪声影响结果，通常情况下很小\\
如果没有s，则可直接用高斯消元法求a。\\
将U当成格，v是U的线性组合\\
原本v在格上，但加入了噪声使得v有些偏离\\
要做的就是求v的最近向量，解出CVP，再用高斯消元就可求出a
\]

```python
import random
import hashlib
from Crypto.Util.number import *
from Crypto.Cipher import AES
from secret import flag,V
def get_random_U(n):
    def get_U1():
        A = Matrix(ZZ, n, n)
        for i in range(0,n):
            for j in range(0,n):
                if i<j:
                    A[i,j] = random.randint(1,1000)
                if i==j:
                    A[i,j] = 1
        return A
    def get_U2():
        A = Matrix(ZZ, n, n)
        for i in range(0,n):
            for j in range(0,n):
                if i>j:
                    A[i,j] = random.randint(1,1000)
                if i==j:
                    A[i,j] = 1
        return A
    return get_U1()*get_U2()
def get_public_key():
    U = get_random_U(9)
    V = matrix(V)
    W = V*U
    return W
def get_random_r():
    n = 9
    delta = 4
    r = random_vector(ZZ, n, x=-delta+1, y=delta)
    r = matrix(r)
    return r
def encrypt():
    M = [getPrime(10)for i in range(9)]
    m = matrix(M)
    W = get_public_key()
    r = get_random_r()
    e = m*W+r
    print("e =",e)
    print("W =",W)
    return M
def new_encrypt():
    M = encrypt()
    key = hashlib.sha256(str(M).encode()).digest()
    cipher = AES.new(key, AES.MODE_ECB)
    c = cipher.encrypt(flag).hex()
    print("c =",c)
new_encrypt()
#e = [151991736758354 115130361237591  58905390613532 130965235357066  74614897867998  48099459442369  45894485782943   7933340009592     25794185638]
#W = [-10150241248 -11679953514  -8802490385 -12260198788 -10290571893   -334269043 -11669932300  -2158827458     -7021995]
#[ 52255960212  48054224859  28230779201  43264260760  20836572799   8191198018  14000400181   4370731005     14251110]
#[  2274129180  -1678741826  -1009050115   1858488045    978763435   4717368685   -561197285  -1999440633     -6540190]
#[ 45454841384  34351838833  19058600591  39744104894  21481706222  14785555279  13193105539   2306952916      7501297]
#[-16804706629 -13041485360  -8292982763 -16801260566  -9211427035  -4808377155  -6530124040  -2572433293     -8393737]
#[ 28223439540  19293284310   5217202426  27179839904  23182044384  10788207024  18495479452   4007452688     13046387]
#[   968256091  -1507028552   1677187853   8685590653   9696793863   2942265602  10534454095   2668834317      8694828]
#[ 33556338459  26577210571  16558795385  28327066095  10684900266   9113388576   2446282316   -173705548      -577070]
#[ 35404775180  32321129676  15071970630  24947264815  14402999486   5857384379  10620159241   2408185012      7841686]
#c =1070260d8986d5e3c4b7e672a6f1ef2c185c7fff682f99cc4a8e49cfce168aa0
```

```python
from sage.modules.free_module_integer import IntegerLattice
import random
import hashlib
from Crypto.Util.number import *

c =1070260d8986d5e3c4b7e672a6f1ef2c185c7fff682f99cc4a8e49cfce168aa0

def Babai(L, w):
    G, _ = L.gram_schmidt()
    t = w
    i = L.nrows() - 1

    while i >= 0:
        x = (w*G[i]) / G[i].norm()^2
        w = w - matrix(ZZ,int(round(float(x[0]) )) * L[i])
        i -= 1
    return t - w

W = [[-10150241248 ,-11679953514 , -8802490385 ,-12260198788 ,-10290571893  , -334269043, -11669932300 , -2158827458 ,    -7021995],
[ 52255960212 , 48054224859 , 28230779201 , 43264260760 , 20836572799 ,  8191198018 , 14000400181 ,  4370731005  ,   14251110],
[  2274129180 , -1678741826 , -1009050115 ,  1858488045  ,  978763435 ,  4717368685 ,  -561197285 , -1999440633  ,   -6540190],
[ 45454841384 , 34351838833 , 19058600591 , 39744104894 , 21481706222 , 14785555279 , 13193105539  , 2306952916   ,   7501297],
[-16804706629 ,-13041485360 , -8292982763 ,-16801260566 , -9211427035 , -4808377155 , -6530124040 , -2572433293  ,   -8393737],
[ 28223439540 , 19293284310  , 5217202426 , 27179839904 , 23182044384 , 10788207024 , 18495479452 ,  4007452688   ,  13046387],
[   968256091 , -1507028552 ,  1677187853  , 8685590653 ,  9696793863 ,  2942265602 , 10534454095 ,  2668834317   ,   8694828],
[ 33556338459 , 26577210571 , 16558795385 , 28327066095 , 10684900266  , 9113388576  , 2446282316 ,  -173705548   ,   -577070],
[ 35404775180 , 32321129676 , 15071970630 , 24947264815 , 14402999486 ,  5857384379 , 10620159241  , 2408185012   ,   7841686]]
e = [151991736758354 ,115130361237591 , 58905390613532 ,130965235357066 , 74614897867998 , 48099459442369 , 45894485782943  , 7933340009592   ,  25794185638]

W = matrix(ZZ, W)
e = matrix(ZZ, e)

Q = W.LLL()
cvp = Babai(Q,e)

res = Matrix(W)
res = FLAG.solve_left(cvp)
key = hashlib.sha256(str(a).encode()).digest()
key
#b'k\x86\xb2s\xff4\xfc\xe1\x9dk\x80N\xffZ?WG\xad\xa4\xea\xa2/\x1dI\xc0\x1eR\xdd\xb7\x87[K'
cipher = AES.new(key, AES.MODE_ECB)
flag = cipher.decrypt(c)
print("flag =",flag)
#flag{be5152d04a49234a251956a32b}
```

这里没有模数，如果有模数就把U扩展一下，在底下加一个p的对角阵，接着用格基规约再babai算法就可以了
