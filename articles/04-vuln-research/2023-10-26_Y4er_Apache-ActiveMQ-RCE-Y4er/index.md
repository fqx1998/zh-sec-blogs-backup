---
title: Apache ActiveMQ RCE | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/apache-activemq-rce
published_at: '2023-10-26'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- ActiveMQ
- RCE
summary: 这里可以调用任意类的一个string类型的有参公有构造函数，很容易想到ClassPathXmlApplicationContext。
license: 版权归原作者所有
content_hash: sha256:8b164abdf7c19836c93912bdc72adaa299c151990248504e4b0e37a675cff8bd
---

> **原文标题**：Apache ActiveMQ RCE | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/apache-activemq-rce>
> **发布日期**：2023-10-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# Apache ActiveMQ RCE

这里可以调用任意类的一个string类型的有参公有构造函数，很容易想到ClassPathXmlApplicationContext。

Y4er2023年10月26日更新于 2023年12月8日2 分钟阅读

[#ActiveMQ](/tags/ActiveMQ/)[#RCE](/tags/RCE/)

文章目录

[分析](#分析)

## 分析

commit <https://github.com/apache/activemq/commit/958330df26cf3d5cdb63905dc2c6882e98781d8f>

加了个验证

![image.png](./images/01.webp)

![image.png](./images/02.webp)

服务端61616服务`org.apache.activemq.transport.tcp.TcpTransport#doRun`接收command，在`org.apache.activemq.openwire.OpenWireFormat#doUnmarshal`根据dataType选择不同的反序列化器

![image.png](./images/03.webp)

在ExceptionResponseMarshaller反序列化器中其反序列化方法looseUnmarshal调用looseUnmarsalThrowable

![image.png](./images/04.webp)

然后分别从反序列化数据流中读取clazz和message

![image.png](./images/05.webp)

接着进入`org.apache.activemq.openwire.v12.BaseDataStreamMarshaller#createThrowable`

![image.png](./images/06.webp)

这里可以调用任意类的一个string类型的有参公有构造函数，很容易想到ClassPathXmlApplicationContext。

接着写一下poc，我们需要发送ExceptionResponse给服务端，直接用X1r0z的思路，patch`org.apache.activemq.transport.tcp.TcpTransport#oneway`写入ExceptionResponse对象，然后patch `org.springframework.context.support.ClassPathXmlApplicationContext`继承Throwable就完事了

![image.png](./images/07.webp)

![image.png](./images/08.webp)

堆栈如下

```
start:1071, ProcessBuilder (java.lang)
invoke0:-1, NativeMethodAccessorImpl (jdk.internal.reflect)
invoke:62, NativeMethodAccessorImpl (jdk.internal.reflect)
invoke:43, DelegatingMethodAccessorImpl (jdk.internal.reflect)
invoke:566, Method (java.lang.reflect)
invokeCustomInitMethod:1930, AbstractAutowireCapableBeanFactory (org.springframework.beans.factory.support)
invokeInitMethods:1872, AbstractAutowireCapableBeanFactory (org.springframework.beans.factory.support)
initializeBean:1800, AbstractAutowireCapableBeanFactory (org.springframework.beans.factory.support)
doCreateBean:620, AbstractAutowireCapableBeanFactory (org.springframework.beans.factory.support)
createBean:542, AbstractAutowireCapableBeanFactory (org.springframework.beans.factory.support)
lambda$doGetBean$0:335, AbstractBeanFactory (org.springframework.beans.factory.support)
getObject:-1, 1177721061 (org.springframework.beans.factory.support.AbstractBeanFactory$$Lambda$175)
getSingleton:234, DefaultSingletonBeanRegistry (org.springframework.beans.factory.support)
doGetBean:333, AbstractBeanFactory (org.springframework.beans.factory.support)
getBean:208, AbstractBeanFactory (org.springframework.beans.factory.support)
preInstantiateSingletons:955, DefaultListableBeanFactory (org.springframework.beans.factory.support)
finishBeanFactoryInitialization:920, AbstractApplicationContext (org.springframework.context.support)
refresh:583, AbstractApplicationContext (org.springframework.context.support)
<init>:144, ClassPathXmlApplicationContext (org.springframework.context.support)
<init>:85, ClassPathXmlApplicationContext (org.springframework.context.support)
oneway:144, TcpTransport (org.apache.activemq.transport.tcp)
doOnewaySend:336, AbstractInactivityMonitor (org.apache.activemq.transport)
oneway:318, AbstractInactivityMonitor (org.apache.activemq.transport)
sendWireFormat:181, WireFormatNegotiator (org.apache.activemq.transport)
sendWireFormat:84, WireFormatNegotiator (org.apache.activemq.transport)
start:74, WireFormatNegotiator (org.apache.activemq.transport)
start:64, TransportFilter (org.apache.activemq.transport)
start:1077, TransportConnection (org.apache.activemq.broker)
run:226, TransportConnector$1$1 (org.apache.activemq.broker)
runWorker:1128, ThreadPoolExecutor (java.util.concurrent)
run:628, ThreadPoolExecutor$Worker (java.util.concurrent)
run:834, Thread (java.lang)
```

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**dnlib使用**](/posts/dnlib-usage/)

[下一篇 →**dotnet反序列化新链学习**](/posts/dotnet-new-gadget/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年9月26日1 分钟阅读

## [CVE-2023-42793 JetBrains TeamCity 权限绕过](/posts/cve-2023-42793-jetbrains-teamcity-auth-bypass-rce/)

唯一作用就是从RequestInterceptors对象中拿到myPreHandlingDisabled字段值，然后移除掉//RPC2。

[#TeamCity](/tags/TeamCity/)[#JetBrains](/tags/JetBrains/)[#CVE](/tags/CVE/)[#RCE](/tags/RCE/)

[→](/posts/cve-2023-42793-jetbrains-teamcity-auth-bypass-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年9月9日2 分钟阅读

## [LG Simple Editor 的几个RCE漏洞](/posts/lg-simple-editor-rce/)

LG是一家专门搞LED的公司，旗下有一些产品，这次看的是zdi爆出来的LG Simple Editor，公网数量虽然不多，但是漏洞是未授权RCE。

[#CVE](/tags/CVE/)[#RCE](/tags/RCE/)

[→](/posts/lg-simple-editor-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年8月29日8 分钟阅读

## [CVE-2023-39476 Inductive Automation Ignition JavaSerializationCodec Deserialization RCE](/posts/cve-2023-394760-inductive-automation-ignition-javaserializationcodec-deserialization-rce/)

根据公告来看 未授权，反序列化点在JavaSerializationCodec，漏洞比较特殊，可能是设计问题，找找吧。

[#CVE](/tags/CVE/)[#Ignition](/tags/Ignition/)[#RCE](/tags/RCE/)[#Deserialization](/tags/Deserialization/)

[→](/posts/cve-2023-394760-inductive-automation-ignition-javaserializationcodec-deserialization-rce/)
