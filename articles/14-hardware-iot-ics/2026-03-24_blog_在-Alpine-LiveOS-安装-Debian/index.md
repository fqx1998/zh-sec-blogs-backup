---
title: 在 Alpine LiveOS 安装 Debian
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/install-debian-from-alpine-liveos
published_at: '2026-03-24'
archived_at: '2027-01-01'
category: 14-hardware-iot-ics
tags: []
summary: 前言:总有奇奇怪怪的需求需要手动安装系统的,本教程适用最低配置为512MBRAM+5G磁盘...随手记录的喵,适用于BIOS(MBR)启动模式Step1:进入AlpineLiveOS并安装基础软件包apkupdateapkaddpartede2fsprogsf2fs-toolscoreutilsnanoecho'htt...
license: 版权归原作者所有
content_hash: sha256:1007368e032f05052b2427d01bdcb7fb53ffcc04686c06a1de48ecb7fea4ce81
---

> **原文标题**：在 Alpine LiveOS 安装 Debian
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/install-debian-from-alpine-liveos>
> **发布日期**：2026-03-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前言: 总有奇奇怪怪的需求需要手动安装系统的, 本教程适用最低配置为 512MB RAM + 5G 磁盘... 随手记录的喵, 适用于BIOS(MBR)启动模式

Step 1: 进入 Alpine LiveOS 并安装基础软件包

```bash
apk update
apk add parted e2fsprogs f2fs-tools coreutils nano
```

```bash
echo 'http://dl-cdn.alpinelinux.org/alpine/edge/main
http://dl-cdn.alpinelinux.org/alpine/edge/community' | tee /etc/apk/repositories
```

```bash
apk update && apk upgrade
apk add debootstrap perl parted wget coreutils grub-bios btop lsblk cfdisk arch-install-scripts
```

Step 2: 分区 (GPT + BIOSBOOT) ...这里假设机器有20G磁盘, 如果是5G磁盘的极限环境, /boot 可以只分配 512MB

```bash
# 创建 GPT 分区表
parted /dev/vda mklabel gpt
# 1. BIOS Boot Partition (GRUB 必需)
parted /dev/vda mkpart primary 1MiB 2MiB
parted /dev/vda set 1 bios_grub on
# 2. /boot 分区 (2GB)
parted /dev/vda mkpart primary ext4 2MiB 2050MiB
# 3. / 根分区 (18.75GB ≈ 19200MiB)
# 2050 + 19200 = 21250
parted /dev/vda mkpart primary f2fs 2050MiB 21250MiB
```

```bash
mount -t f2fs -o compress_algorithm=zstd,compress_chksum,compress_cache,atgc,background_gc=sync,fsync_mode=posix /dev/vda3 /mnt
mkdir -p /mnt/boot
mount -t ext4 /dev/vda2 /mnt/boot
```

Step 3: 建立Debian系统

```bash
debootstrap --arch amd64 trixie /mnt http://ftp.hk.debian.org/debian
arch-chroot /mnt
apt install linux-image-amd64 grub-pc
apt install f2fs-tools
echo "root:password" | chpasswd
apt install openssh-server ifupdown2 bash bash-completion curl nano btop htop
echo 'PermitRootLogin yes' | tee /etc/ssh/sshd_config.d/01-PermitRootLogin.conf
```

Step 4: 设置基础系统信息 (这里记得需要 arch-chroot /mnt 哦)

```bash
blkid -s UUID -o value /dev/vda2
blkid -s UUID -o value /dev/vda3
```

需要记录一下获取到的UUID哦

```bash
# /etc/fstab: static file system information.
#
# Use 'blkid' to print the universally unique identifier for a
# device; this may be used with UUID= as a more robust way to name devices
# that works even if disks are added and removed. See fstab(5).
#
# <file system> <mount point>   <type>  <options>       <dump>  <pass>

# /dev/vda3 (LinuxRoot)
UUID=93e9d234-5e2f-49b8-9623-66ee9ab1f56e    /        f2fs rw,relatime,lazytime,nodiscard,background_gc=sync,fsync_mode=posix,compress_algorithm=zstd:6,compress_chksum,compress_cache,errors=continue 0 1

# /dev/vda2 (LinuxBoot)
UUID=68579c7c-b4a2-46e7-ae92-629ed7ef7c12    /boot    ext4 errors=remount-ro 0 2
```

然后就是安装 GRUB

PVE / 稍后需要启动测试的, 本喵建议这么设置:

```bash
# /etc/default/grub
GRUB_CMDLINE_LINUX="rootfstype=f2fs rootflags=compress_algorithm=zstd:6,compress_chksum,compress_cache,atgc console=tty0 console=ttyS0,115200 earlyprintk=tty0 consoleblank=0"
GRUB_TERMINAL="console serial"
GRUB_SERIAL_COMMAND="serial --speed=115200"
```

确认一切就绪后, 执行

```bash
grub-install /dev/vda
update-grub
```

网络设置...因为相对比较繁琐, 这里暂时不教咪

```bash
# /etc/systemd/network/10-eth0.link
[Match]
MACAddress=bc:24:11:d5:47:6a

[Link]
Name=eth0
```

Step 5: 解除文件系统挂载(这里需要先 exit 然后回到主系统Shell)

```bash
umount /mnt/boot
umount -l /mnt/
```

Step 6: QEMU启动测试 (如果你的机器不支持嵌套虚拟化, 需要去掉 -enable-kvm -cpu host 参数哦 )

```bash
apk add qemu-system-x86_64 qemu-img
qemu-system-x86_64 -m 384 -enable-kvm -cpu host -drive file=/dev/vda,format=raw,if=virtio -netdev user,id=net0 -device virtio-net-pci,netdev=net0,mac=bc:24:11:d5:47:6a -nographic
```

Step 7: 确认一切无误后。。。重启

题外话:

```bash
小内存机器在AlpineLiveOS编辑(如果生成initramfs出现Killed):
/etc/initramfs-tools/initramfs.conf
MODULES=dep
COMPRESS=zstd
COMPRESSLEVEL=19

/etc/initramfs-tools/modules
f2fs
ext4
crc32
crc32c_generic
virtio
virtio_pci
virtio_blk
virtio_scsi
```
