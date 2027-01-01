---
title: Java反射
author: Dre4m
blog_name: Dre4m
blog_url: https://dre4m017.github.io/
source_url: https://dre4m017.github.io/post/java-reflection-z1evhqq.html
published_at: '2025-08-04'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- Java安全
summary: Java反射在学习这种语言基础时，一定要要动手去写一些demo，不要只停留在看的层面 所以我写这篇博客的主要目的就是想要更直观的去了解Java反射，比较适合新手小白入门 正射反射之中包含了一个「反」字，所以想要解释反射就必须先从「正」开始解释。
  正射就是在编写代码时当需要使用到某一个类的时候，我们要先了解这个类是做什么...
license: 版权归原作者所有
content_hash: sha256:1095c86f4cb44b5bcbe9827da71027f43c9bbfd8a207e8724cf3967a1c2e1e5e
---

> **原文标题**：Java反射
> **作者 / 博客**：Dre4m（[Dre4m](https://dre4m017.github.io/)）
> **原文链接**：<https://dre4m017.github.io/post/java-reflection-z1evhqq.html>
> **发布日期**：2025-08-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在学习这种语言基础时，一定要要动手去写一些demo，不要只停留在看的层面

所以我写这篇博客的主要目的就是想要更直观的去了解Java反射，比较适合新手小白入门

# 正射

反射之中包含了一个「反」字，所以想要解释反射就必须先从「正」开始解释。

正射就是在编写代码时当需要使用到某一个类的时候，我们要先了解这个类是做什么的，然后实例化这个类，接着用实例化好的对象进行操作。

```java
public class Person {
    public String name;
    private int age;

    public Person(){

    }

    public Person(String name,int age){
        this.name=name;
        this.age=age;
    }

    public void action(String act){
        System.out.println(act);
    }

    public String toString() {
        return "Person{" +
                "name='" + name + '\'' +
                ", age=" + age +
                '}';
    }

    public static void main(String[] args) throws Exception{
        Person person = new Person("abc",22);
        System.out.println("Name: " + person.name);
        System.out.println(person);
    }
}
```

# 反射

而反射则是一开始并不知道我要初始化的类对象是什么，自然也无法使用 new 关键字来创建对象了。

总结为四个步骤

1.操作Class

2.从原型class里面实例化对象

3.获取类里面属性

4.调用类里面方法

## 操作Class

加载类，返回Class类型的对象

讲反射的第一个就先了解一下getClass

![image](./images/01.webp)

这个是Object里面的一个final方法，会返回一个大Class类型

可以看一下大Class类里面有什么东西

### forname

```java
public static Class<?> forName(String className)
               throws ClassNotFoundException {
       Class<?> caller = Reflection.getCallerClass();
       return forName0(className, true, ClassLoader.getClassLoader(caller), caller);
   }
```

返回的也是一个泛型的Class，就是你把它的名字传进去，就会返回对应的原型类

```java
Class c = Class.forName("Person");
```

## 实例化对象

### newInstance

```java
public T newInstance()
    throws InstantiationException, IllegalAccessException
{
    if (System.getSecurityManager() != null) {
        checkMemberAccess(Member.PUBLIC, Reflection.getCallerClass(), false);
    }
```

一个无参的方法

### getConstructor

```java
public Constructor<T> getConstructor(Class<?>... parameterTypes)
    throws NoSuchMethodException, SecurityException {
    checkMemberAccess(Member.PUBLIC, Reflection.getCallerClass(), true);
    return getConstructor0(parameterTypes, Member.PUBLIC);
}
```

可以接收参数

```java
Constructor personConstructor = c.getConstructor(String.class, int.class);
```

然后我们再实例化

```java
public static void main(String[] args) throws Exception{
    Class c = Class.forName("Person");
    Constructor personConstructor = c.getConstructor(String.class, int.class);
    Person p = (Person) personConstructor.newInstance("abc", 22);
    System.out.println(p);
}
```

## 获取类里面属性

### getFields

它的参数类型是一个数组，我们来打印看一下返回什么

```java
Field[] personfields = c.getFields();
for (Field f:personfields){
     System.out.println(f);
}
```

返回了

​`public java.lang.String Person.name`​

也就是string类型的name，但是要知道我们一开始写的demo里面还有一个age，age并没有打印出来，即这个只可以返回public类型的参数

### getDeclaredFields

那么我们就用这个看能否把private的age返回，直接进行修改

​`public java.lang.String Person.name private int Person.age`​

ok，成功返回了私有属性的参数

也就是说Declared会把所有的变量都打印出来

### getField

我们用这个进行属性值的更改

```java
Field namefield = c.getField("name");
namefield.set(p,"aaaaaaaaaa");
```

![image](./images/02.webp)

同理，这个也只是可以修改公有属性的值

### getDeclaredField

如果我们直接把它改成这个运行会报access的问题

于是我们需要加上一行赋予权限

​`namefield.setAccessible(true);`​

![image](./images/03.webp)

## 调用类里面的方法

### getMethods

```java
Method[] personmethods = c.getMethods();
for (Method f:personmethods){
    System.out.println(f);
}
```

![image](./images/04.webp)

大部分都是继承的方法，但是也可以看到有我定义的action方法

### getMethod

接收一个函数名和一个类的泛型

用这个来调用我们的方法

跟getField类似，但这里不适用set而是用invoke

```java
Method actionmethod = c.getMethod("action", String.class);
actionmethod.invoke(p,"sdfghhj");
```

### getDeclaredMethod

与getDeclaredField一样

# 总结

**反射就是在运行时才知道要操作的类是什么，并且可以在运行时获取类的完整构造，并调用对应的方法。**

‍
