---
title: 栈数据的采集与使用 - ebpf番外篇之解析perf_event
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/ctf/ebpf/ebpf0x4.5
published_at: '2025-08-25'
archived_at: '2027-01-02'
category: 13-network-system
tags:
- Android
- ebpf
summary: 在研究stackplz的代码时发现其是用perf_event_open进行栈数据的采集，并且因为libbpf的perf_event_open并没有带上PERF_SAMPLE_STACK_USER标记所以还要修改libbpf代码，感觉总体实现并不是很好并且perf_buffer性能也不咋地，所以研究有无其他获取栈数据的方...
license: 版权归原作者所有
content_hash: sha256:fedb2eb8163ba694d7c24e70402387df2fc04a24abceaaf29d922974a417b13d
---

> **原文标题**：栈数据的采集与使用 - ebpf番外篇之解析perf_event
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/ctf/ebpf/ebpf0x4.5>
> **发布日期**：2025-08-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-08-25Updated 2025-12-09[ebpf](/categories/ebpf/)9 minutes read (About 1318 words)

在研究stackplz的代码时发现其是用`perf_event_open`进行栈数据的采集，并且因为`libbpf`的`perf_event_open`并没有带上`PERF_SAMPLE_STACK_USER`标记所以还要修改`libbpf`代码，感觉总体实现并不是很好并且`perf_buffer`性能也不咋地，所以研究有无其他获取栈数据的方式

### perf_event_open

#### 采集项开关

根据linux syscall手册，[perf_event](https://man7.org/linux/man-pages/man2/perf_event_open.2.html)返回的数据通过`attr`结构体中的一系列掩码决定,其中开启采集栈数据的就是`PERF_SAMPLE_STACK_USER`

#### stackplz的解决方案

[stackplz](https://blog.seeflower.dev/archives/175/#title-6)是在libbpf调用`perf_event_open`时手动为掩码添加新采集项

#### perf_event_open如何获取栈数据

既然bpf程序对用户内存有读取权限，不如考虑有没有直接把目标栈内存整个读下来的方案，先来看看`perf_event_open`是如何获取栈数据的

![](./images/01.webp)

![](./images/02.webp)

可以看到这里只是注册了perf事件，触发事件的回调在`perf_event_output`

![](./images/03.webp)

这里关键的函数是`perf_output_sample`，负责把数据拷贝到目标缓冲区里

![](./images/04.webp)

根据对应开关我们找到`perf_output_sample_ustack`这个函数
检查一下这个`stack_user_size`是怎么初始化的
可以跟到`perf_prepare_sample`这个函数中，这样和前面的逻辑是对的上的

![](./images/05.webp)

这里通过`perf_sample_ustack_size`获取栈大小，可以看到用户传递的`attr.stack_size`只是参考，真正dump的大小要根据`perf_sample_ustack_size`得到
这里进一步通过`perf_ustack_task_size`计算栈大小

![](./images/06.webp)

这里`perf_ustack_task_size`是计算栈不从用户地址空间溢出的前提下的最大大小，然后和用户指定的大小取min，再和perf事件一次最多采样65535字节的限制取min，最后算出最多能采多少数据

![](./images/07.webp)

这里先是提交了`dump_size`作为预期dump的大小，再通过`__output_copy_user`从`sp`开始拷贝栈数据，最后提交`dyn_size`作为实际拷贝成功的大小
这里主要关注这个`dyn_size`是怎么计算出来的，因为`unwindstack`需要这个数据

这个`__output_copy_user`宏最后可以跟到`__copy_from_user_inatomic`这个函数

![](./images/08.webp)

最后从`raw_copy_from_user`继续跟，就是内联汇编的代码了，这里真正执行了拷贝操作

![](./images/09.webp)

这里只找到了x86的代码，但估计arm的也是差不多的
`rep movsb`指令是字符串复制指令，其行为是

- 从`rsi`读一个字节并写入`rdi`
- 递增`rsi`和`rdi`
- 递减`rcx`
- 循环直到`rcx`变为0

`_ASM_EXTABLE_UA（1b,2b）`是注册了一个异常处理事件，在内核访问用户内存发生异常时跳到`2:`处继续执行而不是崩溃

最后是把c变量绑定到寄存器，这里是把`len`绑定到`rcx`，把`to`绑定到`rdi`，把`from`绑定到`rsi`，其中`to`和`from`都只是储存，而`len`则是更新并储存，可以理解为`len`的值始终和`rcx`相同
可以发现这里return的话返回的值就是还剩多少没拷贝（比如发生了页错误），和前面的`stack_size`相减算出了实际的`dyn_size`

### bpf_probe_read_user

既然本质是从sp开始读数据，那没道理说直接拿`bpf_probe_read_user`读就不行，一个比较直接的思路是直接拿到`stack`段的基地址，然后和sp减一下算出来一段合法的区间，直接去读这段区间的内存，唯一的缺点是和内联汇编相比遇到错误整个读取都会失败

#### 如何确定栈基址

目前的思路是通过解析maps文件获取栈基址，属于栈内存的区段会有`stack`标记，具体规则是单独的`[stack]`属于主线程，`[stack:xxxxx]`是对应的子线程内存，`[stack:main]`不确定是什么东西，但查看了多个进程都发现这个段只有4kb(一个页)，估计不是很重要

### 效果

采用了这个方案后在部分场景确实能正确获取栈数据，但是在追踪某社交平台app时还是出现了回溯截断现象，推测是在复杂场景中获取的内存数据有错误（毕竟是野路子，没错误处理，还直接从sp开始硬读），也可能是大型app的回溯本身就需要很多其他数据，后续如果想解析`vdex`符号还是直接上`remote_unwinder`吧，bpf侧只需要发送中断信号和读取寄存器数据就好了

栈数据的采集与使用 - ebpf番外篇之解析perf_event

<https://sgsgsama.github.io/ctf/ebpf/ebpf0x4.5/>

###### Author

SGSG

###### Posted on

2025-08-25

###### Updated on

2025-12-09

###### Licensed under

#[Android](/tags/Android/)[ebpf](/tags/ebpf/)
