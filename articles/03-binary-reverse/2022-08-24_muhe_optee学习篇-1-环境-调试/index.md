---
title: optee学习篇(1) 环境&调试
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2022/08/24/optee%E5%AD%A6%E4%B9%A0
published_at: '2022-08-24'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- optee
summary: 环境配置本篇主要是环境配置、调试、流程梳理
license: 版权归原作者所有
content_hash: sha256:597e50d06e3b91e4f62c3921d1fddffb97bb74d017c04c58be774d39a9afe4c2
---

> **原文标题**：optee学习篇(1) 环境&调试
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2022/08/24/optee%E5%AD%A6%E4%B9%A0>
> **发布日期**：2022-08-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 环境配置

本篇主要是环境配置、调试、流程梳理

### qemu_v8环境搭建

> <https://optee.readthedocs.io/en/latest/building/prerequisites.html>

```bash
$ repo init -u https://github.com/OP-TEE/manifest.git -m qemu_v8.xml
$ repo sync -c -j8
$ cd build
$ make toolchains
$ make run
```

同步下来的仓库如下

![image-20220822175933034](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220822175933034.png)

运行一下试试看:

![image-20220824161556316](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220824161556316.png)

需要指定版本跑的话 : `make -f qemu_v8.mk run-only`

> <https://optee.readthedocs.io/en/latest/debug/index.html>

这里以qemu-v8为例

```bash
cd build
make  DEBUG=1  -f qemu_v8.mk all
```

```bash
make DEBUG=1 -f qemu_v8.mk run-only
```

因为Makefile中启动的时候已经写了设置了 `-s -S`了 ，所以可以直接连接

![image-20220824163338069](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220824163338069.png)

![image-20220824163032421](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220824163032421.png)

