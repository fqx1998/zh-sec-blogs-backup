---
title: 把 ROP 全都防出去：启用阴影栈
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2025/10/28/shstk
published_at: '2025-10-28'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- pwn
- ROP
- tricks
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:eb46f0cbde0f9f4aac443fef2cc54f1255344793039db4c2f6374c2fcc75c662
---

> **原文标题**：把 ROP 全都防出去：启用阴影栈
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2025/10/28/shstk>
> **发布日期**：2025-10-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 引入

我们在这几年的题目里常常看见题目给的ELF里出现大量的`endbr64`指令，
但是我们总是无视它，毕竟它从来不起作用。那么这个指令原先设计的用意是什么呢？
直接搜索，我们发现它和Intel CET强相关，这是Intel引入的一项安全措施，
旨在尽量减少ROP/COP/JOP攻击。具体来说， **IBT** 措施会让处理器每次在执行
`call`、`jmp`等操作时，检查要跳转的地址有没有出现`endbr*`指令，否则就引发段错误。
**SHSTK** 会在`call`时向阴影栈中也压入返回地址，并在返回时检查栈上的返回地址是否和阴影栈上的一致。

**IBT**: Indirect Branch Tracking, 间接分支追踪；
**SHSTK**: Shadow Stack, 阴影栈。

# 在 Linux 中启用 CET

现在的主线Linux已经支持CET了，但是开启需要大量的条件，具体可以看[这篇博客](https://h3xduck.github.io/cfi/2025/06/26/enabling-intel-cet.html)。
省流：

- 处理器支持：Intel 11代及以后；AMD 5000系以后 (AMD不支持IBT，只有SHSTK)
- 内核支持：Linux 5.18+ 支持IBT；Linux 6.6+ 支持SHSTK(用户态支持)
- 编译器支持：GCC 8.1+；Clang 11+
- 应用支持：需要编译时使用`-fcf-protection=full`编译
- 依赖库支持：所有依赖库必须使用以上旗标编译
- 运行时支持：通过在环境变量里设置`GLIBC_TUNABLES=glibc.cpu.hwcaps=SHSTK`通知LD启用CET

满足所有条件后，才能打开CET保护。

根据[Linux文档](https://docs.kernel.org/next/x86/shstk.html)，SHSTK通过`arch_prctl(ARCH_SHSTK_ENABLE, ARCH_SHSTK_SHSTK)`开启，
但是我们不能自己开启，否则系统调用返回时阴影栈开启了，却没有返回条目，就会直接崩溃。

# 测试 SHSTK

我的CPU是AMD CPU，只能测试SHSTK特性了。编写测试代码：

```iseeu
#include <stdlib.h>
#include <stdio.h>
#include <unistd.h>
static void hack() {
    puts("HIJACKED!!!");
    _exit(0);
}

int main(int argc, char **argv) {
    if (argc == 1) {
        puts("require a number");
        return 1;
    }
    register int num = atoi(argv[1]);
    long buf[1];
    for (register int i = 0; i < num; i++)
        buf[i] = (long)hack;
    return 0;
}
```

我们将其编译后，尝试运行查看结果：

![shstk](./images/01.webp)

可以看到SHSTK开启后直接阻止了ROP的执行。继续使用gdb尝试检查，就是在返回时崩溃的。

![crash](./images/02.webp)

同时查看journalctl可以看到报错记录，由 *near ret* 引发。

```iseeu
10月 29 00:24:07 aRchOG kernel: a.out[22715] control protection ip:5597371d321d sp:7ffe7746dc18 ssp:7f9a21ffffe8 error:1(near ret) in a.out[121d,5597371d3000+1000]
```

# 尝试绕过限制

有没有办法能绕过shstk的限制，执行rop呢？如果我们搜索call后的返回地址，发现它出现了两次，
另一个出现在阴影栈上。阅读Linux源码，可知它对用户态是只读，内核态可读写。

```iseeu
static unsigned long alloc_shstk(unsigned long addr, unsigned long size,
                                 unsigned long token_offset, bool set_res_tok)
{
        ...
        mapped_addr = do_mmap(NULL, addr, size, PROT_READ, flags,
                              VM_SHADOW_STACK | VM_WRITE, 0, &unused, NULL);
        ...
}
```

## 尝试直接写 rw 阴影栈

经过测试，这个阴影栈刚好出现在libc的低地址处，并且在`maps`文件上显示为`rw-`权限。
难道可以直接写？编写poc测试，可以看到直接崩溃了。

```iseeu
#include <stdlib.h>
#include <stdio.h>
#include <unistd.h>

int main(int argc, char **argv) {
    char buf[0x20];
    char *save = NULL;
    fgets(buf, 0x20, stdin);
    register long num = strtol(buf, &save, 0);
    if (save == buf) {
        puts("not a number");
        return 1;
    }
    *(long *)num = 0xdeadbeef;
    return 0;
}
```

![no write](./images/03.webp)

## 尝试先将阴影栈权限变更为 rw

那我们先用`mprotect`将阴影栈变更为`rw-`呢？也不行。

```iseeu
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <unistd.h>
#include <sys/mman.h>

int main(int argc, char **argv) {
    char buf[0x20];
    char *save = NULL;
    fgets(buf, 0x20, stdin);
    register long num = strtol(buf, &save, 0);
    if (save == buf) {
        puts("not a number");
        return 1;
    }
    long rc = mprotect((void *)num, 0x1000, PROT_READ | PROT_WRITE);
    assert(!rc);
    *(long *)num = 0xdeadbeef;
    return 0;
}
```

![still no write](./images/04.webp)

## 清除环境变量

最后再尝试一次，由于要想启用SHSTK，必须存在这个环境变量，那如果我们预先清除这个环境变量，
再次执行程序，会不会有变化呢？结果发现确实能关闭SHSTK。在SHSTK变成默认启用前，
恐怕这是唯一的绕过方式。（如果默认启用的话恐怕就无法关闭了）

```iseeu
#include <stdlib.h>
#include <stdio.h>
#include <unistd.h>
static void hack() {
    puts("HIJACKED!!!");
    _exit(0);
}

int main(int argc, char **argv) {
    if (argc == 1) {
        unsetenv("GLIBC_TUNABLES");
        execl("./a.out", "./a.out", "100");
    }
    register int num = atoi(argv[1]);
    long buf[1];
    for (register int i = 0; i < num; i++)
        buf[i] = (long)hack;
    return 0;
}
```

![bypass](./images/05.webp)

由于篇幅原因，没有展示代码正确性验证，实际上我自己测试过是正确的（例如修改只读段的权限，
没有崩溃），也可以自己测试示例代码。

# 参考

1. [How to enable Intel CET | h3xduck blog](https://h3xduck.github.io/cfi/2025/06/26/enabling-intel-cet.html)
2. [Control-flow Enforcement Technology (CET) Shadow Stack](https://docs.kernel.org/next/x86/shstk.html)
