---
title: reverse-hash暴破实例
author: IX221
blog_name: 摘星阁
blog_url: https://ix221.github.io/
source_url: https://ix221.github.io/2023/02/25/reverse-hash%E6%9A%B4%E7%A0%B4%E5%AE%9E%E4%BE%8B
published_at: '2023-02-25'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Reverse
summary: 看题目 考点是hash算法 直接拖入ida 看啥逻辑 跟入4113F2 打开MSDN去查看这个模块 看是什么hash 贴网站 <https://learn.microsoft.com/en-us/windows/win32/seccrypto/alg-id>
  欧克 是sha1 以一行00 + 00 00 00 分开了...
license: 版权归原作者所有
content_hash: sha256:545d80685648ea12e299ba144d9481785b6021c0d4c074f543ad791d91ce0d4f
---

> **原文标题**：reverse-hash暴破实例
> **作者 / 博客**：IX221（[摘星阁](https://ix221.github.io/)）
> **原文链接**：<https://ix221.github.io/2023/02/25/reverse-hash%E6%9A%B4%E7%A0%B4%E5%AE%9E%E4%BE%8B>
> **发布日期**：2023-02-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# NewStarCTF 公开赛 - week4hash

看题目 考点是hash算法

直接拖入ida 看啥逻辑

![image-20230225200637257](./images/01.webp)

跟入4113F2

![image-20230225200713660](./images/02.webp)

打开MSDN去查看这个模块 看是什么hash

贴网站 <https://learn.microsoft.com/en-us/windows/win32/seccrypto/alg-id>

![image-20230225200800012](./images/03.webp)

欧克 是sha1

![image-20230225201037576](./images/04.webp)

![image-20230225201150603](./images/05.png)

以一行00 + 00 00 00 分开了

放入Sublime整理一下

```bash
text = ['A2F17ED1C6A8BC31769CDF654DF4B8A937042CB6', '0CA8A2EDB0C1D34A432A5A4464E0D6ABD847C831',
        'C359D69F3F08BB920F2C3B51133205533462093E', 'CC5C3FE6E7356A26A134CFF5633349F597C40A9D',
        '4AC4BB3F27F245BA9178651AA5CDEDCBB2862E2A', 'A01E33F4DCDB6BA1AE9F34A97CF8F6DEEEDF1A8D',
        'D3AF70912A8C1B22CFDECE071BA36BC4662B58FA', '9395EAB195D25B676D7D07075D3838A9AC19DF21',
        'FDB43C5EF76ECDA0C1661D6D199B5BFAC1DB538A', 'DA8E9997A010BE78B20108CE79FEC1FB9C63D8DC',
        '809DA627F1AD01D65864C376E3179B62D9D74261', '8F61EE21AC7579626934E0FFB6A62B3D4A82EEC4',
        'E2A954758FDB61F869998E9788B7B7E48480B832', 'B8E3349B97532B27AA62B8718B68240179158144']
```

然后兴高采烈找个在线解密网站

贴一下 网站 还是很好用的 **免费**

<https://md5.cn/>

哎 妹解出来

![image-20230225201508946](./images/06.webp)

哥们菜菜 就去找了个暴破脚本

改一改 跑一下

贴exp

```python
import hashlib
import itertools

text = ['A2F17ED1C6A8BC31769CDF654DF4B8A937042CB6', '0CA8A2EDB0C1D34A432A5A4464E0D6ABD847C831',
        'C359D69F3F08BB920F2C3B51133205533462093E', 'CC5C3FE6E7356A26A134CFF5633349F597C40A9D',
        '4AC4BB3F27F245BA9178651AA5CDEDCBB2862E2A', 'A01E33F4DCDB6BA1AE9F34A97CF8F6DEEEDF1A8D',
        'D3AF70912A8C1B22CFDECE071BA36BC4662B58FA', '9395EAB195D25B676D7D07075D3838A9AC19DF21',
        'FDB43C5EF76ECDA0C1661D6D199B5BFAC1DB538A', 'DA8E9997A010BE78B20108CE79FEC1FB9C63D8DC',
        '809DA627F1AD01D65864C376E3179B62D9D74261', '8F61EE21AC7579626934E0FFB6A62B3D4A82EEC4',
        'E2A954758FDB61F869998E9788B7B7E48480B832', 'B8E3349B97532B27AA62B8718B68240179158144']

# print(hashlib.sha1('fla'.encode()).hexdigest())

for i in range(len(text)):
    print(len(text[i]))

modle = list(itertools.product(
    ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
     'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
     'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', '{', '}', '_', '!', '@', '|'],
    repeat=3))

i = -1
flag = ''

for k in range(len(text)):
    while True:
        i += 1
        # print(modle[i])
        str = ''.join(modle[i])

        if hashlib.sha1(str.encode()).hexdigest() in text[k].lower():
            print('correct: ', str)
            # input()
            flag += str
            break
        else:
            print('[-]:' + str)
    i = -1
print(flag)
```

``

提交一下 过啦

Orz Orz

（又偷到一招） bushi 又学到一招

# 总结

学到了 个 暴破脚本

然后贴一下itertools 是啥模块

![image-20230225202228811](./images/07.webp)

好的 本期结束

感谢观看

Orz
