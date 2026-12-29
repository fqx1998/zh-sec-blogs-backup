---
title: ArchLinux 2011.8 基于grub的硬盘安装简易指南
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/archlinux-2011-8-%E5%9F%BA%E4%BA%8Egrub%E7%9A%84%E7%A1%AC%E7%9B%98%E5%AE%89%E8%A3%85%E7%AE%80%E6%98%93%E6%8C%87%E5%8D%97
published_at: '2011-09-03'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- ArchLinux ISO 硬盘安装
summary: 本文论述在有grub的前提下，通过grub直接载入iso映像安装archlinux的先行步骤。 参考文献： Boot an iso via Grub2 GNU Grub2 mannual Arch-wiki
license: 版权归原作者所有
content_hash: sha256:a1de36cb24f673f43f63b32a147d9850acf9b4a3dd07e44d41154817c498b3a4
---

> **原文标题**：ArchLinux 2011.8 基于grub的硬盘安装简易指南
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/archlinux-2011-8-%E5%9F%BA%E4%BA%8Egrub%E7%9A%84%E7%A1%AC%E7%9B%98%E5%AE%89%E8%A3%85%E7%AE%80%E6%98%93%E6%8C%87%E5%8D%97>
> **发布日期**：2011-09-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文论述在有grub的前提下，通过grub直接载入iso映像安装archlinux的先行步骤。
参考文献：
[Boot an iso via Grub2](http://michael-prokop.at/blog/2009/05/25/boot-an-iso-via-grub2/)
[GNU Grub2 mannual](http://www.gnu.org/software/grub/manual/grub.html#Command_002dline-and-menu-entry-commands)
Arch-wiki

首先，找到通过grub的ls命令找到iso文件所在分区的名字，可以先ls显示所有分区，再对每一个分区执行ls以查看文件。
假设在ls (hd0,1)下有archlinux-2011.08.19-core-i686.iso，我们利用loopback来把iso映射为loop设备，以此引导系统
loopback loop (hd0,1)/archlinux-2011.08.19-core-i686.iso
linux    (loop)/arch/boot/i686/vmlinuz archisolabel=ARCH2011_08
initrd  (loop)/arch/boot/i686/archiso.img
boot
这时应该可以进入到arch的安装界面，然后它会提示找不到安装介质waiting for device，我们要再做一次映射：
（以下摘自archwiki )

> 注意这里增加了参数archisolabel=archiso，archisolabel参数用于指定在引导安装环境时所选安装源的标签（label）
> 若是用2011.08的ISO，在启动过程中会查找/dev/disk/by-label/archiso文件，如果找不到（因为使用的硬盘ISO方式），会得到一个shell，通过这个shell可以手动使用losetup将ISO挂到某个loop设备上，最后将这个loop设备ln到/dev/disk/by-label/archiso。
> 注意这里的archiso即grub引导时内核参数archisolabel的值，如果在grub引导内核时未指定参数，那么这里将无法读取到光盘镜像。
> #mkdir /win
> #mkdir -p /dev/disk/by-label
> #mount -r -t ntfs /dev/sda1 /win
> #modprobe loop
> #losetup /dev/loop6 /win/archlinux-2011.08-core-i686.iso
> #ln -s /dev/loop6 /dev/disk/by-label/ARCH2011_08
> #exit
> 注意：这句#mount -r -t ntfs /dev/sda1 /win中的ntfs,如果你用到的分区是fat32格式，请将其改为vfat。
> 使用exit(Ctrl-D)退出shell，就可以进入安装环境，剩下的安装过程基本同光盘安装一样，可以参考[正式的安装向导](https://wiki.archlinux.org/index.php?title=%E6%AD%A3%E5%BC%8F%E7%9A%84%E5%AE%89%E8%A3%85%E5%90%91%E5%AF%BC&action=edit&redlink=1)。

（假设你的iso文件在/dev/sda1下）
注意！：archlinux硬盘安装中对硬盘分区更改时请注意源grub所在分区，如果中途安装重启时如果arch的grub还没有写入系统将会面临没有引导项的窘境，此时进入的grub rescure中是无法使用loopback命令的，也就是这时你无法从硬盘载入ISO！
所以如果更改/删除原grub分区时要保证arch的grub在下一次引导系统之前写入磁盘

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/archlinux-2011-8-%e5%9f%ba%e4%ba%8egrub%e7%9a%84%e7%a1%ac%e7%9b%98%e5%ae%89%e8%a3%85%e7%ae%80%e6%98%93%e6%8c%87%e5%8d%97/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/archlinux-2011-8-%e5%9f%ba%e4%ba%8egrub%e7%9a%84%e7%a1%ac%e7%9b%98%e5%ae%89%e8%a3%85%e7%ae%80%e6%98%93%e6%8c%87%e5%8d%97/?share=facebook "Click to share on Facebook")
