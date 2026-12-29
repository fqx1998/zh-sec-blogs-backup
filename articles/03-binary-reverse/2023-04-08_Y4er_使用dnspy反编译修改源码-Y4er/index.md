---
title: 使用dnspy反编译修改源码 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/modify-code-using-dnspy
published_at: '2023-04-08'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- dnspy
summary: 修改源码 一般情况下使用dnspy来改源码都是因为没有可编译的项目，你要是有可编译的项目那改项目就行了。
license: 版权归原作者所有
content_hash: sha256:bf11fe6fd7d1b345307bede52361244dabc95934b3dbb09f375d1fe3b63c3b57
---

> **原文标题**：使用dnspy反编译修改源码 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/modify-code-using-dnspy>
> **发布日期**：2023-04-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# 使用dnspy反编译修改源码

修改源码 一般情况下使用dnspy来改源码都是因为没有可编译的项目，你要是有可编译的项目那改项目就行了。

Y4er2023年4月8日2 分钟阅读

[#dnspy](/tags/dnspy/)

文章目录

[前言](#前言)[修改源码](#修改源码)[编辑IL指令](#编辑il指令)

解决一些混淆之后patch源码的问题。

## 前言

dnspy是csharp中反编译神器，只要你接触反编译相关的，那你一定离不开他。 [官方的GitHub](https://github.com/dnSpy/dnSpy)仓库已经不维护了，不过有人在官方基础上维护了[另一个仓库](https://github.com/dnSpyEx/dnSpy)。本质没变，都是反编译神器。

## 修改源码

一般情况下使用dnspy来改源码都是因为没有可编译的项目，你要是有可编译的项目那改项目就行了。

一个最简单的exe

```csharp
using System;

namespace ConsoleApp4
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("hello");
            Console.ReadKey();
        }
    }
}
```

执行后打印`hello`字符串。

将其使用dnspy修改

![image.png](./images/01.webp)

不论是编辑方法、编辑类，都可以直接修改代码。

![image.png](./images/02.webp)

我改成输出`hello bro`，点击编译，然后点击保存

![image.png](./images/03.webp)

点确定

![image.png](./images/04.webp)

然后再执行exe就会输出`hello bro`了。

## 编辑IL指令

遇到了一个混淆之后的dll，想要在不反混淆的情况下修改dll中的一个方法体。

![image.png](./images/05.webp)

使用dnspy编辑方法体时，编译出错，报错内容大多是不识别Unicode字符串，导致编译不通过。

怎么解决？可以通过编辑il指令来达到修改代码逻辑的效果。

![image.png](./images/06.webp)

还拿前面的hello程序举例，编辑il指令，修改`hello`为`hello bro`

![image.png](./images/07.webp)

点击确定，然后保存即可。混淆程序保存的时候勾上这几个选项可能会有所帮助。

![image.png](./images/08.webp)

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**VMware vROPS 文件读取到反序列化RCE**](/posts/vmware-vrops-fileread-to-rce/)

[下一篇 →**CVE-2023-28432 Minio信息泄露导致RCE**](/posts/minio-cve-2023-28432/)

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
