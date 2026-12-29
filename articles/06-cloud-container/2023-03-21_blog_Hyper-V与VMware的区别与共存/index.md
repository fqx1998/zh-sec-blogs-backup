---
title: Hyper-V与VMware的区别与共存
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/03/hyper-v%E4%B8%8Evmware%E7%9A%84%E5%8C%BA%E5%88%AB%E4%B8%8E%E5%85%B1%E5%AD%98
published_at: '2023-03-21'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Linux
- docker
- windows
- wsl
- 工具
- 渗透
summary: Hyper-V Hyper-V，代号Viridian，旧称Windows Server Virtualizat…
license: 版权归原作者所有
content_hash: sha256:0be529e032d681bc65b3be1b766348fe16da9aade3d359aacef76d40f74b9344
---

> **原文标题**：Hyper-V与VMware的区别与共存
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/03/hyper-v%E4%B8%8Evmware%E7%9A%84%E5%8C%BA%E5%88%AB%E4%B8%8E%E5%85%B1%E5%AD%98>
> **发布日期**：2023-03-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Hyper-V

Hyper-V，代号Viridian，旧称Windows Server Virtualization，是Microsoft的本地虚拟机管理程序，它可以在运行x86-64位的Windows上创建虚拟机。从Windows 8开始，Hyper-V取代Windows Virtual PC作为Windows客户端版本的硬件虚拟化组件。可以配置运行Hyper-V的服务器计算机能够将单个虚拟机公开到一个或多个网络。Hyper-V是与Windows Server 2008一起首次发布，自Windows Server 2012和Windows 8以来一直无需额外付费。独立的Windows Hyper-V Server是免费的，但仅具有命令行接口。

> 省流：Hyper-V是微软自己系统的虚拟化工具

### VMware

> Vmware是一家提供云计算和硬件虚拟化的软件和服务的公司。

**下列的Vmware部分代指Vmware Workstation**
VMware Workstation是VMware公司销售的商业软件产品之一。该工作站软件包含一个用于英特尔x86兼容电脑的虚拟机套装，其允许用户同时创建和运行多个x86虚拟机。每个虚拟机可以运行其安装的操作系统，如（但不限于）Windows、Linux、BSD变生版本。用简单术语来描述就是，VMware Workstation允许一台真实的电脑在一个操作系统中同时开启并运行数个操作系统，其它VMware产品帮助在多个宿主电脑之间管理或移植VMware虚拟机。免费版本为VMware Workstation Player。
VMware Fusion是VMware针对Mac电脑推出的一款虚拟机软件。

> 省流：Vmware是针对商业化使用的虚拟化软件

### Hyper-V VS VMware

#### Hyper-V的优势

1. Windows 8及以上专业版自带，无需下载安装即可免费使用（开箱即用）
2. 虚拟磁盘采用的是vhd/vhdx格式，可以直接挂载到Windows上读取文件（假如是Linux的话还是不可以的）
3. 动态资源调度，可以动态调度内存和CPU，自动分配资源。
4. 挂起速度快，检查点效率较高

#### VMware的优势

1. 可以动态调整窗口大小（需要安装open-vm-tools）
2. 可以宿主机和虚拟机复制粘贴文件
3. 可以直通USB设备（U盘、网卡、蓝牙之类的）
4. 可以通过vmware-tools调用GPU，DirectX11及以上版本可以调用主机显卡（Vulkan在VMware Workstation 17是支持的）
5. 支持更多操作系统，可以一键安装

### Hyper-V和VMware结构区别

借用知乎老哥的一张图
[![](./images/01.webp)](/wp-content/uploads/2023/03/wp_editor_md_489530cdda7a5a536ae19bbffbb58073.jpg)

> 省流1：开了Hyper-V的Windows实际上的相当于是运行在Hyper-V中的虚拟化Windows，即Type1中的GuestOS VM。
> 省流2：使用VMware是在系统层上跑的虚拟化软件，实际上相当于Type2中的Hypervisor

