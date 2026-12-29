---
title: 密码学脚本记录
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2022/05/%E5%AF%86%E7%A0%81%E5%AD%A6%E8%84%9A%E6%9C%AC%E8%AE%B0%E5%BD%95
published_at: '2022-05-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 密码学\脚本
summary: 看题目中由 encode 可以猜到是一种编码方式 来源 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 <?php /* convert_uudecode() 函数对 uuencode 编码的字符串进行解码。
  该函数常与 convert_uuencode() 函数一起使用。 */ $str =...
license: 版权归原作者所有
content_hash: sha256:3d2b232c37f74870321319241270f637c6505b6a5c93e2fa273fae55eea87288
---

> **原文标题**：密码学脚本记录
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2022/05/%E5%AF%86%E7%A0%81%E5%AD%A6%E8%84%9A%E6%9C%AC%E8%AE%B0%E5%BD%95>
> **发布日期**：2022-05-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

May 6, 2022

[#密码学\脚本](/tags/%E5%AF%86%E7%A0%81%E5%AD%A6%5C%E8%84%9A%E6%9C%AC/)

3 min read

目录

> 看题目中由 encode 可以猜到是一种编码方式 [来源](https://www.21r000.xyz/article/fb6d43a6.html)

```
<?php
/*
convert_uudecode() 函数对 uuencode 编码的字符串进行解码。
该函数常与 convert_uuencode() 函数一起使用。
*/

$str = "Hello world!";
// 对字符串进行编码
$encodeString = convert_uuencode($str);
echo $encodeString . "<br>";

// 对字符串进行解码(注意转义字符)
$decodeString = convert_uudecode($encodeString);
echo $decodeString;
?>
```

去这里运行试试>>>[PHP在线运行](https://www.dooccn.com/php/)

> 脚本[来源](https://blog.csdn.net/shuaicenglou3032/article/details/116953015)

## 异性相吸

最近出现了一个奇葩观点，说性别都不一样，怎么能谈恋爱？为了证明这个观点错误，请大家证明异性是相吸的。 注意：得到的 flag 请包上 flag{} 提交

> [正解](https://blog.csdn.net/qq_53315404/article/details/112972049)

```
key=open('key.txt').read()
se=open('密文.txt').read()
flag=''
for i in range(0,len(key)):
    res=ord(key[i])^ord(se[i])
    flag=flag+chr(res)
print(flag)
```

[#密码学\脚本](/tags/%E5%AF%86%E7%A0%81%E5%AD%A6%5C%E8%84%9A%E6%9C%AC/)
