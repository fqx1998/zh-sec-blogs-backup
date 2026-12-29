---
title: Ubuntu 下 LVM 使用笔记
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/34ad1f97
published_at: '2023-08-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Ubuntu
- Linux
- LVM
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文是 Ubuntu 系统下 LVM 的使用笔记，记录了从查看磁盘布局、创建物理卷（PV）、卷组（VG）、逻辑卷（LV），到创建 XFS 文件系统、设置挂载点、配置开机自挂载的完整步骤，附具体操作命令。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:0619199a4b3219c32ce983594213d8ef0e6ac1930831046954e59dab3d9b3acb
---

> **原文标题**：Ubuntu 下 LVM 使用笔记
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/34ad1f97>
> **发布日期**：2023-08-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

查看现有磁盘布局

```bash
sudo fdisk -l | grep -i /dev/sd
```

创建物理卷 PV（Physical Volume）

```bash
sudo pvcreate /dev/nvme0n1 /dev/nvme1n1
```

创建卷组 VG（Volume Group）

```bash
sudo vgcreate vg0 /dev/nvme0n1 /dev/nvme1n1
```

将 VG 分配到一个 LV（Logical Volume）

```bash
# 分配整个 VG [VG|PVS|FREE]
sudo lvcreate -l 100%VG -n lv_data vg0

# 分配剩余的 VG
sudo lvcreate -l 100%FREE -n lv_data vg0

# 指定大小
sudo lvcreate --size 100g -n lv_data vg0
```

创建 XFS 文件系统

```bash
sudo mkfs -t xfs /dev/vg0/lv_data
```

创建 /data 挂载点目录

```bash
sudo mkdir /data
```

将 LV 挂载到 /data

```bash
sudo mount /dev/vg0/lv_data /data
```

查看 LV 的 UUID

```bash
lsblk -f
```

配置开机自挂载

```bash
#用查找到的 UUID 替换到下面的文本中，然后追加到 /etc/fstab 文件
UUID=0e18425c-413f-418c-96de-5bf5faaab77b /data xfs defaults,nofail 0 2
```

重启操作系统

```bash
sudo init 6
```
