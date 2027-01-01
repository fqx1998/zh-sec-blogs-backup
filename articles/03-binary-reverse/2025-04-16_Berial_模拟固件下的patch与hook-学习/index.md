---
title: 《模拟固件下的patch与hook》学习
author: Berial
blog_name: Berial's Blog
blog_url: https://berial.cn/
source_url: https://berial.cn/posts/%E6%A8%A1%E6%8B%9F%E5%9B%BA%E4%BB%B6%E4%B8%8B%E7%9A%84patch%E4%B8%8Ehook%E5%AD%A6%E4%B9%A0.html
published_at: '2025-04-16'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- Hexo Theme Redefine
- IOT
- 其他
summary: Berial's Blog Of Pwn.
license: 版权归原作者所有
content_hash: sha256:f5324a65603d235f9793d20f6498aca73e9bef50c309aae4c221c8274b16b30b
---

> **原文标题**：《模拟固件下的patch与hook》学习
> **作者 / 博客**：Berial（[Berial's Blog](https://berial.cn/)）
> **原文链接**：<https://berial.cn/posts/%E6%A8%A1%E6%8B%9F%E5%9B%BA%E4%BB%B6%E4%B8%8B%E7%9A%84patch%E4%B8%8Ehook%E5%AD%A6%E4%B9%A0.html>
> **发布日期**：2025-04-16 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

在之前的固件模拟中我遇到了各种各样的问题，大多都是通过patch的方法去解决，知道hook的办法却一直没有用过，正好刷到了[模拟启动ASUS华硕路由器的http服务 - IOTsec-Zone](https://www.iotsec-zone.com/article/304)这篇文章，之前我复现华硕的漏洞时也是没有成功模拟，发现这篇文章利用了hook的办法，并且引用了《模拟固件下的patch与hook》，是同一作者写的，所以准备学习一下这两篇文章，本文主要学习hook方法，下篇文章学习华硕的固件模拟。

由于原文中只给了某些示例和演示过程，而我又没怎么接触过hook，所以示例用的还是原文中的示例，我主要补充一些详细的知识点。

# 引入LD_PRELOAD

## LD_PRELOAD实现注入的原理

`LD_PRELOAD`是linux系统中的一个环境变量，可以指定优先加载某个动态库。当主程序中有相同的符号出现在不同的动态库中，会使用优先加载的动态库中的符号。

根据这个原理，如果要被`hook`的函数在动态库`a`中，那么可以重载一个相同定义的函数并把它编译成动态库`b`，并使用`LD_PRELOAD`执行优先加载动态库`b`。当启动主程序的时候，主程序会调用动态库`b`中的函数。

通过这个环境变量，我们可以在主程序和其动态链接库的中间加载别的动态链接库，去覆盖正常的函数库。

默认linux的动态库链接顺序：`LD_PRELOAD --> LD_LIBRARY_PATH --> /lib --> /usr/lib`；

## 示例

该例子是利用`strncmp`对比密码是否正确

```iseeu
// gcc -g test1.c -o test1
#include <stdio.h>
#include <string.h>
#include <unistd.h>

void init(){
    setbuf(stdin,NULL);
    setbuf(stdout,NULL);
    setbuf(stderr,NULL);
}
int main(){
    init();
    char* password = "berial";
    char buffer[0x10] = "";
    printf("plz input your password!\n");
    read(0,buffer,0x10);
    printf("Your input is %s",buffer);
    if (!strncmp(password,buffer,strlen(buffer)-1)){    		// strlen(buffer)-1 去掉最后的\n
       printf("\033[0;32;32mYour password is Correct!\n\033[m");
    } else {
        printf("\033[0;32;31mYour password is Wrong!\n\033[m");
    }
    return 0;
}
```

![image-20250416203725567](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416203725567.png)

image-20250416203725567

接着我们自己编写编译一个`hook.so`，并且使用`LD_PRELOAD`加载该动态链接库：

```iseeu
// gcc -g -shared -fPIC hook.c -o hook.so
#include <stdlib.h>
#include <stdio.h>

int strncmp(const char *__s1, const char *__s2, size_t __n){
    // Dynamic Link Library have't main fucntion
    // We want to hook strncmp
    // int strncmp(const char *__s1, const char *__s2, size_t __n)
    if(getenv("LD_PRELOAD") != NULL){
        printf("\033[0;32;32mSuccess hook strncmp\n\033[m");
        unsetenv("LD_PRELOAD");         			// 必须清除LD_PRELOAD环境变量，否则会陷入hook的死循环。
    } else {
        printf("\033[0;32;31mFail to hook strncmp!\n\033[m");
    }
    return 0;                       				// return 0
}
```

![image-20250416204207958](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416204207958.png)

image-20250416204207958

此时，无论我们输入什么都会显示密码正确，使用gdb动态调试看下

![image-20250416205145453](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416205145453.png)

image-20250416205145453

步进到`strncmp`函数

![image-20250416205225285](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416205225285.png)

image-20250416205225285

确实是我们写的`strncmp`。

## 注

`LD_PRELOAD=$PWD/hook.so ./test1`等同于：

```iseeu
export LD_PRELOAD=$PWD/hook.so
./test1
```

# Topic.1（Hack In The Box Amsterdam: Bin 100）

[题目下载链接](https://github.com/ctfs/write-ups-2014/blob/master/hack-in-the-box-amsterdam-2014/bin-100/hitb-bin100.elf)

以2014年的Hack In The Box Amsterdam: Bin 100逆向题作为小菜，hook方法之一的LD_PRELOAD开始在本题中崭露头角：

![image-20250416211056723](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416211056723.png)

image-20250416211056723

程序一直打印英文句子，并且大小写是混乱的，我们用IDA来分析

![image-20250416211332503](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416211332503.png)

image-20250416211332503

原本是正常的，那么就说明有流程对字母会有大小写的转换

我把程序分为两部分，一部分打印英文句子，另一部分打印flag

![image-20250416212053083](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416212053083.png)

image-20250416212053083

![image-20250416212131472](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416212131472.png)

image-20250416212131472

根据第一部分，我们需要v19在最后循环结束的值，这也是为什么这个不能直接nop掉sleep的原因，但sleep(1)在循环多次后耗费的时间又很长，并且调用sleep的最终目的是为了v6的增加而非真的要等待1s；所以我们可以利用`LD_PRELOAD`的预先加载功能达到`hook`这两个函数的目的；

而我们的目的就是每次v6自增1，所以修改`sleep`函数和`time`函数

```iseeu
// 编译命令：gcc -shared -fPIC hook_time.c -o hook_time.so
static int t = 0;		// t变量也就是v6,该值可以为任意值，因为重点在于时间差（v6 - v18）而非某个时刻

void sleep(int sec) {
    t += sec;			// count = count + sec
}						// 每循环一次，count加1

int time() {
    return t;
}
// 源码的srand(0xDEFACED - v18 + v6);中的v6 - v18表示程序已经启动的时间。
```

printf到最终在屏幕显示所耗费的时间不会拖延程序执行代码的时间，就算是程序在短时间内打印出大量数据，则打印出某一数据时该printf肯定早已完成执行（屏幕的显示与printf的执行并不同步）。

![image-20250416222832329](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416222832329.png)

image-20250416222832329

拿到flag了

# Topic.2 （Cisco RV160W固件模拟“qemu-system”）

[固件下载地址](https://download.csdn.net/download/The54No1/88269511)，该固件涉及的漏洞为CVE-2021-1291，本文主要是学习环境模拟，所以不分析漏洞，后面会发文章分析；

![image-20250416224025030](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416224025030.png)

image-20250416224025030

接着我们系统级模拟

本机：

net.sh：

```iseeu
sudo tunctl -t tap0 -u `whoami`  # 为了与 QEMU 虚拟机通信，添加一个虚拟网卡
sudo ifconfig tap0 10.10.10.1/24 # 为添加的虚拟网卡配置 IP 地址
```

run.sh：

```iseeu
#!/bin/sh
qemu-system-arm \
	-M vexpress-a9 \
	-kernel /home/lxxxt/qemu-images/arm/vmlinuz-3.2.0-4-vexpress \
	-initrd /home/lxxxt/qemu-images/arm/initrd.img-3.2.0-4-vexpress \
	-drive if=sd,file=/home/lxxxt/qemu-images/arm/debian_wheezy_armhf_standard.qcow2 \
	-append "root=/dev/mmcblk0p2 console=ttyAMA0" \
	-net nic -net tap,ifname=tap0,script=no,downscript=no -nographic
```

qemu虚拟机：

```iseeu
ifconfig eth0 10.10.10.2/24
```

文件系统用python传入即可

![image-20250416225139049](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416225139049.png)

image-20250416225139049

```iseeu
$ chmod -R 777 ./rootfs
$ mount -o bind /dev ./rootfs/dev && mount -t proc /proc ./rootfs/proc
$ chroot ./rootfs sh
```

该路由器的服务有`mini_httpd`提供，运行下试试

![image-20250416225814953](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416225814953.png)

image-20250416225814953

运行失败了，我们用ida去看下，根据报错字符串搜索

![image-20250416230330448](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416230330448.png)

image-20250416230330448

错误原因就是函数`setsockopt`在这是有关套接字的选项时由于参数不合法导致的函数返回值小于0，该函数返回值为1就行了。

首先安装编译arm的依赖

```iseeu
sudo apt install libncurses5-dev gcc-arm-linux-gnueabi build-essential synaptic gcc-aarch64-linux-gnu
```

gcc-arm-linux-gnueabi所采用的是glibc

![image-20250416232106181](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416232106181.png)

image-20250416232106181

而Cisco RV160W则采用的是eglibc

![image-20250416232238823](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416232238823.png)

image-20250416232238823

glibc与eglibc编译得到的可执行程序是相互兼容的；

`hook`代码：

```iseeu
// 编译命令：arm-linux-gnueabi-gcc -shared -fPIC hook.c -o hook.so
#include <sys/socket.h>

int setsockopt(int sockfd, int level, int optname, const void *optval, socklen_t optlen){
    return 1;
}
```

![image-20250416232539250](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416232539250.png)

image-20250416232539250

接着启动程序试试

![image-20250416232740517](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416232740517.png)

image-20250416232740517

成功启动了，但是403了，搜索下字符串

![image-20250416232851502](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416232851502.png)

image-20250416232851502

直接给nop了

![image-20250416234252344](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416234252344.png)

image-20250416234252344

nop之后发现界面不是很正常，回文件系统找原因

![image-20250416234414781](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250416234414781.png)

image-20250416234414781

发现了`.sh`和`.init`文件，回去执行init

![image-20250417000153821](https://berial123.oss-cn-beijing.aliyuncs.com/undefinedimage-20250417000153821.png)

image-20250417000153821

但我的界面还是有些问题，不知道是什么原因。
