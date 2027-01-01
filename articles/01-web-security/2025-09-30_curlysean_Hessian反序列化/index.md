---
title: Hessian反序列化
author: curlysean
blog_name: CurlySean's Blog
blog_url: https://curlysean.github.io/
source_url: https://curlysean.github.io/2025/09/30/Hessian%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96
published_at: '2025-09-30'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- Hessian
summary: 这里是 CurlySean 的个人技术博客，记录漏洞研究、代码审计与攻防实践，整理可以复现、验证与继续推演的技术细节。
license: 版权归原作者所有
content_hash: sha256:ab1df0c5dbe84659c36887f179b5c0bd378d293253dbaf2c70492d5192fcae6a
---

> **原文标题**：Hessian反序列化
> **作者 / 博客**：curlysean（[CurlySean's Blog](https://curlysean.github.io/)）
> **原文链接**：<https://curlysean.github.io/2025/09/30/Hessian%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96>
> **发布日期**：2025-09-30 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

FIELD NOTE / 2025

[Java ↗](/categories/Java/)

ON THIS PAGE

发布2025.09.30

更新2025.09.30

阅读**约 8 分钟**

标签**1**

## 前言

最近来学习一下Hessian反序列化，感觉这个组件也是非常常见的，看了看感觉有点类似于RMI的远程方法调用，但是触发点并不是`readObject`了，变成了`hashCode/equals/compareTo`其中之一

## Hessian介绍

Hessian 是一种基于二进制的轻量级网络传输协议，用于在不同的应用程序之间进行远程过程调用（RPC）。它是由 Caucho Technology 开发的，并在 Java 社区中得到广泛应用。
Hessian 的设计目标是提供一种高效、简单和可移植的远程调用协议。相比于其他文本协议如 XML-RPC 或 SOAP，Hessian 使用二进制格式进行数据序列化和网络传输，可以实现更高的性能和较小的网络传输开销。这也使得 Hessian 在低带宽或高延迟的网络环境下表现出色。

## 基本使用

### 环境搭建

首先创建需要一个Java项目，为其配置一个Tomcat（如果是Spring项目，创建Spring即可）

版本如下：

- Tomcat 8.5.76
- JDK8u65

![Hessian反序列化](./images/01.webp)

我们需要配置pom.xml，导入Hession依赖

```xml
<dependency>
  <groupId>com.caucho</groupId>
  <artifactId>hessian</artifactId>
  <version>4.0.59</version>
</dependency>
```

### 使用示例

Hessian也是基于HTTP协议的，也通过Web应用提供服务，一般的使用场景有以下几种

#### 基于Servlet项目

##### 继承类

在Servlet项目中，可以将提供服务的类注册成Servlet的方式作为服务端进行交互

在Server端和Client端，都需要去构造同一个接口

```java
public interface Greeting {
    String sayHello(HashMap map);
}
```

在服务端中，需要有一个该方法的具体实现，通过继承`HessianServlet`类，实现`Greeting`接口并重写具体方法，构造成一个提供服务的Servlet

```java
public class HelloServlet extends HessianServlet implements Greeting{
    @Override
    public String sayHello(HashMap map) {
        return "Hello" + map.toString();
    }
}
```

然后在`web.xml`中配置Servlet的映射

```xml
<servlet>
  <servlet-name>hessian</servlet-name>
  <servlet-class>com.hessian.HelloServlet</servlet-class>
</servlet>
<servlet-mapping>
  <servlet-name>hessian</servlet-name>
  <url-pattern>/hessian</url-pattern>
</servlet-mapping>
```

在Client端通过`HessianProxyFactory`工厂类创建对应接口的代理对象，然后进行调用

```java
public class Client {
    public static void main(String[] args) throws MalformedURLException {
        String url = "http://127.0.0.1:8080/hessian";
        HessianProxyFactory factory = new HessianProxyFactory();
        Greeting greeting = (Greeting) factory.create(Greeting.class, url);

        HashMap hashMap = new HashMap<>();
        hashMap.put("name", "CurlySean");

        System.out.println("Call:" + greeting.sayHello(hashMap));
    }
}
```

启动Tomcat环境后，运行Client端代码，可以看到成功执行了服务端的逻辑，并返回实现方法的返回值

![Hessian反序列化](./images/02.webp)

上面说Hessian是基于HTTP协议的，这里通过WireShark追踪HTTP流看一下

![Hessian反序列化](./images/03.webp)

##### 配置文件

服务类也可以不继承HessianServlet类，我们可以通过直接配置web.xml来设置

首先将服务类改成以下这样

```java
public class HelloServlet implements Greeting{
    @Override
    public String sayHello(HashMap map) {
        return "Hello" + map.toString();
    }
}
```

然后我们修改web.xml中的映射配置，即可达到一样的效果

```xml
<servlet>
  <servlet-name>hessian</servlet-name>
  <servlet-class>com.hessian.HelloServlet</servlet-class>
  <init-param>
    <param-name>home-class</param-name>
    <param-value>com.hessian.HelloServlet</param-value>
  </init-param>
  <init-param>
    <param-name>home-api</param-name>
    <param-value>com.hessian.Greeting</param-value>
  </init-param>
</servlet>
```

#### 基于Spring项目

在Spring-Web包中提供了`HessianServiceExporter`类来暴露远程调用的接口和实现类，使用该类export的HessianService可以被任何HessianClient访问

从SpringWeb5.3之后，该类被标记为了`@Deprecated`，Spring逐渐淘汰了对基于序列化的远程调用的相关支持

![Hessian反序列化](./images/04.webp)

##### 注解

同样我们需要构造接口和具体实现类，是和上面一样的，任何我们使用注解来实现服务端

```java
@SpringBootApplication
public class SprHessianApplication {

    @Autowired
    private Greeting greeting;

    public static void main(String[] args) {
        SpringApplication.run(SprHessianApplication.class, args);
    }

    @Bean(name = "/hessian")
    public HessianServiceExporter accountService() {
        HessianServiceExporter exporter = new HessianServiceExporter();
        exporter.setService(greeting);
        exporter.setServiceInterface(Greeting.class);
        return exporter;
    }
}
```

除此之外，还需要给`HelloServlet`类添加一个`@Component`注解，用于自动装配

```java
@Component
public class HelloServlet extends HessianServlet implements Greeting{
    @Override
    public String sayHello(HashMap map) {
        return "Hello" + map.toString();
    }
}
```

最后我们的Client端不变即可

![Hessian反序列化](./images/05.webp)

##### 配置文件

除了注解以外，我们可以使用配置文件方式进行实现（就是有点麻烦）

首先还是创建服务接口

```java
public interface MyService {
    String sayHello();
}
```

然后实现接口服务，并重写方法实现具体业务逻辑

```java
public class MyServiceImpl implements MyService {
    @Override
    public String sayHello() {
        return "Hello, Hessian!";
    }
}
```

然后再Spring的配置文件中来配置Hessian的Server端

```xml
<bean name="/myService" class="org.springframework.remoting.caucho.HessianServiceExporter">
    <property name="service" ref="myService"/>
    <property name="serviceInterface" value="com.example.MyService"/>
</bean>

<bean id="myService" class="com.example.MyServiceImpl"/>
```

在Spring中也可以配置Clinet端，向Spring配置文件中添加如下配置

```xml
<bean id="myServiceProxy" class="org.springframework.remoting.caucho.HessianProxyFactoryBean">
  <property name="serviceUrl" value="http://localhost:8080/myService"/>
  <property name="serviceInterface" value="com.example.MyService"/>
</bean>
```

远程调用服务

```java
@Autowired
private MyService myServiceProxy;

public void doSomething() {
    String result = myServiceProxy.sayHello();
    System.out.println(result);
}
```

#### 自封装使用

除了配合Web项目使用，也可以通过对Hessian内相关方法封装，自行实现传输存储等逻辑，使用 Hessian 进行序列化和反序列化数据

```java
public class HessianUtil {
    public static byte[] hessianSerialize(Object obj){
        Hessian2Output output = null;
        byte[] bytes = null;

        try{
            ByteArrayOutputStream outputStream = new ByteArrayOutputStream();
            output = new Hessian2Output(outputStream);
            output.writeObject(obj);
            output.flush();
            output.close();
            bytes = outputStream.toByteArray();
        }catch (Exception e){
            e.printStackTrace();
        }
        return bytes;
    }

    public static Object hessianDeserialize(byte[] bytes){
        Object obj = null;
        try {
            ByteArrayInputStream byteArrayInputStream = new ByteArrayInputStream(bytes);
            Hessian2Input hessian2Input = new Hessian2Input(byteArrayInputStream);
            obj = hessian2Input.readObject();
        }catch (Exception e){
            e.printStackTrace();
        }
        return obj;
    }
}
```

#### JNDI源配置

Hessian 还可以通过将 HessianProxyFactory 配置为 JNDI Resource 的方式来调用（之前没怎么见过这种方式）

例如我们可以在resin.xml中添加以下配置

```xml
<reference>
  <jndi-name>hessian/jndi</jndi-name>
  <factory>com.caucho.hessian.client.HessianProxyFactory</factory>
  <init-parm url="http://localhost:8080/hessian"/>
  <init-parm tyep="com.hessian.Greeting"/>
</reference>
```

然后我们可以使用JNDI查询的方法进行调用，代码如下

```java
Context ic = new InitialContext();
Greeting hello = (Greeting) ic.lookup("java:comp/env/hessian/jndi");
HashMap<String, String> o = new HashMap<String, String>();
o.put("a", "c");
System.out.println("Hello: " + hello.sayHello(o));
```

## 源码分析

### 服务端接口

#### 基于Servlet

在上面基本使用时，我们的Servlet需要继承`HessianServlet`类，而`HessianServlet`是`HttpServlet`的子类，因此我们主要关注的有两个方法：

- `init`：初始化功能
- `service`：相关处理的起始位置

##### init方法

init方法总体来说就是用来初始化`HessianServlet`的成员变量，例如：`_homeAPI`(调用类的接口Class)、 `_homeImpl`(具体实现类的对象)、`_serializerFactory`(序列化工厂类)、`_homeSkeleton`(封装方法)等等

![Hessian反序列化](./images/06.webp)

我的IDEA中截图截不全，这里借用一下su18大佬的图

![Hessian反序列化](./images/07.webp)

##### service方法

我们知道对于Servlet，其中最重要的业务逻辑代码就在`service`方法中

![Hessian反序列化](./images/08.webp)

进入`invoke`方法后，会根据objectId是否为空，来判断调用哪个`Skeleton`

![Hessian反序列化](./images/09.webp)

在objectId为空时，我们会走到`HessianSkeleton#invoke`方法中，首先会读取头部信息，根据头部信息判断使用哪种协议类型进行数据交换

![Hessian反序列化](./images/10.webp)

![Hessian反序列化](./images/11.webp)

最后创建好对于的输入流和输出流后，进行下一步的调用

![Hessian反序列化](./images/12.webp)

跟进到`invoke`方法里面，会查找对应方法、根据参数类型反序列化参数值

![Hessian反序列化](./images/13.webp)

在最后的`method.invoke`方法中，就会反射调用远程获取的方法

![Hessian反序列化](./images/14.webp)

#### 基于Spring

在Spring项目中，关键类为`HessianExporter`，关键方法是`doInvoke`，但是里面的处理逻辑是相类似的

![Hessian反序列化](./images/15.webp)

### 序列化和反序列化流程

在反序列化漏洞分析时，关键类包括：输入流/输出流、序列化器/反序列化器、相关工厂类

这里我们写一段序列化和反序列化的测试代码，因为这条链子的入口用到的是`HashMap`类，因此这里对`HashMap`作为我们的测试对象，我们用`Hessian2Output/Hessian2Input`为例

```java
public class SerializeTest {
    public static void main(String[] args) throws IOException {
        // 先序列化
        HashMap hashMap = new HashMap<>();
        hashMap.put("name", "CurlySean");
        ByteArrayOutputStream byteArrayOutputStream = new ByteArrayOutputStream();
        Hessian2Output hessian2Output = new Hessian2Output(byteArrayOutputStream);
        hessian2Output.writeObject(hashMap);
        hessian2Output.close();
        System.out.print(byteArrayOutputStream.toString() + "\n");

        // 反序列化
        ByteArrayInputStream byteArrayInputStream = new ByteArrayInputStream(byteArrayOutputStream.toByteArray());
        Hessian2Input hessian2Input = new Hessian2Input(byteArrayInputStream);
        Object student1 = hessian2Input.readObject();
        System.out.println(student1.toString());
    }
}
```

程序运行结果如下

![Hessian反序列化](./images/16.webp)

#### 序列化流程

我们在`hessian2Output.writeObject`方法处下一个断点，来调试序列化流程

![Hessian反序列化](./images/17.webp)

跟进`writeObject`方法后，该方法做了两个操作，一个操作是获取对应类型的序列化器，另一个操作就是用该序列化器对传入的类进行序列化操作

![Hessian反序列化](./images/18.webp)

跟进`getObjectSerializer`方法，再次跟进`getSerializer`

这里首先从缓存中找是否存在该类对应的序列化器，当没有的时候就调用`loadSerializer`方法获取对应序列化器，并放进缓存中

![Hessian反序列化](./images/19.webp)

![Hessian反序列化](./images/20.webp)

进入`loadSerializer`方法后，从`_contextFactory`中找到对应的序列化器（可以看到里面有39个序列化器，对应着不同类）

> 在对于自定义类型，将会使用 JavaSerializer/UnsafeSerializer/JavaUnsharedSerializer 进行相关的序列化动作，默认情况下是 UnsafeSerializer

![Hessian反序列化](./images/21.webp)

获取到`MapSerializer`序列化器后，使用其对Map进行序列化操作

![Hessian反序列化](./images/22.webp)

首先调用`writeMapBegin`方法，写入Map类序列化数据头部，然后遍历键值对，继续调用`writeObject`方法将键值写入输出流中，这里也会根据键值的类型，找到对应的序列化器进行序列化，最后调用`writeMapEnd`方法写入Map类序列化数据尾部

![Hessian反序列化](./images/23.webp)

#### 反序列化流程

同样我们在`readObject`处下一个断点

![Hessian反序列化](./images/24.webp)

首先读取头部信息，根据头部信息判断所反序列化的类

![Hessian反序列化](./images/25.webp)

进入`readMap`方法，在_hashMapDerializer为空的情况下，会传入`HashMap.class`来new一个`MapDeserializer`类作为`HashMap`的反序列化器

![Hessian反序列化](./images/26.webp)

在`readMap`方法中，会根据_type创建对应的Map类，这里我们会构造`HashMap`类，后面调用`in.readObejct`方法反序列化出键值对，利用`put`方法放入`HashMap`中，前面我们写入了序列化数据的对应尾部，这里调用`readEnd`方法读取尾部信息

这样我们的反序列化流程就走完了，这里以Map类为例，其他类有其对应的反序列化流程，可以自行调试一下

![Hessian反序列化](./images/27.webp)

有人要问了，在学习其他组件反序列化链时，我们不是一般都会想办法利用某个类的getter方法来触发我们的反序列化链吗，为什么这次没有看到getter的身影呢？

这里是因为Hessian反序列化中，并没有构造方法、setter和getter方法的调用，对于值的获取与设置，是通过反射进行的，可以自行调试一下

![Hessian反序列化](./images/28.webp)

## 漏洞点

在反序列化的过程中，构造方法、getter/setter方法都不会被触发，那么我们该怎么触发反序列化链呢？

在之前的反序列化链中，有些链子的入口点在`HashMap#readObejct`中，我们当时以`hash`方法为入口点

![Hessian反序列化](./images/29.webp)

那么学过的师傅应该还有印象，正常我们在序列化的过程中，调用到`put`方法时也是会触发我们的链子的，因为`put`方法中也调用了`hash`方法

![Hessian反序列化](./images/30.webp)

在对于Map类的序列化器中，还可以处理`TreeMap`类，在其`put`方法中会调用`compareTo`方法，对key进行比较操作

![Hessian反序列化](./images/31.webp)

那么相比于原生的反序列化利用链，有以下几个限制：

- 利用链的其实方法为 hashCode/equals/compareTo
- 利用链中的成员变量不能为transient修饰
- 所有的调用中不依赖类中的`readObject`逻辑，也不依赖 getter/setter 的逻辑

## 利用链

### ROME链

在Rome链中的核心为`ToStringBean`类，该类的`toString`方法会调用其封装类的所有无参getter方法

```xml
<dependency>
  <groupId>rome</groupId>
  <artifactId>rome</artifactId>
  <version>1.0</version>
</dependency>
```

#### JdbcRowSetImpl 利用链

因此我们可以调用`JdbcRowSetImpl#getDatabaseMetaData`方法

![Hessian反序列化](./images/32.webp)

在`getDatabaseMetaData`方法中调用了`connect`方法，在此处调用了`lookup`方法，且`getDataSourceName`是可控的，在这里我们可以触发JNDI注入

![Hessian反序列化](./images/33.webp)

#### 二次反序列化

利用JNDI注入是需要出网的，但是其一目标机器可能不出网，其二是有设备的检测，JNDI很容易触发告警，因此我们可以使用Rome链进行二次反序列化来去除出网的限制

二次反序列化的调用栈如下

```xml
hessianInput.readObject()
	MapDeserializer.readMap()
		map.put()
			ObjectBean.hashCode()
				ToStringBean.toString()
					SignedObject.getObject()
					 ···
```

这里我们看到关键的`SignedOb，ject#getObject`方法中，会调用`readObejct`原生反序列化，反序列化this.content 数据流，触发二次反序列化

![Hessian反序列化](./images/34.webp)

## 总结

除了Rome链以外，还有一些其他利用链，例如：Resin和Xbean、Spring AOP、Groovy等，但是目前来说只学习了Rome链，其他的慢慢补吧

[# Hessian](/tags/Hessian/)

[更新一篇
**SpringAop链**](/2025/09/30/SpringAop%E9%93%BE/)
[更早一篇
**高版本JDKSpring原生反序列化链**](/2025/08/31/%E9%AB%98%E7%89%88%E6%9C%ACJDKSpring%E5%8E%9F%E7%94%9F%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E9%93%BE/)
