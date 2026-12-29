---
title: PHP死亡exit()绕过
author: sunempty
blog_name: sunempty
blog_url: https://sun1028.top/
source_url: https://sun1028.top/2025/07/22/php%E6%AD%BB%E4%BA%A1exit%E7%BB%95%E8%BF%87
published_at: '2025-07-22'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web
- Java
- CTF
- 学习笔记
- sunempty
summary: file_put_contents($filename,”<?php exit();”.$content […]
license: 版权归原作者所有
content_hash: sha256:21e3618024683911a972dd1bb0e702d7756c6f38ba04d85b98127ac6160e61d0
---

> **原文标题**：PHP死亡exit()绕过
> **作者 / 博客**：sunempty（[sunempty](https://sun1028.top/)）
> **原文链接**：<https://sun1028.top/2025/07/22/php%E6%AD%BB%E4%BA%A1exit%E7%BB%95%E8%BF%87>
> **发布日期**：2025-07-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
file_put_contents($filename,”<?php exit();”.$content);
```

前提就是$filename和$content可控

相对简单来说就是要把<? php exit();给干掉

所以我们要利用php://filter协议可以写入文件

那么原理是什么呢？

```
通过伪协议把文件当作文本流、非 PHP 代码、压缩文件等其他形式解析，从而避免 PHP 正常解析 exit() 语句！
```

也可以这么理解，用协议的话会用过滤器进行编码，目标就是把<? php exit();解码成php不认识的字符，而我们构造的内容可以正常的解码出来

我去参考了[P牛的文章](https://www.leavesongs.com/PENETRATION/php-filter-magic.html)

`<? php exit();`实际上是一个XML标签（我的理解是它符合XML中的写法），然后就可以利用strip_tags函数去除它

再解释一下strip_tags函数

```
strip_tags() 是 PHP 的一个函数，用来去除字符串中的 HTML 和 PHP 标签，也可以去除XML标签，其实只要是这样的<tag>就会给去除
```

```
示例：
$string = "<b>Hello</b> <i>world</i>";
echo strip_tags($string);  // 输出: Hello world
​
echo strip_tags($string, '<b>');  // 输出: <b>Hello</b> world
```

刚好php://filter就是支持这个方法的

php允许使用多个过滤器，可以先将webshell用base64编码，在调用完成strip_tags后再进行base64-encode

但是注意base64编码有个问题，就是特殊符号没办法进行编码，而且base64编码是以=作为结尾的，所以正常解码到=就会解码结束，所以会导致我们过滤器解码失败，从而报错

同时也可以使用rot13编码完成

```
php://filter/write=string.rot13|cuc cucvasb();|/resource=shell.php
```
