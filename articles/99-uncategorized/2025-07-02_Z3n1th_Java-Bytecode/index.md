---
title: Java Bytecode
author: Z3n1th
blog_name: Z3n1th Blog
blog_url: https://z3n1th1.com/
source_url: https://z3n1th1.com/2025/07/java-bytecode
published_at: '2025-07-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Java
- ASM
- Javassist
- Bytecode
summary: Z3n1th blog
license: 版权归原作者所有
content_hash: sha256:78000695215a4ff852c496d30a751fcb0a53f6df1bd1cc2428107dc34fb512a4
---

> **原文标题**：Java Bytecode
> **作者 / 博客**：Z3n1th（[Z3n1th Blog](https://z3n1th1.com/)）
> **原文链接**：<https://z3n1th1.com/2025/07/java-bytecode>
> **发布日期**：2025-07-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Class File Format

在官方[文档](https://docs.oracle.com/javase/specs/jvms/se15/html/jvms-4.html)中有对 Class 文件进行结构的规定

```
ClassFile {
    u4             magic;
    u2             minor_version;
    u2             major_version;
    u2             constant_pool_count;
    cp_info        constant_pool[constant_pool_count-1];
    u2             access_flags;
    u2             this_class;
    u2             super_class;
    u2             interfaces_count;
    u2             interfaces[interfaces_count];
    u2             fields_count;
    field_info     fields[fields_count];
    u2             methods_count;
    method_info    methods[methods_count];
    u2             attributes_count;
    attribute_info attributes[attributes_count];
}
```

其中多字节数据项始终以大端序存储,ux代表x个字节无符号数,其余info类型是复合结构,写段最简单的代码如下

```java
public class Hello {
    public static void World(){

    }
    public static void main(String[] args) {

    }
}
```

然后这里直接用 010Editor 查看(因为有自带模板),刚好也是能对应上面写的

![image.png](./images/01.webp)

### magic

magic 是 class 文件的标识符(文件固定的文件头),为固定值 `0xCAFEBABE`,JVM加载 class 文件时会先读取4字节(u4 magic)的魔数信息校验是否是一个class文件

### minor_version vs major_version

class文件的版本号由两个u2组成 `(u2 minor_version; u2 major_version;)`，分别表示的是minor_version(副版本号)、major_version (主版本号),我们常说的JDK1.8、Java9等说的就是主版本号,这里为 `0x00000034` 可知主版本号(0x34=52)为 1.8,次版本号为 0

**Java版本对应表：**

| JDK版本 | **十进制** | **十六进制** | 发布时间 |
| --- | --- | --- | --- |
| JDK1.1 | 45 | 2D | 1996-05 |
| JDK1.2 | 46 | 2E | 1998-12 |
| JDK1.3 | 47 | 2F | 2000-05 |
| JDK1.4 | 48 | 30 | 2002-02 |
| JDK1.5 | 49 | 31 | 2004-09 |
| JDK1.6 | 50 | 32 | 2006-12 |
| JDK1.7 | 51 | 33 | 2011-07 |
| JDK1.8 | 52 | 34 | 2014-03 |
| Java9 | 53 | 35 | 2017-09 |
| Java10 | 54 | 36 | 2018-03 |
| Java11 | 55 | 37 | 2018-09 |
| Java12 | 56 | 38 | 2019-03 |
| Java13 | 57 | 39 | 2019-09 |
| Java14 | 58 | 3A | 2020-03 |
| Java15 | 59 | 3B | 2020-09 |
| Java16 | 60 | 3C | 2021-03 |
| Java17 | 61 | 3D | 2021-09 |
| Java18 | 62 | 3E | 2022-03 |
| Java19 | 63 | 3F | 2022-09 |
| Java20 | 64 | 40 | 2023-03 |
| Java21 | 65 | 41 | 2023-09 |

### constant_pool_count

`u2 constant_pool_count;`表示的是常量池中的数量,`constant_pool_count`的值等于常量池中的数量加1,需要特别注意的是long和double类型的常量池对象占用两个常量位

### constant_pool

常量池是一个结构表,代表各种字符串常量、类和接口名称、字段名称,以及其他在结构及其子结构中被引用的常量,`cp_info`表示的是常量池对象

```java
cp_info {
   u1 tag;
   u1 info[];
}
```

`u1 tag;` 表示的是常量池中的存储类型，常量池中的 `tag` 说明:

| Constant Kind | Tag | `class` file format | Java SE |
| --- | --- | --- | --- |
| `CONSTANT_Utf8` | 1 | 45.3 | 1.0.2 |
| `CONSTANT_Integer` | 3 | 45.3 | 1.0.2 |
| `CONSTANT_Float` | 4 | 45.3 | 1.0.2 |
| `CONSTANT_Long` | 5 | 45.3 | 1.0.2 |
| `CONSTANT_Double` | 6 | 45.3 | 1.0.2 |
| `CONSTANT_Class` | 7 | 45.3 | 1.0.2 |
| `CONSTANT_String` | 8 | 45.3 | 1.0.2 |
| `CONSTANT_Fieldref` | 9 | 45.3 | 1.0.2 |
| `CONSTANT_Methodref` | 10 | 45.3 | 1.0.2 |
| `CONSTANT_InterfaceMethodref` | 11 | 45.3 | 1.0.2 |
| `CONSTANT_NameAndType` | 12 | 45.3 | 1.0.2 |
| `CONSTANT_MethodHandle` | 15 | 51.0 | 7 |
| `CONSTANT_MethodType` | 16 | 51.0 | 7 |
| `CONSTANT_Dynamic` | 17 | 55.0 | 11 |
| `CONSTANT_InvokeDynamic` | 18 | 51.0 | 7 |
| `CONSTANT_Module` | 19 | 53.0 | 9 |
| `CONSTANT_Package` | 20 | 53.0 | 9 |

### access_flags

`u2 access_flags` 表示某个类或者接口的访问权限及属性

| 标志名 | 十六进制值 | 描述 |
| --- | --- | --- |
| ACC_PUBLIC | 0x0001 | 声明为public |
| ACC_FINAL | 0x0010 | 声明为final |
| ACC_SUPER | 0x0020 | 废弃/仅JDK1.0.2前使用 |
| ACC_INTERFACE | 0x0200 | 声明为接口 |
| ACC_ABSTRACT | 0x0400 | 声明为abstract |
| ACC_SYNTHETIC | 0x1000 | 声明为synthetic，表示该class文件并非由Java源代码所生成 |
| ACC_ANNOTATION | 0x2000 | 标识注解类型 |
| ACC_ENUM | 0x4000 | 标识枚举类型 |
|  |  |  |
| 同时这些标记可以通过或运算组合 |  |  |

### this_class vs super_class

`u2 this_class;` 表示的是当前 class 文件的类名所在常量池中的索引位置, `u2 super_class;` 表示的是当前 clas s文件的父类类名所在常量池中的索引位置。`java/lang/Object` 类的 `super_class` 的为0,其他任何类的super_class都必须是一个常量池中存在的索引位置

### interfaces_count vs interfaces[]

`u2 interfaces_count;` 表示的是当前类继承或实现的接口数, `u2 interfaces[interfaces_count];` 表示的是所有接口数组

### fields_count vs fields[]

`u2 fields_count;` 表示的是当前class中的成员变量个数, `field_info fields[fields_count];` 表示的是当前类的所有成员变量，`field_info` 表示的是成员变量对象。

**field_info数据结构：**

```
field_info {
   u2 access_flags;//表示的是成员变量的修饰符；
   u2 name_index;//表示的是成员变量的名称
   u2 descriptor_index;//表示的是成员变量的描述符；
   u2 attributes_count;//表示的是成员变量的属性数量
   attribute_info attributes[attributes_count];//表示的是成员变量的属性信息；
}
```

| Flag Name | Value | Interpretation |
| --- | --- | --- |
| `ACC_PUBLIC` | 0x0001 | Declared `public`; may be accessed from outside its package. |
| `ACC_PRIVATE` | 0x0002 | Declared `private`; accessible only within the defining class and other classes belonging to the same nest ([§5.4.4](https://docs.oracle.com/javase/specs/jvms/se15/html/jvms-5.html#jvms-5.4.4)). |
| `ACC_PROTECTED` | 0x0004 | Declared `protected`; may be accessed within subclasses. |
| `ACC_STATIC` | 0x0008 | Declared `static`. |
| `ACC_FINAL` | 0x0010 | Declared `final`; never directly assigned to after object construction (JLS §17.5). |
| `ACC_VOLATILE` | 0x0040 | Declared `volatile`; cannot be cached. |
| `ACC_TRANSIENT` | 0x0080 | Declared `transient`; not written or read by a persistent object manager. |
| `ACC_SYNTHETIC` | 0x1000 | Declared synthetic; not present in the source code. |
| `ACC_ENUM` | 0x4000 | Declared as an element of an `enum`. |

### methods_count vs methods[]

`u2 methods_count;`表示的是当前class中的成员方法个数。
`method_info methods[methods_count];`表示的是当前class中的所有成员方法，`method_info`表示的是成员方法对象。

**method_info数据结构：**

```
method_info {
   u2 access_flags; //表示的是成员方法的修饰符；
   u2 name_index; //表示的是成员方法的名称；
   u2 descriptor_index; //表示的是成员方法的描述符；
   u2 attributes_count; //表示的是成员方法的属性数量；
   attribute_info attributes[attributes_count]; //表示的是成员方法的属性信息；
}
```

| Flag Name | Value | Interpretation |
| --- | --- | --- |
| `ACC_PUBLIC` | 0x0001 | Declared `public`; may be accessed from outside its package. |
| `ACC_PRIVATE` | 0x0002 | Declared `private`; accessible only within the defining class and other classes belonging to the same nest ([§5.4.4](https://docs.oracle.com/javase/specs/jvms/se15/html/jvms-5.html#jvms-5.4.4)). |
| `ACC_PROTECTED` | 0x0004 | Declared `protected`; may be accessed within subclasses. |
| `ACC_STATIC` | 0x0008 | Declared `static`. |
| `ACC_FINAL` | 0x0010 | Declared `final`; must not be overridden ([§5.4.5](https://docs.oracle.com/javase/specs/jvms/se15/html/jvms-5.html#jvms-5.4.5)). |
| `ACC_SYNCHRONIZED` | 0x0020 | Declared `synchronized`; invocation is wrapped by a monitor use. |
| `ACC_BRIDGE` | 0x0040 | A bridge method, generated by the compiler. |
| `ACC_VARARGS` | 0x0080 | Declared with variable number of arguments. |
| `ACC_NATIVE` | 0x0100 | Declared `native`; implemented in a language other than the Java programming language. |
| `ACC_ABSTRACT` | 0x0400 | Declared `abstract`; no implementation is provided. |
| `ACC_STRICT` | 0x0800 | Declared `strictfp`; floating-point mode is FP-strict. |
| `ACC_SYNTHETIC` | 0x1000 | Declared synthetic; not present in the source code. |

### attributes_count vs attributes[]

`u2 attributes_count;`表示当前class文件属性表的成员个数。
`attribute_info attributes[attributes_count];`表示的是当前class文件的所有属性，`attribute_info`是一个非常复杂的数据结构，存储着各种属性信息。

**`attribute_info`数据结构：**

```
attribute_info {
   u2 attribute_name_index; //表示的是属性名称索引，读attribute_name_index在常量池中查找可以得到属性名称
   u4 attribute_length;
   u1 info[attribute_length];
}
```

## JVM

栈指令是由0-255的整型表示, JVM 的指令集是基于栈而不是寄存器,基于栈可以具备很好的跨平台性。在线程中执行一个方法时我们会创建一个栈帧入栈并执行,如果该方法又调用另一个方法时会再次创建新的栈帧然后入栈,方法返回之际,原栈帧会返回方法的执行结果给之前的栈帧,随后虚拟机将会丢弃此栈帧

**栈帧**
用来存储数据和部分过程结果的数据结构,同时也用来处理动态连接、方法返回值和异常分派。栈帧随着方法调用而创建,随着方法结束而销毁——无论方法正常完成还是异常完成都算作方法结束。栈帧的存储空间由创建它的线程分配在Java虚拟机栈之中,每一个栈帧都有自己的本地变量表(局部变量表)、操作数栈和指向当前方法所属的类的运行时常量池的引用。

### Local Variable Table

局部变量表是一组变量值存储空间,用于存放方法参数和方法内定义的局部变量。局部变量表的容量以变量槽(Variable Slot)为最小单位,JVM 规范并没有定义一个槽所应该占用内存空间的大小,但是规定了一个槽应该可以存放一个32位以内的数据类型。

一个局部变量可以保存一个类型为 `boolean、byte、char、short、int、float、reference` 和 `returnAddress` 类型的数据。reference类型表示对一个对象实例的引用。`returnAddress` 类型是为 `jsr、jsr_w、ret` 指令服务的，目前已经很少使用了。

虚拟机通过索引定位的方法查找相应的局部变量,索引的范围是从`0~局部变量表最大容量`。如果Slot是32位的,遇到一个64位数据类型的变量(如long或double型)则会连续使用两个连续的Slot来存储。比如之前的set方法

```
public void setTest(String test) {
        this.test = test;
    }
```

通过javap查看，可以看到局部变量表有两个元素，其中一个为this，如果该方法为静态方法则为1个

```
  public void setTest(java.lang.String);
    descriptor: (Ljava/lang/String;)V
    flags: (0x0001) ACC_PUBLIC
    Code:
      stack=2, locals=2, args_size=2
         0: aload_0
         1: aload_1
         2: putfield      #3                  // Field test:Ljava/lang/String;
         5: return
      LineNumberTable:
        line 16: 0
        line 17: 5
      LocalVariableTable:
        Start  Length  Slot  Name   Signature
            0       6     0  this   Ldemo1/HelloWorld;
            0       6     1  test   Ljava/lang/String;
```

### Operand Stack

操作数栈也常称为操作栈,它是一个后入先出栈(LIFO)。同局部变量表一样,操作数栈的最大深度也在编译的时候写入到方法的Code属性的`max_stacks`数据项中。

操作数栈的每一个元素可以是任意Java数据类型,32位的数据类型占一个栈容量,64位的数据类型占两个栈容量,且在方法执行的任意时刻，操作数栈的深度都不会超过 `max_stacks` 中设置的最大值。

当一个方法刚刚开始执行时其操作数栈是空的,随着方法执行和字节码指令的执行,会从局部变量表或对象实例的字段中复制常量或变量写入到操作数栈,再随着计算的进行将栈中元素出栈到局部变量表或者返回给方法调用者,也就是出栈/入栈操作。一个完整的方法执行期间往往包含多个这样出栈/入栈的过程。

### Dynamic Linking

在一个class文件中,一个方法要调用其他方法需要将这些方法的符号引用转化为其在内存地址中的直接引用,而符号引用存在于方法区中的运行时常量池。

Java虚拟机栈中,每个栈帧都包含一个指向运行时常量池中该栈所属方法的符号引用，持有这个引用的目的是为了支持方法调用过程中的**动态连接**。

这些符号引用一部分会在类加载阶段或者第一次使用时就直接转化为直接引用,这类转化称为**静态解析**,另一部分将在每次运行期间转化为直接引用,这类转化称为动态连接。

### Returning from a Method

**当一个方法开始执行时，可能有两种方式退出该方法：**

- **正常完成出口**
- **异常完成出口**

**正常完成出口**是指方法正常完成并退出,没有抛出任何异常(包括Java虚拟机异常以及执行时通过throw语句显示抛出的异常)。如果当前方法正常完成,则根据当前方法返回的字节码指令,这时有可能会有返回值传递给方法调用者(调用它的方法),或者无返回值。具体是否有返回值以及返回值的数据类型将根据该方法返回的字节码指令确定。

**异常完成出口**是指方法执行过程中遇到异常,并且这个异常在方法体内部没有得到处理导致方法退出。

### JVM Instruction Set

记一些简单的就行,具体的虚拟机指令可以看看官方文档：

| 描述符 | Java类型 | 示例 |
| --- | --- | --- |
| `B` | `byte` | `B` |
| `C` | `char` | `C` |
| `D` | `double` | `D` |
| `F` | `float` | `F` |
| `I` | `int` | `I` |
| `J` | `long` | `J` |
| `S` | `short` | `S` |
| `Z` | `boolean` | `Z` |
| `[` | `数组` | `[IJ` |
| `L类名;` | `引用类型对象` | `Ljava/lang/Object;` |

关于 dup 指令可以看这个[链接](https://www.cnblogs.com/CLAYJJ/p/7698035.html)的

> 一个dup指令，这是因为实例的初始化方法肯定需要用到一次，然后第二个留给程序员使用，例如给变量赋值，抛出异常等，如果我们不用，那编译器也会生成dup指令，在初始化方法调用完成后再从栈顶pop出来。例如我们仅仅创建一个对象而不做任何操作

## ASM

### Concept

Java字节码库允许我们通过字节码库的API动态创建或修改Java类、方法、变量等操作而被广泛使用,ASM是一种通用Java字节码操作和分析框架,它可以直接以二进制形式修改一个现有的类或动态生成类文件,性能高,功能全

### Function

ASM提供了三个基于 `ClassVisitor API` 的核心API，用于生成和转换类：

1. `ClassReader` 类用于解析class文件或二进制流；
2. `ClassWriter` 类是 `ClassVisitor` 的子类，用于生成类二进制
3. `ClassVisitor` 是一个抽象类,自定义 `ClassVisitor` 重写 `visitXXX` 方法,可获取捕获ASM类结构访问的所有事件

#### ClassReader

用于解析类字节码,创建 ClassReader 对象可传入类名、类字节码数组或者类输入流对象,创建完ClassReader 对象就会触发字节码解析(解析class基础信息，如常量池、接口信息等)，所以可以直接通过ClassReader对象获取类的基础信息,调用ClassReader类的accpet方法需要传入自定义的ClassVisitor对象,ClassReader会按照如下顺序依次调用该ClassVisitor的类方法。

```
visit
        [ visitSource ] [ visitModule ][ visitNestHost ][ visitPermittedclass ][ visitOuterClass ]
        ( visitAnnotation | visitTypeAnnotation | visitAttribute )*
        ( visitNestMember | visitInnerClass | visitRecordComponent | visitField | visitMethod )*
        visitEnd

```

#### ClassVisitor

ClassVisitor 类是一个抽象类,比较常见的 ClassVisitor 子类有 ClassWriter 类(Core API)和ClassNode类(Tree API)

#### ClassWriter

ClassWriter定义的构造方法有两个,我们这里只关注其中一个,也就是只接收一个int类型参数的构造方法。在使用new关键字创建 ClassWriter 对象时推荐使用 `COMPUTE_FRAMES` 参数

````java
public class ClassWriter extends ClassVisitor {
    /* A flag to automatically compute the maximum stack size and the maximum number of local variables of methods. */
    public static final int COMPUTE_MAXS = 1;
    /* A flag to automatically compute the stack map frames of methods from scratch. */
    public static final int COMPUTE_FRAMES = 2;

    // flags option can be used to modify the default behavior of this class.
    // Must be zero or more of COMPUTE_MAXS and COMPUTE_FRAMES.
    public ClassWriter(final int flags) {
        this(null, flags);
    }
}```

关于这两个参数的区别

```text
COMPUTE_MAXS: 计算max stack和max local信息
COMPUTE_FRAMES: 既计算stack map frame信息，又计算max stack和max local信息
````

flags 参数，它可以选择的值有三个：

1.可以选取的值是0,ASM不会自动计算 `max stacks` 和 `max locals` ,也不会自动计算 `stack map frames`
2.可以选取的值是 `ClassWriter.COMPUTE_MAXS`,ASM会自动计算 `max stacks` 和 `max locals`,但不会自动计算 `stack map frames`
3.可以选取的值是 `ClassWriter.COMPUTE_FRAMES`,ASM 会自动计算`max stacks`和`max locals`,也会自动计算`stack map frames`

#### FieldVisitor

通过调用 ClassVisitor类的 `visitField()` 方法，会返回一个 FieldVisitor 类型的对象。

```java
public FieldVisitor visitField(int access, String name, String descriptor, String signature, Object value);

{
fieldVisitor = classWriter.visitField(ACC_PUBLIC | ACC_STATIC, "a", "I", null, null);
fieldVisitor.visitEnd();
}
```

在FieldVisitor类内定义的多个方法也需要遵循一定的调用顺序

```
(
 visitAnnotation |
 visitTypeAnnotation |
 visitAttribute
)*
visitEnd
```

但是暂时只关注visitEnd即可,比如这个visitAnnotation其实就是生成注解如下

```java
public class HelloWorld {
    @MyAnnocation(a = "a", b = 1)
    String annocation = "";
}
```

ASM部分

```java
{
  fieldVisitor = classWriter.visitField(0, "annocation", "Ljava/lang/String;", null, null);
  {
    annotationVisitor0 = fieldVisitor.visitAnnotation("LMyAnnocation;", false);
    annotationVisitor0.visit("a", "a");
    annotationVisitor0.visit("b", new Integer(1));
    annotationVisitor0.visitEnd();
  }
  fieldVisitor.visitEnd();
}
```

#### MethodVisitor

在MethodVisitor类当中定义了许多的visitXxx()方法，这些方法的调用要遵循一定的顺序这里更关注下面几个

```
[
    visitCode
    (
        visitFrame |
        visitXxxInsn |
        visitLabel |
        visitTryCatchBlock
    )*
    visitMaxs
]
visitEnd
```

visitCode:访问的开始
visitMaxs:访问的结束
visitInsn:访问无操作数指令如return
visitLdcInsn:访问ldc指令,也就是访问常量池索引
visitMethodInsn:访问方法指令,也就是调用某个方法

## Javassist

`Javassist` 提供了类似于Java反射机制的API如:[CtClass](http://www.javassist.org/html/javassist/CtClass.html)，[CtConstructor](http://www.javassist.org/html/javassist/CtConstructor.html)、[CtMethod](http://www.javassist.org/html/javassist/CtMethod.html)、[CtField](http://www.javassist.org/html/javassist/CtField.html) 与Java反射的 `Class`、`Constructor`、`Method`、`Field` 非常的类似

| 类 | 描述 |
| --- | --- |
| ClassPool | ClassPool是一个存储CtClass的容器，如果调用`get`方法会搜索并创建一个表示该类的CtClass对象 |
| CtClass | CtClass表示的是从ClassPool获取的类对象，可对该类就行读写编辑等操作 |
| CtMethod | 可读写的类方法对象 |
| CtConstructor | 可读写的类构造方法对象 |
| CtField | 可读写的类成员变量对象 |

`Javassist`使用了内置的标识符来表示一些特定的含义,如`$_`表示返回值。我们可以在动态插入类代码的时候使用这些特殊的标识符来表示对应的对象

| 表达式 | 描述 |
| --- | --- |
| `$0, $1, $2, ...` | `this`和方法参数 |
| `$args` | `Object[]`类型的参数数组 |
| `$$` | 所有的参数，如`m($$)`等价于`m($1,$2,...)` |
| `$cflow(...)` | cflow变量 |
| `$r` | 返回类型，用于类型转换 |
| `$w` | 包装类型，用于类型转换 |
| `$_` | 方法返回值 |
| `$sig` | 方法签名，返回`java.lang.Class[]`数组类型 |
| `$type` | 返回值类型，`java.lang.Class`类型 |
| `$class` | 当前类，`java.lang.Class`类型 |

`Javassist` 的类方法修改只需要调用 `CtMethod` 类的对应的API就行, `CtMethod` 提供了类方法修改的API如 `setModifiers` 可修改类的访问修饰符, `insertBefore` 和 `insertAfter` 能够实现在类方法执行的前后插入任意的Java代码片段, `setBody` 可以修改整个方法的代码等

本文参考以下文章:

<https://github.com/Y4tacker/JavaSec/blob/main/1.%E5%9F%BA%E7%A1%80%E7%9F%A5%E8%AF%86/ASM%E5%AD%A6%E4%B9%A0/index.md#%E5%B1%80%E9%83%A8%E5%8F%98%E9%87%8F%E8%A1%A8>

<https://www.javasec.org/javase/JavaByteCode/ASM.html>

<https://www.javasec.org/javase/JavaByteCode/Javassist.html>
