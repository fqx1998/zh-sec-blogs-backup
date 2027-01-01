---
title: Interprocedural Analysis - 过程间分析
author: KaGty1
blog_name: KaGty1 's Personal Blog
blog_url: https://kagty1.github.io/
source_url: https://kagty1.github.io/2026/02/22/Interprocedural%20Analysis%20-%20%E8%BF%87%E7%A8%8B%E9%97%B4%E5%88%86%E6%9E%90_cos
published_at: '2026-02-22'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 调用图Call Graph指从调用点连接到调用的目标方法target Method​ ‍ ​Method Call in Java可以分为三类，其中Virtual Call是构建Call Graph的关键所在 ‍ 如何去解构resolve一个Virtual
  Call​ (1) 首先确定返回值的类型receiver ob...
license: 版权归原作者所有
content_hash: sha256:ff23eb8c71aa1eb9c68b537674e726390dd4a35edae5f24cd81053bf8ebe861a
---

> **原文标题**：Interprocedural Analysis - 过程间分析
> **作者 / 博客**：KaGty1（[KaGty1 's Personal Blog](https://kagty1.github.io/)）
> **原文链接**：<https://kagty1.github.io/2026/02/22/Interprocedural%20Analysis%20-%20%E8%BF%87%E7%A8%8B%E9%97%B4%E5%88%86%E6%9E%90_cos>
> **发布日期**：2026-02-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Call Graph Construction

#### What is Call Graph

调用图`Call Graph`指从调用点连接到调用的目标方法`target Method`​

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131141105-1mhramz.png)

‍

#### Method Calls in Java

​`Method Call in Java`可以分为三类，其中`Virtual Call`是构建`Call Graph`的关键所在

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131141725-coc3i76.png)

‍

#### Method Dispatch of Virtual Call

如何去解构`resolve`一个`Virtual Call`​

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131142420-6vilw8x.png)

(1) 首先确定返回值的类型`receiver object`​

(2) 其次是确定方法签名`signature`​

如上图所示，方法签名`Signature` = `Class Type`(方法所在类名) + `method name`(方法名) + `descriptor`(方法描述)

其中`descriptor` = `return type`(返回值类型) + `parameter types`(参数类型) 组成

‍

确定了`Virtual Call`的组成，就可以进行`dispatch`了

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131143339-65cj1xa.png)

我们可以定义一个函数`Dispatch(c,m)`，其中`c`为返回值类型，`m`为要调用的方法的签名`signature`，如果类`class c`中有这样一个非抽象`non-abstract`方法`m'`，它的方法名`name`和方法描述`descriptor`与`m`相同，则`m'`即为函数结果

若在类`class c`未找到这样一个方法，就将`c`替换为`c'`，这里`c'`为类`class c`的父类，继续调用`Dispatch(c',m)`来求解

‍

下面是一个利用`Dispatch`函数的样例

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131144128-l8e4bd6.png)

‍

#### Class Hierarchy Analysis - CHA

中文翻译-“类层次分析”

​`CHA`也是用来解`Call Graph`的一个方法

使用这个分析方法需要知道类的层次信息，比如一个类的父类有哪些、子类有哪些

以下面这个例子解释

```java
A a = ...
a.foo();
```

​`CHA`的思想是假设，假设`a`可能指向`A`类的对象/`A`的所有子类的对象

然后`CHA`通过查询`A`整个类的继承结构去找目标方法是谁

‍

可以通过定义一个函数 `Resolve(cs) - cs指call site调用点`，来表示使用`CHA`去寻找目标方法

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131150142-t968up4.png)

​`T={}`中`T`指`Target Method`目标方法

​`m=method signature ai CS`指的是目标方法的签名

分为三种情况：`static call, special call, virtual call`​

‍

**(1)** **​`Static Call`​**​

```java
Class C {
	static T foo(P p, Q q) {......}
}

C.foo(x, y);  // Call Site
```

这个示例中，`cs`为`C.foo(x, y)`，签名`m`为`<C: T foo(P, Q)>`​

显而易见，`T`为`C.foo`​

这是最简单的一种情况

‍

**(2)** **​`Special Call`​**​

在学习`Method Calls in Java`时已知，`Special Call`调用的是构造函数、私有方法以及父类的方法，这里以调用父类方法为例进行解释分析

```java
Class C extends B {
	T foo(P p, Q q) {
		...
		super.foo(p, q);  // Call Site
	}
}
```

这里`super.foo(p, q)`为`Call Site`​

签名`m`为`<B: T foo(P, Q)>`​

​`c^m=class type of m` 为`B`​

然后利用`Dispatch(c^m,m)`，也就是`Dispatch(B, m)`进行求解

那么不禁会有这样一个疑问，为什么结果不直接使用`B.foo(P p, Q q)`，而还要`Dispatch`去解呢

因为类`B`的构造可能如下所示

```java
Class B extendes A {....}

Class A {
	T foo(P p, Q q) {...}
}
```

类`B`中并没有`foo`方法，而是`B`的父类`A`中有`foo`方法，所以`Dispatch`就可以避免这样的问题，通过层层结构得到最后的目标方法

‍

**(3)** **​`Virtual Call`​**​

以下面代码为例解释分析

```java
class C {
	T foo(P p, Q q) {...}
}

C c = ...
c.foo(x, y);  // Call Site
```

​`cs`为`c.foo(x, y)`​

​`m`为`<C: T foo(P, Q)>`​

根据图中算法所示

首先取出调用点`cs`返回值的声明类型并将其赋值给`c`，这里`cs`返回值的声明类型为`C`​

然后利用`for`循环去不断地调用`Dispatch(c', m)`，这里`c'`指的是`c`自身以及其子类以及其子类的子类

‍

一个简单使用`CHA`进行分析的案例如下所示

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131153628-3od1nl7.png)

这里在`Resolve(b.foo())`中可以看出`CHA`算法的一个不足

那就是程序运行时不会调用`C.foo(), D.foo()`，属于假结果，结果不准确

‍

​`IDEA`中就使用了`CHA`​

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131154505-2qo0s3t.png)

‍

**综上所述**

​`CHA`的优点-快，缺点-结果不够准确

‍

#### Construct Call Graph by CHA

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131155350-yihog7b.png)

‍

##### BuildCallGraph Algorithm

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260131161128-k63fxjw.png)

‍

​`WL - Work List` - 待处理的初始方法，最开始通常只有一个`Main`方法

​`CG - Call Graph` - 算法返回的结果

​`RM - Reachable Methods` - 记录已经到达，即已经处理过的方法，不做重复处理

‍

利用上面的算法可以构造一个完整的`Call Graph`，如下图所示

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260201092054-tj1mbhx.png)

‍

### Interprocedural Control Flow Graph - ICFG

#### What is ICFG

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260201092530-uwvvekw.png)

紧跟着`Call Site`的语句被叫作`Return Site`​

```java
void foo() {
	bar(...);  // Call Site
	int n = 10;  // Return Site
}
```

​`Return edges`就会从`bar`方法的`Return`语句连回到`n = 10`​

简而言之，`ICFG = CFS(s) + Call & Return edges`​

示例如下所示

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260201093125-eb17hif.png)

‍

### Interprocedural Data Flow Analysis

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260201095450-1jjjav4.png)
