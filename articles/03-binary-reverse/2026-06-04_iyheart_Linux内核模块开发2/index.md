---
title: Linux内核模块开发2
author: iyheart
blog_name: iyheart的博客
blog_url: https://iyheart.github.io/
source_url: https://iyheart.github.io/2026/06/04/Linux/Linux%E5%86%85%E6%A0%B8%E6%A8%A1%E5%9D%97%E5%BC%80%E5%8F%91/Linux%E5%86%85%E6%A0%B8%E6%A8%A1%E5%9D%97%E5%BC%80%E5%8F%912
published_at: '2026-06-04'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 博客
- 笔记
summary: 前言：学习内核模块的编写
license: 版权归原作者所有
content_hash: sha256:b1381478ad0e18cc4069082e564d2ab83d7a9290d2fb1629d35e6cc3295f4bd1
---

> **原文标题**：Linux内核模块开发2
> **作者 / 博客**：iyheart（[iyheart的博客](https://iyheart.github.io/)）
> **原文链接**：<https://iyheart.github.io/2026/06/04/Linux/Linux%E5%86%85%E6%A0%B8%E6%A8%A1%E5%9D%97%E5%BC%80%E5%8F%91/Linux%E5%86%85%E6%A0%B8%E6%A8%A1%E5%9D%97%E5%BC%80%E5%8F%912>
> **发布日期**：2026-06-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Linux内核模块补充知识

- 在正式编写内核模块第一个程序之前，还需要了解一些关于Linux内核的知识。包括如下：
  - Linux内核模块与Linux用户程序的对比
  - Linux内核模块的可用的函数
  - Linux内核空间与用户空间
  - Linux内核模块的命名空间与Linux的代码空间（虚拟内存在内核和进程上的体现）
  - Linux内核模块最常见的一类 `设备驱动程序`相关的介绍

## 内核模块与用户程序对比

- 用户程序：
  - 用户程序启动一般是从`start->libc_start_main->libc_start_call_main->main`这样的一个启动流程
  - 用户程序结束一般是执行完`main`函数之后返回到`libc_start_call_main`这边再调用`exit`函数从而结束一个进程的运行。
  - 用户程序的库函数：用户程序使用的`printf()`等库函数都是需要进行系统调用这一步。库函数完全由用户空间运行，为系统调用提供一个方便的接口。
- 内核模块：
  - 内核模块的启动：一般就是从`init_module`或者`module_init`指定的函数作为入口。这个入口函数会告诉内核模块提供了什么功能并进行设置然后返回，之后模块处于空闲状态，当内核需要用到该模块的代码时就会执行该模块的代码。
  - 内核模块的结束：一般就是从`cleanup_module`或者`module_exit`指定的函数作为结束。这个退出函数是`撤销入口函数所做的一切`，注销已注册的功能。**注意：每个模块都必须同时拥有入口函数和出口函数**
  - 内核模块的函数：内核模块的符号在`insmod`时解析，符号的定义来自内核本身，要查看导出的符号，可以查看`/proc/kallsyms`这个文件目录。**注意：可以通过编写替换掉内核系统调用模块，这样用户程序在进行某个进行系统调用的时候执行的并不是正常的系统调用，而是被替换掉的，这种技术在`rootkit`和`bootkit`很常见；但是替换的目的也可以用于好的地方**
- 使用`cat /proc/kallsyms`命令查看内核符号表：

![image-20260605230412027](./images/01.webp)

## 内核模块可用函数

- 对于监控用户程序的系统调用情况，可以使用`strace`命令对用户程序进行监控。

```c
#include <stdio.h>
int main()
{
	printf("hello");
	return 0;
}

// gcc -Wall -o test test.c
```

- 使用命令`strace ./test`，就会显示如下输出，`strace`是用于跟踪一个进程执行过程中发生的**系统调用**和**接收到的信号**：

![image-20260604220143393](./images/02.webp)

## 内核空间与用户空间

- 内核管理对硬件资源的访问，如显卡、硬盘和内存。CPU可以在不同的模式下运行，每种模式提供不同程度的自由度。其中`Intel 80386`架构有4种这样的模式，称为环。`Unix`使用其中两种：`环0`即超级用户模式，允许一切操作；`最低环`即用户模式。

![image-20260605234549921](./images/03.webp)

- 库函数在用户模式下运行，它们调用系统调用，系统调用作为内核的一部分在超级用户模式下执行。完成后，执行回到用户模式。
- 所以根据上面的介绍，可以给`用户态`和`内核态`下一个定义：
  - 用户态：CPU 运行在 ring3 + 用户进程运行环境上下文。
  - 内核态：CPU 运行在 ring0 + 内核代码运行环境上下文。

## 模块命名空间与代码空间

- 在小型`C`程序中，变量名在局部范围内使用。但是对于大型C项目中的代码，全局变量可能会冲突。这个问题被称为`命名空间污染`。

  - 内核代码(即使是最小的模块)需要链接到整个内核，因此`命名空间污染`需要非常重视。
  - 最佳做法有下面两种：
    - 将所有变量声明为`static` 并使用定义良好的小写前缀。
    - 可以声明一个符号表将其注册到内核。
- 现代操作系统都有虚拟内存机制，并且对于国内操作系统课程来说，内存管理好像都是在讲`操作系统管理硬件的`，似乎都没有讲`操作系统对进程的内存管理`。对于操作系统对进程的内存管理，学`PWN`的确实比较容易理解

  - 对于进程来说：
    - 当进程被创建时，内核为其分配代码、变量、堆栈等所需的物理内存。这块内存从`0x00000000`开始，并根据需要扩展。
    - 但是因为虚拟内存机制，不同进程的内存空间不重叠，每个进程访问地址`0xdeadbeff`的时候，实际上是访问不同的物理内存位置。也就是说每个进程的内存空间是相互独立的。并且进程通常不能访问另一个进程的空间。
  - 对于内核来说：
    - 内核拥有自己的内存空间。由于模块是动态插入/移除的内核代码，它共享内核的代码空间，而不是拥有自己的空间。
    - 因此，如果某个模块发生段错误，内核也会段错误，这就导致内核崩溃`在Windows上常见的是蓝屏`。因此一个差错就会破坏内核数据或代码，这适用于任何具有单体内核的操作系统。
    - 微内核则为模块提供了各自的代码空间。
- 下面贴一张图表示虚拟内存代码的具体布局，从用户态到内核态，是`32`位Linux下的：

![image-20260608122236937](./images/04.webp)

- 接下来这张图片是`64位Linux`下的虚拟内存布局：

![image-20260608123815852](./images/05.webp)

## 设备驱动程序

- 在Linux内核模块中，最常见的一种模块类型就是设备驱动程序，为迎接（如电视卡或串口）提供功能。
- 在`Unix`上，每个硬件都由`/dev`目录中的一个称为设备文件的文件夹表示。

![image-20260606001558922](./images/06.webp)

- 驱动程序有`主设备号`以及`次设备号`，接下来以`VM`虚拟机中的`/dev/cpu`这个文件夹为例子，该虚拟机我定义了`2个处理器，每个处理器4核`，所以会出现如下：
  - 第一个数字`203、202`是主设备号，表示处理此硬件的驱动程序。
  - 第二给数字`0、1、2`是次设备号，表示驱动程序用于区分不同的硬件。
  - 注意：在这里应该算是两个驱动程序处理8个硬件，也就是`cpuid、msr`这两个驱动程序处理`0~8`个CPU核

![image-20260606003242872](./images/07.webp)

- 设备一般分为两种类型：
  - 字符设备：`字符设备`则根据需要使用任意数量的字节，大多数设备是字符设备。
  - 块设备：`块设备`有请求缓冲区，可以优化请求顺序，这对存储设备非常重要，因为连续读取/写入附近扇区更快。块设备以固定大小的块接受输入/输出
  - 使用`ls -l`输出中的第一个字符`b`表示块设备，`c`表示字符设备，标识了设备类型。上面的`cpu`就显示为字符设备。
  - 已经分配的主设备号列表可以查看：`/usr/src/linux/Documentation/devices.txt`
- 设备文件类型和普通文件类型是不一样的，所以不能使用`mkdir`创建设备文件，要使用`mknod`创建一个设备文件。
  - 例如：要创建一个名为`coffee`、主设备号为`12`、次设备号为`2`的新字符设备，就可以使用这样的一个命令：`mknod /dev/coffee c 12 2`
  - 注意：一般设备文件都是放在`/dev`这个目录下面的。
  - 注意：在测试的时候，通常是在工作目录下面创建设备文件。
- 在给设备文件命名的时候一般会标识硬件类型或是某种标号，比如下面：
  - 下面这两种都是块设备，由同一个驱动程序处理，主设备号是`2`都代表同一个软盘驱动器
  - 其中一个软盘是标准的`1.44MB`格式，另一个是`超级格式化`的`1.68MB`变体。

```
% ls -l /dev/fd0 /dev/fd0u1680
brwxrwxrwx   1 root  floppy   2,  0 Jul  5  2000 /dev/fd0
brw-rw----   1 root  floppy   2, 44 Jul  5  2000 /dev/fd0u1680
```

# 字符设备文件与驱动

- 补充了内核模块的一些相关知识后，接下来就开始写一个字符设备驱动程序。编写字符设备驱动程序的时候需要了解以下几点：
  - `file_operations`、`file`结构体
  - `注册设备`与`注销设备`

## file_operations结构体

- `file_operations`结构体，该结构体定义在`linux/fs.h`中，包含指向驱动程序函数的指针：
  - 这些函数对设备会执行各种操作。
  - 每个字段对应处理特定请求操作的驱动程序函数地址。
- 每个字符驱动程序都需要一个读函数，该结构体保存的都是函数地址，下面这个是在内核`5.15.1`中的`file_operations`结构体：

```c
struct file_operations {
	struct module *owner;
	loff_t (*llseek) (struct file *, loff_t, int);
	ssize_t (*read) (struct file *, char __user *, size_t, loff_t *);
	ssize_t (*write) (struct file *, const char __user *, size_t, loff_t *);
	ssize_t (*read_iter) (struct kiocb *, struct iov_iter *);
	ssize_t (*write_iter) (struct kiocb *, struct iov_iter *);
	int (*iopoll)(struct kiocb *kiocb, bool spin);
	int (*iterate) (struct file *, struct dir_context *);
	int (*iterate_shared) (struct file *, struct dir_context *);
	__poll_t (*poll) (struct file *, struct poll_table_struct *);
	long (*unlocked_ioctl) (struct file *, unsigned int, unsigned long);
	long (*compat_ioctl) (struct file *, unsigned int, unsigned long);
	int (*mmap) (struct file *, struct vm_area_struct *);
	unsigned long mmap_supported_flags;
	int (*open) (struct inode *, struct file *);
	int (*flush) (struct file *, fl_owner_t id);
	int (*release) (struct inode *, struct file *);
	int (*fsync) (struct file *, loff_t, loff_t, int datasync);
	int (*fasync) (int, struct file *, int);
	int (*lock) (struct file *, int, struct file_lock *);
	ssize_t (*sendpage) (struct file *, struct page *, int, size_t, loff_t *, int);
	unsigned long (*get_unmapped_area)(struct file *, unsigned long, unsigned long, unsigned long, unsigned long);
	int (*check_flags)(int);
	int (*flock) (struct file *, int, struct file_lock *);
	ssize_t (*splice_write)(struct pipe_inode_info *, struct file *, loff_t *, size_t, unsigned int);
	ssize_t (*splice_read)(struct file *, loff_t *, struct pipe_inode_info *, size_t, unsigned int);
	int (*setlease)(struct file *, long, struct file_lock **, void **);
	long (*fallocate)(struct file *file, int mode, loff_t offset,
			  loff_t len);
	void (*show_fdinfo)(struct seq_file *m, struct file *f);
#ifndef CONFIG_MMU
	unsigned (*mmap_capabilities)(struct file *);
#endif
	ssize_t (*copy_file_range)(struct file *, loff_t, struct file *,
			loff_t, size_t, unsigned int);
	loff_t (*remap_file_range)(struct file *file_in, loff_t pos_in,
				   struct file *file_out, loff_t pos_out,
				   loff_t len, unsigned int remap_flags);
	int (*fadvise)(struct file *, loff_t, loff_t, int);
} __randomize_layout;
```

注意：对于未实现的操作应将对应项设置为`NULL`，例如一个显卡驱动不会区读取目录。

- 对于给这些结构体元素进行赋值操作，可以有以下两种办法：

  - 使用`GCC`扩展允许在现代驱动程序中看到的比较方便的赋值风格：

  ```c
  struct file_operations fops = {
      read: device_read,
      write: device_write,
      open: device_open,
      release: device_release
  };
  ```

  - 使用`C99`语法而非`GNU`扩展，建议使用这种语法，这种语法可移植性比较强。

  ```c
  struct file_operations fops = {
      .read = device_read,
      .write = device_write,
      .open = device_open,
      .release = device_release
  };
  ```
- 对于任何未显式赋值的结构体成员都会被`gcc`初始化为`NULL`。
- `struct file_operations`的实例通常命名为`fops`。

## file结构体

- 每个设备在内核中由一个`file`结构体表示，该结构体在`linux/fs.h`表示。这是内核级别的结构体，与`glibc`中的`FILE`不同。
  - 内核级别的`file`结构体：
    +
    +
    +
  - 用户级别的`file`结构体：
    - 有用户态的缓冲
    - `glibc`中的`FILE`通过`int _fileno`字段持有一个文件描述符，这个`fd`就是内核`struct file`在进程文件描述表中的索引。
- 下面是内核版本为`5.15.1`版本`file`结构体：

```c
struct file {
	union {
		struct llist_node	fu_llist;
		struct rcu_head 	fu_rcuhead;
	} f_u;
	struct path		f_path;
	struct inode		*f_inode;	/* cached value */
	const struct file_operations	*f_op;

	/*
	 * Protects f_ep, f_flags.
	 * Must not be taken from IRQ context.
	 */
	spinlock_t		f_lock;
	enum rw_hint		f_write_hint;
	atomic_long_t		f_count;
	unsigned int 		f_flags;
	fmode_t			f_mode;
	struct mutex		f_pos_lock;
	loff_t			f_pos;
	struct fown_struct	f_owner;
	const struct cred	*f_cred;
	struct file_ra_state	f_ra;

	u64			f_version;
#ifdef CONFIG_SECURITY
	void			*f_security;
#endif
	/* needed for tty driver, and maybe others */
	void			*private_data;

#ifdef CONFIG_EPOLL
	/* Used by fs/eventpoll.c to link all the hooks to this file */
	struct hlist_head	*f_ep;
#endif /* #ifdef CONFIG_EPOLL */
	struct address_space	*f_mapping;
	errseq_t		f_wb_err;
	errseq_t		f_sb_err; /* for syncfs */
} __randomize_layout
  __attribute__((aligned(4)));	/* lest something weird decides that 2 is OK */
```

- `struct file`的实例通常命名为`filp`，因此要避免使用`struct file file`这样的命名。
- 大多数成员不直接由设备驱动程序使用，驱动程序只需使用在别处创建的`file`结构体。

## 注册与注销设备

- 注册设备，字符设备通过设备文件，通常位于`/dev`访问。

  - 主设备号标识哪个驱动程序处理该设备文件；次设备号在驱动程序内部区分不同的设备。
  - 注册设备是通过`linux/fs.h`中的`register_chrdev`完成：
    - `unsigned int major`：请求的主设备号
    - `const char *name`：设备名称，将显示在`/proc/devices`中
    - `struct file_operations *fops`：指向驱动程序的`file_operations`表的指针。
    - 注意1：返回值如果是负数就表示注册失败。
    - 注意2：次设备号没有被传入，内核不使用它，只有驱动程序需要。
    - 注意3：传入`0`作为主设备号会请求动态分配的主设备号，该主设备号会作为注册函数的返回值返回。这种方式分配的主设备号缺点就是无法提前创建设备文件。解决方案如下：
      - 驱动程序打印分配的号码，手动创建设备文件
      - 设备出现在`/proc/devices`中，使用`shell`脚本读取并创建文件。
      - 驱动程序可以在注册后自行调用`mknod`，在`cleanup_module`中调用`rm`。

  ```c
  int register_chrdev(unsigned int major, const char *name, struct file_operations *fops);
  ```
- 注销设备，在设备文件打开时一处内核模块会导致调用指向无效内存的位置，可能会跳转到另一个已加载的模块代码中，产生未定义行为或者直接段错误。

  - 可以使用计数器跟踪有多少进程正在使用该模块（会在`/proc/modules`的第三列中显示）。如果不为零，`rmmod`会失败。可以通过一下两个函数管理计数器：
    - `try_module_get(THIS_MODULE)`：增加使用计数。
    - `module_put(THIS_MODULE)`：减少使用计数。
  - 检查在`sys_delete_module`中自动进行，保持计数器的准确至关重要如果丢失，将永远无法卸载模块，这个时候就要重启电脑了。

## 示例程序

- 接下来了解上面这几个之后，来创建一给示例程序来简单了解一下这个程序。该示例程序是一个名为`chardev`的字符驱动程序。

  - 读取其设备文件会返回一条消息，显示该设备已经被读取的次数。
  - 不支持写入设备的操作，如果进行写入设备的请求就会返回错误。
- 首先创建一个`chardev.h`文件并写入如下内容：

```c
#include <linux/module.h>
#include <linux/kernel.h>
#include <linux/fs.h>
#include <asm/uaccess.h>

int init_module(void);
void cleanup_module(void);
static int device_open(struct inode *, struct file *);
static int device_release(struct inode *, struct file *);
static ssize_t device_read(struct file *, char *, size_t, loff_t *);
static ssize_t device_write(struct file *, const char *, size_t, loff_t *);
```

- 接着创建一个`chardev.c`文件并写入如下内容：

```c
/*
    chardev.c 创建一个只读字符设备，显示从该设备文件读取的次数
*/

#include <linux/module.h>
#include <linux/kernel.h>
#include <linux/fs.h>
#include <asm/uaccess.h>
#include "chardev.h"

#define SUCCESS 0
#define DEVICE_NAME "chardev" /* 设备名,显示在/proc/devices中 */
#define BUF_LEN 80 /* 设备消息的最大长度 */

// 按照标准实验static定义变量
static int Major; /* 主设备号 */
static int Device_Open = 0; /* 设备是否打开 */
static char msg[BUF_LEN]; /* 从设备读取的消息 */
static char *msg_Ptr; /* 消息指针 */

static struct file_operations fops = {
    .read = device_read,
    .write = device_write,
    .open = device_open,
    .release = device_release
};

int init_module(void) {
    // 调用register_chrdev注册字符设备，主设备号为0表示由系统分配
    // register_chrdev在库函数 linux/fs.h 中声明
    Major = register_chrdev(0, DEVICE_NAME, &fops);

    // 注册失败返回负数，并进行错误处理
    if (Major < 0){
        printk(KERN_ALERT "Registering char device failed with %d\n", Major);
        return Major;
    }

    //
    printk(KERN_INFO "I was assigned major number %d. To talk to\n", Major);
    printk(KERN_INFO "the driver, create a dev file with\n");
    printk(KERN_INFO "'mknod /dev/%s c %d 0'.\n", DEVICE_NAME, Major);
    printk(KERN_INFO "Try various minor numbers. Try to cat and echo to\n");
    printk(KERN_INFO "the device file.\n");
    printk(KERN_INFO "Remove the device file and module when done.\n");
    return SUCCESS;
}

/*
    模块卸载时调用函数
*/
void cleanup_module(void) {
    // 注销设备
    unregister_chrdev(Major, DEVICE_NAME);
}

// 实现设备文件的相关函数
// 当进程尝试打开设备文件时调用,例如" cat /dev/chardev"
static int device_open(struct inode *inode, struct file *file) {
    static int counter = 0;

    if (Device_Open)
        return -EBUSY; // 设备已被打开，返回错误

    Device_Open++;
    // 将消息传递给缓冲区,该消息还会统计并输出打开该设备的次数
    sprintf(msg, "I already told you %d times Hello world!\n", counter++);
    msg_Ptr = msg; // 将消息指针指向消息缓冲区的开始
    try_module_get(THIS_MODULE); // 增加模块的使用计数，防止模块被卸载
    return SUCCESS;
}

static int device_release(struct inode *inode, struct file *file) {
    Device_Open--; // 设备关闭，减少使用计数
    module_put(THIS_MODULE); // 释放模块
    return 0;
}

// 当已打开设备文件的进程尝试从中读取数据时调用
static ssize_t device_read(struct file *filp, char *buffer, size_t length, loff_t * offset)
{
    // 实现写入缓冲区的字节数
    int bytes_read = 0;

    // 如果已经达到消息末尾，返回0表示文件结束
    if (*msg_Ptr == 0)
        return 0;

    // 将实际数据放入缓冲区

    while (length && *msg_Ptr) {
        // 将一个字节从消息指针复制到用户空间缓冲区
        put_user(*(msg_Ptr++), buffer++);
        length--;
        bytes_read++;
    }
    return bytes_read; // 返回读取的字节数
}

// 当进程写入设备文件时,例如 使用 echo "hi" > /dev/hello,会调用下面的函数
static ssize_t device_write(struct file *filp, const char *buff, size_t len, loff_t * off)
{
    printk(KERN_ALERT "Sorry, this operation isn't supported.\n");
    return -EINVAL; // 返回错误码，表示不支持写操作
}

MODULE_LICENSE("GPL");
```

- 接着将该模块移动到`bosybox`文件系统中，并进行打包，然后使用`qemu`进行模拟，并使用`inmod` 命令加载模块。
- 接着使用`dmes | tail`查看模块输出的信息，发现是`init_module`函数输出的信息

![image-20260608104938678](./images/08.webp)

- 上面的信息告诉我们，如果要与该内核模块交互，我们先要使用`mknod /dev/chardev c 242 0`在`/dev`目录下创建一个`chardev`的字符设备文件。

![image-20260608105638260](./images/09.webp)

- 接下来我们对`/dev/chardev`这个文件的操作，就会调用相关的模块函数。**这就揭示了Linux万物皆文件的思想，对模块的操作就是对文件的操作**
- 先来使用`cat /dev/chardev`命令，就会调用前面的`device_open`函数。

![image-20260608105942489](./images/10.webp)

- 接着使用`echo "hi" > /dev/chardev`命令就会出现如下现象，也就是调用`device_write`的结果。

![image-20260608110317532](./images/11.webp)
