---
title: 从dotnet源码看文件上传绕waf | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/fileupload-bypass-with-dotnet
published_at: '2022-02-25'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- .NET
- bypass
- waf
- fileupload
summary: 前言 看了赛博群的《从commons-fileupload源码看文件上传绕waf》，文末提到了dotnet也有这种问题，于是看了下dotnet的源码。
license: 版权归原作者所有
content_hash: sha256:bcae13d7b3c62e4cdd28740b665779351341a2796eaeef3f4753adf69fdc5a16
---

> **原文标题**：从dotnet源码看文件上传绕waf | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/fileupload-bypass-with-dotnet>
> **发布日期**：2022-02-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# 从dotnet源码看文件上传绕waf

前言 看了赛博群的《从commons-fileupload源码看文件上传绕waf》，文末提到了dotnet也有这种问题，于是看了下dotnet的源码。

Y4er2022年2月25日3 分钟阅读

[#.NET](/tags/.NET/)[#bypass](/tags/bypass/)[#waf](/tags/waf/)[#fileupload](/tags/fileupload/)

文章目录

[前言](#前言)[环境](#环境)[分析](#分析)[写在文后](#写在文后)

## 前言

看了赛博群的《从commons-fileupload源码看文件上传绕waf》，文末提到了dotnet也有这种问题，于是看了下dotnet的源码。

## 环境

```csharp
public ActionResult Index()
{
    if (Request.Files.Count>0)
    {
        var file = Request.Files[0];
        var filename = file.FileName;
        var contenttype = file.ContentType;
        var reader = new StreamReader(file.InputStream);
        var content = reader.ReadToEnd();
        var filepath = Request.MapPath("~/ ") + filename;
        file.SaveAs(filepath);
        var resp = $" filename:{filename}\n save file path:{filepath}\n file content:{content}\n file content type:{contenttype}";
        return Content(resp);
    }
    else
    {
        return Content("no file");
    }
}
```

## 分析

对于上传的文件处理类位于`System.Web.HttpMultipartContentTemplateParser.Parse()`函数

```csharp
internal static MultipartContentElement[] Parse(HttpRawUploadedContent data, int length, byte[] boundary, Encoding encoding)
{
	HttpMultipartContentTemplateParser httpMultipartContentTemplateParser = new HttpMultipartContentTemplateParser(data, length, boundary, encoding);
	httpMultipartContentTemplateParser.ParseIntoElementList();
	return (MultipartContentElement[])httpMultipartContentTemplateParser._elements.ToArray(typeof(MultipartContentElement));
}
```

和Request.Files的层级调用关系如图

![image.png](./images/01.webp)

在FillInFilesCollection()中，content-type必须以multipart/form-data开头

![image.png](./images/02.png)

这里和common fileupload的处理不同，然后进入this.GetMultipartContent()

![image.png](./images/03.webp)

1来处理boundary 2来解析上传文件流 主要看1

```csharp
		private byte[] GetMultipartBoundary()
		{
			string text = HttpRequest.GetAttributeFromHeader(this.ContentType, "boundary");
			if (text == null)
			{
				return null;
			}
			text = "--" + text;
			return Encoding.ASCII.GetBytes(text.ToCharArray());
		}
```

GetAttributeFromHeader是关键函数

![image.png](./images/04.png)

分号逗号和等于号作为分隔符，并根据字符集忽略一些空白字符

![image.png](./images/05.png)

所以content-type可以这么写

```
Content-Type: multipart/form-data\u0085,;;,,,,,;;, boundary =   aaa
```

接着看GetMultipartContent函数，解析完boundary和文件内容流之后，进入3 Parse函数也就是我们开篇提到的函数。

![image.png](./images/06.webp)

Parse函数就直接跟进了ParseIntoElementList函数

![image.png](./images/07.webp)

其中1 ParsePartHeaders是关键函数

![image.png](./images/08.png)

能看到这个函数用来解析`Content-Disposition`和`Content-Type`，先以冒号分割拿到冒号后的部分

```
Content-Disposition: form-data; name="file"; filename="1.txt"
Content-Type: text/plain
```

即 `form-data; name="file"; filename="1.txt"`

再看ExtractValueFromContentDispositionHeader函数

![image.png](./images/09.png)

```csharp
string text = " " + name + "=";
int num = CultureInfo.InvariantCulture.CompareInfo.IndexOf(l, text, pos, CompareOptions.IgnoreCase);
if (num < 0)
{
	text = ";" + name + "=";
	num = CultureInfo.InvariantCulture.CompareInfo.IndexOf(l, text, pos, CompareOptions.IgnoreCase);
	if (num < 0)
	{
		text = name + "=";
		num = CultureInfo.InvariantCulture.CompareInfo.IndexOf(l, text, pos, CompareOptions.IgnoreCase);
	}
}
```

会自动加上分号和等号，所以可以随便构造

```
Content-Disposition:\u0;;;;!@#$%^&*(;asdas\u0085d;085filename=11.aspx
Content-Disposition:filename=11.aspx
Content-Disposition:aaaaaaaaaaafilename=11.aspx;aaaaaaaaa
```

两个对比一下就知道

```
Content-Disposition: form-data; name="file";filename="11.aspx"
```

1. form-data字段可以不要
2. 可以随便在`filename`和`name`前随意填充字段
3. 但是`filename`和`name`后必须跟随等号，并且末尾有分号标识结束。

在ExtractValueFromContentDispositionHeader函数中会对取的值进行Trim()处理，也能用\u0085来处理

content-type同上

最后贴一张构造的图

![image.png](./images/10.webp)

## 写在文后

Request.Files[0]的name字段是忽略大小写的，Request.Files[0]和Request.Files[“file”]两种写法绕过时可能会出一些拿不到name的问题。

dotnet的特殊空白符如上文，但是位置一般只能放在两侧来用Trim去除。

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**CVE-2022-22947 SpringCloud GateWay SPEL RCE Echo Response**](/posts/cve-2022-22947-springcloud-gateway-spel-rce-echo-response/)

[下一篇 →**CVE-2022-23131 Zabbix Web Frontend Bypassing the SAML SSO Authentication**](/posts/cve-2022-23131-zabbix-web-frontend-bypassing-the-saml-sso-authentication/)

Continue reading

## 相关文章

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2021年3月26日5 分钟阅读

## [使用C#开发IIS模块后门](/posts/using-csharp-to-develop-the-iis-module-backdoor/)

iis后门的两种形式 根据微软的文档，iis开发功能分为两种，分别是IIS module和IIS handler，即IIS模块和IIS处理程序。

[#开发](/tags/%E5%BC%80%E5%8F%91/)[#后门](/tags/%E5%90%8E%E9%97%A8/)[#.NET](/tags/.NET/)[#backdoor](/tags/backdoor/)

[→](/posts/using-csharp-to-develop-the-iis-module-backdoor/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2021年3月11日8 分钟阅读

## [使用C#进行直接系统调用syscall](/posts/using-csharp-to-syscall/)

最近看了很多关于syscall的文章，国外大多数安全研究员使用syscall来绕过edr的hook，使用的语言也五花八门，而我c系列的语言只会一点c#，所以我就用C#来简单实现一个syscall。

[#.NET](/tags/.NET/)[#syscall](/tags/syscall/)

[→](/posts/using-csharp-to-syscall/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2021年1月14日4 分钟阅读

## [C#免杀之自实现DNS服务器传输shellcode](/posts/csharp-dns-server-shellcode/)

程序设计 因为dns为递归查询，所以dns的数据最终会被我们的vps接收。而对比cs的dns传输，我们需要设计一个传输规范，规定哪部分为command，哪部分为data。

[#shellcode](/tags/shellcode/)[#.NET](/tags/.NET/)[#dns](/tags/dns/)

[→](/posts/csharp-dns-server-shellcode/)
