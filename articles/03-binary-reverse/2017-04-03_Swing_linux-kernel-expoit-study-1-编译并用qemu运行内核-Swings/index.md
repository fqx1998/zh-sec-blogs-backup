---
title: linux-kernel expoit study（1） ---编译并用qemu运行内核 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/Complie-linux-kernel-and-running-it-using-qemu.html
published_at: '2017-04-03'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 有几个linux kernel的坑没搞了，mueh师傅都搞完了，muhe师傅的飞机真稳
license: 版权归原作者所有
content_hash: sha256:67a9190b18add9a35c30b9cb514feff73454e40f32b614d39e11da4099f9c2ba
---

> **原文标题**：linux-kernel expoit study（1） ---编译并用qemu运行内核 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/Complie-linux-kernel-and-running-it-using-qemu.html>
> **发布日期**：2017-04-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20170404

Joker师傅老早前发了两个 linux kernel的pwn demo给我们，我到现在才开始搞

# 编译linux kernel

## [linux内核下载](https://www.kernel.org/pub/linux/kernel/v2.6/)

创建目录，放我们要放的linux kernel

```bash
$ madir linux-kernel
$ cd linux-kernel
$ mkdir linux-2.6.32.1
$ cd linux-2.6.32.1/
$ wget https://www.kernel.org/pub/linux/kernel/v2.6/linux-2.6.32.1.tar.gz -O linux-2.6.32.1.tar.gz
```

## 解压

```bash
$ tar -xjvf linux-2.6.32.1.tar.gz
$ cd linux-2.6.32.1/
```

## 配置

```bash
$ sudo apt-get install libncurses5-dev
$ sudo apt-get install qemu qemu-system
$ make menuconfig
```

## 编译

```bash
$ make
$ make all
$ make modules
```

编译这个地方，可能会出现几个错误~

### 报错 以及解决办法

#### 编译出现的问题

```cpp
错误：
	rch/x86/kernel/ptrace.c:1472:17: error: conflicting types for ‘syscall_trace_enter’
 asmregparm long syscall_trace_enter(struct pt_regs *regs)
                 ^
In file included from /home/joker/linux_kernel/linux-2.6.32.1/arch/x86/include/asm/vm86.h:130:0,
                 from /home/joker/linux_kernel/linux-2.6.32.1/arch/x86/include/asm/processor.h:10,
                 from /home/joker/linux_kernel/linux-2.6.32.1/arch/x86/include/asm/thread_info.h:22,
                 from include/linux/thread_info.h:56,
                 from include/linux/preempt.h:9,
                 from include/linux/spinlock.h:50,
                 from include/linux/seqlock.h:29,
                 from include/linux/time.h:8,
                 from include/linux/timex.h:56,
                 from include/linux/sched.h:56,
                 from arch/x86/kernel/ptrace.c:11:
/home/joker/linux_kernel/linux-2.6.32.1/arch/x86/include/asm/ptrace.h:145:13: note: previous declaration of ‘syscall_trace_enter’ was here
 extern long syscall_trace_enter(struct pt_regs *);
             ^
arch/x86/kernel/ptrace.c:1517:17: error: conflicting types for ‘syscall_trace_leave’
 asmregparm void syscall_trace_leave(struct pt_regs *regs)
                 ^
In file included from /home/joker/linux_kernel/linux-2.6.32.1/arch/x86/include/asm/vm86.h:130:0,
                 from /home/joker/linux_kernel/linux-2.6.32.1/arch/x86/include/asm/processor.h:10,
                 from /home/joker/linux_kernel/linux-2.6.32.1/arch/x86/include/asm/thread_info.h:22,
                 from include/linux/thread_info.h:56,
                 from include/linux/preempt.h:9,
                 from include/linux/spinlock.h:50,
                 from include/linux/seqlock.h:29,
                 from include/linux/time.h:8,
                 from include/linux/timex.h:56,
                 from include/linux/sched.h:56,
                 from arch/x86/kernel/ptrace.c:11:
/home/joker/linux_kernel/linux-2.6.32.1/arch/x86/include/asm/ptrace.h:146:13: note: previous declaration of ‘syscall_trace_leave’ was here
 extern void syscall_trace_leave(struct pt_regs *);
             ^
make[2]: *** [arch/x86/kernel/ptrace.o] 错误 1
make[1]: *** [arch/x86/kernel] 错误 2
make: *** [arch/x86] 错误 2
```

