---
title: Python学习--函数
author: MosHSasA
blog_name: MosHSasA_Blog
blog_url: https://moshsasa.github.io/
source_url: https://moshsasa.github.io/2025/03/24/Python%E5%AD%A6%E4%B9%A0--%E5%87%BD%E6%95%B0
published_at: '2025-03-24'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 🎷理解有关Python自定义函数的工作原理
license: 版权归原作者所有
content_hash: sha256:500231d7e73fc5573ff26164e2713fe9f35e7f068a97549ceb8b6f7580bb3811
---

> **原文标题**：Python学习--函数
> **作者 / 博客**：MosHSasA（[MosHSasA_Blog](https://moshsasa.github.io/)）
> **原文链接**：<https://moshsasa.github.io/2025/03/24/Python%E5%AD%A6%E4%B9%A0--%E5%87%BD%E6%95%B0>
> **发布日期**：2025-03-24 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 函数

> [!NOTE]
>
> 以下内容部分摘录自`《Python编程快速上手——让繁琐的工作自动化（第二版）》`，并加入了一些自己的理解，仅用于个人交流与学习，如涉及侵权请联系站长删除！

## 1. 函数定义与调用

- **语法**：使用 `def` 关键字定义函数。
- **参数**：函数可以接收`参数（变元）`，`参数`在函数内部作为局部变量使用。
- **示例**：

  ```python
  def hello(name):
      print('Hello, ' + name)

  hello('GSY')  # 输出：Hello, GSY
  hello('CYX')  # 输出：Hello, CYX
  ```

- **解释**：像`print()`或者 `len()` 函数括号中经常带有一些值，他们称之为函数的`参数`，也可以自己定义接收到参数的函数。

  - 如同上述例子一样：`hello函数`中有一个名叫`name`的变元，当函数被调用时，`参数`就存放在其中（保存在变元中的值，在函数返回后就消失了，例如：`在hello('CYX')`之后再`print(name)`那么程序就会报错。)
- **示例**：

  ```python
  def sayHello(abc):
      print('Hello, ' + abc)
  sayHello('AI')
  ```
- **解释**：`def sayHello(abc)`就是定义了一个这样的函数，而`sayHello('AI')`行则是调用了这样的函数,这样的函数调用也将字符串里的`AI` 传递给该函数，传递给函数的值称为`参数`，这里的`abc`就是接受`参数AI` 的局部变量，也叫做变元。

## 2. 参数与返回值

- **返回值**：使用 `return` 语句指定函数的返回值。若无 `return`，默认返回 `None`。
- **示例**：

  ```python
  import random
  def getAnswer(answerNumber):
      if answerNumber == 1:
          return 'It is certain'
      elif answerNumber == 2:
          return 'It is decidedly so'
      elif answerNumber == 3:
          return 'Yes'
      elif answerNumber == 4:
          return 'Replay hazy try again'
      elif answerNumber == 5:
          return 'Ask again later'
      elif answerNumber == 6:
          return 'Concentrate and ask again'
      elif answerNumber == 7:
          return 'My replay is no'
      elif answerNumber == 8:
          return 'Outlook not so good'
      elif answerNumber == 9:
          return 'Very doubtful'

  r = random.randint(1, 9)
  fortune = getAnswer(r)
  print(fortune)  # 随机输出结果
  ```

- **解释**：这是一个随机返回一句话的例子，我们首先定义了一个函数`getAnswer()`，之后又生成了一个随机变元`r`它通过`random`函数在1-9之间随机一个数字，之后再通过对应我们定义函数中对应的部分来返回相应的句子，一般来说函数调用求值的结果称为函数的`返回值`，用`def语句`创建函数时可以用`return语句`指定应该返回什么值，`return语句`包含 :
  - 1.`return`关键字
  - 2.函数应该返回的值或者表达式（如果return语句中是有了表达式那么返回值就是求值的结果）

## 3. 关键字参数与 None 值

- **None 值**：无显式返回值的函数默认返回 `None`。例如：`print()`函数,它直接在屏幕上显示文本，但不需要返回任何值，既然所有的函数调用都需要一个返回值，那么它的返回值就是None，而对于所有没有`return语句`的函数和不带值的`return语句`他们的返回值都默认是`None`
- **关键字参数**：通过参数名指定值，常用于可选参数。
- **示例**：

  ```python
  print('Hello', end=' ')  # 输出：Hello World（不换行）
  print('World')

  print('cats', 'dogs', 'mice', sep=',')  # 输出：cats,dogs,mice
  ```

- **解释**：上面所展示的就是`print()`函数的两个可选的变元`end`和`sep`：
  - `sep`：指定参数间的分隔符，即：在参数之间输入什么来将他们分隔开（默认空格）。
  - `end`：指定末尾字符，即：指定在参数末尾输出什么（默认换行）。

## 4. 调用栈

