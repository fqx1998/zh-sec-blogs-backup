---
title: fastjson反序列化
author: luo-kaihong
blog_name: zhizuijimi
blog_url: https://luo-kaihong.github.io/
source_url: https://luo-kaihong.github.io/p/fastjson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96
published_at: '2026-01-29'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- emo
summary: fastjson反序列化 fastjson 是阿里巴巴开发的 java语言编写的高性能 JSON 库，用于将数据在 Json 和 Java Object之间相互转换。它没有用java的序列化机制，而是自定义了一套序列化机制。提供两个主要接口：JSON.toJSONString
  和 JSON.parseObject/JS...
license: 版权归原作者所有
content_hash: sha256:9c97b8d041ba1b1549a0234e288aef6b1d7497031a0d37557c79df1424cb1493
---

> **原文标题**：fastjson反序列化
> **作者 / 博客**：luo-kaihong（[zhizuijimi](https://luo-kaihong.github.io/)）
> **原文链接**：<https://luo-kaihong.github.io/p/fastjson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96>
> **发布日期**：2026-01-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

---

fastjson 是阿里巴巴开发的 java语言编写的高性能 JSON 库，用于将数据在 Json 和 Java Object之间相互转换。它没有用java的序列化机制，而是自定义了一套序列化机制。提供两个主要接口：`JSON.toJSONString` 和 `JSON.parseObject/JSON.parse` 分别实现序列化和反序列。

```
Fastjson 反序列化漏洞的核心原理可以用一句话概括：利用 Fastjson 的 AutoType 特性（@type），在解析 JSON 字符串时，让服务端实例化攻击者指定的危险类，并利用 Fastjson 自动调用 Setter/Getter 方法的特性，触发该类中的恶意逻辑。
```

接下来写个序列化和反序列化的操作

```
package org.example;

import com.alibaba.fastjson.JSON;

class Person {
    //使用Alt+Insert键可以快速生成属性的getter和setter方法
    public String name;
    public int age;

    public String getName() {
        System.out.println("执行了getName方法");
        return name;
    }

    public void setName(String name) {
        System.out.println("执行了setName方法");
        this.name = name;
    }

    public int getAge() {
        System.out.println("执行了getAge方法");
        return age;
    }

    public void setAge(int age) {
        System.out.println("执行了setAge方法");
        this.age = age;
    }
}
public class Main {
    public static void main(String[] args) {
        Person p = new Person();
        p.setName("John");
        p.setAge(22);

        //序列化
        System.out.println("----------序列化操作----------");
        String json = JSON.toJSONString(p);
        System.out.println(json);

        //反序列化
        System.out.println("----------反序列化操作----------");
        Person unserjson = JSON.parseObject(json, Person.class);
        System.out.println(unserjson);
    }
}
```

![image-20260129164841735](./images/01.webp)

序列化的时候，JSON#toJSONString方法会调用原生类的getter方法。反序列化的时候，JSON#parseObject()方法会再一次调用原生类的Setter方法。
