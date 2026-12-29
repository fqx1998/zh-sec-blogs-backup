---
title: 通过hook eval解密混淆的PHP文件 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/hook-eval
published_at: '2020-02-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- PHP
- shell
summary: 本文主要针对第二种，而单文件加密的一般都是对源码进行字符串操作，比如对字符串移位、拼接，或者重新定义变量，重新赋值数组，总之就是尽可能减少程序可读性。
license: 版权归原作者所有
content_hash: sha256:3806fa176c35d7d1f92339e04fa962c1f1ec5f901ed9f266fa4d9fccdeaee09f
---

> **原文标题**：通过hook eval解密混淆的PHP文件 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/hook-eval>
> **发布日期**：2020-02-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[二进制](/categories/%E4%BA%8C%E8%BF%9B%E5%88%B6/)

# 通过hook eval解密混淆的PHP文件

本文主要针对第二种，而单文件加密的一般都是对源码进行字符串操作，比如对字符串移位、拼接，或者重新定义变量，重新赋值数组，总之就是尽可能减少程序可读性。

Y4er2020年2月2日3 分钟阅读

[#PHP](/tags/PHP/)[#shell](/tags/shell/)

文章目录

[PHP混淆原理](#php混淆原理)[hook eval](#hook-eval)[参考链接](#参考链接)

扒开加密shell的底裤。

想找一款好用的大马，还得分析分析有没有后门，但很多大马都是加密的，于是想试试能不能解密这些鬼代码，遂有此文。

## PHP混淆原理

一般来讲，混淆分为两种

1. 利用拓展进行加密
2. 不需要拓展，单文件加密

本文主要针对第二种，而单文件加密的一般都是对源码进行字符串操作，比如对字符串移位、拼接，或者重新定义变量，重新赋值数组，总之就是尽可能减少程序可读性。但是所有加密过的代码都会经过多次eval来重新还原为php代码执行，所以我们可以hook PHP中的eval函数来输出经过eval函数的参数，参数就是源码。

## hook eval

PHP中的eval函数在Zend里需要调用zend_compile_string函数，我们写一个拓展直接hook这个函数就行了。不过我不会写c代码，所以参考网上的文章，在GitHub中找到了现成的一个拓展库。

<https://github.com/bizonix/evalhook> 需要编译，不过我在文末提供了编译好的so文件。

修改 evalhook.c 中这部分代码，否则只能在命令行中使用。

![image](./images/01.webp)

```c
static zend_op_array *evalhook_compile_string(zval *source_string, char *filename TSRMLS_DC)
{
        int c, len, yes;
        char *copy;

        /* Ignore non string eval() */
        if (Z_TYPE_P(source_string) != IS_STRING) {
                return orig_compile_string(source_string, filename TSRMLS_CC);
        }

        len  = Z_STRLEN_P(source_string);
        copy = estrndup(Z_STRVAL_P(source_string), len);
        if (len > strlen(copy)) {
                for (c=0; c<len; c++) if (copy[c] == 0) copy[c] == '?';
        }
        php_printf("\n--------- Decrypt start ------------\n");
        php_printf(copy);
        php_printf("\n--------- Decrypt done ------------\n");
        return orig_compile_string(source_string, filename TSRMLS_CC);

}
```

centos php5.6+apache 然后运行

```
yum install http://rpms.remirepo.net/enterprise/remi-release-7.rpm
yum install --enablerepo=remi --enablerepo=remi-php56 php-devel
phpize && ./configure && make
```

将 evalhook/modules/evalhook.so 拷贝到 php 的拓展目录下，并且向php.ini中添加

```
extension=evalhook.so
```

重新启动apache之后，可以通过web访问php文件，会直接打印出源码。

拿一个大马举例，没加拓展之前访问。

![image](./images/02.webp)

加了拓展之后

![image](./images/03.webp)

## 参考链接

1. [解密混淆的PHP程序](http://weaponx.site/2018/04/27/%E8%A7%A3%E5%AF%86%E6%B7%B7%E6%B7%86%E7%9A%84PHP%E7%A8%8B%E5%BA%8F/)
2. <http://blog.evalbug.com/2017/09/21/phpdecode_01/>
3. <https://www.leavesongs.com/PENETRATION/unobfuscated-phpjiami.html>
4. <https://github.com/bizonix/evalhook>
5. [放一个我基于PHP 5.6.40编译好的so文件](https://gitee.com/Y4er/static/raw/master/hook.so)

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**Weblogic CVE-2016-3510 MarshalledObject反序列化绕过分析**](/posts/weblogic-cve-2016-3510/)

[下一篇 →**Weblogic CVE-2016-0638 StreamMessageImpl反序列化绕过分析**](/posts/weblogic-cve-2016-0638/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2019年6月30日2 分钟阅读

## [一个有趣的PHP一句话](/posts/insterest-shell/)

源代码是这样的。其实刚拿到这个shell的时候我挺蒙的，不知道该怎么去利用，然后分析了一下，发现其实也还简单，下面我们一起来看下。

[#PHP](/tags/PHP/)[#shell](/tags/shell/)

[→](/posts/insterest-shell/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年5月16日6 分钟阅读

## [Trend Micro Mobile Security 认证绕过/文件上传/文件包含 RCE](/posts/trend-micro-mobile-security-rce/)

WFUser权限绕过+setcertificatesconfig文件上传+getWidgetPoolManager文件包含，很明显的组合拳。

[#CVE](/tags/CVE/)[#PHP](/tags/PHP/)[#getshell](/tags/getshell/)[#bypass](/tags/bypass/)[#upload](/tags/upload/)

[→](/posts/trend-micro-mobile-security-rce/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2022年8月24日1 分钟阅读

## [Tomcat Upgrade Memshell](/posts/tomcat-upgrade-memshell/)

需要加一个Upgrade等于hello的头，并且Connection要为Upgrade。

[#Tomcat](/tags/Tomcat/)[#Java](/tags/Java/)[#shell](/tags/shell/)

[→](/posts/tomcat-upgrade-memshell/)
