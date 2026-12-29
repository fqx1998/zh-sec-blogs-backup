---
title: 解决Mac OS挂载NTFS格式硬盘无法读写
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2018-10-30/1
published_at: '2018-10-30'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 高效
summary: '查看分区 rvn0xsy@Rvn0xsy ~/> diskutil list /dev/disk0 (internal): #: TYPE NAME SIZE IDENTIFIER 0: GUID_partition_scheme
  500.3 GB disk0 1: EFI EFI 314.6 MB disk0s1 2...'
license: 版权归原作者所有
content_hash: sha256:925ef6d17e1261e4245d16d00d8a08b6a3b13efa428a44950305179dacb15c4f
---

> **原文标题**：解决Mac OS挂载NTFS格式硬盘无法读写
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2018-10-30/1>
> **发布日期**：2018-10-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2018.10.30·
倾旋

## 查看分区

```sh
rvn0xsy@Rvn0xsy ~/> diskutil list
/dev/disk0 (internal):
   #:                       TYPE NAME                    SIZE       IDENTIFIER
   0:      GUID_partition_scheme                         500.3 GB   disk0
   1:                        EFI EFI                     314.6 MB   disk0s1
   2:                 Apple_APFS Container disk1         500.0 GB   disk0s2

/dev/disk1 (synthesized):
   #:                       TYPE NAME                    SIZE       IDENTIFIER
   0:      APFS Container Scheme -                      +500.0 GB   disk1
                                 Physical Store disk0s2
   1:                APFS Volume Macintosh HD            209.0 GB   disk1s1
   2:                APFS Volume Preboot                 25.1 MB    disk1s2
   3:                APFS Volume Recovery                515.8 MB   disk1s3
   4:                APFS Volume VM                      3.2 GB     disk1s4

/dev/disk2 (external, physical):
   #:                       TYPE NAME                    SIZE       IDENTIFIER
   0:                            disk                    *2.0 TB     disk2

rvn0xsy@Rvn0xsy ~/>
```

那个`/dev/disk2`是我的硬盘

## 重新挂载

### 卸载

```sh
sudo umount /Volumes/disk
```

### 挂载

```sh
sudo mount -t ntfs -o rw,auto,nobrowse /dev/disk2 /Volumes/Mydisk/
```

[←ASP.NET 文件上传黑名单解决办法](https://payloads.online/archivers/2018-11-04/1/)[xssValidator→](https://payloads.online/archivers/2018-10-19/1/)
