---
title: 开发 - GoLang - 并发简单理解
author: Zjacky
blog_name: Zjacky Blog
blog_url: https://zjackky.github.io/
source_url: https://zjackky.github.io/post/develop-golang-paimorizing-a-simple-understanding-1okfrd.html
published_at: '2024-01-05'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Zjacky
- 开发
summary: ‍ 前言emm这里会记录下我学Go​的一些小基础吧，毕竟之后肯定会接触Go​，用一些简单的例子来解释一些内容，这里大家可以尝试以写端口扫描工具来感受下并发 ‍ ‍ 并发机制‍ 不并发‍ 1234567891011121314151617181920212223242526272829package
  mainimport...
license: 版权归原作者所有
content_hash: sha256:a23dcedf8c96dcd8a078b4cc260f90236936f5fe5858e5026319638b28c4c28a
---

> **原文标题**：开发 - GoLang - 并发简单理解
> **作者 / 博客**：Zjacky（[Zjacky Blog](https://zjackky.github.io/)）
> **原文链接**：<https://zjackky.github.io/post/develop-golang-paimorizing-a-simple-understanding-1okfrd.html>
> **发布日期**：2024-01-05 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

‍

# 前言

emm这里会记录下我学`Go`​的一些小基础吧，毕竟之后肯定会接触`Go`​，用一些简单的例子来解释一些内容，这里大家可以尝试以写端口扫描工具来感受下并发

‍

‍

# 并发机制

‍

## 不并发

‍

```golang
package main

import (
	"fmt"
	"net"
)

func porter() {
	for port := 0; port < 65535; port++ {

		address := fmt.Sprintf("192.168.0.128:%d", port)
		connect, connect_error := net.Dial("tcp", address)
//这行代码创建了一个TCP连接到指定的address。net.Dial函数尝试去连接一个网络端点，并返回一个Conn接口和一个error
//net.Dial是Go语言标准库net包中的一个函数，用于创建一个到指定网络和地址的连接。第一个参数是网络类型（如"tcp"、"udp"、"ip"等），第二个参数是地址（如"localhost:8080"）
		if connect_error != nil {
			fmt.Printf("[-] %d --> close\n", port)
			continue
		} else {
			connect.Close()
			fmt.Printf("[+] %d -->opening \n", port)
		}
		fmt.Println(address)
	}
}

func main() {
	porter()
}
```

‍

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051729422.png)

​

可以说是龟速

‍

## goroutine并发

‍

```golang
package main

import (
	"fmt"
	"net"
	"sync"
	"time"
)

func porter() {
	var wait_group sync.WaitGroup //声明一个类型为sync.WaitGroup的变量wait_group，用于等待所有的goroutine完成
	time_start := time.Now()
	for port := 0; port < 65535; port++ {
		wait_group.Add(1)// 每次循环时，将等待组的计数器增加1
		go func(f_port int) {
			defer wait_group.Done() //当goroutine完成时，将等待组的计数器减1
			address := fmt.Sprintf("192.168.0.128:%d", f_port)
			connect, connect_error := net.Dial("tcp", address)
			if connect_error != nil {
				//fmt.Printf("[-] %d --> close\n", f_port)
				return
			}
			connect.Close()
			fmt.Printf("[+] %d -->opening \n", f_port)
		}(port) // 结束goroutine函数，并传入当前的端口号
	}
	wait_group.Wait() //等待所有的goroutine完成
	time_stop := time.Now()
	time_def := time_stop.Sub(time_start)
	fmt.Printf("[*] 1-65535端口扫描完毕，共用时：%v。\n", time_def)
}

func main() {
	porter()
}
```

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051729851.png)

​

对上述代码进行理解，其实就是在循环当中每次循环计数器加一来起一个`Goroutines`​ 去执行我的匿名函数，相当于主线程在循环的当中多了很多独立的协程去跑我们函数体

如图 —> 还能开无数个 然后每个协程的任务完成后就计数器减一，(因为循环肯定比扫描快，所以肯定是先计数器完才到函数执行完)

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051729966.png)

​

‍

计数器的流程

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051729090.png)

​

‍

‍

## Goroutines是什么

Goroutines 可以看作是轻量级线程。创建一个 goroutine 非常简单，只需要把 `go`​关键字放在函数调用语句前

‍

## channel是什么

他是一个用来实现多个goroutine之间数据共享的东西 比如goroutine1和goroutine2 这两个都是独立的 使用channel 通过管道连接在一起 达到数据共享，可以把goroutine1得到的内容给goroutine2

![d6fda19df616c7410e709aa90a98fe5](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051729216.png)

​

‍

![d0ece49809e6cb929e7e440ef869d42](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202401051729956.png)

​
