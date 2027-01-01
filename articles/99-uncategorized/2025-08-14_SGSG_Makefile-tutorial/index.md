---
title: Makefile tutorial
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/development/Makefile_tutorial
published_at: '2025-08-14'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Makefile
summary: 总结一下makefile tutorial里的教程，总不能一直拿bash做构建系统
license: 版权归原作者所有
content_hash: sha256:38c444e8d5b47b3b55b8637742e164c9a707e3a47e136c2d858a44eb8874f864
---

> **原文标题**：Makefile tutorial
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/development/Makefile_tutorial>
> **发布日期**：2025-08-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-08-14Updated 2025-08-14[Development](/categories/Development/)10 minutes read (About 1452 words)

总结一下[makefile tutorial](https://makefiletutorial.com/#top)里的教程，总不能一直拿bash做构建系统

#### Makefile rules

`rules`是makefile最基本的内容，当运行`make`时，其实就是在执行对应rule下面的命令

```makefile
target: prerequirement
    command
    command
    ...
    command
```

一个rule由以上结构组成，`target`是rule的目标文件名称，`prerequirement`是rule的依赖文件，只有这些文件都存在才会执行对应的rule，`command`是make命令或者shell命令，前面有一个`tab`缩进

rule之间可以互相依赖

```makefile
test: test.o
	gcc -o test test.o

test.o: test.c
	gcc -c test.c test.o

```

比如上面这个，`test`的依赖是`test.o`，运行make时会先运行`test.o`，再执行`test`

#### 变量

makefile变量只能是纯文本，引号之类的也不会转义，有三种给变量赋值的方式

```makefile
a:= 1
b?= 2
c=  3
```

`:=`是立刻赋值，`=`是当使用到了才赋值（延迟赋值）,`?=`是未初始化则赋值
使用`+=`实现变量字符串的拼接

变量通过`$()`来使用

```makefile
a:= test1 test2 test3
test:
	echo $(a)
```

#### target

rule可以设置多个`prerequirement`

```makefile
all: one two three

one:

two:

three:
```

这个经典的例子就是`make all`,等价于`make one two three`

rule同时也可以设置多个`target`，等价于执行好多遍

```makefile
f1.o f2.o:
	echo $@
# $@的意思是target名，这个等价于
# f1.o:
#	 echo f1.o
# f2.o:
#	 echo f2.o
```

#### 预设变量

下面是几个常用的预设变量

- `$@` `target`名
- `$?` 所有时间戳比`target`新的`prerequirement`
- `$^` 所有的`prerequirement`
- `$<` 第一个`prerequirement`

#### 正则匹配

只有`*`和`%`两种匹配符，`*`正则匹配只建议由`wildcard`函数包裹使用

- `*`的功能是匹配任意字符，比如`$(wildcard *.c)`就是目录下所有后缀为`.c`的文件
- `%`的功能是匹配并替换，通常用在模式固定的rule或者字符串替换中

```makefile
%.o : %.c
    $(CC) -c $(CFLAGS) $< -o $@
```

这里就是匹配目录下所有`.c`文件的名称作为`pattern`然后生成对应名字的`.o`文件

```makefile
objects = foo.o bar.o all.o
$(objects): %.o: %.c
	$(CC) -c $^ -o $@
```

这个则是从`objects`中提取符合`%.o`的模式，然后替换到`%.c`中，等于是为每个`.o`寻找对应的`.c`文件并编译

#### c/cpp

makefile会自动对目录下的与目标同名的`c/cpp`文件生成编译命令，**不建议使用这个技巧**

- n.o会以n.c作为源被以下命令编译`$(CC) -c $(CPPFLAGS) $(CFLAGS) $^ -o $@`
- 如果是n.cc或n.cpp则是如下`$(CXX) -c $(CPPFLAGS) $(CXXFLAGS) $^ -o $@`
- n会以n.o默认以以下命令链接`$(CC) $(LDFLAGS) $^ $(LOADLIBES) $(LDLIBS) -o $@`

#### 命令

在命令前加`@`可以静默执行，`make -s`可以让所有命令静默执行
每行命令的shell环境是独立的，但是可以用`;`在一行连接多个命令，然后用`\` 连接多个行

```makefile
all:
	cd ..
	# The cd above does not affect this line, because each command is effectively run in a new shell
	echo `pwd`

	# This cd command affects the next because they are on the same line
	cd ..;echo `pwd`

	# Same as above
	cd ..; \
	echo `pwd`
```

#### shell变量

shell环境变量和makefile变量是两种不同的东西，要使用shell环境变量，则要在变量名前加`$$`且不用括号包裹（这里类似转义）

```makefile
make_var = I am a make variable
all:
	# Same as running "sh_var='I am a shell variable'; echo $sh_var" in the shell
	sh_var='I am a shell variable'; echo $$sh_var

	# Same as running "echo I am a make variable" in the shell
	echo $(make_var)
```

#### 递归调用make

如果需要在子文件夹中递归调用`make`则使用`$(MAKE)`命令而不是shell命令，因为前者会帮助传递makefile变量

#### export

由export命令设置成环境变量的makefile变量可以被所有的rule和子makefile访问

```makefile
shell_env_var=Shell env var, created inside of Make
export shell_env_var
all:
	echo $(shell_env_var)
	echo $$shell_env_var
```

这里输出的两行都是一样的

#### override

带override修饰的变量会忽略来自命令行的传参
`override option_one = did_override`
`option_one`永远是`did_override`

#### target特化的变量

```makefile
all: one = cool

all:
	echo one is defined: $(one)

other:
	echo one is nothing: $(one)
```

变量可以为不同的target设置不同的值,这里`make all`时`one`的值为`cool`,否则为空
这里的`target`也可以用正则

```makefile
%.c: one = cool

blah.c:
	echo one is defined: $(one)

other:
	echo one is nothing: $(one)
```

#### 条件表达式

```makefile
foo = ok

all:
ifeq ($(foo), ok)
	echo "foo equals ok"
else
	echo "nope"
endif
```

#### 函数

函数通过这两种模式的任意一种调用`${fn,arguments}`,`$(fn,arguments)`
第一个参数的参数前不要带空格，否则空格会被识别成参数字符串的一部分

##### 字符串替换

`$(patsubst pattern,replacement,text)`
`patsubst`函数从`text`中筛选符合`pattern`的空格分隔的字符串并替换成`replacement`，这里通常结合正则使用

```makefile
foo := a.o b.o l.a c.o
one := $(patsubst %.o,%.c,$(foo))
```

##### 批量修改

`$(foreach var,list,text)`
`foreach`函数把`list`中按空格分隔的每个字符串修改成新的，`var`是遍历时的变量，在`text`中使用，`text`是目标字符串

```makefile
foo := who are you
# For each "word" in foo, output that same word with an exclamation after
bar := $(foreach wrd,$(foo),$(wrd)!)

all:
	# Output is "who! are! you!"
	@echo $(bar)
```

##### 过滤

`$(filter pattern,objects)`
`filter`从`objects`中按空格为分隔符筛选出符合`pattern`的字符串
`filter-out`则是筛掉符合的

#### vpath

`vpath <pattern> <directories, space/colon separated>`
`vpath`是为指定`pattern`的文件添加搜索路径，`pattern`可以是`%`正则
`vpath %.h ../headers ../other-directory`
比如这个就会在`headers`里搜索`.h`文件

#### .PHONY

`.PHONY`是伪目标宏,听起来很难懂，其实就是带`.PHONY`修饰的rule不管target状态如何都会执行

```makefile
.PHONY: clean
clean:
	rm -f some_file
	rm -f clean
```

Makefile tutorial

<https://sgsgsama.github.io/development/Makefile_tutorial/>

###### Author

SGSG

###### Posted on

2025-08-14

###### Updated on

2025-08-14

###### Licensed under

#[Makefile](/tags/Makefile/)
