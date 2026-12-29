---
title: Java Reflection
author: Z3n1th
blog_name: Z3n1th Blog
blog_url: https://z3n1th1.com/
source_url: https://z3n1th1.com/2025/05/java-reflection
published_at: '2025-05-04'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Java
- Reflection
summary: Z3n1th blog
license: 版权归原作者所有
content_hash: sha256:38b81357e9ee514bd4e0274fc4c85f7f55e2418559bd82e3d8a308b46325d7f7
---

> **原文标题**：Java Reflection
> **作者 / 博客**：Z3n1th（[Z3n1th Blog](https://z3n1th1.com/)）
> **原文链接**：<https://z3n1th1.com/2025/05/java-reflection>
> **发布日期**：2025-05-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Concept

引用自 Y4👴的[文章](https://github.com/Y4tacker/JavaSec/blob/main/1.%E5%9F%BA%E7%A1%80%E7%9F%A5%E8%AF%86/%E5%8F%8D%E5%B0%84/%E5%8F%8D%E5%B0%84.md)

Java反射机制是在运行状态时对于任意一个类都能够获取到这个类的所有属性和方法,对于任意一个对象都能够调用它的任意一个方法和属性(包括私有的方法和属性)这种动态获取的信息以及动态调用对象的方法的功能

可以通过反射将Java这种静态语⾔附加上动态特性(通过改变代码中的变量使得这段代码发生功能性的变化)

## Obtain a class

在 JVM 中会对每个加载的 `class` 生成对应的 `Class` 实例并在该实例中保存了该 `class` 的所有信息,于是如果获取了某个 `Class` 实例,我们就可以通过该实例获取到该实例对应的 `class` 的所有信息

1.直接通过一个 `class` 的静态变量 `class` 获取：

```java
Class cls = String.class;
```

2.通过该实例变量提供的 `getClass()` 方法获取

```java
String name = "Z3n1th";
Class cls = name.getClass();
```

3.知道一个 `class` 的完整类名，可以通过静态方法 `Class.forName()` 获取

```java
Class cls = Class.forName("java.lang.String");
```

因为 `Class` 实例在JVM中是唯一的,所以上述方法获取的 `Class` 实例是同一个实例,因为它们都对应 `java.lang.String` 这个类

获取Runtime类Class对象代码:

```java
String className     = "java.lang.Runtime";
Class  runtimeClass1 = Class.forName(className);
Class  runtimeClass2 = java.lang.Runtime.class;
Class  runtimeClass3 = ClassLoader.getSystemClassLoader().loadClass(className);
```

通过以上任意一种方式就可以获取 `java.lang.Runtime` 类的 Class 对象了,反射调用内部类的时候需要使用 `$` 来代替 `.` 如 `com.challenge.Test` 类有一个叫做Hello的内部类,那么调用的时候就应该将类名写成: `com.challenge.Test$Hello`
另一个例子:Java的普通类 C1 中支持编写内部类 C2 ,而在编译的时候会生成两个文件:`C1.class` 和`C1$C2.class` ,我们可以把他们看作两个无关的类通过`Class.forName("C1$C2")` 即可加载这个内部类

## Access Fields

该类位于 `java.lang.reflect` 包中

`Field getField(String name)`:获取某个 public 的字段(包括父类)

`Field getDeclaredField(String name)`:获取当前类中声明的某个字段(包括 private、protected、默认、public，不包括父类)

`Field[] getFields()`:获取当前类及其所有父类中 所有 public 修饰的字段

`Field[] getDeclaredFields()`:获取当前类中声明的 所有字段(包括 private、protected、默认、public，不包括父类)

```java
import java.lang.reflect.*;

class Parent {
    public int age = 50;
    private String secret = "aaabbb";
}

public class demo1 extends Parent {
    public String name = "Z3n1th";
    private int salary = 1000;

    public static void main(String[] args) throws Exception {
        demo1 demo = new demo1();
        Class<?> cls = demo.getClass();

        System.out.println("=== getFields() ===");
        for (Field f : cls.getFields()) {
            System.out.println(f.getName());
        }

        System.out.println("\n=== getDeclaredFields() ===");
        for (Field f : cls.getDeclaredFields()) {
            System.out.println(f.getName());
        }
    }
}

//=== getFields() ===
//name
//age

//=== getDeclaredFields() ===
//name
//salary
```

`get` 方法获取成员变量值, `set` 方法修改成员变量值,当我们没有修改的成员变量权限时可以使用 `field.setAccessible(true)` 的方式修改为访问成员变量访问权限

```java
import java.lang.reflect.*;

public class demo1 {
    private int salary = 1000;

    public static void main(String[] args) throws Exception {
        demo1 demo = new demo1();
        Class<?> cls = demo.getClass();

        Field field = cls.getDeclaredField("salary");
        field.setAccessible(true);
        System.out.println("原始 salary: " + field.get(demo));
        field.set(demo, 8888);
        System.out.println("修改后 salary: " + field.get(demo));
    }
}
```

如果我们需要修改被 `FINAL` 关键字修饰的成员变量,那么我们需要先去掉 `modifiers` 中的 `FINAL` 修饰符

```java
// 反射获取Field类的modifiers
Field modifiers = Field.class.getDeclaredField("modifiers");

// 设置modifiers修改权限
modifiers.setAccessible(true);

// 修改成员变量的Field对象的modifiers值(去掉 FINAL 修饰符)
modifiers.setInt(field, field.getModifiers() & ~Modifier.FINAL);

// 修改成员变量值
field.set(obj, "xxx");
```

```java
import java.lang.reflect.*;

public class demo1 {
    private final String name = "Z3n1th";

    public static void main(String[] args) throws Exception {
        demo1 obj = new demo1();
        Class<?> cls = obj.getClass();

        Field field = cls.getDeclaredField("name");
        field.setAccessible(true);

        // 获取 Field 的 modifiers 字段
        Field modifiers = Field.class.getDeclaredField("modifiers");
        modifiers.setAccessible(true);

        // 去掉 FINAL 修饰符
        modifiers.setInt(field, field.getModifiers() & ~Modifier.FINAL);

        // 修改值
        field.set(obj, "xxx");

        // 验证修改是否成功
        System.out.println("修改后的值: " + field.get(obj));
    }
}
```

## Obtain methods

Class 类提供了以下方法来获取 Method(也可以通过方法名和方法参数类型来获取指定成员方法)

`Method getMethod(name, Class...)`:获取某个 public 的 Method(包括父类)

`Method getDeclaredMethod(name, Class...)`:获取当前类的某个 Method(不包括父类)

`Method[] getMethods()`:获取所有 public 的 Method(包括父类)

`Method[] getDeclaredMethods()`:获取当前类的所有 Method(不包括父类)

简单通过反射调用 `substring`

```java
String name = "Z3n1th";
// 获取 public 方法 substring(int)
Method s = String.class.getMethod("substring", int.class);
System.out.println(s.invoke(name,3));
```

如果调用的方法是静态方法。那么 `invoke` 方法传入的第一个参数永远为 `null`

```java
// 获取Integer.parseInt(String)方法，参数为String:
Method m = Integer.class.getMethod("parseInt", String.class);
// 调用该静态方法并获取结果:
Integer n = (Integer) m.invoke(null, "114514");
System.out.println(n);
```

## Obtain Constructor

通过 Class 获取 `Constructor` 的方法有这几个

`Constructor getConstructor(Class...)`: 获取某个 public 的构造方法(不包括父类构造方法)

`Constructor getDeclaredConstructor(Class...)`: 获取某个构造方法(可为 private/protected/default/public，不包括父类)

`Constructor[] getConstructors()`: 获取所有 public 构造方法(不包括父类)

`Constructor[] getDeclaredConstructors()`: 获取当前类定义的所有构造方法(包括 private/protected/public,**不包括父类**)

**Constructor不会被子类继承而字段和方法可以被继承所以 getField 和 getMethod 可以获取父类**

```java
import java.lang.reflect.*;

class Person {
    public Person(String name) {
        System.out.println("Hello, " + name);
    }
}

public class demo1 {
    public static void main(String[] args) throws Exception {
        Constructor<Person> c = Person.class.getConstructor(String.class);
        c.newInstance("Z3n1th");
    }
}
```

`getConstructor()` 可以解决如果一个类没有无参构造方法,也没有类似单例模式里的静态方法的情况, `getConstructor()` 接收的参数是构造函数列表类型,因为构造函数也支持重载,所以必须用参数列表类型才能唯一确定一个构造函数,获取到构造函数后使用 `newInstance` 来执行
如用 `ProcessBuilder` 通过反射来获取其构造函数然后调用 `start()` 来执行命令

```java
Class clazz = Class.forName("java.lang.ProcessBuilder");
((ProcessBuilder)clazz.getConstructor(List.class).newInstance(Arrays.asList("calc.exe"))).start();
```

`ProcessBuilder` 有两个构造函数:

```java
public ProcessBuilder(List<String> command)
public ProcessBuilder(String... command)
```

上面用到了第一个形式的构造函数,所以在 `getConstructor()` 的时候传入的是 `List.class`,但是前面的 payload 运用到了强制类型转换,那我们完整的重写一个用反射的(因为在很多环境是不能使用强制转换的)

```java
Class clazz = Class.forName("java.lang.ProcessBuilder");
clazz.getMethod("start").invoke(clazz.getConstructor(List.class).newInstance(Arrays.asList("calc")));
```

通过 `getMethod("start")` 获取到 `start` 方法然后 `invoke` 执行, `invoke` 的第一个参数就是 `ProcessBuilder Object` 了

那如果要用 `public ProcessBuilder(String... command)` 会涉及到可变长参数(varargs),就是当定义函数的时候不确定参数数量的时候可以使用 `...` 这样的语法来表示"这个函数的参数个数是可变的",对于可变长参数，Java其实在编译的时候会编译成一个数组,如下这两种写法在底层是等价的(也就不能重载)

```java
public void hello(String[] names) {}
public void hello(String...names) {}
```

如果我们有一个数组想传给hello函数只需直接传即可

```java
String[] names = {"hello", "world"};
hello(names);
```

对于反射来说如果要获取的目标函数里包含可变长参数,其实认为它是数组就行,那我们将字符串数组的类 `String[].class` 传给 `getConstructor` ,获取`ProcessBuilder` 的第二种构造函数

```java
Class clazz = Class.forName("java.lang.ProcessBuilder");
clazz.getConstructor(String[].class)
```

在调用 `newInstance` 的时候,因为这个函数本身接收的是一个可变长参数,我们传给
`ProcessBuilder` 的也是一个可变长参数,二者叠加为一个二维数组,所以Payload如下

```java
Class clazz = Class.forName("java.lang.ProcessBuilder");
((ProcessBuilder)clazz.getConstructor(String[].class).newInstance(new
String[][]{{"calc.exe"}})).start();

Class clazz = Class.forName("java.lang.ProcessBuilder");
clazz.getMethod("start").invoke(clazz.getConstructor(String[].class).newInstance(new String[][]{{"calc"}}));
```

## Create Instance

反射后实例化对象,主要用 `newInstance()` 方法,作用就是调用这个类的无参构造函数(静态方法会返回一个实例对象不需要该方法),然后**使用的类没有无参构造函数**和**使用的类构造函数是私有的**情况使用该函数会失败

```java
Class c = Class.forName("类名");
// 加载并返回表示类的 Class对象
Object m1 =  c.newInstance();
// 调用该类的无参构造函数创建这个类的实例
```

然后这里也说一下 `invoke()` 方法,该方法位于 `java.lang.reflect.Method` 类中,用于执行某个的对象的目标方法,一般会和 `getMethod` 方法配合进行调用

```java
public Object invoke(Object obj, Object... args)
```

第一个参数为类的实例,第二个参数为相应函数中的参数
obj:从中调用底层方法的对象,必须是实例化对象
args:用于方法的调用,是一个 object 的数组,参数有可能是多个
`invoke()`方法第一个参数并不是固定的:
**如果调用这个方法是实例方法,必须先拿到实例对象如 getRuntime()再调用方法,第一个参数是类对象,而如果是静态方法用 invoke(null) 调用,不需要实例对象,第一个参数是类**
可以这么理解我们正常执行方法是 `[1].method([2], [3], [4]...)` ,其实在反射里就是
`method.invoke([1], [2], [3], [4]...)`

## Example

调用反射执行命令,这里是要实现 `Runtime.getRuntime().exec("calc")`
这里不能这么写原因是 Runtime 类的构造方法是私有的

```java
Class clazz = Class.forName("java.lang.Runtime");
clazz.getMethod("exec", String.class).invoke(clazz.newInstance(), "id");
```

下面的写法就可以

```java
Class<?> clazz = Class.forName("java.lang.Runtime");
//获取 Runtime 类的 Class 对象
Method method = clazz.getDeclaredMethod("getRuntime");
//获取 Runtime 的静态方法 getRuntime(),它的作用是返回一个 Runtime 实例
Object obj = method.invoke(null);
//调用 getRuntime() 方法,由于是静态方法所以传 null,得到一个 Runtime 实例对象
Method exec = clazz.getDeclaredMethod("exec", String.class);
//获取 exec(String) 这个实例方法
exec.invoke(obj, "calc");
//用刚才得到的 Runtime 实例对象执行 exec("calc") 命令

Class.forName("java.lang.Runtime").getMethod("exec", String.class).invoke(Class.forName("java.lang.Runtime").getMethod("getRuntime").invoke(Class.forName("java.lang.Runtime")),"calc");

//第一个java.lang.Runtime是为了获取exec(String)方法对象
//第二个java.lang.Runtime是为了获取getRuntime()方法对象,静态方法会返回一个 Runtime 类的实例对象
//第三个java.lang.Runtime其实写为null也可以因为getRuntime()是一个静态方法,但这里写成 Class.forName(...)其实是传入 Runtime 类对象也可以

Class.forName("java.lang.Runtime").getMethod("exec", String.class).invoke(Class.forName("java.lang.Runtime").getMethod("getRuntime").invoke(null),"calc");
```

## Summary

反射就是在运行时先获取类,再创建对象,最后动态访问类的字段、方法和构造器,主要的使用方法如下
获取类的⽅法: `forName()`
实例化类对象的⽅法: `newInstance()`
获取函数的⽅法: `getMethod()`
执⾏函数的⽅法: `invoke()`

`forName()` 函数其实有两个函数重载

```java
Class<?> forName(String name)
//可以理解成第二种的封装
Class<?> forName(String name, **boolean** initialize, ClassLoader loader)
//其实在 forName 的时候,构造函数并不会执⾏,即使我们设置 initialize=true,可以将这个“初始化”理解为类的初始化

Class.forName(className)
// 等于
Class.forName(className, true, currentLoader)
```

默认情况下 `forName` 的第⼀个参数是类名,第⼆个参数表示是否初始化,第三个参数就是 `ClassLoader` (加载器),Java默认的 `ClassLoader` 就是根据类名来加载类,这个类名是类完整路径,如 `java.lang.Runtime`
**使⽤功能”.class”来创建Class对象的引⽤时,不会⾃动初始化该Class对象,使⽤forName()会⾃动初始化该Class对象**
这里根据 p 牛给的例子来尝试

```java
public class TrainPrint {
 {
 System.out.printf("Empty block initial %s\n", this.getClass());
 }
 static {
 System.out.printf("Static initial %s\n", TrainPrint.class);
 }
 public TrainPrint() {
 System.out.printf("Initial %s\n", this.getClass());
 }
}
```

在这里⾸先调⽤的是 `static {}` ,其次是 `{}` ,最后是构造函数, `static {}` 就是在"类初始化"的时候调⽤的,而 `{}` 中的代码会放在构造函数的 `super()` 后⾯,但在当前构造函数内容的前面,所以 `forName()` 中的 `initialize=true` 其实就是告诉Java虚拟机是否执⾏“类初始化”,那根据这个思路假设我们有一个可控参数 name 的函数,我们可以编写⼀个恶意类,将恶意代码放置在 `static {}` 中从而执行

```java
public class demo1 {
    public static void main(String[] args) throws Exception {
        Class.forName("calc");
    }
}

import java.io.IOException;

public class calc {
    static {
        try {
            Runtime.getRuntime().exec("calc");
        } catch (IOException e) {
            e.printStackTrace();
        }
    }

}
```

P 牛给的两个思考问题之:

1.如果一个类没有无参构造方法,也没有类似单例模式里的静态方法,我们怎样通过反射实例化该类呢？
(这个在 Constructor 部分写了)

2.如果一个方法或构造方法是私有方法，我们是否能执行它

这涉及到 getDeclared 系列的反射了,与普通的 `getMethod`, `getConstructor` 区别:

`getMethod` 系列方法获取的是当前类中所有公共方法,包括从父类继承的方法

`getDeclaredMethod` 系列方法获取的是当前类中"声明"的方法,是实在写在这个类里的,包括私有的方法,但从父类里继承来的就不包含了前文我们说过Runtime这个类的构造函数是私有的,我们需要用 `Runtime.getRuntime()` 来获取对象,其实我们也可以直接用 `getDeclaredConstructor` 来获取这个私有的构造方法来实例化对象进而执行命令

```java
Class clazz = Class.forName("java.lang.Runtime");
Constructor c = clazz.getDeclaredConstructor();
c.setAccessible(true);
clazz.getMethod("exec", String.class).invoke(c.newInstance(),"calc");
```

这里使用了一个方法 `setAccessible` ,在获取到一个私有方法后必须用`setAccessible` 修改它的作用域否则仍然不能调用

本文参考:
<https://github.com/Y4tacker/JavaSec/blob/main/1.%E5%9F%BA%E7%A1%80%E7%9F%A5%E8%AF%86/%E5%8F%8D%E5%B0%84/%E5%8F%8D%E5%B0%84.md>

<https://www.javasec.org/javase/Reflection/Reflection.html>

<https://drun1baby.top/2022/05/20/Java%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%9F%BA%E7%A1%80%E7%AF%87-02-Java%E5%8F%8D%E5%B0%84%E4%B8%8EURLDNS%E9%93%BE%E5%88%86%E6%9E%90>

Java 安全漫谈 1-3(Phith0n)
