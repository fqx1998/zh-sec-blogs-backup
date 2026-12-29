---
title: dotnet反序列化之并不安全的SerializationBinder | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/dotnet-deserialize-bypass-binder
published_at: '2022-07-04'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 反序列化
- deserialize
- .NET
summary: 使用SerializationBinder 先来一个demo，用SerializationBinder限制一下反序列化的类型。
license: 版权归原作者所有
content_hash: sha256:4b161f1d3498a6d7fd8b905bbdd06518ac5b59c4db84cdc3405e8b2ee4acefc9
---

> **原文标题**：dotnet反序列化之并不安全的SerializationBinder | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/dotnet-deserialize-bypass-binder>
> **发布日期**：2022-07-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# dotnet反序列化之并不安全的SerializationBinder

使用SerializationBinder 先来一个demo，用SerializationBinder限制一下反序列化的类型。

Y4er2022年7月4日3 分钟阅读

[#反序列化](/tags/%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/)[#deserialize](/tags/deserialize/)[#.NET](/tags/.NET/)

文章目录

[使用SerializationBinder](#使用serializationbinder)[不起作用的Binder](#不起作用的binder)[如何正确使用binder？](#如何正确使用binder)[CVE-2022-23277 of exchange](#cve-2022-23277-of-exchange)[总结](#总结)[参考](#参考)

前几天看到了[这篇文章](https://codewhitesec.blogspot.com/2022/06/bypassing-dotnet-serialization-binders.html)，记录一下。

## 使用SerializationBinder

先来一个demo，用SerializationBinder限制一下反序列化的类型。

```csharp
using System;
using System.IO;
using System.Runtime.Serialization;
using System.Runtime.Serialization.Formatters.Binary;

namespace Serialize
{
    internal class Program
    {
        static void Main(string[] args)
        {
            BinaryFormatter binaryFormatter = new BinaryFormatter();
            MemoryStream memoryStream = new MemoryStream();
            RCE calc = new RCE("calc");
            binaryFormatter.Serialize(memoryStream, calc);

            memoryStream.Position = 0;
            binaryFormatter.Binder = new MyBinder();
            object v = binaryFormatter.Deserialize(memoryStream);
            Console.WriteLine(v);
            Console.ReadKey();
        }
    }

    [Serializable]
    class RCE
    {
        public string cmd;

        public RCE(string cmd)
        {
            this.cmd = cmd;
        }

        public override string ToString()
        {
            return $"exec cmd:{cmd}";
        }
    }
    class MyBinder : SerializationBinder
    {
        public override Type BindToType(string assemblyName, string typeName)
        {
            Console.WriteLine($"assemblyName:{assemblyName},typeName:{typeName}.");
            Type typeToDeserialize = Type.GetType(String.Format("{0}, {1}", typeName, assemblyName));

            if (typeToDeserialize.Equals(typeof(RCE)))
            {
                //throw new Exception("can't deseriliza rce class.");
                Console.WriteLine("can't deseriliza rce class.");
                return null;
            }
            return typeToDeserialize;
        }
    }
}
```

解释下代码，有一个RCE的类，通过反序列化cmd字段，然后触发他的tostring方法就可以rce执行命令。

在main函数中，我们先new了一个没有用binder的BinaryFormatter来序列化执行calc命令的RCE对象，在反序列化的时候，绑定了Binder实例做反序列化的类型判断。

在Binder中

![image.png](./images/01.png)

通过Type.GetType拿到类型和typeof(RCE)进行比较，如果反序列化类型等于RCE，那么直接返回null，否则返回正确的type。

此时运行一下

![image.png](./images/02.png)

发现Binder并没有起作用，calc命令仍然赋值给了RCE的cmd字段。why？

## 不起作用的Binder

dnspy调试断在binder的return上然后下一步发现

![image.png](./images/03.png)

在调用完`m_binder.BindToType(assemblyString, typeString)`之后，如果type为空，dotnet会帮我们再次处理类型，也就是`FastBindToType()`

![image.png](./images/04.webp)

FastBindToType先从typecache中获取程序集，如果拿不到程序集就尝试进行加载程序集获取type。

其中bSimpleAssembly值取自FEassemblyFormat

![image.png](./images/05.webp)

而FEassemblyFormat是InternalFE的一个字段

![image.png](./images/06.png)

通过 `binaryFormatter.AssemblyFormat = System.Runtime.Serialization.Formatters.FormatterAssemblyStyle.Simple`我们赋值bSimpleAssembly，如果不赋值默认值也为`FormatterAssemblyStyle.Simple`，所以bSimpleAssembly默认为true，接着看

![image.png](./images/07.png)

通过 ObjectReader.ResolveSimpleAssemblyName 解析程序集，然后`ObjectReader.GetSimplyNamedTypeFromAssembly(assembly, typeName, ref type)`从程序集中拿type

在断点的地方已经拿到了RCE类的type

![image.png](./images/08.webp)

最终反序列化仍然拿到了RCE的type

![image.png](./images/09.webp)

而并没有受限于binder的类型绑定。

## 如何正确使用binder？

其实上文的demo中我已经给了修复的方法，当加载不允许的程序集type时应该直接抛出异常，而不是返回null。

![image.png](./images/10.png)

在BlueHat中也提到过 <https://www.slideshare.net/MSbluehat/dangerous-contents-securing-net-deserialization>

![image.png](./images/11.webp)

## CVE-2022-23277 of exchange

本地没有环境，直接用原作者的图了

![image.png](./images/12.webp)

exchange的binaryformatter都用到了ChainedSerializationBinder，上图是其实现。

在InternalBindToType返回空值时，不进行ValidateTypeToDeserialize导致黑名单完全不起作用。

InternalBindToType转发到LoadType函数

![image.png](./images/13.webp)

通过重写GetObjectData让序列化时自定义AssemblyName和FullTypeName

![image.png](./images/14.png)

这样在LoadType的`Type.GetType(string.Format("{0}, {1}",typeName,assemblyName))`就会抛出异常

![image.png](./images/15.webp)

抛了异常但是被catch捕获之后相当于LoadType返回了null，那么接着ValidateTypeToDeserialize失效，从而交由FastBindToType获取type，绕过了binder。

## 总结

当binder返回null值时，binder对反序列化的类型校验不起作用。

## 参考

1. <https://codewhitesec.blogspot.com/2022/06/bypassing-dotnet-serialization-binders.html>
2. <https://testbnull.medium.com/note-nhanh-v%E1%BB%81-binaryformatter-binder-v%C3%A0-cve-2022-23277-6510d469604c>

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**CVE-2022-2143 Advantech iView NetworkServlet 命令注入RCE**](/posts/cve-2022-2143-advantech-iview-networkservlet-command-inject-rce/)

[下一篇 →**CVE-2022-28219 Zoho ManageEngine ADAudit Plus XXE到RCE**](/posts/cve-2022-28219-zoho-manageengine-adaudit-plus-xxe-rce/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年2月6日1 分钟阅读

## [GoAnywhere 未授权反序列化RCE](/posts/goanywhere-preauth-rce/)

文章围绕《GoAnywhere 未授权反序列化RCE》展开，主要梳理复现、原理等内容。

[#RCE](/tags/RCE/)[#goanywhere](/tags/goanywhere/)[#deserialize](/tags/deserialize/)[#反序列化](/tags/%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/)

[→](/posts/goanywhere-preauth-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月26日6 分钟阅读

## [dnlib使用](/posts/dnlib-usage/)

前言 看了老外的白皮书兴高采烈去挖洞了，然后发现人家挖洞是黑名单，我挖洞是白名单。需要自己找gadget，可是一个一个找构造函数、getter、setter是真的慢，干脆学一下 看能不能整个.net的tabby出来算求。

[#.NET](/tags/.NET/)[#dnlib](/tags/dnlib/)

[→](/posts/dnlib-usage/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月23日5 分钟阅读

## [dotnet反序列化新链学习](/posts/dotnet-new-gadget/)

@chudyPB在Hexacon 2023会议上发布了他的dotnet反序列化的研究白皮书，一个长达124页的pdf，这是我看过最强的一篇关于dotnet序列化漏洞的文章。

[#.NET](/tags/.NET/)

[→](/posts/dotnet-new-gadget/)
