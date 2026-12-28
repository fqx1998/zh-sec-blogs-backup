---
title: PyJail python沙箱逃逸探究 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2023/02/PyJail%20python%E6%B2%99%E7%AE%B1%E9%80%83%E9%80%B8%E6%8E%A2%E7%A9%B6
published_at: '2025-11-03'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: PyJail python沙箱逃逸探究
license: 版权归原作者所有
content_hash: sha256:af2c586d7b7142cab9a1cf6db6f0a404ec83fbb0986d808ae62f6e60c7457c9f
---

> **原文标题**：PyJail python沙箱逃逸探究 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2023/02/PyJail%20python%E6%B2%99%E7%AE%B1%E9%80%83%E9%80%B8%E6%8E%A2%E7%A9%B6>
> **发布日期**：2025-11-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章探讨了Python在沙箱环境中的逃逸行为，特别是通过分析Python的特性和魔术方法来揭示潜在的安全漏洞。文章详细介绍了Python的继承机制、魔术方法的使用，以及如何利用这些特性来规避传统的安全防护措施。文章还讨论了Python在Web应用防火墙（WAF）中的潜在利用方式，包括对敏感操作的过滤和绕过。最后，文章提供了一些参考链接，供读者进一步学习和探索。通过这篇文章，读者可以更深入地理解Python在安全方面的脆弱性，以及如何在实际应用中加以防范。

PyJail python沙箱逃逸探究

## python 特性

在 python 中，类均继承自`object`基类；

### python 魔术方法

- `__init__`：构造函数。这个在实例化类的时候就会用到，一般是接受类初始化的参数，并且进行一系列初始化操作。
- `__len__`：返回对象的长度。
- `__str__`：返回对象的字符串表示。对一个对象`a`使用`str(a)`时，会尝试调用`a.__str__()`。相似地，还有`__int__`魔术方法也用于类型转换，不过较少使用。
- `__getitem__`：根据索引返回对象的某个元素。对一个对象`a`使用`a[1]`时，会尝试调用`a.__getitem__(1)`。
- `__add__`、`__sub__`、`__mul__`、`__div__`、`__mod__`：算术运算，加减乘除模。如对一个对象`a`使用`a+b`时，会尝试调用`a.__add__(b)`。相应地，对于有些运算，对象需放在后面（第二个操作数）的，则需实现`__radd__`、`__rsub__`、`__rmul__`、`__rdiv__`、`__rmod__`，如椭圆曲线上的点的倍点运算`G -> d * G`，就可以通过实现`__rmul__`来实现。
- `__and__`，`__or__`、`__xor__`：逻辑运算，和算术运算类似；
- `__eq__`，`__ne__`、`__lt__`、`__gt__`、`__le__`、`__ge__`：比较运算，和算术运算类似；例如`'贵州' > '广西'`，就会转而调用`'贵州'.__gt__('广西')`；
- `__getattr__`：对象是否含有某属性。如果我们对对象`a`所对应的类实现了该方法，那么在调用未实现的`a.b`时，就会转而调用`a.__getattr__(b)`。这也等价于用函数的方法调用：`getattr(a, 'b')`。有`__getattr__`，自然也有对应的`__setattr__`；
- `__subclasses__`：返回当前类的所有子类。一般是用在`object`类中，在`object.__subclasses__()`中，我们可以找到`os`模块中的类，然后再找到`os`，并且执行`os.system`，实现 RCE。

### python 魔术属性

- `__dict__`：可以查看内部所有属性名和属性值组成的字典。
- `__doc__`：类的帮助文档。默认类均有帮助文档。对于自定义的类，需要我们自己实现。
- `__class__`：返回当前对象所属的类。如`''.__class__`会返回`<class 'str'>`。拿到类之后，就可以通过构造函数生成新的对象，如`''.__class__(4396)`，就等价于`str(4396)`，即`'4396'`；
- `__base__`：返回当前类的基类。如`str.__base__`会返回`<class 'object'>`；

