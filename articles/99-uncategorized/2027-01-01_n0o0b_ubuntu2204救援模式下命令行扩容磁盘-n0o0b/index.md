---
title: ubuntu2204救援模式下命令行扩容磁盘 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/1749307604866
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 当ubuntu系统磁盘占用100%时候无法正常进入系统，正常扩容是在桌面下ui操作，当然也可以救援模式清理空间，然后再进去扩展分区 这里讲进入救&
license: 版权归原作者所有
content_hash: sha256:9212b69dd9602904ef6c3f97390edf1fc029e847f25da585814d36407216a73a
---

> **原文标题**：ubuntu2204救援模式下命令行扩容磁盘 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/1749307604866>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

当ubuntu系统磁盘占用100%时候无法正常进入系统，正常扩容是在桌面下ui操作，当然也可以救援模式清理空间，然后再进去扩展分区

这里讲进入救援模式，命令行直接对磁盘进行扩容操作

首先，将外部磁盘容量进行扩容，如vmware

![image-20250607222409620](https://oss.n0o0b.com/img/202506072224674.png)

启动时，长按shift进入GRUB

![image-20250607222459981](https://oss.n0o0b.com/img/202506072225031.png)

选中救援模式，按e

![image-20250607222527061](https://oss.n0o0b.com/img/202506072225099.png)

修改启动配置，编辑可写，ro改为rw，ctrl+x引导

![image-20250607222011972](https://oss.n0o0b.com/img/202506072220079.png)

选中root，输入密码，进入root shell

![image-20250607222750089](https://oss.n0o0b.com/img/202506072227120.png)

df -h可以看到sda3已经满了

![image-20250607222839390](https://oss.n0o0b.com/img/202506072228424.png)

扩展分区

![image-20250607224047944](https://oss.n0o0b.com/img/202506072240979.png)

扩展文件系统

![image-20250607224042243](https://oss.n0o0b.com/img/202506072240273.png)

再df -h可以发现已经扩容成功

reboot重启进入系统
