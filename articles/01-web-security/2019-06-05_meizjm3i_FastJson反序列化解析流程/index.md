---
title: FastJson反序列化解析流程
author: meizjm3i
blog_name: 梅子酒の笔记本
blog_url: https://meizjm3i.github.io/
source_url: https://meizjm3i.github.io/2019/06/05/FastJson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E8%A7%A3%E6%9E%90%E6%B5%81%E7%A8%8B
published_at: '2019-06-05'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 这是一篇炒冷饭性质的文章，距离FastJson的反序列化漏洞曝出已经过去了差不多两年的时间，网上相关的漏洞分析文章也是十分充足，但是我最近在阅读相关文章的时候发现普遍都是分析漏洞利用环节，许多解析部分的细节便不可得知。于是用了些时间分析了下其解析流程，也就有了本文。本篇内容主要为FastJson反序列化解析流程中涉及到...
license: 版权归原作者所有
content_hash: sha256:10230e89cd9c442d440ba8164cccfdc0ac90fdacfc605261d79ef2c167d486a2
---

> **原文标题**：FastJson反序列化解析流程
> **作者 / 博客**：meizjm3i（[梅子酒の笔记本](https://meizjm3i.github.io/)）
> **原文链接**：<https://meizjm3i.github.io/2019/06/05/FastJson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E8%A7%A3%E6%9E%90%E6%B5%81%E7%A8%8B>
> **发布日期**：2019-06-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

这是一篇炒冷饭性质的文章，距离FastJson的反序列化漏洞曝出已经过去了差不多两年的时间，网上相关的漏洞分析文章也是十分充足，但是我最近在阅读相关文章的时候发现普遍都是分析漏洞利用环节，许多解析部分的细节便不可得知。于是用了些时间分析了下其解析流程，也就有了本文。本篇内容主要为FastJson反序列化解析流程中涉及到的类及函数的分析。

## 整体调用栈

![](./images/01.webp)

## 解析过程中的关键类

在用以调试的demo中，处理JSON数据的语句为:

```java
JSONObject obj = JSON.parseObject(data,Feature.SupportNonPublicField);
```

整个JSON数据的处理也就是从`parseObject`这个函数开始。

### com.alibaba.fastjson.parser.DefaultJSONParser

从demo开始，进入的第一个类本应是`JSON`，但是因为JSON类并未进行关键操作，因此就采取忽略，转而关注在`com.alibaba.fastjson.JSON:74`处调用的DefaultJSONParser。

在DefaultJSONParser中，我们需要关注的函数有两个:

- parse
- parseObject

借助这两个函数，`DefaultJSONParser`完成了对于JSON数据的解析。

### com.alibaba.fastjson.parser.deserializer.FieldDeserializer

在Java反射中，可以通过Field获取某个类的属性或该属性的值，类`FieldDeserializer`用于存储字段所对应的反序列化器，FiledDeserializer会存储至ObjectDeserializer中，其中Key对应为字段名称。

在`FieldDeserializer`类中，主要由几类函数组成:

- 构造函数
- parseField
- setValue
- getFastMatchToken

### com.alibaba.fastjson.parser.JavaBeanDeserializer

`JavaBeanDeserializer`是一个反序列化器，也就是我们上面在`FieldDeserializer`中提到的"反序列器"。

`JavaBeanDeserializer`在进行反序列化时，会接受如下参数:

```java
protected <T> T deserialze(DefaultJSONParser parser, Type type, Object fieldName, Object object, int features)
```

![](./images/02.webp)

## 解析过程中的关键函数

### com.alibaba.fastjson.parser.DefaultJSONParser$parseObject

在此函数中，`DefaultJSONParser`会完成对于JSON数据的处理，我们所追求的命令执行也是在这一步中实现。该函数的主体实现包裹在一个`while(True)`循环中，在这个while循环中，会不断取JSON数据中的下一个token(也就是字符)进行处理:

```java
while(true) {
    lexer.skipWhitespace();
    char ch = lexer.getCurrent(); /* 比如 ch = '"' */
    ...
```

以下面这个demo为例子:

```
{"name":{"@type":"..."}}
```

会首先取出`name`添加至`SymbolTable`，再深入对`name`键对应的数据进行循环处理。

### com.alibaba.fastjson.parser.JSONLexerBase$scanSymbol

`scanSymbol`主要调用点在刚才提到的parseObject中:

```java
key = lexer.scanSymbol(this.symbolTable, '"');
```

在`scanSymbol`函数中，会首先取出键，比如下面这个例子中的`name`:

```
{"name":"..."}
```

在取出键之后，会调用`addSymbol`函数，将`name`这个键名添加至`SymbolTable`中:

![](./images/03.webp)

### com.alibaba.fastjson.parser.ParserConfig$deserialze

谈及该函数，必然需要理解`ParserConfig`类，`ParserConfig`在反序列化的过程维护了常用类型和反序列化器的对应关系，并将该对应关系存放至`IdentityHashMap`。我们可以通过`getDeserializer`方法获得对象反序列化器`ObjectDeserializer`。

当出现未定义的类型时，则会在获取该类型的反序列化器的同时建立起对应关系，并存放至`IdentityHashMap`。为了更好地理解它，可以举一个例子:`ParserConfig$getDeserializer(Type type)`，我们可以分析其实现源码：

```java
ObjectDeserializer derializer = (ObjectDeserializer)this.derializers.get(type);
if (derializer != null) {
    return derializer;
} else if (type instanceof Class) {
    return this.getDeserializer((Class)type, type);
} else if (type instanceof ParameterizedType) {
    Type rawType = ((ParameterizedType)type).getRawType();
    return rawType instanceof Class ? this.getDeserializer((Class)rawType, type) : this.getDeserializer(rawType);
} else {
    return JavaObjectDeserializer.instance;
}
```

该函数为获取ParserConfig中存储的反序列化器，当反序列化器存在时，则直接将其返回，不存在时则调用`getDeserializer(Class<?> clazz, Type type)`，获取类与反序列器的对应关系，并在最后存入`IdentityHashMap`:

```java
this.putDeserializer((Type)type, (ObjectDeserializer)derializer);
```

### parseField

由于该函数存在重名实现，因此以序号分开。

1. com.alibaba.fastjson.parser.deserializer.JavaBeanDeserializer$parseField
2. com.alibaba.fastjson.parser.deserializer.DefaultFieldDeserializer$parseField

虽然上述的两个函数重名，然而在一般情况下，`DefaultFieldDeserializer$parseField`在`JavaBeanDeserializer$parseField`中被调用:

```java
else {
            lexer.nextTokenWithColon(((FieldDeserializer)fieldDeserializer).getFastMatchToken());
    ((FieldDeserializer)fieldDeserializer).parseField(parser, object, objectType, fieldValues);
    return true;
}
```

在`JavaBeanDeserializer$parseField`中，当检测到存在与传入的Key所匹配的反序列化器时，便会调用`DefaultFieldDeserializer$parseField`进行反序列化。

当进入`DefaultFieldDeserializer$parseField`时，我们可以看到`this`中已经存在`fieldValueDeserializer`了:

![](./images/04.webp)

随后调用对应的反序列化器，这里以我图中为例:

![](./images/05.webp)

对应的语句为:

```java
value = this.fieldValueDeserilizer.deserialze(parser, fieldType, this.fieldInfo.name);
```

### com.alibaba.fastjson.parser.deserializer.FieldDeserializer$setValue

`setValue`接受两个传参:

```java
public void setValue(Object object, Object value)
```

`object`为类对象，`value`为属性值。

![](./images/06.webp)

在`setValue`中会进行字段的赋值操作，对object的get方法进行触发，当检测到method返回的类型与Map类型一致时，则会进一步触发反射，完成RCE，关键代码如下所示:

```java
 else if (Map.class.isAssignableFrom(method.getReturnType())) {
    Map map = (Map)method.invoke(object);
    if (map != null) {
        map.putAll((Map)value);
    }
}
```

其中，`method`为:

![](./images/07.webp)

### com.alibaba.fastjson.util.JavaBeanInfo.JavaBeanInfo$build

`build`函数接受三个参数传入:

```java
public static JavaBeanInfo build(Class<?> clazz, Type type, PropertyNamingStrategy propertyNamingStrategy)
```

在`build`函数中，通过反射获得传入参数的`clazz`类及父类的所有方法，随后遍历这些方法，将其中的set方法以及get方法取出，如图中`fields`所示:

![](./images/08.webp)

其中，`beanInfo`的生成的语句为:

```java
beanInfo = JavaBeanInfo.build(clazz, type, this.propertyNamingStrategy);
```

## Reference

- [FastJson 反序列化漏洞利用的三个细节 - TemplatesImpl 利用链](https://paper.seebug.org/636/)
- [fastjson 远程反序列化poc的构造和分析](http://xxlegend.com/2017/04/29/title-%20fastjson%20%E8%BF%9C%E7%A8%8B%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96poc%E7%9A%84%E6%9E%84%E9%80%A0%E5%92%8C%E5%88%86%E6%9E%90/)
- [FastJson技术内幕](https://www.oschina.net/question/54100_25366)
- [XMLDecoder解析流程分析](https://paper.seebug.org/916/#addcharacter)
- [Java Json反序列化之殇](https://github.com/shengqi158/fastjson-remote-code-execute-poc/blob/master/Java_JSON%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E4%B9%8B%E6%AE%87_%E7%9C%8B%E9%9B%AA%E5%AE%89%E5%85%A8%E5%BC%80%E5%8F%91%E8%80%85%E5%B3%B0%E4%BC%9A.pdf)
