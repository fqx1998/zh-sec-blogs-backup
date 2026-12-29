---
title: RSA解密方案
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/38
published_at: '2022-02-27'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hugo
- FixIt
- 知识
summary: '已有公钥，解密文本 公钥与私钥的产生 ##计算过程 目的是得到 N e p q 从而解密 使用openssl计算模数N和指数e openssl rsa -pubin -text -modulus -in warmup -in
  <public key file> 使用yafu对N进行因数分解 关于yafu的安装使用，请看...'
license: 版权归原作者所有
content_hash: sha256:c5b0aa3c1134af686f0b33d6adfbcbe0c2ec2588cb2c0ca938a45a85ae662efc
---

> **原文标题**：RSA解密方案
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/38>
> **发布日期**：2022-02-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

# 已有公钥，解密文本

## 公钥与私钥的产生

[![HKJ6Q@810_4K@S<del>PO}VD8</del>E.png](http://blog.shenghuo2.top/usr/uploads/2022/02/360412939.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/360412939.png?size=large)

##计算过程

**目的是得到 N e p q 从而解密**

使用openssl计算模数N和指数e

```
openssl rsa -pubin -text -modulus -in warmup -in <public key file>
```

使用yafu对N进行因数分解

关于yafu的安装使用，请看这篇帖子：http://blog.shenghuo2.top/index.php/archives/40/

或者使用在线网站查询结果 <http://factordb.com/>

得到p q

使用脚本解密

```
import gmpy2
import rsa

p =
q =
N =
e =
d = int(gmpy2.invert((e,p - 1) * (q - 1)))
privatekey = rsa.PrivateKey(N,e,d,p,q)
s = open("xxx.enc","rb")
print rsa.decrypt(s.read().privatekey).decode()
```

待更新
