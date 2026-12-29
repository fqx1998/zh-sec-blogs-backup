---
title: PHP中非法参数名问题分析
author: D05TL3
blog_name: D05TL3's blog
blog_url: https://ml-hacker.github.io/
source_url: https://ml-hacker.github.io/posts/php-parameter
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- delete blog
- 安全
- 博客
summary: Web 安全知识点的原理分析与实践记录。
license: 版权归原作者所有
content_hash: sha256:2345adfbbf6c0127ea44e13a1b21361426412af04e00398bf4583e2c96a46ae1
---

> **原文标题**：PHP中非法参数名问题分析
> **作者 / 博客**：D05TL3（[D05TL3's blog](https://ml-hacker.github.io/)）
> **原文链接**：<https://ml-hacker.github.io/posts/php-parameter>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 基础

### tip: PHPversion <8.0

源代码：

```tag
<?php
highlight_file(__FILE__);
error_reporting(0);

$var  = $_REQUEST['D T.'];
var_dump($_REQUEST);

echo '</br>';
echo phpversion();
```

可以看见这里做了一个传参，参数名为`D T.` 我们可以试一下传参

![](./images/01.webp)

可以看见这里将空格和`.`号做了转义变成了`_`

同样的我们举例子·

```tag
<?php
highlight_file(__FILE__);
error_reporting(0);

$var  = $_REQUEST['D_T.'];
var_dump($_REQUEST);

echo '</br>';
echo phpversion();
```

明显可以知道，我们无法传入我们需要的参数

那么此时要用到一个phpversion<8的特性：当传入的参数中含有`[`时，`[`会被转义成`_`但是后面的参数就不会被转义
也就是说

![](./images/02.webp)

可以看见我们传入的参数名是正确的

# 分析

首先，从php官网查看

![](./images/03.webp)

发现了这个特性
然后我们去github找到对应的代码

![](./images/04.webp)

可以看见这里对转义写的很明白了
所以我们在php8中可以预见

![](./images/05.webp)

后面的点号也被转义了

# 示例

```tag
<?php
highlight_file(__FILE__);
error_reporting(0);
$query = $_SERVER['QUERY_STRING'];
if (preg_match('/_|%5f|\.|%2E/i', $query)){
    die('you are a hacker!');
}
$var  = $_REQUEST['D_T_'];
var_dump($_REQUEST);

echo '</br>';
echo phpversion();
```

这时候，需要你去传入D_T_这个参数，这个时候可以看见

> query=query = query=_SERVER['QUERY_STRING'];

对传入的参数也做了限制，无法直接传入`_`所以我们就可以利用php的特性

![](./images/06.webp)

从而进行绕过

简单的举个CTF中的例子

```tag
<?php
highlight_file(__FILE__);
error_reporting(0);
$query = $_SERVER['QUERY_STRING'];
if (preg_match('/_|%5f|\.|%2E/i', $query)){
    die('you are a hacker!');

}
$var  = $_REQUEST['D_T.'];
$b  = $_GET['b'];
var_dump($_REQUEST);
if(is_null($var)){
    eval($b);
}else{

    echo '没有成功！';

}
echo '</br>';
echo phpversion();
```

所以我们的playload就是`http://127.0.0.1/1/1.php?D T[=1&b=phpinfo();`

![](./images/07.webp)
