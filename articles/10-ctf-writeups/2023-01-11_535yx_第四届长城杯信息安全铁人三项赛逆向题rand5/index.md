---
title: 第四届长城杯信息安全铁人三项赛逆向题rand5
author: 535yx
blog_name: YX'BLOG - 分享信安知识
blog_url: https://535yx.cn/
source_url: https://535yx.cn/index.php/archives/1009
published_at: '2023-01-11'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- 逆向
- ctf
- 长城杯
- 信安铁人三项赛
summary: 0x00前言最近学弟们刚比完第四届长城杯信息安全铁人三项赛。向他们要了题逆向题练练手。这是一道比较简单的base64变异题。0x01正文先去查壳一下，发现是64位无壳ELF文件可以发现，该程序是...
license: 版权归原作者所有
content_hash: sha256:9f279ecc6e4765de492a2d742e0e74a3a72049251512334147ab02f11c34cd3e
---

> **原文标题**：第四届长城杯信息安全铁人三项赛逆向题rand5
> **作者 / 博客**：535yx（[YX'BLOG - 分享信安知识](https://535yx.cn/)）
> **原文链接**：<https://535yx.cn/index.php/archives/1009>
> **发布日期**：2023-01-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00前言

最近学弟们刚比完第四届长城杯信息安全铁人三项赛。向他们要了题逆向题练练手。
这是一道比较简单的base64变异题。

## 0x01正文

先去查壳一下，发现是64位无壳ELF文件

![13503-092i2ycq5evm.png](./images/01.webp)

![26940-2huhfpm3k4j.png](./images/02.webp)

可以发现，该程序是通过

```
     for ( i = 0; i <= 4; ++i )
  {
    v3 = gtable();
    s1 = encode(s1, (__int64)v3);
  }
```

后，然后用strcmp与一大串加密字符进行比较，若相同则返回Congratulations!。
先点进encode()函数，来看一下逻辑。
可以发现这里是base64加密的逻辑。

![64770-xy7khr0ysf.png](./images/03.webp)

传入的V3自然就是base64变表了。进入gtable()来看看变表生成逻辑

![30999-3e00jfx1i3j.png](./images/04.webp)

![85377-dfowzi0ohop.png](./images/05.webp)

从上图可知。他会先生成v2值(rand()%64说明值应该是在0-63之间)，然后从aAbcdefghijklmn表中的第v2位开始一共取64位字符形成base64变表。
最后这种变异加密一共会进行五次。理清楚了逻辑，就可以之间用python写exp了。

![68789-ip9bn7c1jg.png](./images/06.webp)

最后结果如下图

![28386-26sv8p4w7ri.png](./images/07.webp)
