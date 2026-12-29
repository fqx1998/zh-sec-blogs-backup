---
title: Bypass JEP290 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/bypass-jep290
published_at: '2020-05-29'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Java
- 反序列化
summary: 关于JEP290 JEP290是Java底层为了缓解反序列化攻击提出的一种解决方案，主要做了以下几件事。
license: 版权归原作者所有
content_hash: sha256:58e02ff61c24e2796c6fe3472be547e2babae8fe7c2de4d149f276bd3d8d4522
---

> **原文标题**：Bypass JEP290 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/bypass-jep290>
> **发布日期**：2020-05-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# Bypass JEP290

关于JEP290 JEP290是Java底层为了缓解反序列化攻击提出的一种解决方案，主要做了以下几件事。

Y4er2020年5月29日5 分钟阅读

[#Java](/tags/Java/)[#反序列化](/tags/%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/)

文章目录

[关于JEP290](#关于jep290)[JEP290的实际限制](#jep290的实际限制)[JEP290的过滤机制](#jep290的过滤机制)[绕过JEP290](#绕过jep290)[参考](#参考)

本文学习如何绕过JEP290反序列化限制

## 关于JEP290

JEP290是Java底层为了缓解反序列化攻击提出的一种解决方案，主要做了以下几件事

1. 提供一个限制反序列化类的机制，白名单或者黑名单。
2. 限制反序列化的深度和复杂度。
3. 为RMI远程调用对象提供了一个验证类的机制。
4. 定义一个可配置的过滤机制，比如可以通过配置properties文件的形式来定义过滤器。

## JEP290的实际限制

写一个RMIServer

RMIServer.java

```java
package org.chabug.rmi.server;

import java.rmi.Naming;
import java.rmi.registry.LocateRegistry;

public class RMIServer {
    public static String HOST = "127.0.0.1";
    public static int PORT = 1099;
    public static String RMI_PATH = "/hello";
    public static final String RMI_NAME = "rmi://" + HOST + ":" + PORT + RMI_PATH;

    public static void main(String[] args) {
        try {
            // 注册RMI端口
            LocateRegistry.createRegistry(PORT);
            // 创建一个服务
            Hello hello = new HelloImpl();
            // 服务命名绑定
            Naming.rebind(RMI_NAME, hello);

            System.out.println("启动RMI服务在" + RMI_NAME);
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
```

HelloImpl.java

```java
package org.chabug.rmi.server;

import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;

public class HelloImpl extends UnicastRemoteObject implements Hello {
    protected HelloImpl() throws RemoteException {
    }

    public String hello() throws RemoteException {
        return "hello world";
    }

    public String hello(String name) throws RemoteException {
        return "hello" + name;
    }

    public String hello(Object object) throws RemoteException {
        System.out.println(object);
        return "hello "+object.toString();
    }
}
```

Hello.java

```java
package org.chabug.rmi.server;

import java.rmi.Remote;
import java.rmi.RemoteException;

public interface Hello extends Remote {
    String hello() throws RemoteException;
    String hello(String name) throws RemoteException;
    String hello(Object object) throws RemoteException;
}
```

使用JDK7u21打Commonscollections1，成功弹出calc。

![image.png](./images/01.webp)

使用JDK8u221启动RMIServer攻击失败

![image.png](./images/02.webp)

报错显示

```
ObjectInputFilter REJECTED: class sun.reflect.annotation.AnnotationInvocationHandler, array length: -1, nRefs: 8, depth: 2, bytes: 298, ex: n/a
```

## JEP290的过滤机制

在上文的报错中可见`sun.reflect.annotation.AnnotationInvocationHandler`被拒绝，跟一下RMI的过程，看下在哪里过滤了，JEP290又是怎么实现的。以下使用JDK8U221调试

首先我们要清楚RMI的实现流程

![image.png](./images/03.webp)

在远程引用层中客户端服务端两个交互的类分别是`RegistryImpl_Stub`和`RegistryImpl_Skel`，在服务端的`RegistryImpl_Skel`类中，向注册中心进行bind、rebind操作时均进行了readObject操作以此拿到Remote远程对象引用。

![image.png](./images/04.webp)

跟进63行进入到`java.io.ObjectInputStream#readObject`，然后进入`readObject0()`

![image.png](./images/05.webp)

在readObject0()之中进入readOrdinaryObject()

![image.png](./images/06.webp)

继续进入readClassDesc()

![image.png](./images/07.webp)

进入readProxyDesc()

![image.png](./images/08.webp)

在readProxyDesc()中有filterCheck

![image.png](./images/09.webp)

先检查其所有接口，然后检查对象自身。进入filterCheck()之后

![image.png](./images/10.webp)

调用了serialFilter.checkInput()，最终来到`sun.rmi.registry.RegistryImpl#registryFilter`

![image.png](./images/11.webp)

```java
return String.class != var2 && !Number.class.isAssignableFrom(var2) && !Remote.class.isAssignableFrom(var2) && !Proxy.class.isAssignableFrom(var2) && !UnicastRef.class.isAssignableFrom(var2) && !RMIClientSocketFactory.class.isAssignableFrom(var2) && !RMIServerSocketFactory.class.isAssignableFrom(var2) && !ActivationID.class.isAssignableFrom(var2) && !UID.class.isAssignableFrom(var2) ? Status.REJECTED : Status.ALLOWED;
```

![image.png](./images/12.webp)

没有给`AnnotationInvocationHandler`白名单，所以返回REJECTED。

## 绕过JEP290

在RMI远程方法调用过程中，方法参数需要先序列化，从本地JVM发送到远程JVM，然后在远程JVM上反序列化，执行完后，将结果序列化，发送回本地JVM，而在本地的参数是我们可以控制的，如果向参数中注入gadget会怎么样？

我在HelloImpl实现了三个hello()方法，分别是void、string、Object类型的参数

![image.png](./images/13.webp)

在客户端我向Object参数类型注入cc5的gadget

![image.png](./images/14.webp)

运行成功弹出calc

![image.png](./images/15.webp)

也就是说：如果目标的RMI服务暴漏了Object参数类型的方法，我们就可以注入payload进去。

那么别的参数类型呢？在sun.rmi.server.UnicastRef#unmarshalValue中判断了远程调用方法的参数类型

![image.png](./images/16.webp)

如果不是基本类型，就进入readObject，之后的流程也走了filterCheck过滤

![image.png](./images/17.webp)

不过在`sun.rmi.transport.DGCImpl#checkInput`这里ObjID是在白名单中的，所以可以被反序列化。

那这个只是object类型的参数可以，其他的参数类型呢？

由于攻击者可以完全控制客户端，因此他可以用恶意对象替换从Object类派生的参数（例如String）有几种方法：

1. 将java.rmi软件包的代码复制到新软件包，然后在其中更改代码
2. 将调试器附加到正在运行的客户端，并在序列化对象之前替换对象
3. 使用Javassist之类的工具更改字节码
4. 通过实现代理来替换网络流上已经序列化的对象

afanti师傅用的是通过RASP hook住`java.rmi.server.RemoteObjectInvocationHandler`类的`InvokeRemoteMethod`方法的第三个参数非Object的改为Object的gadget。他的项目地址在[RemoteObjectInvocationHandler](https://github.com/Afant1/RemoteObjectInvocationHandler)。

修改`src\main\java\afanti\rasp\visitor\RemoteObjectInvocationHandlerHookVisitor.java`的dnslog地址，然后打包出来在RMIClient运行前加上`-javaagent:e:/rasp-1.0-SNAPSHOT.jar`

虽然报错参数类型不匹配

![image.png](./images/18.webp)

但是dnslog已经收到请求了。

![image.png](./images/19.webp)

## 参考

1. <https://mogwailabs.de/blog/2019/03/attacking-java-rmi-services-after-jep-290/>
2. <https://www.anquanke.com/post/id/200860>
3. <https://github.com/Afant1/RemoteObjectInvocationHandler>
4. <https://paper.seebug.org/454/>

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**CVE-2019-3799 Spring-Cloud-Config-Server 路径穿越/任意文件读取**](/posts/cve-2019-3799-spring-cloud-config-server/)

[下一篇 →**CVE-2020-9484 Tomcat Session Rce 复现分析**](/posts/cve-2020-9484-tomcat-session-rce/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年4月12日4 分钟阅读

## [VMware vROPS 文件读取到反序列化RCE](/posts/vmware-vrops-fileread-to-rce/)

配置调试 修改/opt/vmware/etc/vmware-vcops-firewall.conf配置文件，修改加上自己的端口然后vmware-vcops-firewall restart开防火墙。

[#vROPS](/tags/vROPS/)[#RCE](/tags/RCE/)[#反序列化](/tags/%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/)[#Java](/tags/Java/)

[→](/posts/vmware-vrops-fileread-to-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2022年9月20日5 分钟阅读

## [fastjson 1.2.80 漏洞分析](/posts/fastjson-1280/)

回顾fastjson历史漏洞 fastjson1.2.47是通过MiscCodec向白名单缓存中put任意类。

[#Java](/tags/Java/)[#反序列化](/tags/%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/)

[→](/posts/fastjson-1280/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2020年9月30日14 分钟阅读

## [Java Agent实现反序列化注入内存shell](/posts/javaagent-tomcat-memshell/)

本文将要讲解的是通过Java agent拦截修改关键类的字节码，最大程度实现一套代码通用注入内存shell。

[#shell](/tags/shell/)[#反序列化](/tags/%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/)[#Java](/tags/Java/)[#Agent](/tags/Agent/)[#内存马](/tags/%E5%86%85%E5%AD%98%E9%A9%AC/)

[→](/posts/javaagent-tomcat-memshell/)
