---
title: fastcoll进行md5碰撞
author: piiick
blog_name: piiick的博客
blog_url: https://piiick.github.io/
source_url: https://piiick.github.io/2024/10/27/fastcoll%E5%B7%A5%E5%85%B7md5%E7%A2%B0%E6%92%9E
published_at: '2024-10-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 前言：记录一下fastcoll工具的使用 fastcoll做php题的时候有不少md5碰撞的题，fastcoll这个工具还蛮好用的。 网上下载fastcoll的exe程序，我把程序名改为了fastcoll.exe 我们再存在fastcoll的目录下打开cmd
  输入fastcoll.exe -h可以查看fastcoll的...
license: 版权归原作者所有
content_hash: sha256:1ab9e27b9f67b8ec2b736ccc3945d48743d94b9d24e2cb5db4bf8430a20cf94e
---

> **原文标题**：fastcoll进行md5碰撞
> **作者 / 博客**：piiick（[piiick的博客](https://piiick.github.io/)）
> **原文链接**：<https://piiick.github.io/2024/10/27/fastcoll%E5%B7%A5%E5%85%B7md5%E7%A2%B0%E6%92%9E>
> **发布日期**：2024-10-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 前言：

记录一下fastcoll工具的使用

#### fastcoll

做php题的时候有不少md5碰撞的题，fastcoll这个工具还蛮好用的。

网上下载fastcoll的exe程序，我把程序名改为了fastcoll.exe

我们再存在fastcoll的目录下打开cmd

输入`fastcoll.exe -h`可以查看fastcoll的命令

![](./images/01.webp)

常用的参数为`-p`和`-o`
我们首先创建一个名为test的txt文件，写入一个test

我们可以使用命令`fastcoll.exe -p test.txt -o md5_msg1.txt md5_msg2.txt`生成两个md5值相等的文件

![](./images/02.webp)

我们就生成了两个md5相等的文件，我们可以使用命令分别查看两个文件的md5值

`certutil -hashfile md5_msg1.txt MD5`

`certutil -hashfile md5_msg2.txt MD5`

![](./images/03.webp)

可以看到两个文件的md5相等，成功了。

#### do

##### SHCTF 2024 week1 MD5 Master

```php
<?php
highlight_file(__file__);

$master = "MD5 master!";

if(isset($_POST["master1"]) && isset($_POST["master2"])){
    if($master.$_POST["master1"] !== $master.$_POST["master2"] && md5($master.$_POST["master1"]) === md5($master.$_POST["master2"])){
        echo $master . "<br>";
        echo file_get_contents('/flag');
    }
}
else{
    die("master? <br>");
}
```

使用官方payload，test.txt文件写入MD5 master!

```php
<?php
$md51=file_get_contents('./md5_msg1.txt');
$md52=file_get_contents('./md5_msg2.txt');
$master = "MD5 master!";

if($md51 !== $md52 && md5($md51)===md5($md52)){
    echo "master1=".urlencode(substr($md51,strlen($master)));
    echo "&";
    echo "master2=".urlencode(substr($md52,strlen($master)));
}
```

这题只能bp才行而且传参最后不能有空格，还得加上&才行，有点(

![](./images/04.webp)

**或者**

可以使用在线工具碰撞[MD5 在线碰撞 - 百川在线工具箱 (chaitin.cn)](https://rivers.chaitin.cn/tools/md5fastcollision)

![](./images/05.webp)

写个php

```php
<?php
$hex1="4d4435206d6173746572210000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c1b4267b7af8c15bdd43f3b5c872ab73bb68aec4178e854614c6412d13b09c4b16c3d1e8ee87996a8b246b992f94546f9602335d1323ce4520e9c7c987820fbeca38ed14cc95aa9fe3aab474c59951b231f3b15f741d12f20bb530382b60a8c8cbab7848af04705cfb48ce5242840911cec5e61e421ccca0b9d01584ce250bf2";
$hex2="4d4435206d6173746572210000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c1b4267b7af8c15bdd43f3b5c872ab73bb68ae44178e854614c6412d13b09c4b16c3d1e8ee87996a8b246b992f14556f9602335d1323ce4520e9c74987820fbeca38ed14cc95aa9fe3aab474c59951b231f3b1df741d12f20bb530382b60a8c8cbab7848af04705cfb48ce5242040911cec5e61e421ccca0b9d01504ce250bf2";
echo "master1=".urlencode(hex2bin($hex1));
echo "&";
echo "master2=".urlencode(hex2bin($hex2));
```

手动把两个的`MD5+master%21`删除，bp传值

![](./images/06.webp)

#### 结语：

就这样吧