所以开了Hyper-V后，Windows性能会有一定降低，而Vmware是运行在Host OS（宿主机系统）上的一个虚拟化软件，效率相对来说更高
（经过更新优化，现在Hyper-V性能降低感知不明显）

由于兼容性问题，两个Hypervisor层是不能共存的，这也就造成了Hyper-V系统和VMware不能同时使用。
于是VMware想了个招，将自己套在了Hyper-V中，再使用里面的资源虚拟化，这样就解决了Hyper-V和VMware共存的问题了。
(从Vmware15开始官方就解决了共存问题)
结构类似下图
[![](./images/02.webp)](/wp-content/uploads/2023/03/wp_editor_md_e103a03f4815196b34801d1082d5ac46.jpg)

由于现在Windows很多方便的功能如WSL（Linux 的 Windows 子系统），WSA（Android 的 Windows 子系统），Docker on desktop都需要用到Hyper-V技术，这也就让VMware嵌套一层Hyper-V变得无可厚非

更加详细的可以看[Revercc’s Blog](https://www.cnblogs.com/revercc/p/16982107.html)的内容
[![](./images/03.webp)](/wp-content/uploads/2023/03/wp_editor_md_41c908ca4efb8a0cbf75797798018041.jpg)

### Hyper-V与VMware的共存

由于Hyper-V虚拟机再开启了Hyper-V的情况下，相对于VMware有更好的资源调度优势，运行需要高性能的应用时有一定优势，而VMware在用户界面、管理、体验上均优于Hyper-V，也成为平时使用的首选，可以经过设置在VMware和Hyper-V共享使用虚拟机
下列以Kali Linux为例
首先我们确保虚拟机的Secure Boot是关闭状态，并且磁盘格式为VHD格式，如果不是的话请用工具将其转化为VHD格式
[![](./images/04.webp)](/wp-content/uploads/2023/03/wp_editor_md_ae5975a0c0c7d722344a1ae5ea5b1e4c.jpg)
Hyper-V Manager里面既可以实现VHD格式和VHDX格式的相互转换
记住这边的Firmware框起来的设置，后面会有用的
[![](./images/05.webp)](/wp-content/uploads/2023/03/wp_editor_md_948e1e2e2c0c101118aa2f0072486a31.jpg)
在转换之后记得将虚拟机的磁盘修改为VHD格式
[![](./images/06.webp)](/wp-content/uploads/2023/03/wp_editor_md_1a847e1bf203d5914c04519e1301dc16.jpg)
在VMware新建虚拟机，并且选择挂载你刚刚转换的VHD磁盘
[![](./images/07.webp)](/wp-content/uploads/2023/03/wp_editor_md_f14db6899fac5ed9b1b8ad3c48af274f.jpg)
[![](./images/08.webp)](/wp-content/uploads/2023/03/wp_editor_md_3dc7eafba9270be28d6a207cea2ad91e.jpg)
Version和Firmware Type要选对应的那个
如果是BIOS启动的话应该可以直接使用了，但是如果是UEFI要进行其他的设置
开机按F2进入Boot Manager
[![](./images/09.webp)](/wp-content/uploads/2023/03/wp_editor_md_72de874d163ef570967803430b39a658.jpg)
Enter setup->Configure boot options->Add boot option->选择你的磁盘和文件（找回上面你Hyper-V的图，一般为第一个）
[![](./images/10.webp)](/wp-content/uploads/2023/03/wp_editor_md_9232c34f44c5674237518a89411a231f.jpg)
[![](./images/11.webp)](/wp-content/uploads/2023/03/wp_editor_md_608d14b50a996a74210efc36426f1468.jpg)
找到你的EFI文件并且选择Commit changes and exit
再进入Configure boot options->Change boot order修改启动顺序，保存重启即可

然后两边都可以进入系统，两边都能正常使用了
在进入VMware后记得安装相关vmware-tools才能使用自动调节分辨率，调用GPU等一些相关功能

```bash
sudo apt update
sudo apt install open-vm-tools -y
```

开始快乐使用VMware的各种功能而又可以充分利用Hyper-V的高性能咯
