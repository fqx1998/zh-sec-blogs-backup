---
title: D-Link Firmware
author: k0rian
blog_name: k0rian's blog
blog_url: https://k0rian.github.io/
source_url: https://k0rian.github.io/posts/dlink-en.html
published_at: '2024-12-26'
archived_at: '2027-01-01'
category: 14-hardware-iot-ics
tags:
- firmware pwn
summary: 'D-Link Firmware:DIR-2640_REVA_FIRMWARE_1.11B02 After extracting the firmware using binwalk, drag prog.cgi into IDA
  for analysis: In the sub_481FC8 function, we...'
license: 版权归原作者所有
content_hash: sha256:5e6ae918026c92d26d36c9f6b9ae4525fb8fe0c07e10ad005077d290733598aa
---

> **原文标题**：D-Link Firmware
> **作者 / 博客**：k0rian（[k0rian's blog](https://k0rian.github.io/)）
> **原文链接**：<https://k0rian.github.io/posts/dlink-en.html>
> **发布日期**：2024-12-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## D-Link Firmware:

DIR-2640_REVA_FIRMWARE_1.11B02

#### After extracting the firmware using binwalk, drag `prog.cgi` into IDA for analysis:

![image](./images/01.webp)

In the `sub_481FC8` function, we can see a variable `count` controlling the number of iterations of a `for` loop. Within the loop, the `strcpy` function is used to copy `haystack` into `ptr`. However, since `count` is not validated, if `count` is sufficiently large, it can cause a heap overflow.

#### Checksec Analysis:

![image](./images/02.webp)

It turns out that no protections are enabled. First, let’s test it under QEMU in user mode. Run `prog.cgi`:

![image](./images/03.webp)

It seems some devices are not mounted, so let’s first start a `chroot` container and run `rcS`:

```bash
chroot . ./qemu-mipsel-static ./bin/ash
cd /etc/init.d && ./rcS
```

![image](./images/04.webp)

Although there are some issues, some disks are successfully mounted. Now let’s try running `prog.cgi` again:

![image](./images/05.webp)

It throws an error. After debugging, we found that the program exits at the `sub_42D2DC` function. This function is a registry function that triggers an `ioctl` error when calling the `trace` function. Therefore, we patched it, successfully entering the main loop:

![image](./images/06.webp)

Later, we discovered that this program does not communicate over the network but instead uses the `getenv` function to interact with the web application via environment variables. Despite various attempts, the author could not successfully launch the entire web application, so another approach was needed.

## How to Make the Program Crash:

The vulnerable code is as follows:

```c
ptr = malloc(0xFFF0u);
if ( ptr )
{
    memset(ptr, 0, 2184 * v45);
    Count = webGetCount(a1, "/SetScheduleSettings/ScheduleInfoLists#");
    if ( !Count )
        Count = 0;
    for ( i = 0; i < Count; ++i )
    {
        memset(v50, 0, sizeof(v50));
        snprintf(v50, 0x200u, "/SetScheduleSettings/ScheduleInfoLists:%d/%s", i, "ScheduleName");
        haystack = (char *)webGetVarString(a1, (int)v50);
        if ( !haystack )
        {
            v26 = '\v';
            goto LABEL_87;
        }
        if ( !*haystack )
        {
            sub_4812CC(v45);
            goto LABEL_78;
        }
        strcpy((char *)ptr + 0x888 * i + 4, haystack);
        ...
    }
    ...
}
```

To trigger the loop and reach `strcpy`, two conditions must be satisfied:

1. `webGetVarString` must return a valid value.
2. `*haystack` must not be empty.

Once these two conditions are met, the `strcpy` function will be called within the loop, copying up to `0x888` bytes from `haystack` into `ptr`. To keep the loop running, observe the following part of the code:

```c
memset(v50, 0, sizeof(v50));
snprintf(v50, 0x200u, "/SetScheduleSettings/ScheduleInfoLists:%d/ScheduleInfo#", i);
v46 = webGetCount(a1, v50);
if ( strstr(haystack, "-UH1xLTJa7O") )
{
    v37 = 0;
    v52[0] = ++v36 + 1;
    v35 = 1;
    strncpy((char *)&v52[761 * v36 + 2], haystack, 0x10u);
    v52[761 * v36 + 1] = 0;
}
else
{
    v35 = 0;
}
if ( v46 ){
    ...
}
...
```

To simplify the model, set `v46` to 0 so the `if` branch is skipped. After entering `else`, the program will proceed to the next iteration of the loop, achieving our objective.

## Debugging Method:

Copy `qemu-mipsel-static` to the root directory of the firmware. Start the `chroot` container and run the following commands:

```bash
cp /usr/bin/qemu-mipsel-static .
chroot . ./qemu-mipsel-static ./bin/ash
cd /etc/init.d && ./rcS
cd / && ./qemu-mipsel-static -g 1234 ./bin/prog.cgi
```

In another terminal, start `gdb-multiarch`:

```bash
gdb-multiarch
# Note: The author used the pwndbg plugin for GDB, but gef should also work.
pwndbg> set architecture mips
pwndbg> file ./bin/prog.cgi
pwndbg> target remote localhost:1234
# Then set a breakpoint inside the main function.
```

## Hooking into the `sub_481FC8` Function:

Write a `main_hook.so` library to hook into the `sub_481FC8` function using `libc_start_main`. Provide an arbitrary input, setting `count` to 64. Below is `seeds.bin`:

```txt
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
```

The I/O hook function is as follows:

![image](./images/07.webp)

With 64 uppercase ‘A’s, set `LD_PRELOAD` to `main_hook.so` and run the following command:

```bash
chroot . ./qemu-mipsel-static -L . -E LD_PRELOAD=/lib/libdl.so.0:./stack_hook.so -g 1234 ./bin/prog-cgi seeds.bin > log.txt
```

Debug further, and notice a segmentation fault:

![image](./images/08.webp)

Upon inspection, it turns out the `haystack` string overwrote the `ptr` below it, causing an error when dereferencing `ptr`. In short, this is a buffer overflow that allows arbitrary write primitives.

The stack structure is as follows:

![image](./images/09.png)