可以从[这里](https://developer.arm.com/downloads/-/gnu-a)下载对应的gdb来用

装了`libncurses5-dev`还是找不到so的话，可以参考 <https://www.cnblogs.com/wanglouxiaozi/p/14987053.html>

`gdb-multiarch` 也可以，更好用

![image-20220824174332829](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220824174332829.png)

![image-20220824174546625](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220824174546625.png)

符号加载

```
bl1 --- /home/work/optee/trusted-firmware-a/build/qemu/debug/bl1/bl1.elf
bl2 ---  /home/work/optee/trusted-firmware-a/build/qemu/debug/bl2/bl2.elf
bl31 ---  /home/work/optee/trusted-firmware-a/build/qemu/debug/bl31/bl31.elf
bl32(teeOS)  ----  /home/work/optee/optee_os/out/arm/core/tee.elf
bl33(UEFI)  ---  /home/work/optee/edk2/Build/
```

![image-20220824175034184](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220824175034184.png)

### fvp可视化调试环境搭建

#### 代码获取

```bash
$ repo init -u https://github.com/OP-TEE/manifest.git -m fvp.xml
$ repo sync -j4 -c
Updating depot_tools...
```

#### 工具链

需要下载 `FVP_Base_RevC-2xAEMvA_11.18_16_Linux64.tgz`并解压到`optee-fvp`目录下

```bash
$ tar -zxvf ../FVP_Base_RevC-2xAEMvA_11.18_16_Linux64.tgz -C .
```

```bash
# work @ work-virtual-machine in ~/optee-fvp [23:34:36]
$ ls -al
total 72
drwxrwxr-x 18 work work 4096 Sep 22 23:32 .
drwx------ 70 work work 4096 Sep 22 23:34 ..
drwxrwxr-x 10 work work 4096 Sep 22 23:32 Base_RevC_AEMvA_pkg
drwxrwxr-x 12 work work 4096 Sep 22 23:26 build
drwxrwxr-x 14 work work 4096 Sep 22 23:26 buildroot
drwxrwxr-x 50 work work 4096 Sep 22 23:26 edk2
drwxrwxr-x  4 work work 4096 Sep 22 23:26 edk2-platforms
drwxrwxr-x 14 work work 4096 Sep 22 23:26 grub
drwxr-xr-x  3 work work 4096 Jun 16 10:34 license_terms
drwxrwxr-x 24 work work 4096 Sep 22 23:26 linux
drwxrwxr-x 14 work work 4096 Sep 22 23:26 mbedtls
drwxrwxr-x  5 work work 4096 Sep 22 23:26 ms-tpm-20-ref
drwxrwxr-x  9 work work 4096 Sep 22 23:26 optee_client
drwxrwxr-x 10 work work 4096 Sep 22 23:26 optee_examples
drwxrwxr-x 10 work work 4096 Sep 22 23:26 optee_os
drwxrwxr-x  7 work work 4096 Sep 22 23:26 optee_test
drwxrwxr-x  7 work work 4096 Sep 22 23:26 .repo
drwxrwxr-x 19 work work 4096 Sep 22 23:26 trusted-firmware-a
```

#### 编译

> 编译流程参考上面qemu_v8部分

```bash
# work @ work-virtual-machine in ~/optee-fvp [23:35:06]
$ cp -rf Base_RevC_AEMvA_pkg Foundation_Platformpkg # build toolchains的时候文件夹名需要改一下
$ cd build
$ make toolchains
$ make DEBUG=1 FVP_USE_BASE_PLAT=y  -f fvp.mk all
```

#### 开启调试

修改build/fvp.mk ，以便启动时进入调试模式

添加:

```
-I \
--iris-allow-remote\
```

```bash
################################################################################
# Run targets
################################################################################
# This target enforces updating root fs etc
run: all
        $(MAKE) run-only

ifeq ($(FVP_USE_BASE_PLAT),y)
FVP_ARGS ?= \
        -I \
        --iris-allow-remote\
        -C bp.ve_sysregs.exit_on_shutdown=1 \
        -C cache_state_modelled=0 \
        -C pctl.startup=0.0.0.0 \
        -C cluster0.NUM_CORES=4 \
```

#### 运行

```bash
cd build
make DEBUG=1 FVP_USE_BASE_PLAT=y  -f fvp.mk run-only
```

#### ARM Developer Studio连接

启动的时候需要license，注册个账号就行，先试用。

![image-20220924200021216](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20220924200021216.png)

启动之后，选择 : `File->New->Model Connection`

模型选择 : Base_RevC_AEMvA 和 `Base_RevC_AEMvA` 都没法直接调试，好像是模型没装好 :(

![image-20220924200407393](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20220924200407393.png)

点Finish之后，需要手动选择，连接本地的模型 `localhost 7100`

加载了bl31的符号，然后对入口下断:

```bash
b *EL3:0x0000000004003000

add-symbol-file /home/muhe/Study/optee-fvp/trusted-firmware-a/build/fvp/debug/bl31/bl31.elf
```

![image-20220924204537245](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20220924204537245.png)

芜湖 🛫️

## ARM 安全架构

> ARM v8 的文档

![image-20220825135100483](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220825135100483.png)

- 分三个异常等级
- 两个“世界”，non-secure 和 secure

`opteeos`跑在 `secure world`，`ta`在`secure world`的上层(`el0`); `linux`在`non-secure world`，`ca`在`el0`

`optee`项目中还有个``atf`，这个跑在`el3`。

> 该图来自[周贺贺老师的OPTEE系列](https://edu.csdn.net/lecturer/6964)课程中

![image-20220825135607360](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220825135607360.png)

## OPTEE 启动流程

这里我直接用了[周贺贺老师OPTEE系列课程中](https://edu.csdn.net/lecturer/6964)的图，我在对着代码分析的时候结合这个图感觉十分的清晰，有助于理解 :)

![image-20220901215718045](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20220901215718045.png)

先来看大概的启动流程

```bash
bl31_entrypoint (trusted-firmware-a/bl31/aarch64/bl31_entrypoint.S)
    bl31_main (trusted-firmware-a/bl31/bl31_main.c)
        runtime_svc_init (trusted-firmware-a/common/runtime_svc.c)
            opteed_setup (trusted-firmware-a/services/spd/opteed/opteed_main.c DECLARE_RT_SVC里定义)
                bl31_plat_get_next_image_ep_info(SECURE)
                opteed_init_optee_ep_state
                bl31_register_bl32_init(&opteed_init);

        bl32_init // 这个函数就是opteed_init，在上面注册的
            // 进入tee
            opteed_synchronous_sp_entry(optee_ctx);
                opteed_enter_sp(&optee_ctx->c_rt_ctx);
            // 出tee
    bl31_prepare_next_image_entry (进入uboot)
```

> 下断点的時候注意，切换到对应的阶段之后再去 file xxx 加载符号

```bash
file /home/work/optee/trusted-firmware-a/build/qemu/debug/bl1/bl1.elf
file /home/work/optee/trusted-firmware-a/build/qemu/debug/bl2/bl2.elf
file /home/work/optee/trusted-firmware-a/build/qemu/debug/bl31/bl31.elf
file /home/work/optee/optee_os/out/arm/core/tee.elf
```

比如下面要进入tee的时候

![ready_enter_tee](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/from_atf_to_tee.png)

加载符号之后:

![tee](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/tee.png)

### ads可视化流程梳理

> ads可视化调试记录

#### bl1

> add-symbol-file /home/muhe/Study/optee-fvp/trusted-firmware-a/build/fvp/debug/bl1/bl1.elf

#### bl2

> b *EL1S:0x0000000004022000

> add-symbol-file /home/muhe/Study/optee-fvp/trusted-firmware-a/build/fvp/debug/bl2/bl2.elf

#### bl31

> b *EL3:0x0000000004003000

> add-symbol-file /home/muhe/Study/optee-fvp/trusted-firmware-a/build/fvp/debug/bl31/bl31.elf

#### bl32

> b *EL1S:0x6000000
>
> add-symbol-file /home/muhe/Study/optee-fvp/optee_os/out/arm/core/tee.elf

UEFI 的符号加载比较特殊， 这个部分是相对地址， 并且很多模块是动态加载的， 断点下到加载UEFI的地址， 也就是BL31 跳转到BL33时的地址。 断下后，

commands下通过 cmd_load_symbols 加载， 执行前先要弄清楚几个参数

> /home/muhe/Study/optee-fvp/edk2/ArmPlatformPkg/Scripts/Ds5/cmd_load_symbols.py

```shell
def usage():
    print "-v,--verbose"
    print "-a,--all: Load all symbols"
    print "-l,--report=: Filename for the EDK2 report log"
    print "-m,--sysmem=(base,size): System Memory region"
    print "-f,--fv=(base,size): Firmware region"
    print "-r,--rom=(base,size): ROM region"
```

-m 参数在

> /home/muhe/Study/optee-fvp/edk2-platforms/Platform/ARM/VExpressPkg/ArmVExpress-FVP-AArch64.dsc

```c
# System Memory (2GB - 16MB of Trusted DRAM at the top of the 32bit address space)

gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000

gArmTokenSpaceGuid.PcdSystemMemorySize|0x7F000000
```

-f 参数在

> /home/muhe/Study/optee-fvp/edk2-platforms/Platform/ARM/VExpressPkg/ArmVExpress-FVP-AArch64.fdf

```c
[FD.FVP_AARCH64_EFI]

!ifdef ARM_FVP_RUN_NORFLASH

BaseAddress   = 0x08000000|gArmTokenSpaceGuid.PcdFdBaseAddress  # The base address of the Firmware in Flash0.

!else

BaseAddress   = 0x88000000|gArmTokenSpaceGuid.PcdFdBaseAddress  # UEFI in DRAM + 128MB.

!endif

Size          = 0x04000000|gArmTokenSpaceGuid.PcdFdSize         # The size in bytes of the device (64MiB).

ErasePolarity = 1
```

#### bl33

#### UEFI

> b *EL2N:0x88000000

断点触发后， 执行下面的命令加载符号。

```bash
source /home/muhe/Study/optee-fvp/edk2/ArmPlatformPkg/Scripts/Ds5/cmd_load_symbols.py  -a  -m (0x80000000, 0x7F000000)  -f (0x88000000, 0x04000000)
```

```bash
info files
Symbols from "/home/muhe/Study/optee-fvp/edk2-platforms/Build/ArmVExpress-FVP-AArch64/DEBUG_GCC49/AARCH64/ArmPlatformPkg/PrePi/PeiUniCore/DEBUG/ArmPlatformPrePiUniCore.dll".
Local exec file:
        "/home/muhe/Study/optee-fvp/edk2-platforms/Build/ArmVExpress-FVP-AArch64/DEBUG_GCC49/AARCH64/ArmPlatformPkg/PrePi/PeiUniCore/DEBUG/ArmPlatformPrePiUniCore.dll", file type ELF64.
        Entry point: EL2N:0x0000000088000800.
        EL2N:0x0000000088000800 - EL2N:0x0000000088018AD7 is .text
        EL2N:0x0000000088019000 - EL2N:0x000000008801916F is .data
```

DxeCore的加载这个脚本处理不了，还是要自己加载

```bash
add-symbol-file /home/muhe/Study/optee-fvp/edk2-platforms/Build/ArmVExpress-FVP-AArch64/DEBUG_GCC49/AARCH64/MdeModulePkg/Core/Dxe/DxeMain/DEBUG/DxeCore.dll 0x00fe3d3000
```

现在就正常了:

```bash
Symbols from "/home/muhe/Study/optee-fvp/edk2-platforms/Build/ArmVExpress-FVP-AArch64/DEBUG_GCC49/AARCH64/ArmPlatformPkg/PrePi/PeiUniCore/DEBUG/ArmPlatformPrePiUniCore.dll".
Local exec file:
        "/home/muhe/Study/optee-fvp/edk2-platforms/Build/ArmVExpress-FVP-AArch64/DEBUG_GCC49/AARCH64/ArmPlatformPkg/PrePi/PeiUniCore/DEBUG/ArmPlatformPrePiUniCore.dll", file type ELF64.
        Entry point: EL2N:0x0000000088000800.
        EL2N:0x0000000088000800 - EL2N:0x0000000088018AD7 is .text
        EL2N:0x0000000088019000 - EL2N:0x000000008801916F is .data
Symbols from "/home/muhe/Study/optee-fvp/edk2-platforms/Build/ArmVExpress-FVP-AArch64/DEBUG_GCC49/AARCH64/MdeModulePkg/Core/Dxe/DxeMain/DEBUG/DxeCore.dll".
Local exec file:
        "/home/muhe/Study/optee-fvp/edk2-platforms/Build/ArmVExpress-FVP-AArch64/DEBUG_GCC49/AARCH64/MdeModulePkg/Core/Dxe/DxeMain/DEBUG/DxeCore.dll", file type ELF64.
        Entry point: EL2N:0x00000000FE3D4000.
        EL2N:0x00000000FE3D4000 - EL2N:0x00000000FE41AEBF is .text
        EL2N:0x00000000FE41B000 - EL2N:0x00000000FE435860 is .data
```

#### GRUB

TODO，这部分一直没时间搞，先挂起了

#### Linux Kernel

> BL33是UEFl,其实UEFI 还会引导grub2, 这里grub2作为一个UEFl的driver(or 应用)被UEFl加载, grub执行完毕,引导linux时,其实linux 内核也打包作为一个UEFl的应用了,所以BL33的执行过程是, UEFI-＞ grub->linux内核的efi stub -＞ linux内核

加载符号，注意EL1N：0，因为内核主要运行在EL1N

```bash
add-symbol-file /home/muhe/Study/optee-fvp/linux/vmlinux EL1N:0
```

根据启动流程 :

```
__HEAD
        primary_entry
                __primary_switch
                        __enable_mmu
                        __primary_switched
                                设置异常向量表 // `adr_l       x8, vectors`
                                start_kernel()
```

我们可以对`__primary_switch` 下断，如果符号对不上，可以根据地址下断

```bash
# muhe @ muhe-NUC11PAHi5 in ~/Study/optee-fvp/linux on git:29aee39cf x [23:24:42]
$ cat System.map | grep "primary_switched"
ffff80000919032c t __primary_switched
```

![debug_linux_kernel](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/debug_linux_kernel.png)

#### JVM设置

修改ads的jvm，否则调试的时候容易oom影响体验

> <https://developer.arm.com/documentation/ka003567/latest>

```bash
# muhe @ muhe-NUC11PAHi5 in /usr/arm/developmentstudio-2022.1/sw/ide [20:20:40]
$ cat armds_ide.ini
-startup
plugins/org.eclipse.equinox.launcher_1.6.400.v20210924-0641.jar
--launcher.library
plugins/org.eclipse.equinox.launcher.gtk.linux.x86_64_1.2.400.v20211117-0650
-vm
../java/lib/server/libjvm.so
-vmargs
--add-opens=java.base/java.io=ALL-UNNAMED
--add-opens=java.base/sun.nio.ch=ALL-UNNAMED
--add-opens=java.base/java.lang=ALL-UNNAMED
--add-opens=java.base/java.util=ALL-UNNAMED
--add-opens=java.base/java.nio.charset=ALL-UNNAMED
--add-opens=java.base/java.nio=ALL-UNNAMED
--add-opens=java.base/java.lang.reflect=ALL-UNNAMED
-Dnashorn.args=--no-deprecation-warning
```

添加参数

```bash
-Xms4096m
-Xmx4096m
-Xmn256m
```

## 参考

<https://download.csdn.net/course/detail/37655>

<https://optee.readthedocs.io/en/latest/>

<https://armv8-ref.codingbelief.com/zh/>

<https://edu.csdn.net/lecturer/6964>
