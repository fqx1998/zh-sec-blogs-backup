---
title: 【WSL】WSL2-Ubuntu安装CUDA
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2022/04/%E3%80%90wsl%E3%80%91wsl2-ubuntu%E5%AE%89%E8%A3%85cuda
published_at: '2022-04-27'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
- Windows
- WSL
- 脚本
summary: 某一天，在摸鱼的时候被人拍了一下，叫我用Kali跑一下hashcat，因为hashcat可以调用CUDA（显卡…
license: 版权归原作者所有
content_hash: sha256:cff92388e829abb1897c5f82abc37230eee674f0c214c5b86346abcf2bee55c5
---

> **原文标题**：【WSL】WSL2-Ubuntu安装CUDA
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2022/04/%E3%80%90wsl%E3%80%91wsl2-ubuntu%E5%AE%89%E8%A3%85cuda>
> **发布日期**：2022-04-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

某一天，在摸鱼的时候被人拍了一下，叫我用Kali跑一下hashcat，因为hashcat可以调用CUDA（显卡）模块，加速爆破 虽然实际上，我的CPU跑起来也很快

![file](./images/01.png)

但是，既然来了就研究一下。但是我又不想装多系统，那么就该想想怎么在WSL里面调用CUDA了。

Update： 其实做到最后我又重新做了一遍。原因在于，我的linux核心其实不支持CUDA。 [GPU_CUDA_IN_WSL](https://docs.microsoft.com/en-us/windows/ai/directml/gpu-cuda-in-wsl) 在安装前，你需要确认一下你的内核版本，只有5.10.43.3以上的版本才是默认支持的

```bash
PS C:\Users\hz2016> wsl cat /proc/version
Linux version 5.10.16.3-microsoft-standard-WSL2 (oe-user@oe-host) (x86_64-msft-linux-gcc (GCC) 9.3.0, GNU ld (GNU Binutils) 2.34.0.20200220) #1 SMP Fri Apr 2 22:23:49 UTC 2021
```

你需要打开下面的功能，并且把内核更新到最新版

![file](./images/02.webp)

1. 安装Ubuntu的WSL版并换源

由于WSL版的Ubuntu不自带gcc，所以我们在安装CUDA前要自己装一个

```bash
apt-get install gcc -y
```

2. 安装CUDA for WSL-Ubuntu

[CUDA Toolkit官网下载](https://developer.nvidia.com/cuda-downloads) 我安装的十CUDA Toolkit 11.6版本，选择的是Runfile(可执行文件)安装 别问为什么，只要知道我翻车很多次就是了。

![file](./images/03.webp)

```bash
wget https://developer.download.nvidia.com/compute/cuda/11.6.2/local_installers/cuda_11.6.2_510.47.03_linux.run
sudo sh cuda_11.6.2_510.47.03_linux.run
```

千万别点进去Options的Drives，别问我为什么问就是我在来了一次

![file](./images/04.webp)

安装完成

```bash
===========
= Summary =
===========

Driver:   Not Selected
Toolkit:  Installed in /usr/local/cuda-11.6/

Please make sure that
 -   PATH includes /usr/local/cuda-11.6/bin
 -   LD_LIBRARY_PATH includes /usr/local/cuda-11.6/lib64, or, add /usr/local/cuda-11.6/lib64 to /etc/ld.so.conf and run ldconfig as root

To uninstall the CUDA Toolkit, run cuda-uninstaller in /usr/local/cuda-11.6/bin
***WARNING: Incomplete installation! This installation did not install the CUDA Driver. A driver of version at least 510.00 is required for CUDA 11.6 functionality to work.
To install the driver using this installer, run the following command, replacing with the name of this run file:
    sudo .run --silent --driver
```

3. 添加PATH路径

```bash
export PATH=/usr/local/cuda-11.6/bin${PATH:+:${PATH}}
export LD_LIBRARY_PATH=/usr/local/cuda-11.6/lib64${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}
```

4. 验证是否更新成功

```bash
root@hz2016-pc:~# nvcc -V
nvcc: NVIDIA (R) Cuda compiler driver
Copyright (c) 2005-2022 NVIDIA Corporation
Built on Tue_Mar__8_18:18:20_PST_2022
Cuda compilation tools, release 11.6, V11.6.124
Build cuda_11.6.r11.6/compiler.31057947_0
```

5. 更新你的显卡驱动

> A driver of version at least 510.00 is required for CUDA 11.6 functionality to work.

打开GPU-Z查看一下

![file](./images/05.webp)

发现自己是497.29版本的显卡驱动，于是更新一下

![file](./images/06.webp)

然后你就可以在你的WSL里面跑CUDA了~

6. 安装OpenCL相关(翻车)

```bash
apt-get install beignet clinfo
apt-get install beignet-dev
apt-cache search opencl
```

运行clinfo测试一下

```bash
root@hz2016-pc:~# clinfo
······
clCreateContextFromType(NULL, CL_DEVICE_TYPE_GPU)  No devices found in platform
clCreateContextFromType(NULL, CL_DEVICE_TYPE_ACCELERATOR)  No devices found in platform
clCreateContextFromType(NULL, CL_DEVICE_TYPE_CUSTOM)  No devices found in platform
······
```

还是找不到GPU，翻了下文档，还是我想多了

```bash
OpenGL-CUDA Interop is not yet supported. Applications relying on OpenGL will not work.
```

要用GPU跑[hashcat](https://github.com/hashcat/hashcat)还是去win版跑吧

![file](./images/07.webp)

实测GPU跑比CPU跑快130倍
