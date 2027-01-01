---
title: 软连接&&getshell
author: cl1mb3r
blog_name: cl1mb3r的小站
blog_url: https://c11mb3r.github.io/
source_url: https://c11mb3r.github.io/2024/03/01/%E8%BD%AF%E8%BF%9E%E6%8E%A5
published_at: '2024-03-01'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: 软连接 软连接是linux中一个常用命令， 它的功能是为某一个文件在另外一个位置建立一个同步的链接。软连接类似与c语言中的指针，传递的是文件的地址。简单说，通过软连接将文件a与文件b连接在一起，那么我们对文件a的操作都会转换成对文件b的操作。
  [CISCN 2023] unzip 开题，发现文件上传。 随便上传一个文件...
license: 版权归原作者所有
content_hash: sha256:8a8cdfabf04e226e26a68bf4146993637e9689c57fe1de9d8fb50fd5408cf162
---

> **原文标题**：软连接&&getshell
> **作者 / 博客**：cl1mb3r（[cl1mb3r的小站](https://c11mb3r.github.io/)）
> **原文链接**：<https://c11mb3r.github.io/2024/03/01/%E8%BD%AF%E8%BF%9E%E6%8E%A5>
> **发布日期**：2024-03-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 软连接

软连接是linux中一个常用命令， 它的功能是为某一个文件在另外一个位置建立一个同步的链接。软连接类似与c语言中的指针，传递的是文件的地址。简单说，通过软连接将文件`a`与文件`b`连接在一起，那么我们对文件`a`的操作都会转换成对文件`b`的操作。

# [CISCN 2023] unzip

![image-20240301162525944](./images/01.webp)

开题，发现文件上传。

随便上传一个文件后发现。

![image-20240301163026497](./images/02.webp)

分析一下这个代码

```php
 <?php
error_reporting(0);
highlight_file(__FILE__);

$finfo = finfo_open(FILEINFO_MIME_TYPE);
if (finfo_file($finfo, $_FILES["file"]["tmp_name"]) === 'application/zip'){
    exec('cd /tmp && unzip -o ' . $_FILES["file"]["tmp_name"]);
};

//only this!
```

首先提示我们要上传一个zip文件，然后程序会打卡`tmp`文件夹，然后解压这个压缩包，也就是说我们上传的内容会被解压到`tmp`文件夹下，但是我们无法访问`tmp`文件夹，及时上传一个包含木马的压缩包，也无法利用。

那么这时，我们就可以使用软连接的方法，首先建立一个`tmp`与根目录`/var/www/html`的软连接，那么我们在`tmp`文件下解压，就相当于在根目录下解压，这时候我们的木马可以被执行。

![image-20240301163707706](./images/03.webp)

这样我们就创建了一个指向`\var\www\html`的文件夹`link`

对`link`进行压缩，压缩成l`ink.zip`

![1](./images/04.webp)

我们接下来要删除`link`文件夹（防止文件重名），因为我们下一步要在`link`中写入木马。

![2](./images/05.webp)

将新的`link` 文件压缩成新的压缩包

![3](./images/06.webp)

这时候我们先上传`link.zip` 创建软连接，然后上传含有木马的文件`links.zip`这样我们的木马文件`shell.php`就会被解压到根目录，我们访问这个文件就可以getshell。
