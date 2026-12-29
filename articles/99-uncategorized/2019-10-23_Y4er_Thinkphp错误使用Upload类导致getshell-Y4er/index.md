---
title: Thinkphp错误使用Upload类导致getshell | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/thinkphp-upload-file
published_at: '2019-10-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 熟悉 thinkphp 的应该知道， upload() 函数不传参时为多文件上传，整个 $FILES 数组的文件都会上传保存。
license: 版权归原作者所有
content_hash: sha256:e223a6ba02a3c3592d7821c1186eb89c3a193e4beecc4e6335e2c23f9a0881e4
---

> **原文标题**：Thinkphp错误使用Upload类导致getshell | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/thinkphp-upload-file>
> **发布日期**：2019-10-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# Thinkphp错误使用Upload类导致getshell

熟悉 thinkphp 的应该知道， upload() 函数不传参时为多文件上传，整个 $FILES 数组的文件都会上传保存。

Y4er2019年10月23日2 分钟阅读

对tp的错误使用导致的。

本文来自RoarCTF的 [simple_upload](https://github.com/berTrAM888/RoarCTF-Writeup-some-Source-Code/tree/master/Web/simple_upload)

源代码

```php
<?php
namespace Home\Controller;

use Think\Controller;

class IndexController extends Controller
{
    public function index()
    {
        show_source(__FILE__);
    }
    public function upload()
    {
        $uploadFile = $_FILES['file'] ;

        if (strstr(strtolower($uploadFile['name']), ".php") ) {
            return false;
        }

        $upload = new \Think\Upload();// 实例化上传类
        $upload->maxSize  = 4096 ;// 设置附件上传大小
        $upload->allowExts  = array('jpg', 'gif', 'png', 'jpeg');// 设置附件上传类型
        $upload->rootPath = './Public/Uploads/';// 设置附件上传目录
        $upload->savePath = '';// 设置附件上传子目录
        $info = $upload->upload() ;
        if(!$info) {// 上传错误提示错误信息
          $this->error($upload->getError());
          return;
        }else{// 上传成功 获取上传文件信息
          $url = __ROOT__.substr($upload->rootPath,1).$info['file']['savepath'].$info['file']['savename'] ;
          echo json_encode(array("url"=>$url,"success"=>1));
        }
    }
}
```

源码中限制了$_FILES[file]文件名不能是.php文件，得想办法绕过。 **$upload->allowExts** 并不是 **Think\Upload** 类的正确用法，所以 **allowexts** 后缀名限制是无效的。

熟悉 **thinkphp** 的应该知道， **upload()** 函数不传参时为多文件上传，整个 **$_FILES** 数组的文件都会上传保存。

题目中只限制了 **$_FILES[file]** 的上传后缀，也只给出 **$_FILES[file]** 上传后的路径，那我们上传多文件就可以绕过 **php** 后缀限制。

![20191023211558](./images/01.webp)

下一步就是要知道上传后的php文件名。看一下 **think\upload** 类是怎么生成文件名的

<https://github.com/berTrAM888/RoarCTF-Writeup-some-Source-Code/blob/master/Web/simple_upload/docker/html/ThinkPHP/Library/Think/Upload.class.php#L27>

```php
'saveName'     => array('uniqid', ''), //上传文件命名规则，[0]-函数名，[1]-参数，多个参数使用数组
```

可以看到使用的是uniqid来生成文件名，同时上传txt文件跟php文件，txt上传后的文件名跟php的文件名非常接近。我们只需要构造Burp包，遍历爆破txt文件名后三位 **0-9 a-f** 的文件名，就能猜出php的文件名。

把 **$upload->allowExts** 替换成 **$upload->exts** 就可以修补这个漏洞了。

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**MSSQL使用CLR程序集来执行命令**](/posts/mssql-execute-command-with-clr-assemblies/)

[下一篇 →**Java 反序列化基础**](/posts/java-deserialization-1/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月26日6 分钟阅读

## [dnlib使用](/posts/dnlib-usage/)

前言 看了老外的白皮书兴高采烈去挖洞了，然后发现人家挖洞是黑名单，我挖洞是白名单。需要自己找gadget，可是一个一个找构造函数、getter、setter是真的慢，干脆学一下 看能不能整个.net的tabby出来算求。

[#.NET](/tags/.NET/)[#dnlib](/tags/dnlib/)

[→](/posts/dnlib-usage/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月26日2 分钟阅读

## [Apache ActiveMQ RCE](/posts/apache-activemq-rce/)

这里可以调用任意类的一个string类型的有参公有构造函数，很容易想到ClassPathXmlApplicationContext。

[#ActiveMQ](/tags/ActiveMQ/)[#RCE](/tags/RCE/)

[→](/posts/apache-activemq-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月23日5 分钟阅读

## [dotnet反序列化新链学习](/posts/dotnet-new-gadget/)

@chudyPB在Hexacon 2023会议上发布了他的dotnet反序列化的研究白皮书，一个长达124页的pdf，这是我看过最强的一篇关于dotnet序列化漏洞的文章。

[#.NET](/tags/.NET/)

[→](/posts/dotnet-new-gadget/)
