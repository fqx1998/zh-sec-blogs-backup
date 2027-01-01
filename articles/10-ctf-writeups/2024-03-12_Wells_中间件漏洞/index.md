---
title: 中间件漏洞
author: Wells
blog_name: Wells's Blog
blog_url: https://wells.host/
source_url: https://wells.host/posts/895d3c4b
published_at: '2024-03-12'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF-Web
- Web-Middleware
summary: 'Apache2.0-2.2版本存在个漏洞 CE-2012-0053: 攻击者可通过向网站植人超大的Cookie,令其HTTP头超过Apache的LititRequestFieldSize (最大请求长度，4192字节)，使得Apache返回400错误，状态页中包含了HttpOnly
  保护的Cookie。 core -...'
license: 版权归原作者所有
content_hash: sha256:4ca7672b91d6408417d2b16722b842f2c5fdf56287f9eb0adda906025172fc6f
---

> **原文标题**：中间件漏洞
> **作者 / 博客**：Wells（[Wells's Blog](https://wells.host/)）
> **原文链接**：<https://wells.host/posts/895d3c4b>
> **发布日期**：2024-03-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Apache

2.0-2.2版本存在个漏洞 CE-2012-0053:

攻击者可通过向网站植人超大的Cookie,令其HTTP头超过Apache的LititRequestFieldSize (最大请求长度，4192字节)，使得Apache返回400错误，状态页中包含了HttpOnly 保护的Cookie。

[core - Apache HTTP Server 版本 2.4](https://httpd.apache.org/docs/2.4/zh-cn/mod/core.html#sethandler)

## Apache解析配置漏洞\多后缀名解析配置漏洞

### 解析配置漏洞简介

此漏洞实际为**人为的错误配置导致的漏洞**，与Apache本身无关。

**Apache对于多后缀文件的处理规则是**：[Files with Multiple Extensions-mod_mime](https://httpd.apache.org/docs/2.4/zh-cn/mod/mod_mime.html#multipleext)

> 元数据指扩展名映射到关于语言、内容类型、字符集或编码的信息 原文： *metadata (language, content type, character set or encoding)*
>
> 文件可以有多个扩展名；扩展名的顺序通常是无关紧要的。例如，如果文件 welcome.html.fr 映射到内容类型 text/html 和法语，则文件 welcome.fr.html 会映射到完全相同的信息。如果给出了多个映射到相同类型元数据的扩展名，则右边的扩展名将被使用，语言和内容编码除外。例如，如果 .gif 映射到媒体类型 image/gif，而 .html 映射到媒体类型 text/html，则文件 welcome.gif.html 将与媒体类型 text/html 关联。
>
> 语言和内容编码被视为累积的，因为可以为特定资源分配不止一种语言或编码。例如，文件 welcome.html.en.de 将以 Content-Language: en, de 和 Content-Type: text/html 交付。
>
> 当一个具有多个扩展名的文件同时与媒体类型和处理程序关联时，应该小心处理。这通常会导致请求由与处理程序关联的模块处理。例如，如果 .imap 扩展名映射到处理程序 imap-file（来自 mod_imagemap），而 .html 扩展名映射到媒体类型 text/html，则文件 world.imap.html 将同时与 imap-file 处理程序和 text/html 媒体类型关联。处理时，将使用 imap-file 处理程序，因此它将被视为一个 mod_imagemap 图像映射文件。
>
> 如果你希望只有文件名中最后一个点分隔的部分映射到特定的元数据，那么不要使用 Add* 指令。例如，如果你希望文件 foo.html.cgi 被处理为 CGI 脚本，但不希望文件 bar.cgi.html 如此处理，那么不要使用 AddHandler cgi-script .cgi，而是使用
>
> 仅基于最终扩展名SetHandler配置处理程序

```apache
<FilesMatch "[^.]+\.cgi$">
  SetHandler cgi-script
</FilesMatch>
```

Apache对多后缀文件的识别概括来说为：

1. Apache允许**文件有多个扩展名**，并且会**将所有后缀名进行识别**，识别的顺序为：**从右到左**
   - 如： `.html.fr` 映射到 `Content-Type: text/html` 和`Content-Language: de`。
2. Apache允许扩展名映射到元数据(包括：语言、内容类型、字符集或编码)、处理程序。
   - 如 `.html` 映射到 `Content-Type: text/html`。
3. 对于**相同类型元数据，以从右到左第一个出现的为准**，但对于`语言和内容编码`可累积的元数据，将会**叠加**。
   - 如：.`gif.html`根据此规则映射到 `Content-Type: text/html`。
   - ​ `.html.en.de`根据此规则映射到`Content-Language: en, de` 和 `Content-Type: text/html`
4. 由于映射到处理程序和映射媒体类型，最后的**返回结果**不一致（*一个为经过程序处理，一个为返回媒体文件*）。当出现不同扩展名映射到处理程序和媒体类型时，**映射到处理程序的优先等级高于映射到媒体类型**
   - 如：`.imap.html`扩展名`.imap` 映射到处理程序 `imap-file`， `.html` 映射到`Content-Type: text/html` ，根据上述原则，`.imap.html`文件会被`imap-file`程序处理

**按我的理解：元数据（metadata）是用于指示文件的类型或处理方式**

这里我把元数据（metadata）的定义包括了处理方式，根据一下段落合理的进行拓展定义

> If you would prefer only the last dot-separated part of the filename to be mapped to a particular piece of meta-data, then do not use the `Add*` directives. For example, if you wish to have the file `foo.html.cgi` processed as a CGI script, but not the file `bar.cgi.html`, then instead of using `AddHandler cgi-script .cgi`
>
> 如果你希望只有文件名中最后一个点分隔的部分映射到特定的元数据，那么不要使用 Add* 指令。例如，如果你希望文件 foo.html.cgi 被处理为 CGI 脚本，但不希望文件 bar.cgi.html 如此处理，那么不要使用 AddHandler cgi-script .cgi

**因此当出现多个映射到处理程序，会按照从右到左第一个出现的为准，进行处理程序**

**使用** `Add*` **指令，Apache处理一个文件时会应用上述规则**

`Add*` 指令指的是如：`AddType`、`AddDefaultCharset`、`AddEncoding`、`AddHandler`、`AddOutputFilter`、`AddLanguage`、`AddCharset`等指令，其中`AddHandler`设置**对应后缀名映射到处理程序**，如：

```
AddHandler application/x-httpd-php .php
```

由此，当用户上传一个`a.php.jpg`文件时，Apace的配置文件中包含`AddHandler`处理PHP文件，且未对上传后的文件进行重命名，此时`a.php.jpg`**被解析为一个PHP脚本**，解析漏洞由此而来

### 解析配置漏洞条件

- 文件没有被重命名
- Apache中配置中含有`AddHandler`的设置

### 解析配置漏洞解决办法

- 将上传的文件进行重命名
- 根据官方文档的说明，可以使用`SetHandler`指令来代替`AddHandler`，因为`SetHandler`**仅根据最右端的后缀名来判断映射的处理程序**