解决方案：
**两处修改：**
`/linux-kernel/linux-2.6.32.1/arch/x86/include/asm$ vim ptrace.h`
[![](http://i2.muimg.com/567571/6500043e055b4e05.png)](http://i2.muimg.com/567571/6500043e055b4e05.png)

```
#include <linux/init.h>
+#include <linux/linkage.h>

 struct cpuinfo_x86;
 struct task_struct;
@@ -142,8 +143,8 @@
 			 int error_code, int si_code);
 void signal_fault(struct pt_regs *regs, void __user *frame, char *where);

-extern long syscall_trace_enter(struct pt_regs *);
-extern void syscall_trace_leave(struct pt_regs *);
+extern asmregparm long syscall_trace_enter(struct pt_regs *);
+extern asmregparm void syscall_trace_leave(struct pt_regs *);
```

#### gcc: error: elf_i386: 没有那个文件或目录

```
错误:
	gcc: error: elf_i386: 没有那个文件或目录
gcc: error: unrecognized command line option ‘-m’
```

**解决方案：**
`beswing@swing:~/linux-kernel/linux-2.6.32.1$ vim arch/x86/vdso/Makefile`
[![](http://i1.piimg.com/567571/67130a87d6f0cc69.png)](http://i1.piimg.com/567571/67130a87d6f0cc69.png)
两处修改

```c
#VDSO_LDFLAGS_vdso.lds = -m elf_x86_64 -Wl,-soname=linux-vdso.so.1 \
                        -Wl,-z,max-page-size=4096 -Wl,-z,common-page-size=4096
VDSO_LDFLAGS_vdso.lds = -m64 -Wl,-soname=linux-vdso.so.1 \
                        -Wl,-z,max-page-size=4096 -Wl,-z,common-page-size=4096
```

以及

```c
# VDSO_LDFLAGS_vdso32.lds = -m elf_i386 -Wl,-soname=linux-gate.so.1
VDSO_LDFLAGS_vdso32.lds = -m32 -Wl,-soname=linux-gate.so.1
```

#### drivers/net/igbvf/igbvf.h:128:15: error: duplicate member ‘page’

```
错误:
drivers/net/igbvf/igbvf.h:128:15: error: duplicate member ‘page’
  struct page *page;
               ^
make[3]: *** [drivers/net/igbvf/ethtool.o] 错误 1
make[2]: *** [drivers/net/igbvf] 错误 2
make[1]: *** [drivers/net] 错误 2
make: *** [drivers] 错误 2
```

修改名字重复即可，路径在`beswing@swing:~/linux-kernel/linux-2.6.32.1$ vim ./drivers/net/igbvf/igbvf.h`
[![](http://i1.piimg.com/567571/d34539954f6c015b.png)](http://i1.piimg.com/567571/d34539954f6c015b.png)

## 创建文件系统

```bash
$ cd ~/linux-kernel/linux-2.6.32.1/linux-2.6.32.1/arch/i386/boot
$ mkinitramfs -o initrd.img-2.6.23.1
```

## 使用qemu运行编译好的内核

```bash
$ qemu-system-i386 -kernel arch/i386/boot/bzImage -initrd arch/i386/boot/initrd.img-2.6.32.1  -m 512M
```

## 使用qemu运行内核(使用qemu官网提供的文件系统)

```bash
$ wget http://wiki.qemu.org/download/linux-0.2.img.bz2 -O linux-0.2.img.bz2
$ bunzip2 -d linux-0.2.img.bz2
$ qemu-system-i386 -kernel arch/i386/boot/bzImage -hda linux-0.2.img -append "root=/dev/sda"
```

## gdb调试内核

```bash
$ qemu-system-i386 -S -kernel arch/i386/boot/bzImage -hda linux-0.2.img -append "root=/dev/sda"
$ Ctrl+Alt+2即切换到QEMU工作台下
$ Ctrl+Alt+G切换出QEMU工作台
qemu $ gdbserver tcp::1234
$ gdb vmlinux
gdb $ target remote localhost:1234
$ c
```

​

EOFCHECKSUM_OK
