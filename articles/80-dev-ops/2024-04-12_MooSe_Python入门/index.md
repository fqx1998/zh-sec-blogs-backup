---
title: Python入门
author: MooSe
blog_name: MooSe的小窝
blog_url: https://mooseqaq.github.io/
source_url: https://mooseqaq.github.io/2024/04/12/Python%E5%85%A5%E9%97%A8
published_at: '2024-04-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- CTF-Web 1
- Docker复现 1
- Linux 1
- Web-SSRF 1
- Web-awd 1
- Web-文件包含 1
- ctfshow 2
- 前端 2
- 数据库 1
- 文件包含 1
- 比赛 1
summary: Python基础语法第一个 Python 程序1print ("Hello, Python!") 输出结果如下： 1Hello, Python! Python 标识符在 Python 里，标识符由字母、数字、下划线组成。 在
  Python 中，所有标识符可以包括**英文、数字
license: 版权归原作者所有
content_hash: sha256:ffbd3e89a7d4cae1f7d2c389f061df9909e396c6f3707e3278b8303f40d4dcb1
---

> **原文标题**：Python入门
> **作者 / 博客**：MooSe（[MooSe的小窝](https://mooseqaq.github.io/)）
> **原文链接**：<https://mooseqaq.github.io/2024/04/12/Python%E5%85%A5%E9%97%A8>
> **发布日期**：2024-04-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

MooSe2024-04-122024-07-08

# Python基础语法

## 第一个 Python 程序

```
print ("Hello, Python!")
```

输出结果如下：

```
Hello, Python!
```

## Python 标识符

在 Python 里，标识符由**字母、数字、下划线**组成。

在 Python 中，所有标识符可以包括**英文、数字以及下划线(_)**，但不能以*数字*开头。

- **Python 中的标识符是区分大小写的。**

以**下划线**开头的标识符是有特殊意义的。

- 以单下划线开头 **_foo** 的代表不能直接访问的类属性，需通过类提供的接口进行访问，不能用 **from xxx import *** 而导入。
- 以双下划线开头的 **__foo** 代表类的私有成员，以双下划线开头和结尾的 ****foo**** 代表 Python 里特殊方法专用的标识，如 ****init**()** 代表类的构造函数。

---

Python 可以同一行显示多条语句，方法是用**分号 ;** 分开，如：

```
>>> print ('hello');print ('runoob');
hello
runoob
```

---

## Python 保留字符

下面的列表显示了在Python中的保留字。这些保留字不能用作常数或变数，或任何其他标识符名称。

所有 Python 的关键字只包含**小写字母**。

| and | exec | not |
| --- | --- | --- |
| assert | finally | or |
| break | for | pass |
| class | from | print |
| continue | global | raise |
| def | if | return |
| del | import | try |
| elif | in | while |
| else | is | with |
| except | lambda | yield |

---

## 行和缩进

学习 Python 与其他语言最大的区别就是

- Python 的代码块不使用大括号 **{}** 来控制类，函数以及其他逻辑判断。
- python 最具特色的就是用**缩进**来写模块。

缩进的空白数量是可变的，但是所有代码块语句必须包含相同的缩进空白数量，这个必须严格执行。

以下实例缩进为四个空格:

```
if True:
    print ("True")
else:
    print ("False")
```

---

以下代码将会执行错误：

```
#!/usr/bin/python
# -*- coding: UTF-8 -*-
# 文件名：test.py

if True:
    print ("Answer")
    print ("True")
else:
    print ("Answer")
    # 没有严格缩进，在执行时会报错
  print ("False")
```

执行以上代码，会出现如下错误提醒：

```
  File "test.py", line 11
    print ("False")
                  ^
IndentationError: unindent does not match any outer indentation level
```

IndentationError: unindent does not match any outer indentation level

- 错误表明，你使用的缩进方式不一致，有的是 tab 键缩进，有的是空格缩进，改为一致即可。

如果是 `IndentationError: unexpected indent` 错误, 则 python 编译器是在告诉你”Hi，老兄，你的文件里格式不对了，可能是 tab 和空格没对齐的问题”，所以 python 对格式要求非常严格。

- 因此，在 Python 的代码块中必须使用相同数目的行首缩进空格数。

建议:

- 在每个缩进层次使用 **单个制表符**
- 或 **两个空格** 或 **四个空格** , 切记不能混用

## 多行语句

Python语句中一般以新行作为语句的结束符。

但是我们可以使用**斜杠（ \）**将一行的语句分为多行显示，如下所示：

```
total = item_one + \
        item_two + \
        item_three
```

语句中包含 [], {} 或 () 括号就不需要使用多行连接符。如下实例：

```
days = ['Monday', 'Tuesday', 'Wednesday',
        'Thursday', 'Friday']
```

## Python 引号

Python 可以使用**引号( ‘ )、双引号( “ )、三引号( ‘’’ 或 “”” )** 来表示字符串，引号的开始与结束必须是相同类型的。

其中三引号可以由多行组成，编写多行文本的快捷语法，常用于文档字符串，在文件的特定地点，被当做注释。

```
word = 'word'
sentence = "这是一个句子。"
paragraph = """这是一个段落。
包含了多个语句"""
```

---

## Python注释

python中单行注释采用 **#** 开头。

## 实例

```
\#!/usr/bin/python
\# -*- coding: UTF-8 -*-
\# 文件名：test.py

\# 第一个注释
**print** ("Hello, Python!") # 第二个注释
```

输出结果：

```
Hello, Python!
```

注释可以在语句或表达式行末：

```
name = "Runoob" # 这里的内容是一个注释
```

python 中多行注释使用三个单引号 **‘’’** 或三个双引号 **”””**。

```
#!/usr/bin/python
# -*- coding: UTF-8 -*-
# 文件名：test.py

'''
这是多行注释，使用单引号。
这是多行注释，使用单引号。
这是多行注释，使用单引号。
'''

"""
这是多行注释，使用双引号。
这是多行注释，使用双引号。
这是多行注释，使用双引号。
"""
```

## Python空行

函数之间或类的方法之间用**空行**分隔

- 空行表示一段新的代码的开始。
- 类和函数入口之间也用一行空行分隔，以突出函数入口的开始。

**空行**与代码缩进不同，空行并不是Python语法的一部分。书写时不插入空行，Python解释器运行也不会出错。但是空行的作用在于分隔两段不同功能或含义的代码，便于日后代码的维护或重构。

记住：空行也是程序代码的一部分。

---

## 等待用户输入

下面的程序执行后就会等待用户输入，按回车键后就会退出：

```
#!/usr/bin/python
# -*- coding: UTF-8 -*-

raw_input("按下 enter 键退出，其他任意键显示...\n")
```

以上代码中 ，**\n** 实现换行。一旦用户按下 enter(回车) 键退出，其它键显示。

---

## 同一行显示多条语句

Python可以在同一行中使用多条语句，语句之间使用分号(;)分割，以下是一个简单的实例：

```
#!/usr/bin/python

import sys; x = 'runoob'; sys.stdout.write(x + '\n')
```

执行以上代码，输出结果为：

```
$ python test.py
runoob
```

---

## print 输出

print 默认输出是换行的，如果要实现不换行需要在变量末尾加上逗号 **,**。

```
## 实例

\#!/usr/bin/python
\# -*- coding: UTF-8 -*-

x="a"
y="b"
\# 换行输出
**print** x
**print** y

**print** '---------'
\# 不换行输出
**print** x,
**print** y,

\# 不换行输出
**print** x,y
```

以上实例执行结果为：

```
a
b
---------
a b a b
```

## 多个语句构成代码组

缩进相同的一组语句构成一个代码块，我们称之**代码组**。

像**if、while、def**和**class**这样的复合语句，首行以**关键字**开始，以**冒号( : )**结束，该行之后的一行或多行代码构成代码组。

我们将首行及后面的代码组称为一个**子句**(clause)。

如下实例：

```
if expression :
   suite
elif expression :
   suite
else :
   suite
```

---

## Python 变量类型

- 变量是存储在内存中的值，这就意味着在创建变量时会在内存中开辟一个空间。
- 基于变量的数据类型，解释器会分配指定内存，并决定什么数据可以被存储在内存中。

因此，变量可以指定不同的数据类型，这些变量可以存储整数，小数或字符。

## 变量赋值

**Python 中的变量赋值不需要类型声明。**

- 每个变量在**内存**中创建，都包括变量的标识，名称和数据这些信息。
- 每个变量在使用前都必须赋值，变量赋值以后该变量才会被创建。

等号 **=** 用来给变量赋值。

等号 **=** 运算符左边是一个变量名，等号 **=** 运算符右边是存储在变量中的值。例如：
