---
title: Adding your own syscall in linux kernel
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2017/02/08/Adding-your-own-syscall-in-linux-kernel
published_at: '2017-02-08'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- linux kernel
summary: 0x00:主要是一个记录，搞kernel exploit可能会需要。给自己的linux增加一个自定义的系统调用，开始找的资料比较老3.x的内核，然而4.x的源码和3.x源码结构不太一样，所以过程也不太一样，多多参考一些比较官方的文档
license: 版权归原作者所有
content_hash: sha256:30834147dc7b81005e0607b52438f7e2708727264290b19b8ffe11419d7fddc6
---

> **原文标题**：Adding your own syscall in linux kernel
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2017/02/08/Adding-your-own-syscall-in-linux-kernel>
> **发布日期**：2017-02-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 0x00:

主要是一个记录，搞kernel exploit可能会需要。给自己的linux增加一个自定义的系统调用，开始找的资料比较老3.x的内核，然而4.x的源码和3.x源码结构不太一样，所以过程也不太一样，多多参考一些[比较官方的文档](http://lxr.free-electrons.com/source/Documentation/adding-syscalls.txt?v=4.3)

环境准备

- ubuntu 14.04 LTS x86 (4.2.0-42-generic)

#### 0x01:过程

###### 1.获取源码

`apt-get source linux-image-$(uname -r)`

###### 2.编辑源码

首先创建一个目录放新增系统调用的定义
`mkdir helloworld && cd helloworld`
然后进去

```
# muhe @ ubuntu in ~/linux_kernel_study/linux-lts-wily-4.2.0/helloworld [6:48:05]
$ ls
helloworld.c  Makefile
```

```c
#include <linux/kernel.h>
asmlinkage long sys_helloworld(void){

    printk("Hello world\n");
    return 0;
}
```

```
Makefile
obj-y=helloworld.o
```

然后修改源码目录下的Makefile，把刚才新建的helloworld目录加进去
如图所示

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/add_syscall/Makefile.png)

修改`include/linux/syscalls.h`文件，把helloworld原型加进去

```c
...
asmlinkage long sys_bpf(int cmd, union bpf_attr *attr, unsigned int size);

asmlinkage long sys_execveat(int dfd, const char __user *filename,
			const char __user *const __user *argv,
			const char __user *const __user *envp, int flags);
asmlinkage long sys_helloworld(void);
#endif
```

然后修改`arch/x86/entry/syscalls`下的`syscall_32.tbl`文件 添加这个调用的信息

```c
...
355	i386	getrandom		sys_getrandom
356	i386	memfd_create		sys_memfd_create
357	i386	bpf			sys_bpf
358	i386	execveat		sys_execveat			stub32_execveat
359 i386    helloworld      sys_helloworld
```

###### 3.编译新内核

先安装一些需要的工具

```
sudo apt-get build-dep linux-image-$(uname -r)
sudo apt-get update
sudo apt-get install curses-dev
```

然后是配置

```
chmod a+x debian/scripts/*
chmod a+x debian/scripts/misc/*
fakeroot debian/rules clean
fakeroot debian/rules editconfigs
```

编译

```
fakeroot debian/rules clean
fakeroot debian/rules binary-headers binary-generic -j 2
```

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/add_syscall/compiled.png)

###### 4.安装

因为这样编译出来的是deb，所以直接dpkg安装就行了。

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/add_syscall/install.png)

安装结束后直接重启就好了。

#### 0x02：测试

编写测试程序

```c
#include <stdio.h>
#include <linux/kernel.h>
#include <sys/syscall.h>
#include <unistd.h>
int main()
{
    printf("Invoking 'helloworld' system call");

    long int ret = syscall(359); // 359 is the syscall number

    return 0;
}
```

编译后运行，然后使用dmesg查看打印的消息。

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/add_syscall/run.png)

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/add_syscall/dmesg.png)

可以看到打印了helloworld的信息，即这个syscall添加成功。

#### 0x03：参考与引用

[Implementing a system call in Linux Kernel 4.7.1](https://medium.com/@ssreehari/implementing-a-system-call-in-linux-kernel-4-7-1-6f98250a8c38#.4v3t86bf4)
[[UBUNTU 14.04] BUILDING LINUX KERNEL](https://study.prl85.com/?p=93)
[Linux/Documentation/adding-syscalls.txt](http://lxr.free-electrons.com/source/Documentation/adding-syscalls.txt?v=4.3)
[Adding hello world system call to Linux](https://arvindsraj.wordpress.com/2012/10/05/adding-hello-world-system-call-to-linux/)
