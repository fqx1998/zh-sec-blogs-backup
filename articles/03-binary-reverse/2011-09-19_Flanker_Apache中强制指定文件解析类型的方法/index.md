---
title: Apache中强制指定文件解析类型的方法
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/apache%E4%B8%AD%E5%BC%BA%E5%88%B6%E6%8C%87%E5%AE%9A%E6%96%87%E4%BB%B6%E8%A7%A3%E6%9E%90%E7%B1%BB%E5%9E%8B%E7%9A%84%E6%96%B9%E6%B3%95
published_at: '2011-09-19'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Apache
- header set content-type
- 文件解析类型
summary: 在IIS中，可以很方便的规定文件的解析类型。比如一个网站里有上传模块，为了安全起见，如果没有特殊需求，最好将上传文件所在目录的解析类型强制全部指定为binary-octstream，用户在访问任何文件链接时均会直接下载到本机，而不会在服务器端解析后再返回。这样可以杜绝asp、php木马，提高安全性。
  而在Apache中...
license: 版权归原作者所有
content_hash: sha256:8121226305bcbe0b4cb325af4012161ff167cda92bd2ec2dfb04bcf6dea01f45
---

> **原文标题**：Apache中强制指定文件解析类型的方法
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/apache%E4%B8%AD%E5%BC%BA%E5%88%B6%E6%8C%87%E5%AE%9A%E6%96%87%E4%BB%B6%E8%A7%A3%E6%9E%90%E7%B1%BB%E5%9E%8B%E7%9A%84%E6%96%B9%E6%B3%95>
> **发布日期**：2011-09-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在IIS中，可以很方便的规定文件的解析类型。比如一个网站里有上传模块，为了安全起见，如果没有特殊需求，最好将上传文件所在目录的解析类型强制全部指定为binary-octstream，用户在访问任何文件链接时均会直接下载到本机，而不会在服务器端解析后再返回。这样可以杜绝asp、php木马，提高安全性。
而在Apache中如何配置呢？一般情况下会首先想到AddType、Header set content-type或者.htaccess中采用Rewrite Engine。搜索这个问题也通常会得到这三种解释。但问题在于，如果你加载了mime_module，它有一个配置文件，TypesConfig conf/mime.types，在你的apache目录下打开这个文件，会看到很多预定义好的解析类型，Http Server文件解析会优先交给它来做。这样的话，前两种方法在mime_module模块存在下事实上是无效的。而.htaccess虽然可行，但如果我们想把所有的文件全部指定为octstream，每个文件类型都要写规则麻烦且不可行。那我们该如何方便快捷的去完成这个任务？

答案是:ForceType。
以下摘自[Apache Http Server文档](http://httpd.apache.org/docs/current/mod/core.html#forcetype "ForceType文档")：

> ## ForceType Directive
>
> |  |  |
> | --- | --- |
> | [Description:](http://httpd.apache.org/docs/current/mod/directive-dict.html#Description) | Forces all matching files to be served with the specified MIME content-type |
> | [Syntax:](http://httpd.apache.org/docs/current/mod/directive-dict.html#Syntax) | `ForceType MIME-type|None` |
> | [Context:](http://httpd.apache.org/docs/current/mod/directive-dict.html#Context) | directory, .htaccess |
> | [Override:](http://httpd.apache.org/docs/current/mod/directive-dict.html#Override) | FileInfo |
> | [Status:](http://httpd.apache.org/docs/current/mod/directive-dict.html#Status) | Core |
> | [Module:](http://httpd.apache.org/docs/current/mod/directive-dict.html#Module) | core |
> | [Compatibility:](http://httpd.apache.org/docs/current/mod/directive-dict.html#Compatibility) | Moved to the core in Apache 2.0 |
>
> When placed into an `.htaccess` file or a `<Directory>`, or `<Location>` or `<Files>` section, this directive forces all matching files to be served with the content type identification given by MIME-type. For example, if you had a directory full of GIF files, but did not want to label them all with `.gif`, you might want to use:
>
> `ForceType image/gif`
>
> Note that unlike `DefaultType`, this directive overrides all mime-type associations, including filename extensions, that might identify the media type.
> You can override any `ForceType` setting by using the value of `None`:

> `# force all files to be image/gif:
> <Location /images>
> ForceType image/gif
> </Location>`
> # but normal mime-type associations here:
> <Location /images/mixed>
> ForceType None
> </Location>

使用mime_module中的ForceType即可。
本文开头的问题就有了明确的解答：ForceType application/octet-stream即可。设置完成后再访问这个目录下的文件时就会直接下载，而不会再去解析。
这个技巧可能很简单，但我当时为了解决它搜了很多文章，却都没有正确答案。在此也感谢Sakura对我的提醒和指点，指出了mime.types是问题的一个根源。
有的时候有问题了，直接去看文档，或许要比漫无目的的搜索要方便很多:)

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/apache%e4%b8%ad%e5%bc%ba%e5%88%b6%e6%8c%87%e5%ae%9a%e6%96%87%e4%bb%b6%e8%a7%a3%e6%9e%90%e7%b1%bb%e5%9e%8b%e7%9a%84%e6%96%b9%e6%b3%95/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/apache%e4%b8%ad%e5%bc%ba%e5%88%b6%e6%8c%87%e5%ae%9a%e6%96%87%e4%bb%b6%e8%a7%a3%e6%9e%90%e7%b1%bb%e5%9e%8b%e7%9a%84%e6%96%b9%e6%b3%95/?share=facebook "Click to share on Facebook")
