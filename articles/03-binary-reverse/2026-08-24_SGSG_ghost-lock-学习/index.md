---
title: ghost-lock 学习
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/ctf/Android/ghost-lock
published_at: '2026-08-24'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- Android
summary: 前段时间ghost-lock非常火，网上也有很多各机型的poc用来做全绿root，虽然一点pwn不会，但好在ai读得懂poc
license: 版权归原作者所有
content_hash: sha256:e54ed2b469420b4367ecc6bcb7f05b9fa4a5066cab00560a65ee24ccd93ccb53
---

> **原文标题**：ghost-lock 学习
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/ctf/Android/ghost-lock>
> **发布日期**：2026-08-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2026-08-24Updated 2026-10-09[Android](/categories/Android/)14 minutes read (About 2161 words)

前段时间ghost-lock非常火，网上也有很多各机型的poc用来做全绿root，虽然一点pwn不会，但好在ai读得懂poc

这个漏洞出现在内核`rtmutex / Futex PI`组件， 函数`rt_mutex_start_proxy_lock`调用了错误`task`对象的`remove_waiter`，导致该被清理的`pi_blocked_on`对象没有被正确清理，从而在syscall返回后在内核中产生了一个稳定的栈UAF，具体的组件位于`kernel/locking/rtmutex.c`

> 怎么看都像是写昏头了

这个洞只要求内核开启`CONFIG_FUTEX_PI=y`，可以执行native默认权限用户进程

### 漏洞分析

#### 构造死锁逻辑

漏洞所在的代码是一个优先级为环状时的fallback模块，因此要先构造死锁的等待逻辑
先构造3个线程 W，O，R和3个锁C，T，Q
先让W对C上锁
然后再让W等待Q，让W先睡
然后让O对T上锁
接下来再让O对C上锁，这个时候产生依赖了， `O -> C -> W`，O得等W释放C
让R执行requeue操作，让W去等待T
然后就产生环状依赖了

```mathematica
    waits
┌─────────────┐
│             ▼
W ───────────→T ───────→ O
▲                        │
│                        │
│                        ▼
└──────── C ←────────────┘
```

这个时候就会进入漏洞流程了，注意到这里是R通过proxy去修改W，所以会出来最后W线程的waiter指针没被删掉的情况

#### 制造UAF

```pgsql
requeuer/current                  waiter task
      │                              │
      │ FUTEX_CMP_REQUEUE_PI         │ FUTEX_WAIT_REQUEUE_PI
      │                              │
      └──── proxy-lock waiter ───────┘
```

正常场景中，执行的是右边这条路径，此时执行`remove_waiter`的线程就是当前线程，所以回收`current`的`waiter`是没问题的，但是在左侧这个场景中，是由一个`requeuer`线程去执行这个操作，但漏洞代码用了一样的实现，导致`requeuer`的`waiter`指针被清掉了，而该被清掉的目标线程的`waiter`还留着，然后当syscall返回时，这个`waiter`所在的栈帧已经被回收了，这里就产生了一个稳定的内核栈UAF

然后这个时候，让`waiter`没被清掉的线程立刻进入内核，此时kernelstack是不会重置的，也就是说只要想办法让下一次和这个`waiter`有关的调用正好再指向同一块区域，就可以把用户填进去的数据当作`waiter`结构体使用

#### 用户写数据

这个时候，要找一个syscall，能正好往这块UAF里写数据
在pixel 10/Android 17这个场景中，公开研究选择`pselect`这个syscall，这个syscall会把用户提供的`fd_set`参数直接复制到内核栈中，然后恰好可以覆盖到之前的野指针

> 有些机型这个syscall的栈深度不够，覆盖不到，就得换

这个伪造的`waiter`结构体大概长这样

```c
struct rt_mutex_waiter {
    struct rt_waiter_node tree;
    struct rt_waiter_node pi_tree;

    struct task_struct *task;
    struct rt_mutex_base *lock;

    ...
};
```

这里比较关键的是这个红黑树节点`tree`

```css
  A
 /
B
```

假设要删除根节点A，通常的做法是`root = b`
这里其实构造了一次内核写
也就是说我们要想办法构造A的红黑树节点地址，让他正好等于我要写的地址也就是构造`waiters.rb_root.rb_node`，这里的`waiter`正好是之前UAF构造的,root和node都可以自己填
因为实际上红黑树还要做排序操作，所以现实情况中这是一次受限写操作，必须构造很特殊rb_node结构payload才能正常完成写入

#### 获取基址

