---
title: ctfhub-rce | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2022/04/ctfhub-rce
published_at: '2022-05-02'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: ctfhub rce
license: 版权归原作者所有
content_hash: sha256:e8482e8da04ef84a656af581276c1da480dfabae573406904bde9a4550c8264b
---

> **原文标题**：ctfhub-rce | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2022/04/ctfhub-rce>
> **发布日期**：2022-05-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了CTFHub上的一个RCE漏洞——远程代码执行（RCE）。该漏洞允许攻击者向后台服务器注入操作系统命令或代码，从而控制服务器。文章详细解释了eval函数的使用方式，以及如何通过文件包含和phpinfo等手段来利用该漏洞获取flag。文章还提供了关于命令注入、过滤空格和运算符等方面的技巧和练习方法，旨在帮助读者更好地理解和利用此类漏洞。

ctfhub-rce

rce：远程代码执行漏洞
分为远程命令执行 ping 和远程代码执行 evel。
**其实这就是一个接口，可以让攻击者直接向后台服务器远程注入操作系统命令或者代码，从而控制后台系统，这就是 RCE 漏洞**。相当于直接操控服务器电脑的 cmd 命令行！高危漏洞！

## eval 执行

PHP

```php
<?php
    if(isset($_REQUEST['cmd'])){
        eval($_REQUEST['cmd']);
    }
	else{
        highlight_file(__FILE__);
    }
?>
```

传参给 cmd 来 eval

PHP

```php
/?cmd=system("ls /");//此处因为根目录无flag 所以看上一级目录
```

找到后 再 cat /flag_****

## 文件包含

这里使用 strpos 函数

> strpos:查找字符串首次出现的位置
>
> int strpos ( string haystack,mixedhaystack , mixed haystack,mixedneedle [, int $offset = 0 ] )

题目使用

PHP

```php
if(!strpos($_GET["file"],"flag")){//无flag字符即可运行
    include $_GET["file"];
}
```

来包含文件，而下方给出的 shell.txt 含有 eval 漏洞

于是包含它（shell.txt 没有“flag”字符 所以这里 strpos 没影响）

![image-20220218182857507](https://blog.s1rius.space/img/404.webp)

通过 get(包含文件) post(传参)并用来得到 flag

## php info

PHP

```php
<?php
if (isset($_GET['file'])){
	if ( substr($_GET["file"], 0, 6) === "php://" ) {
        include($_GET["file"]);
         }
    else {
        echo "Hacker!!!";
    	}}
else {
    highlight_file(__FILE__);}?>
<hr>i don't have shell, how to get flag? <br><a href="phpinfo.php">phpinfo</a>
```

点击 phpinfo 链接 可查看 php 环境

### php://input

C

```c
/*php:// — 访问各个输入/输出流（I/O streams）

PHP 提供了一些杂项输入/输出（IO）流，允许访问 PHP 的输入输出流、标准输入输出和错误描述符，   内存中、磁盘备份的临时文件流以及可以操作其他读取写入文件资源的过滤器。

php://input是个可以访问请求的原始数据的只读流。
```

![image-20220218162728184](https://blog.s1rius.space/img/404.webp)

## 读取源代码

看环境 无法使用 php://input

Shell

```shell
<?php
error_reporting(E_ALL);
if (isset($_GET['file'])) {
    if ( substr($_GET["file"], 0, 6) === "php://" ) {
        include($_GET["file"]);
    } else {
        echo "Hacker!!!";
    }
} else {
    highlight_file(__FILE__);
}
?>
```

但还必须是 php://开头

### [php://filter](https://www.php.net/manual/zh/wrappers.php.php)

![image-20220219174206504](https://blog.s1rius.space/img/404.webp)

![image-20220219112308277](https://blog.s1rius.space/img/404.webp)

## 远程包含

同 phpinfo 做法相同

## 命令注入

输入命令

Shell

```shell
127.0.0.1;ls
```

然后 cat 时出现了问题

输出被限制了

于是用管道符号来限制输出 base64

得到后再解码

![image-20220218170811553](https://blog.s1rius.space/img/404.webp)

## 过滤 cat

PHP

```php
<?php
$res = FALSE;
if (isset($_GET['ip']) && $_GET['ip']) {
    $ip = $_GET['ip'];
    $m = [];
    if (!preg_match_all("/cat/", $ip, $m)) {//过滤了cat
        $cmd = "ping -c 4 {$ip}";
        exec($cmd, $res);
    }
    else {
        $res = $m;
    }
}
?>

<pre>
<?php
    if ($res) {
        print_r($res);
    }
?>
</pre>
<?php
	show_source(__FILE__);
?>
</body>
</html>
```

## more

Linux more 命令类似 cat ，不过会以一页一页的形式显示，更方便使用者逐页阅读，而最基本的指令就是按空白键（space）就往下一页显示，按 b 键就会往回（back）一页显示，而且还有搜寻字串的功能（与 vi 相似），使用中的说明文件，请按 h 。

INI

```ini
more [-dlfpcsu] [-num] [+/pattern] [+linenum] [fileNames..]
```

![image-20220218171602745](https://blog.s1rius.space/img/404.webp)

## 过滤空格

在 linux 里空格可用< 或 ${IFS}代替

![image-20220218171910282](https://blog.s1rius.space/img/404.webp)

## 过滤运算符

cat [file]|base64 还可以用 base64 [file]

PHP

```php
<?php
$res = FALSE;
if (isset($_GET['ip']) && $_GET['ip']) {
    $ip = $_GET['ip'];
    $m = [];
    if (!preg_match_all("/(\||\&)/", $ip, $m)) {
        $cmd = "ping -c 4 {$ip}";
        exec($cmd, $res);
    } else {
        $res = $m;
    }
}
?>
```

![image-20220219104650896](https://blog.s1rius.space/img/404.webp)

## 综合练习

PHP

```php
!preg_match_all("/(\||&|;| |\/|cat|flag|ctfhub)/", $ip
```

;可以用%0a(url 编码) cat 用 base64 flag 用正则 f*** *lag 等 空格用 ${IFS}

![image-20220219105932534](https://blog.s1rius.space/img/404.webp)

![image-20220219110644693](https://blog.s1rius.space/img/404.webp)

![image-20220219110736333](https://blog.s1rius.space/img/404.webp)

[#web](/tags/web/) [#rce](/tags/rce/) [#ctfhub](/tags/ctfhub/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2022/04/ctfhub-rce/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
