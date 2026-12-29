---
title: Harmony dotnet中的动态patch | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/harmony-dotnet-patch
published_at: '2023-05-10'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags:
- .NET
- Harmony
summary: 前言 想做一个类似于java agent的效果出来，hook某些函数来留后门。搜了一下有很多解决方案，但是都不友好。以下是其中一种Harmony框架的动态patch方案，这种方案更倾向于热更新。
license: 版权归原作者所有
content_hash: sha256:e890b40231b9236fe687eef6e94019a20752466ac4368265d6b65bf747b3b7a2
---

> **原文标题**：Harmony dotnet中的动态patch | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/harmony-dotnet-patch>
> **发布日期**：2023-05-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# Harmony dotnet中的动态patch

前言 想做一个类似于java agent的效果出来，hook某些函数来留后门。搜了一下有很多解决方案，但是都不友好。以下是其中一种Harmony框架的动态patch方案，这种方案更倾向于热更新。

Y4er2023年5月10日更新于 2023年5月11日3 分钟阅读

[#.NET](/tags/.NET/)[#Harmony](/tags/Harmony/)

文章目录

[前言](#前言)[项目地址](#项目地址)[基本使用](#基本使用)[demo](#demo)[原理](#原理)[API](#api)[用途](#用途)

**先说结论，没解决**

## 前言

想做一个类似于java agent的效果出来，hook某些函数来留后门。搜了一下有很多解决方案，但是都不友好。以下是其中一种Harmony框架的动态patch方案，这种方案更倾向于热更新。

## 项目地址

GitHub <https://github.com/pardeike/Harmony>

文档地址 <https://harmony.pardeike.net/articles/intro.html>

## 基本使用

根据文档来看

### demo

Harmony有两种patch模式

1. 注解自动patch
2. 写代码手动patch

自动模式，根据自身程序集的注解来patch

```csharp
var assembly = Assembly.GetExecutingAssembly();
harmony.PatchAll(assembly);

// or implying current assembly:
harmony.PatchAll();
```

注解HarmonyPatch用法如下

```csharp
public class OriginalCode
{
    public void Test(int counter, string name)
    {
        // ...
    }
}

[HarmonyPatch(typeof(OriginalCode), nameof(OriginalCode.Test))]
class Patch
{
    static void Prefix(int counter, ref string name)
    {
        FileLog.Log("counter = " + counter); // read
        name = "test"; // write with ref keyword
    }
}
```

手动模式 一个一个函数找对应关系patch

```csharp
// add null checks to the following lines, they are omitted for clarity
// when possible, don't use string and instead use nameof(...)
var original = typeof(TheClass).GetMethod("TheMethod");
var prefix = typeof(MyPatchClass1).GetMethod("SomeMethod");
var postfix = typeof(MyPatchClass2).GetMethod("SomeMethod");

harmony.Patch(original, new HarmonyMethod(prefix), new HarmonyMethod(postfix));

// You can use named arguments to specify certain patch types only:
harmony.Patch(original, postfix: new HarmonyMethod(postfix));
harmony.Patch(original, prefix: new HarmonyMethod(prefix), transpiler: new HarmonyMethod(transpiler));
```

### 原理

Harmony通过挂钩的形式改变程序执行流，在方法前后可以插入自定义函数，并且可以在hook事件之间传递实例对象及参数。

![image.png](./images/01.webp)

在OriginalMethod执行时在方法体前插入jmp跳转到patch函数，以此实现hook。

### API

有几大特殊事件函数

1. Prefix 函数执行前
2. Postfix 函数执行后
3. Transpiler 转译器
4. Finalizer 异常终结器

一个例子就看懂了，运行代码观察patch前后

```csharp
using HarmonyLib;
using System;
using WebApplication1;
using System.Collections.Generic;
using System.Diagnostics;
using System.Reflection;
using System.Text;

namespace ClassLibrary1
{
    public class Annotations
    {
        private readonly bool _isRunning;

        public IEnumerable<int> GetNumbers()
        {
            Console.WriteLine(nameof(GetNumbers));

            yield return 1;
            yield return 2;
            yield return 3;
        }
    }

    [HarmonyPatch(typeof(Annotations))]
    [HarmonyPatch(nameof(Annotations.GetNumbers))]
    public class AnnotationsPatcher
    {
        static AccessTools.FieldRef<Annotations, bool> isRunningRef =
            AccessTools.FieldRefAccess<Annotations, bool>("_isRunning");

        public static void Patch()
        {
            var harmony = new Harmony(nameof(AnnotationsPatcher));

            Console.WriteLine(new Annotations().GetNumbers().Join());
            harmony.PatchAll();
            Console.WriteLine(new Annotations().GetNumbers().Join());
        }

        static bool Prefix(Annotations __instance)
        {
            Console.WriteLine("Prefix");

            return true;
        }

        /// <summary>Not working</summary>
        static IEnumerable<int> Postfix(IEnumerable<int> values)
        {
            yield return 0;
            foreach (var value in values)
                if (value > 1)
                    yield return value * 10;
            yield return 99;
            Console.WriteLine(nameof(Postfix));
        }

        // looks for STDFLD someField and inserts CALL MyExtraMethod before it
        public static IEnumerable<CodeInstruction> Transpiler(IEnumerable<CodeInstruction> instructions)
        {
            Console.WriteLine(nameof(Transpiler));
            //var found = false;
            foreach (var instruction in instructions)
            {
                //if (instruction.opcode == OpCodes.Stfld && instruction.operand == f_someField)
                //{
                //    yield return new CodeInstruction(OpCodes.Call, m_MyExtraMethod);
                //    found = true;
                //}
                yield return instruction;
            }
            //if (found == false)
            //    ReportError("Cannot find <Stdfld someField> in OriginalType.OriginalMethod");
        }
    }
    class Program
    {
        static void Main(string[] args)
        {
            AnnotationsPatcher.Patch();
            Console.ReadKey();
        }
    }
}
```

输出

```
GetNumbers
1, 2, 3
Transpiler
Prefix
GetNumbers
Postfix
0, 20, 30, 99
```

改变了GetNumbers的执行顺序和返回值

## 用途

本来是想用来做类似于java agent那种内存马，但是发现通过dll注入将patch.dll注入到target.exe进程中不起作用，猜测是appdomain不同的问题导致patch不生效，待解决吧。

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**Trend Micro Mobile Security 认证绕过/文件上传/文件包含 RCE**](/posts/trend-micro-mobile-security-rce/)

[下一篇 →**MessagePack-CSharp Typeless Mode Deserialization RCE**](/posts/messagepack-csharp-typeless-mode-deserialization-rce/)

Continue reading

## 相关文章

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

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年4月24日13 分钟阅读

## [MessagePack-CSharp Typeless Mode Deserialization RCE](/posts/messagepack-csharp-typeless-mode-deserialization-rce/)

MessagePack-CSharp库对于动态类型的处理采用的是Typeless模式，对应的Resolver是TypelessContractlessStandardResolver。

[#RCE](/tags/RCE/)[#.NET](/tags/.NET/)[#MessagePack](/tags/MessagePack/)

[→](/posts/messagepack-csharp-typeless-mode-deserialization-rce/)