内核函数的偏移是好拿的，但是基址不好拿，所以下一步是突破KASLR
研究者选的是`/proc/sys/kernel/random/boot_id`这个路径，其有一个.data指针指向内核中的一个uuid bytes，然后这个是用户态可读的
通过我们之前能拿到的`weak write`，我们可以把一个已知内核偏移的符号指针写进去，这样用户态就能读到，减去偏移就能拿到内核基址了

#### 拓展到任意写

因为安卓有CFI防护，所以实际上不能想调用什么就调用什么
ghostlock中选用了`ashmem(Android shared memory)`和`configfs`来实现受限写到任意写
ashmem自己有一张函数表`ashmem_fops`，用于绑定各种操作需要的handler
选这两个模块的原因是他们恰好共用同一套布局兼容但是部分字段解释不同的数据结构

```csharp
同一个 struct file
│
├── f_op
│    └── 决定“调用哪个模块的 handler”
│
└── private_data
     └── 模块自己决定“把它解释成什么结构”
```

然后他们的函数签名也是兼容的，可以绕过CFI保护

用户可以通过`ioctl`接口影响`ashmem`的`private_data`里面的数据，然后再通过之前的受限写，把`f_op`中的部分handler换成`configfs`的，因为数据结构兼容，所以可以执行，但是`configfs`的handler此时就会错误解释`private_data`中的数据，这时就构造出一条用户态往内核写数据的路径,因为用户调用`pwrite`之类的，都会走`ashmem`的handler，但此时的handler已经被我们调包了
具体来说，`ashmem_area`结构体中的`name`字段有一个11位固定前缀`dev/ashmem/`，在这之后的所有数据都是用户可控制的
然后`configfs_buffer`这个结构体正好有一个`bin_buffer`字段，用于指示写操作的目标的

```c
struct configfs_buffer {
    size_t count;
    loff_t pos;

    char *page;

    ...

    char *bin_buffer;
    int bin_buffer_size;
    int cb_max_size;

    ...
};
```

同理控制`buffer.page`时，我们可以用户读内核

#### pipebuffer

此时我们已经有了读写的能力，但是还不够完全，目前这套能力还受限于`ashmem`对象和handler的处理方式，不适合读写大量的数据，因此我们需要`pipe_buffer`作为代理

```c
struct pipe_buffer {
    struct page *page;
    unsigned int offset;
    unsigned int len;

    const struct pipe_buf_operations *ops;

    unsigned int flags;
    unsigned long private;
};
```

```excel
image offset
   │
   ├──────────────┐
   │              │
   ▼              ▼
未知 KASLR base   已知 physical load/layout
   │              │
   ▼              ▼
runtime image VA  physical/direct-map VA
```

这里面`image offset`开始已知，然后左路用于搞ashmem handler替换，右路用于将虚拟内存转换为物理页映射后走pipebuffer读写

只需要自己创建一个`pipe`，然后用之前那套读写思路修改page,offset和len这三个元数据，然后再正常调用这个pipe的r/w操作，就真正实现了内核任意读写

#### root

现在我们已经又了一套稳定的内核读写能力，下一步是创建一个子进程，并逐步把这个子进程提权到root
遍历内核`task_struct`链表，找到对应的子进程，开始一顿设置
target child task_struct
│
├─ thread_info.flags
│ └─ TIF_SECCOMP bit → 0
│
├─ atomic_flags
│ └─ PFA_NO_NEW_PRIVS bit → 0
│
├─ seccomp
│ ├─ mode → 0
│ ├─ filter_count → 0
│ └─ filter → NULL
│
├─ cred
│ ├─ uid → 0
│ ├─ gid → 0
│ ├─ suid → 0
│ ├─ sgid → 0
│ ├─ euid → 0
│ ├─ egid → 0
│ ├─ fsuid → 0
│ ├─ fsgid → 0
│ ├─ securebits → 0
│ ├─ cap_inheritable → FULL
│ ├─ cap_permitted → FULL
│ ├─ cap_effective → FULL
│ ├─ cap_bset → FULL
│ ├─ cap_ambient → FULL
│ └─ security
│ ├─ osid → 1
│ └─ sid → 1
│
└─ real_cred
 └─ 如果和 cred 不是同一个对象
 → 再做完全相同的一遍

global
└─ selinux_enforcing → 临时 0
 KSU 加载完恢复原值

```
这一套全部搞完后，走kernelsu late-load，root交接给ksu管理，之后就和正常的ksu差不多了，模块也可以正常用
最后要把selinux_enforcing重新设置成1
```

ghost-lock 学习

<https://sgsgsama.github.io/ctf/Android/ghost-lock/>

###### Author

SGSG

###### Posted on

2026-08-24

###### Updated on

2026-10-09

###### Licensed under

#[Android](/tags/Android/)
