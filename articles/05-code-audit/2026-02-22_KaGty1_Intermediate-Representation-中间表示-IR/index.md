---
title: Intermediate Representation - 中间表示 (IR)
author: KaGty1
blog_name: KaGty1 's Personal Blog
blog_url: https://kagty1.github.io/
source_url: https://kagty1.github.io/2026/02/22/Intermediate%20Representation%20-%20%E4%B8%AD%E9%97%B4%E8%A1%A8%E7%A4%BA%20(IR)_cos
published_at: '2026-02-22'
archived_at: '2027-01-01'
category: 05-code-audit
tags: []
summary: 下图给出了编译器Compiler将源代码转换为机器码的具体过程，以及静态分析Static Analysis所在位置 (1) 首先利用词法分析器Lexical Analysis Scanner，结合正则表达式，将Source Code转换成Tokens​
  (2) 然后利用语法分析器Syntax Analysis Pars...
license: 版权归原作者所有
content_hash: sha256:546fc044c9ffe04fab625d02871216f5cc4476b94835e0a2a50bc8afefd0c155
---

> **原文标题**：Intermediate Representation - 中间表示 (IR)
> **作者 / 博客**：KaGty1（[KaGty1 's Personal Blog](https://kagty1.github.io/)）
> **原文链接**：<https://kagty1.github.io/2026/02/22/Intermediate%20Representation%20-%20%E4%B8%AD%E9%97%B4%E8%A1%A8%E7%A4%BA%20(IR)_cos>
> **发布日期**：2026-02-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Compiler and Static Analysis

下图给出了编译器`Compiler`将源代码转换为机器码的具体过程，以及静态分析`Static Analysis`所在位置

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125200815-cyrfqug.png)

(1) 首先利用词法分析器`Lexical Analysis Scanner`，结合正则表达式，将`Source Code`转换成`Tokens`​

(2) 然后利用语法分析器`Syntax Analysis Parser`，结合上下文无关法`Context-Free Grammar`解析为`AST (Abstract Syntax Tree)`抽象语法树

(3) 接着利用语意分析器`Semantic Analysis Type Checker`，结合属性文法`Attribute Grammar`，将`AST`解析为`Decorated AST`，比如图中给出的例子，`Apples eat you`，符合主谓宾，即符合语法，通过了语法检测，但是存在语义问题，因为苹果`apples`是不可能发出吃`eat`这个动作的。

但在编译器的角度，更多的是做简单的语意检查，比如类型检查`Type Checker`，比如用一个`String`类型的值除以一个`int`类型的值，这种类型错误等等

(4) 若这个编译器还要做后续的优化，会通过转换器`Translator`转换成中间表示形式，即`IR`(三地址码)，并基于`IR`进行静态分析

(5) 最后通过`Code Generator`将`IR`转换为`Machine Code`​

‍

### AST vs IR

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125203106-v7aigax.png)

为什么`IR`更适合被用于静态分析

(1) `AST`更接近语法结构，而`IR`更底层更接近于机器码`Machine Code`​

(2) `AST`需要依赖于编程语言，`IR`不需要，不同的编程语言可以被统一转换为`IR`​

(3) 相比于`AST`，`IR`中包含控制流信息，在`AST`中，我们知道这是一个循环是因为头节点的`do-while`关键字，而在`IR`中，通过`if t1 < v goto 1`可以很容易知道这是一个循环

‍

### 3-Address Code (3AC)

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125204426-qk49pc9.png)

一些常用的`3AC`的写法如下图所示

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125204647-0crkevp.png)

### Soot

​`Soot IR`被称为`Jimple - typed 3AC`​

#### Loop 3AC

​`do{}while`的`3AC`如下图所示，不多做赘述
​

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125210023-4yqa9jp.png)

‍

#### Method Call 3AC

​`Method Call`方法调用的`3AC`如下图所示，对应`foo`方法的`3AC`​

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125211241-qs4c5g7.png)

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125211403-gxd0lio.png)

这里的 `specialinvoke` 对应`java.lang.StringBuilder`的构造方法

​`$r3.<java.lang.StringBuilder: void <init>()>()` 中`<>`包裹的值即为`method signiture`​

​`method signiture`通常构成形式为 `<className: returnType MethodName(Parameter1 type, Parameter2 type, .....)>`​

‍

搞懂了`foo`方法，`main`函数的`3AC`就很好理解了

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125212316-slplx8i.png)

‍

#### Class 3AC

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125213659-d7n6lh3.png)

‍

### Static Single Assignment - SSA

给每一个定义一个新的`name`​

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125214748-ep3kp1w.png)

利用`phi-function`解决不同的流交汇的问题

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125215017-6g7pj4s.png)

对比图一`3AC`和`SSA`，可以看出`SSA`更像是一个数据流，通过`p1, p2, p3, q1, q2`​

‍

### Control Flow Analysis

​`IR`三地址码 -> 转换为`Control Flow Graph` -> 在`Control Flow Graph (CFG)`的基础上进行静态分析

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125220100-0un48g4.png)

​`CFG`的`Node`，可以是单独的三地址码指令，也可以把某些指令集中到一起-构成`Basic Block`(如图中所示`B1, B2, .... B6`)

‍

#### Basic Blocks - BB

​`Basic Block`需要满足两个特征

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125221350-uxfxdjo.png)

(1) 只能从块的第一条指令进入

(2) 只能从块的最后一条指令输出

‍

从实际例子分析

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125221912-aioagt8.png)

为什么 (1),(2) 可以作为一个`BB`，而(1),(2),(3)不行，因为 (11) 中的`goto (3)`指令，会导致(1),(2),(3)构成的块同时有两个入口，违背了只允许有一个入口的规则

同理可以分析，为什么(3),(4)可以作为一个`BB`，而(3),(4),(5)不行，因为(3),(4),(5)构成的块同时有两个出口，违背了只允许有一个出口的原则

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125222400-4xiycby.png)

‍

根据上述规则，可以得出构建`BB`的方法

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125222649-20j3hi2.png)

根据上述算法确定所有的`Leader`，一个`Leader`后续所有的指令直至下一个`Leader`中的指令可以构成一个`BB`​

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125223232-eeo4whg.png)

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125223245-yluc1ub.png)

#### Add edges to build CFG

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125223653-okpnrdj.png)

首先进行替换

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125224124-r36z8pj.png)

加边

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125224234-n3p6dft.png)

加完边后，可以称`B1`是`B2`的前驱`predecessor`，`B2`是`B1`的后继`successor`​

通常还要加两个`Node`，`Entry`和`Exit`​

![image](https://img-1325537595.cos.ap-beijing.myqcloud.com/assets/image-20260125224601-qb45jjl.png)

自此`CFG`构建完成
