---
title: PHP CTF tricks parse_str and loose comparison
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2017/09/29/PHP-CTF-tricks-parse-str-and-loose-comparison
published_at: '2017-09-29'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- PHP CTF tricks
- parse_str
- loose comparison
summary: 0x00 题目123456789101112131415161718<meta charset="utf-8"><?phperror_reporting(0);if (empty($_GET['str'])) { show_source(__FILE__);
  die();}else{ include('flag.php...
license: 版权归原作者所有
content_hash: sha256:f3c61ae4669a56e5a74b28470c7106e60a0e0ad1d390422a911f4305dd5d861f
---

> **原文标题**：PHP CTF tricks parse_str and loose comparison
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2017/09/29/PHP-CTF-tricks-parse-str-and-loose-comparison>
> **发布日期**：2017-09-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

```php
<meta charset="utf-8"><?phperror_reporting(0);if (empty($_GET['str'])) {    show_source(__FILE__);    die();}else{    include('flag.php');    $url = "www.hackfun.org";    $str = $_GET['str'];    @parse_str($str);    if ($url[0] != 'QNKCDZO' && md5($url[0]) == md5('QNKCDZO')) {        echo $flag;    }else{        exit('Try angain :-)');    }}?>
```

## 0x01 解题

要得到flag首先要使`if ($url[0] != 'QNKCDZO' && md5($url[0]) == md5('QNKCDZO'))`成立，也就是`$url[0] != 'QNKCDZO'`和`md5($url[0]) == md5('QNKCDZO')`都成立，如果str正常传入情况下，`$url[0]`的值是’w’，满足第一个条件`$url[0] != 'QNKCDZO'`，但是不满足`md5($url[0]) == md5('QNKCDZO')`，但是代码中写了`@parse_str($str)`;，而[parse_str()](http://www.w3school.com.cn/php/func_string_parse_str.asp)函数会把参数字符串当做php变量解析，也就是如果str传入的是`url[0]=hello`，那么就会解析成一个数组url，且数组url的第一个值为hello，此时`$url[0] != 'QNKCDZO'`成立，`md5($url[0]) == md5('QNKCDZO')`不成立，但是至少`$url[0]`的值可控了，仔细研究`md5($url[0]) == md5('QNKCDZO')`，可以发现`md5('QNKCDZO')`的值为字符型的’0e830400451993494058024219903391’，但是根据[PHP手册](http://php.net/manual/zh/language.operators.comparison.php)的描述：如果比较一个数字和字符串或者比较涉及到数字内容的字符串，则字符串会被转换为数值并且比较按照数值来进行。其中0e是科学计数法，因为涉及到数字内容，所以就会转换为数值，而’0e830400451993494058024219903391’转换为数值也就是0*(10^830400451993494058024219903391) = 0，所以我们只需要使`url[0]`的MD5值为类似0e开头后面全为数字的字符串就可以让`md5($url[0]) == md5('QNKCDZO')`成立，通过搜索发现很多字符串都满足条件，具体满足条件的列表可看。

- [0e开头MD5 python生成脚本 PHP哈希弱类型比较缺陷](http://blog.csdn.net/kalbertlee/article/details/70213392)
- [PHP处理0e开头md5哈希字符串缺陷/bug](http://www.cnblogs.com/Primzahl/p/6018158.html)

我们选取240610708作为`url[0]`的值，也就是使str传入的值为`url[0]=240610708`，此时`$url[0] != 'QNKCDZO'`成立，且`md5($url[0]) == md5('QNKCDZO')`也成立：

![flag](./images/01.webp)
