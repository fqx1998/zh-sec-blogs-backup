---
title: Java 反序列化取经路
author: su18
blog_name: 素十八
blog_url: https://su18.org/
source_url: https://su18.org/post/ysuserial
published_at: '2021-07-26'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 你救赎的人 终将成为你的光
license: 版权归原作者所有
content_hash: sha256:61e778a5f9eea23b9032ad6b617d86e6ba5d27c7c75c1fbf8dff0d8f23dd66dd
---

> **原文标题**：Java 反序列化取经路
> **作者 / 博客**：su18（[素十八](https://su18.org/)）
> **原文链接**：<https://su18.org/post/ysuserial>
> **发布日期**：2021-07-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Java 反序列化相关学习笔记、研究内容目录，持续更新ing...

（注：其实这种调用链非常复杂的漏洞调试文章，写出来基本没什么用，写的都是谁调用了谁，怎么想办法让这个 if else 走到这个调用点这一类的，如果只是为了构造 payload，那还好说，但是如果站在更高层面，如漏洞挖掘，0 day 防御这种目标的话，还是要了解思想，不能光看调用，而且如果你不自己动态调试，光看文章说的天花乱坠也是没用的，我在学的时候看其他人的文章也是一头雾水，调试过了才会理解构造的过程，不过依旧是一个学习记录的过程，当流水账般的日记发出来而已）

# 前置知识

- 背景描述 ：[反序列化漏洞的发现与提出](https://su18.org/post/ysoserial-su18-1/#%E4%B8%80-%E8%83%8C%E6%99%AF%E6%8F%8F%E8%BF%B0)
- 序列化与反序列化 ：[序列化与反序列化过程描述](https://su18.org/post/ysoserial-su18-1/#%E4%BA%8C-%E5%BA%8F%E5%88%97%E5%8C%96%E4%B8%8E%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96)
- 反序列化漏洞 ：[反序列化漏洞描述](https://su18.org/post/ysoserial-su18-1/#%E4%B8%89-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E)

# ysoserial 补全计划

特别鸣谢：0range 师傅的相关[博客](https://0range228.github.io/Java%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%88%A9%E7%94%A8%E9%93%BE%E8%A1%A5%E5%85%A8%E8%AE%A1%E5%88%92/)

以下红色为入口点（kick-off），紫色为触发点（sink），其余为中间的调用链（chain）

- URLDNS ：[HashMap + URL](https://su18.org/post/ysoserial-su18-1/#urldns)
- Commons Collections 1 ：[AnnotationInvocationHandler + LazyMap/TransformedMap + Transformer](https://su18.org/post/ysoserial-su18-2/#commonscollections1)
- Commons Collections 2 ：[PriorityQueue + TransformingComparator + Transformer/TemplatesImpl](https://su18.org/post/ysoserial-su18-2/#commonscollections2)
- Commons Collections 3 ：[AnnotationInvocationHandler + LazyMap + Transformer + TrAXFilter + TemplatesImpl](https://su18.org/post/ysoserial-su18-2/#commonscollections3)
- Commons Collections 4 ：[PriorityQueue/TreeBag + TransformingComparator + Transformer + TrAXFilter + TemplatesImpl](https://su18.org/post/ysoserial-su18-2/#commonscollections4)
- Commons Collections 5 ：[BadAttributeValueExpException + TiedMapEntry + LazyMap + Transformer](https://su18.org/post/ysoserial-su18-2/#commonscollections5)
- Commons Collections 6 ：[HashMap/HashSet + TiedMapEntry + LazyMap + Transformer](https://su18.org/post/ysoserial-su18-2/#commonscollections6)
- Commons Collections 7 ：[Hashtable + TiedMapEntry + LazyMap + Transformer](https://su18.org/post/ysoserial-su18-2/#commonscollections7)
- Commons Beanutils ：[PriorityQueue + BeanComparator + CaseInsensitiveComparator + TemplatesImpl](https://su18.org/post/ysoserial-su18-3/#commonsbeanutils1)
- Spring1 ：[AnnotationInvocationHandler + MethodInvokeTypeProvider + TypeProvider +ObjectFactoryDelegatingInvocationHandler + AnnotationInvocationHandler +TemplatesImpl](https://su18.org/post/ysoserial-su18-3/#spring1)
- Spring2 ：[AnnotationInvocationHandler + MethodInvokeTypeProvider + TypeProvider + JdkDynamicAopProxy + AnnotationInvocationHandler + TemplatesImpl](https://su18.org/post/ysoserial-su18-3/#spring2)
- Hibernate1 ：[HashMap + TypedValue + PojoComponentTuplizer + GetterMethodImpl/BasicGetter + TemplatesImpl](https://su18.org/post/ysoserial-su18-3/#hibernate1)
- Hibernate2 ：[HashMap + TypedValue + PojoComponentTuplizer + GetterMethodImpl/BasicGetter + JdbcRowSetImpl](https://su18.org/post/ysoserial-su18-3/#hibernate2)
- Groovy1 ：[AnnotationInvocationHandler + ConvertedClosure + MethodClosure](https://su18.org/post/ysoserial-su18-3/#groovy1)
- FileUpload1 ：[DiskFileItem + DeferredFileOutputStream](https://su18.org/post/ysoserial-su18-4/#fileupload1)
- Wicket1 ：[DiskFileItem + DeferredFileOutputStream](https://su18.org/post/ysoserial-su18-4/#wicket1)
- MozillaRhino1 ：[BadAttributeValueExpException + NativeError + NativeJavaMethod + NativeJavaObject + MemberBox + TemplatesImpl](https://su18.org/post/ysoserial-su18-4/#mozillarhino1)
- MozillaRhino2 ：[NativeJavaObject + JavaAdapter + NativeJavaArray + Environment + JavaMembers + TemplatesImpl](https://su18.org/post/ysoserial-su18-4/#mozillarhino2)
- Myfaces1 ：[HashMap + ValueExpressionMethodExpression + ValueExpression](https://su18.org/post/ysoserial-su18-4/#myfaces1)
- Myfaces2 ：[HashMap + ValueExpressionMethodExpression + ValueExpression](https://su18.org/post/ysoserial-su18-4/#myfaces2)
- ROME1 ：[HashMap + ObjectBean + EqualsBean + ToStringBean + TemplatesImpl](https://su18.org/post/ysoserial-su18-5/#rome)
- BeanShell1 ：[PriorityQueue + XThis$Handler + This +BshMethod](https://su18.org/post/ysoserial-su18-5/#beanshell)
- C3P0 ：[PoolBackedDataSourceBase + ReferenceIndirector + ReferenceableUtils + URLClassLoader](https://su18.org/post/ysoserial-su18-5/#c3p0)
- Clojure1 ：[HashMap + AbstractTableModel$ff19274a + clojure.core$comp$fn__4727 + clojure.core$constantly$fn__4614 + clojure.main$eval_opt + clojure.core$eval + Compiler](https://su18.org/post/ysoserial-su18-5/#clojure)
- Click1 ：[PriorityQueue + Column$ColumnComparator + PropertyUtils + TemplatesImpl](https://su18.org/post/ysoserial-su18-5/#click1)
- Vaadin1 ：[BadAttributeValueExpException + PropertysetItem + NestedMethodProperty + TemplatesImpl](https://su18.org/post/ysoserial-su18-5/#vaadin1)
- AspectJWeaver ：[HashSet + TiedMapEntry + LazyMap + SimpleCache$StorableCachingMap](https://su18.org/post/ysoserial-su18-6/#aspectjweaver)
- Jython ：[PriorityQueue + Comparator + XThis$Handler + PyFunction + PyBytecode](https://su18.org/post/ysoserial-su18-6/#jython)
- JavassistWeld ：[InterceptorMethodHandler + SimpleInterceptionChain + SimpleMethodInvocation + TemplatesImpl](https://su18.org/post/ysoserial-su18-6/#javassistweld)
- JBossInterceptors ：[InterceptorMethodHandler + SimpleInterceptionChain + SimpleMethodInvocation + TemplatesImpl](https://su18.org/post/ysoserial-su18-6/#jbossinterceptors)

# 其他反序列化

# 一些项目的了解和学习

# ysuserial

魔改

目前已经完成魔改尝鲜版，支持了若干功能，可以在如下地址观看：

<https://github.com/su18/ysoserial>

已经打包好的 jar 包点击如下链接下载：

<https://github.com/su18/ysoserial/releases/download/v0.1/ysuserial-0.1-su18-all.jar>

# 一些总结

## AnnotationInvocationHandler 作用

在反序列化 gadget 中多次遇到 AnnotationInvocationHandler 这个类，那么他在反序列化漏洞的利用中都可以起到什么样的作用呢？

# 一些以前没有注意过的点

- Method 对象可以反序列化出去用
- 之前提到反序列化，一直盯着类的 readObject 方法看，实际上一个类的相关漏洞 writeObject 方法也许更重要。
- `Class.forName()` 可以指定 ClassLoader。

# 漏洞调试有感

弹计算器比找女朋友有意思多了。
