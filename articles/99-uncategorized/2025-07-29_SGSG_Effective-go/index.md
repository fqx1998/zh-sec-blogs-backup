---
title: Effective go
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/development/go/go0x4
published_at: '2025-07-29'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- go
summary: 整理Effective go中的一些杂项
license: 版权归原作者所有
content_hash: sha256:e1c9c653d39129a87869073fe5c761f0f52ad77370700b07cc2a8b924e3d056e
---

> **原文标题**：Effective go
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/development/go/go0x4>
> **发布日期**：2025-07-29 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-07-29Updated 2025-07-30[Development](/categories/Development/)4 minutes read (About 624 words)

整理[Effective go](https://go.dev/doc/effective_go)中的一些杂项

注意到`:=`虽然是短构造语句，但其左边其实可以有已经定义过的变量，只要满足左边有一个变量是未定义的`:=`就是合法的，对于已经定义过的变量会进行重新赋值

go里面没有`++`和`--`，`for`循环中的`for i:=0;i<n;i++`其实是一种宏，也就是说如果有两个迭代变量，就只能这么写了`for i, j := 0, len(a)-1; i < j; i, j = i+1, j-1` ，同时go也不能用逗号把表达式压在一个for里

switch可以通过逗号分隔的方式合并多个case

```go
func shouldEscape(c byte) bool {
    switch c {
    case ' ', '?', '&', '=', '#', '+', '%':
        return true
    }
    return false
}
```

可以通过给循环或分支结构打标签的方式让`break`结束特定的循环，比如下方的例子`break Loop`就是直接结束了外层循环而不是`switch`

```go
Loop:
    for n := 0; n < len(src); n += size {
        switch {
        case src[n] < sizeOne:
            if validateOnly {
                break
            }
            size = 1
            update(src[n])

        case src[n] < sizeTwo:
            if n+1 >= len(src) {
                err = errShortInput
                break Loop
            }
            if validateOnly {
                break
            }
            size = 2
            update(src[n] + src[n+1]<<shift)
        }
    }
```

go语言中的`new(T)`语句返回一个`T`类型的填充满零值的指针，不同于c/c++中new用于在堆上分配内存，go语言中变量的生命周期由引用维护，也就是用户不需要关心变量所处的位置，从函数中返回局部变量指针也是合法的
与之类似的`make`只能用于初始化`slice`,`map`,`channal`

go的`Array`有以下几个特点

- `Array`间的赋值是完全拷贝
- `Array`作为参数时也是完全拷贝
- `Array`的长度是其类型的一部分，`[5]int`和`[10]int`是两种类型

go中的格式化输出方式有`fmt.Fprintf fmt.Sprintf fmt.Printf`
格式符有以下几种

```haml
%d 10进制整数
%x 16进制整数
%v value，可以用于打印任何值
%+v 额外打印字段名
%#v 额外打印字段名和类型名
%T 打印类型名
%s String ，输出由该类型的Stringer接口的String()方法实现
```

不定长参数可以通过在类型前加`...`定义，然后在变量后加`...`解包，不定长变量包本身是一个切片
`func test(a ...int)`
切片在传参时可以用`...`解包

```go
x := []int{1,2,3}
y := []int{4,5,6}
x = append(x, y...)
fmt.Println(x)
```

枚举类是一系列常量，通常使用`iota`创建，下面是go创建枚举常量的示例

```go
type ByteSize float64

const (
    _           = iota // ignore first value by assigning to blank identifier
    KB ByteSize = 1 << (10 * iota)
    MB
    GB
    TB
    PB
    EB
    ZB
    YB
)
```

`_`被称为空白标识符，也就是`for`循环或函数返回时被用来忽略多余数据的那个下划线，这在go语言中是一种特殊符号，专门用于接收不需要的数据

`<-`运算符不一定要指定目标，这在传递信号中非常好用

```go
c := make(chan int)  // Allocate a channel.
// Start the sort in a goroutine; when it completes, signal on the channel.
go func() {
    list.Sort()
    c <- 1  // Send a signal; value does not matter.
}()
doSomethingForAWhile()
<-c   // Wait for sort to finish; discard sent value.
```

Effective go

<https://sgsgsama.github.io/development/go/go0x4/>

###### Author

SGSG

###### Posted on

2025-07-29

###### Updated on

2025-07-30

###### Licensed under

#[go](/tags/go/)