### 其他内置函数和变量

- `dir`：查看对象的所有属性和方法。在我们没有思路的时候，可以通过该函数查看所有可以利用的方法；此外，在题目禁用引号以及小数点时，也可以先用拿到类所有可用方法，再索引到方法名，并且通过`getattr`来拿到目标方法。
- `chr`、`ord`：字符与 ASCII 码转换函数，能帮我们绕过一些 WAF
- `globals`：返回所有全局变量的函数；
- `locals`：返回所有局部变量的函数；
- `__import__`：载入模块的函数。例如`import os`等价于`os = __import__('os')`；
- `__name__`：该变量指示当前运行环境位于哪个模块中。如我们 python 一般写的`if __name__ == '__main__':`，就是来判断是否是直接运行该脚本。如果是从另外的地方 import 的该脚本的话，那`__name__`就不为`__main__`，就不会执行之后的代码。更多参考[这里](https://link.zhihu.com/?target=https%3A//www.geeksforgeeks.org/__name__-a-special-variable-in-python/)；
- `__builtins__`：包含当前运行环境中默认的所有函数与类。如上面所介绍的所有默认函数，如`str`、`chr`、`ord`、`dict`、`dir`等。在 pyjail 的沙箱中，往往`__builtins__`被置为`None`，因此我们不能利用上述的函数。所以一种思路就是我们可以先通过类的基类和子类拿到`__builtins__`，再`__import__('os').system('sh')`进行 RCE；
- `__file__`：该变量指示当前运行代码所在路径。如`open(__file__).read()`就是读取当前运行的 python 文件代码。需要注意的是，**该变量仅在运行代码文件时会产生，在运行交互式终端时不会有此变量**；
- `_`：该变量返回上一次运行的 python 语句结果。需要注意的是，**该变量仅在运行交互式终端时会产生，在运行代码文件时不会有此变量**。

## WAF

### 过滤`[]`

使用`pop`、`__getitem__` 代替

例如：`a.__getitem__(0)`、`{"a": 1}.pop("a")`

或使用 next 等指针指向(类似无参 RCE 特殊函数遍历)

需要去别的是 python 需要使用迭代器`iter(object[, sentinel])`作为传入函数

### 过滤字符

###### `chr()` 函数构造字符

#### 利用输出

Python

```python
str(().__class__.__new__)[i]+……
```

Python

```python
>>>print(str(().__class__.__new__))
<built-in method __new__ of type object at 0x00007FFF01FE8AB0>
```

### 过滤数字

- 0：`int(bool([]))`、`Flase`、`len([])`、`any(())`
- 1：`int(bool([""]))`、`True`、`all(())`、`int(list(list(dict(a၁=())).pop()).pop())`
- len：len(str({}.keys))
- 1.0：`float(True)`
- -1：`~0`

### 过滤特殊字符

str 被过滤`type('')()`、`format()` 即可。同理，`int`、`list` 都可以用 `type` 构造出来。

### Non-ASCII Identifiers

在 python3 中支持 Non-ASCII Identifies 并且所有都会被转换成 unicode 的 NFKC（也就是标准模式）。我们可以用斜体或者花体各种各样的与标准字母相像的来进行导包操作。

> #### 参考链接
>
> [PyJail python 沙箱逃逸探究·总览](https://zhuanlan.zhihu.com/p/578966149)
>
> [pyjail-学习总结【CV】 | TWe1v3](http://twe1v3.top/2023/02/pyjail-%E5%AD%A6%E4%B9%A0%E6%80%BB%E7%BB%93%E3%80%90CV%E3%80%91/#more)

[#web](/tags/web/) [#python](/tags/python/) [#沙箱逃逸](/tags/%E6%B2%99%E7%AE%B1%E9%80%83%E9%80%B8/) [#PyJail](/tags/PyJail/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2023/02/PyJail%20python%E6%B2%99%E7%AE%B1%E9%80%83%E9%80%B8%E6%8E%A2%E7%A9%B6/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
