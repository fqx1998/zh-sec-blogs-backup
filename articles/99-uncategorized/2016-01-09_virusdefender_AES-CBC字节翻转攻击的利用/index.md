---
title: AES CBC字节翻转攻击的利用
author: virusdefender
blog_name: virusdefender's blog
blog_url: https://strcpy.me/
source_url: https://strcpy.me/index.php/archives/651
published_at: '2016-01-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 2016-01-09 今天看到这样一道题 大致的做法就是控制$b里面包含uid=1，但是因为加密密钥不知道，所以并不能控制，后来发现这个是利用了 CBC 密文分组的一个问题。 CBC 模式的全称是密文分组链接模式（Cipher
  Block Chainning)。在CBC模式中，首先将明文分组与前一个密文分组进行 xor...
license: 版权归原作者所有
content_hash: sha256:417d0e4e36e41914f469a7ed586145739b1bf5f0f5b565d20706aa0f1b13c32c
---

> **原文标题**：AES CBC字节翻转攻击的利用
> **作者 / 博客**：virusdefender（[virusdefender's blog](https://strcpy.me/)）
> **原文链接**：<https://strcpy.me/index.php/archives/651>
> **发布日期**：2016-01-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*2016-01-09*

今天看到这样一道题

```php
<!-- please login as uid=1!-->
<?php
include("AES.php");
highlight_file('index.php');
$v = "1234567890abcdef1234567890abcdef1234567890abcdef1234567890auid=9;123123123123";
$b = array();
$enc = @encrypt($v);
$b = isset($_COOKIE[user])?@decrypt(base64_decode($_COOKIE[user])):$enc;
$uid = substr($b,strpos($b,"uid")+4,1);
echo 'uid:'.$uid.'<br/>';
if ($uid == 1){
        echo $flag;
}
else {
        echo "Hello Client!";
}
setcookie("user",base64_encode($enc));
?>
uid:9
Hello Client!
```

大致的做法就是控制`$b`里面包含`uid=1`，但是因为加密密钥不知道，所以并不能控制，后来发现这个是利用了 CBC 密文分组的一个问题。

CBC 模式的全称是密文分组链接模式（Cipher Block Chainning)。在CBC模式中，首先将明文分组与前一个密文分组进行 xor 运算，然后再进行加密，当加密第一个明文分组时，由于不存在“前一个密文分组”，因此需要事先准备一个长度为一个分组的比特序列来代替“前一个密文分组”，这个比特序列称为初始化向量（Initialization vector)，通常缩写为 IV,如果每次都使用相同的初始化向量（IV），当用同一密钥对同一明文进行加密时，所得到的密码一定是相同的，所以每次加密时都会随机产生一个不同的比特序列来作为初始化向量，避免这种情况产生。

见示意图

![2015022703012929473.png](./images/01.webp)

这样的话，解密的时候是本组的明文与上一组的密文进行反 xor 操作就可以了，如果我们控制了上一组的密文，那就可以控制本组的明文了。

首先将明文分组

```
1234567890abcdef
1234567890abcdef
1234567890abcdef
1234567890auid=9
;123123123123
```

根据之前的算法原理，以第4组为例，设 A = 第四组解密后的值、B = 第三组的密文，则 C = A xor B -> "1234567890auid=9"

这样的话，就可以反推得到 A = B xor C，很容易就写出反向的公式

```php
<?php
$enc = base64_decode("S9PsFp43k9VgyrggRHLbISjUAjwzSSPPajrF9Dzz0o/ieSZbxwGjTJ5xhAZEi5tDBjvwsQtH0BynlLC0p0F0zOZMx25M6iekcLvX//MNKSA=");
$enc[47] = chr(ord($enc[47]) ^ ord("9") ^ ord ("1"));
echo base64_encode($enc);
?>
```

然后提交就好了

![QQ20160109-4.png](./images/02.webp)

参考 <http://drops.wooyun.org/tips/7828>

---

[#安全](https://strcpy.me/tags/%E5%AE%89%E5%85%A8/)
[#CTF](https://strcpy.me/tags/ctf/)
|
微信打赏 |
转载必须注明原文链接

![微信打赏二维码](./images/03.webp)

## 欢迎评论

昵称

邮箱

评论内容

提交
