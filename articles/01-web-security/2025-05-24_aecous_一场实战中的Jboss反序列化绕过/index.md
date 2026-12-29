---
title: 一场实战中的Jboss反序列化绕过
author: aecous
blog_name: Prove yourself
blog_url: https://aecous.github.io/
source_url: https://aecous.github.io/2025/05/24/%E4%B8%80%E5%9C%BA%E5%AE%9E%E6%88%98%E4%B8%AD%E7%9A%84Jboss%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E7%BB%95%E8%BF%87
published_at: '2025-05-24'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 事出有因 一眼Jboss反序列化的路由，我们拿工具梭哈一下 极好的，存在反序列化的漏洞，但是真的会这么简单吗？ 在进行命令执行时，则发生了报错。 我们先简单了解一下Jboss反序列化 该漏洞位于JBoss的HttpInvoker组件中的ReadOnlyAccessFilter过滤器中，其doFilter方法在没有进行任...
license: 版权归原作者所有
content_hash: sha256:46eb5bb61cc63cb42227767d0897533bf2b23bc4fd3c4ce5f6c6d0dbea18eb04
---

> **原文标题**：一场实战中的Jboss反序列化绕过
> **作者 / 博客**：aecous（[Prove yourself](https://aecous.github.io/)）
> **原文链接**：<https://aecous.github.io/2025/05/24/%E4%B8%80%E5%9C%BA%E5%AE%9E%E6%88%98%E4%B8%AD%E7%9A%84Jboss%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E7%BB%95%E8%BF%87>
> **发布日期**：2025-05-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 梦开始的地方

事出有因

![](./images/01.webp)

一眼Jboss反序列化的路由，我们拿工具梭哈一下

![](./images/02.webp)

极好的，存在反序列化的漏洞，但是真的会这么简单吗？

在进行命令执行时，则发生了报错。

![](./images/03.webp)

我们先简单了解一下Jboss反序列化

该漏洞位于JBoss的HttpInvoker组件中的ReadOnlyAccessFilter过滤器中，其doFilter方法在没有进行任何安全检查和限制的情况下尝试将来自客户端的序列化数据流进行反序列化，导致恶意访问者通过精心设计的序列化数据执行任意代码。

![](./images/04.webp)

而在通常情况下，使用的都是cc的反序列化链

![](./images/05.webp)

在我们的这次实战环境中出现了以下报错

![](./images/06.webp)

可以发现调用栈进入了InvokerTransformer的readObject方法进行了检测，而默认配置是不允许进行反序列化的，这里的cc依赖的版本应该在3.2.2及以上，修复了反序列化漏洞。

### 真的无法战胜吗。。。？

![](./images/07.webp)

好不容易找到一个存在漏洞的服务器，难道就要这样放弃吗？尝试一下cb的链子

```
curl http://xxxx/invoker/JMXInvokerServlet --data-binary @1 --output result.txt
```

![](./images/08.webp)

![](./images/09.webp)

失败，没有cb依赖。

再次尝试jboss自带的反序列化链，失败

![](./images/10.webp)

尝试手搓了一条不在常规内的cc链，依然被过滤

![](./images/11.webp)

只有URLDNS带来捷报。。。。接下来该怎么做呢

### 会赢的

既然URLDNS能够出网，那么我们可以尝试打一个依赖探测去查找可以利用的反序列化链

<https://github.com/kezibei/Urldns/tree/main>

<https://github.com/vulhub/java-chains>

利用hashmap反序列化key和value时，若value不存在则跳出循环，不会触发urldns链，在检测是否存在相关依赖

![](./images/12.webp)

![](./images/13.webp)

![](./images/14.webp)

![](./images/15.webp)

![](./images/16.webp)

存在7u21，立马ping了一下试试，极好的，能够利用

![](./images/17.webp)

在接下来打内存马的过程中发现似乎是jboss的版本太低了，和jmg生成的内存马不太兼容，因为时间问题，这里也没有去调试自己写个内存马，直接使用java实现的反弹cmd，执行命令上线c2了

![](./images/18.webp)
