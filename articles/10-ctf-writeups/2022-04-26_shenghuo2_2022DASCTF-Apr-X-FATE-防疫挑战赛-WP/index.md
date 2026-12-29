---
title: 2022DASCTF Apr X FATE 防疫挑战赛 WP
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/132
published_at: '2022-04-26'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- DASCTF
summary: misc SimpleFlow一个流量包 又是熟悉的蚁剑流量 在最后有一个压缩包 提出来发现有密码 在50流找到 Y2QgIi9Vc2Vycy9jaGFuZy9TaXRlcy90ZXN0Ijt6aXAgLVAgUGFTc1ppUFdvckQgZmxhZy56aXAgLi4vZmxhZy50eHQ7ZWNobyBbU10...
license: 版权归原作者所有
content_hash: sha256:154db4d9db4bc3f4aa26d5a474d86bb6a7bdf2e7658104e2d72f89b3d9ee3c79
---

> **原文标题**：2022DASCTF Apr X FATE 防疫挑战赛 WP
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/132>
> **发布日期**：2022-04-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-02-01，文中内容可能已过时。

## misc

### SimpleFlow

一个流量包 又是熟悉的蚁剑流量

在最后有一个压缩包 提出来发现有密码

在50流找到

[![image-20220426183422897](./images/01.webp)](https://file.shenghuo2.top/typecho/202204261834986.png?size=large)

Y2QgIi9Vc2Vycy9jaGFuZy9TaXRlcy90ZXN0Ijt6aXAgLVAgUGFTc1ppUFdvckQgZmxhZy56aXAgLi4vZmxhZy50eHQ7ZWNobyBbU107cHdkO2VjaG8gW0Vd

[![image-20220426183400980](./images/02.webp)](https://file.shenghuo2.top/typecho/202204261834053.png?size=large)

PaSsZiPWorD

[![image-20220426183528720](./images/03.webp)](https://file.shenghuo2.top/typecho/202204261835751.png?size=large)

## crypto

```
import random
import hashlib

flag = 'xxxxxxxxxxxxxxxxxxxx'
key = random.randint(1,10)
for i in range(len(flag)):
	crypto += chr(ord(flag[i])^key)
m = crypto的ascii十六进制
e = random.randint(1,100)
print(hashlib.md5(e))
p = 64310413306776406422334034047152581900365687374336418863191177338901198608319
q = xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
n = p*q
c = pow(m,e,n)
print(n)
print(c)
#37693cfc748049e45d87b8c7d8b9aacd
#4197356622576696564490569060686240088884187113566430134461945130770906825187894394672841467350797015940721560434743086405821584185286177962353341322088523
#3298176862697175389935722420143867000970906723110625484802850810634814647827572034913391972640399446415991848730984820839735665233943600223288991148186397
```

逆推m

然后我被卡在crypto到ASCII的转换了 没想到libnum

```
import libnum
m = 2976168736142380455841784134407431434784057911773423743751382131043957
flag = libnum.n2s(m)
flag = 'ndios_;9kgE;WK8e;W?gWn<\\;k|nu'
for i in range(1,11):
    for j in range(len(flag)):
        print(chr(ord(flag[j]) ^ i),end='')
    print('')
```

flag{W31coM3_C0m3_7o_f4T3ctf}