- **调用栈**：Python 通过栈结构管理函数调用，每次调用函数时创建帧对象，返回时销毁。

  ```python
  def Alice():
      print('Alice starts')
      Bob()
      Carol()
      print('Alice returns')

  def Bob():
      print('Bob starts')
      Carol()
      print('Bob returns')

  def Carol():
      print('Carol starts')
      print('Carol returns')

  Alice()
  ```
- **解释**：调用栈是Python记住每个函数调用后在那里返回执行的方式，调用栈不是存储在程序的变量中而是由python在后台处理它，程序调用一个函数时python在调用栈的顶部创建一个`帧对象`，`帧对象`保存了再出函数调用的行号，使得python可以记住返回的位置，如果进行了另一个函数的调用python会将另一个`帧对象`放在调用栈中，且在前一个帧对象之上，当函数调用返回时，python从栈顶部删除一个对象并将执行栈转移至保存在其中的行号。

  **注意** ：帧对象始终是从栈顶部添加和删除的。
- **执行流程**：

  1. `Alice()` 调用 `Bob()` 和 `Carol()`。
  2. `Bob()` 调用 `Carol()`。
  3. 函数返回时按栈顺序退出。
- **代码输出**：

  ```python
  Alice starts
  Bob starts
  Carol starts
  Carol returns
  Bob returns
  Carol starts
  Carol returns
  Alice returns
  ```

## 5. 作用域

- **全局作用域**：函数外定义的变量，处于全局作用域中的变量称为全局变量。
- **局部作用域**：函数内定义的变量，函数返回后销毁，处于局部作用域中的变量被称为局部变量。
- **规则**：

  1. **全局作用域不能访问局部变量**

     ```python
     def spam():
         eggs = 31337
     spam()
     print(eggs)
     # 注意：这是错误的代码！！！
     ```

     - **解释**：发生错误是因为`eggs`变量只属于`spam()`调用所创建的局部作用域，在程序执行从`spam`返回后,该局部作用域就被销毁了。
  2. **不同函数的局部作用域相互独立**

     ```python
     def spam():
         eggs = 99
         bacon()
         print(eggs)
     def bacon():
         ham = 101
         eggs = 0

     spam()
     # 这串代码的输出结果为99
     ```

     - **解释**:这串代码第一个局部作用域来自于`spam函数`的调用，其中`eggs`的值为99，然后`bacon函数`被调用，创建了第二个局部作用域，在新的作用域中`ham`被赋值为101，`eggs`赋值为0,当`bacon函数`返回时，这次调用的局部作用域被销毁，程序执行在`spam函数`中继续输出`eggs`的值，所以`eggs`值为99被输出。
  3. **局部作用域可读取全局变量**

     ```python
     def spam():
         print(eggs)
     eggs = 42
     spam()
     print(eggs)
     ```

     **代码输出**：

     ```
     42
     42
     ```

     - **解释**：首先我们调用的`spam()`中的`print(eggs)`处于函数`spam()`的局部作用域中，却可以输出我们在全局作用域中定义的`eggs`的值，这说明局部作用域可读取全局变量。
  4. **同名变量在不同作用域互不影响**

## 6. global 语句

- **作用**：在函数内修改全局变量。
- **示例**：

  ```python
  eggs = 'abc'

  def spam():
      global eggs
      eggs = 'spam'  # 修改全局变量

  spam()
  print(eggs)
  # 代码输出为：spam
  ```

- **解释**：用`global语句`来告诉python我们要在此函数内修改的`eggs`是一个全局变量，不要用这个名字创建一个局部变量。因为`eggs`在`spam()`函数的顶部被声明为`global`所以当`eggs`被赋值为`spam`时赋值发生在全局作用域的`eggs上`没有创建局部`eggs`变量。
- **法则（判断全局变量或局部变量）**：

  1.如果变量在全局作用域中使用（在所有函数之外），它就是全局变量。

  2.如果在一个函数中有针对该变量的`global语句`，它就是全局变量。

  3.如果该变量用于函数中的赋值语句，它就是局部变量。

  4.如果该变量没有用在赋值语句中，它就是全局变量。

## 7. 异常处理

- **语法**：使用 `try` 和 `except` 捕获异常。
- **示例**：

  ```python
  def spam(divideBy):
      return 42 / divideBy

  print(spam(2))
  print(spam(12))
  print(spam(0))
  print(spam(1))
  ```

  **注意**：如果运行以上代码会遇到异常，因为有一个除数为0，遇到这种情况可以使用`try`和`except`语句来进行异常处理处理。例如：

  ```python
  def spam(divideBy):
      try:
          return 42 / divideBy
      except ZeroDivisionError:
          print('Error: Invalid argument.')

  print(spam(2))
  print(spam(12))
  print(spam(0))  # 输出：Error: Invalid argument. 后返回 None
  print(spam(1))
  ```

- **解释**：我们使用`try`和`except`语句来检测代码中可能会报错的细节，但一旦跳到`except`子句的代码,就不会回到`try`的子句，而会继续向下执行。
