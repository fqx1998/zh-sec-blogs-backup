---
title: reverse-[Zer0pts2020]easy strcmp
author: IX221
blog_name: 摘星阁
blog_url: https://ix221.github.io/
source_url: https://ix221.github.io/2023/02/20/reverse-Zer0pts2020-easy-strcmp
published_at: '2023-02-20'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 本来写了好几个的（都挺简单的）但是上传失败了 好烦 就没再搞 然后的话又因为今天要期末考试 所以就找一篇我觉得有用的上传吧 Orz 这题 挺新颖的 打开是个Linux的压缩包 放到虚拟机解压 拖出来 查壳 然后运行一下 回显看不懂
  拖入ida64分析 奇怪了 啥也没调用 怎么整 不慌 随便翻翻看看 翻一下左面函数栏 其...
license: 版权归原作者所有
content_hash: sha256:241211989d74c10a8727524504355e9e72ec89638bbe2d20b19b747b5cca460d
---

> **原文标题**：reverse-[Zer0pts2020]easy strcmp
> **作者 / 博客**：IX221（[摘星阁](https://ix221.github.io/)）
> **原文链接**：<https://ix221.github.io/2023/02/20/reverse-Zer0pts2020-easy-strcmp>
> **发布日期**：2023-02-20 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

本来写了好几个的（都挺简单的）但是上传失败了

好烦 就没再搞 然后的话又因为今天要期末考试

所以就找一篇我觉得有用的上传吧

Orz

# [Zer0pts2020]easy strcmp

这题 挺新颖的

打开是个Linux的压缩包 放到虚拟机解压

拖出来 查壳

![image-20230220170209187](./images/01.webp)

然后运行一下

回显看不懂

![image-20230220170238075](./images/02.webp)

拖入ida64分析

奇怪了 啥也没调用

怎么整 不慌 随便翻翻看看

![image-20230220170414375](./images/03.webp)

翻一下左面函数栏

**其实没有这么麻烦 了解函数调用的约定就能知道**

**为什么先调用init了** –`由右向左传入`

![image-20230220170747797](./images/04.webp)

![image-20230220170555956](./images/05.webp)

![image-20230220170613038](./images/06.webp)

发现先调用的init函数

跟进去看看

![image-20230220170829173](./images/07.webp)

这几个函数都看看 然后跟如889 发现了两个call

都看一下 发现795有用

![image-20230220170852538](./images/08.webp)

跟如795

![image-20230220170931557](./images/09.webp)

然后看到这个是 strcmp call

![image-20230220171020993](./images/10.webp)

这样就知道了 strcmp调用了6EA这个函数

那这个就是关键call了

![image-20230220171250693](./images/11.webp)

跟入6EA

![image-20230220171411920](./images/12.webp)

然后 应该就了解怎么回事了吧

![image-20230220171450636](./images/13.webp)

贴exp

```python
import binascii
cipher = 'zer0pts{********CENSORED********}'

encData = [0, 0x410A4335494A0942, 0x0B0EF2F50BE619F0, 0x4F0A3A064A35282B, 0]

flag = b""  # 由于是字节操作，需要在前面加上b
for i in range(5):
    p = cipher[i * 8:(i + 1) * 8]  # 将cipher字符串8位一组分开
    print(p)
    a = binascii.b2a_hex(p.encode('ascii')[::-1])  # 将分开后的字符串转每一位转换成ascii，然后逆序
    print(a)
    b = binascii.a2b_hex(hex(int(a, 16) + encData[i])[2:])[::-1]  # （cipher[i]的ascii+encData[i]）的结果是16进制，[2::]是舍弃开头的0x，然后[::-1]逆序
    print(b)
    print('\n')

    flag += b  # 拼凑每组还原后的结果

print(flag)

# zer0pts{l3ts_m4k3_4_DETOUR_t0d4y}
```

`flag{l3ts_m4k3_4_DETOUR_t0d4y}`

提交一下 过辣

# 总结

这道题挺难的 我学到了很多东西

哈哈哈 记录一下

然后 就没然后了

哥们去准备期末考试了

好烦 晚上就要考 还有3个小时

好的 本题结束 感谢观看

Orz
