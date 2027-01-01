---
title: 渗透 - JS - 登录加密
author: Zjacky
blog_name: Zjacky Blog
blog_url: https://zjackky.github.io/
source_url: https://zjackky.github.io/post/penetration-js-login-encryption-z1vcpbk.html
published_at: '2024-01-05'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- Zjacky
- 渗透
summary: ‍ JS逆向在一次登录中遇到了JS加密的情况，因为是比较入门级别的JS分析 想记录一下从入门到难得JS逆向 ​​​ 肯定是前端进行了加密，于是在前端进行关键词的查询 个人比较喜欢查询加解密的关键词如下 123456789101112ciphkeycryptosecretmiyaopassAESivpwdpassword...
license: 版权归原作者所有
content_hash: sha256:bbe51e43fdd26f651c2f513948654e653a21d931712461b6cd6f467e8e822f16
---

> **原文标题**：渗透 - JS - 登录加密
> **作者 / 博客**：Zjacky（[Zjacky Blog](https://zjackky.github.io/)）
> **原文链接**：<https://zjackky.github.io/post/penetration-js-login-encryption-z1vcpbk.html>
> **发布日期**：2024-01-05 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

‍

# JS逆向

在一次登录中遇到了JS加密的情况，因为是比较入门级别的JS分析

想记录一下从入门到难得JS逆向

​

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051728499.png)

​​

肯定是前端进行了加密，于是在前端进行关键词的查询 个人比较喜欢查询加解密的关键词如下

```java
ciph
key
crypto
secret
miyao
pass
AES
iv
pwd
password
CryptoJS
encrypt
```

这里搜索`key`​特别多 于是搜索了下`crypto`​

​

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051728341.png)

​​

发现已经找到了`cryptoKey`​这个密钥，那么单纯一个密钥并且这个密钥看上去就很想AES所以通过AES去解密，(可能有小伙伴会问，那不应该也得去找找`iv`​吗)—>

是的，按道理来说应该要去找的，但是如果是ECB模式的就不用找啦

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051728527.png)

​

当然还有另外一种方式拿到`key`​ 就是断点法，这也是在实战过程中用到最多的方式

​

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051728683.png)

​​

在运用到这个`key`​的地方打下断点，点击登录就可以看到密钥了

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051728793.png)

​

‍
