---
title: 使用VMware和GDB进行Linux内核调试 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/linux-kernel-debugging-with-vmware-and-gdb.html
published_at: '2018-03-22'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: Know it then hack it!
license: 版权归原作者所有
content_hash: sha256:22dbfcce1d3d5766a32d9de8d15a494f2f640985d66147ed2bba88e4c3a9b1a8
---

> **原文标题**：使用VMware和GDB进行Linux内核调试 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/linux-kernel-debugging-with-vmware-and-gdb.html>
> **发布日期**：2018-03-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20180323

Intro

之前搭过以qemu+gdb搭内核调试环境，在这次学习`Ubuntu 16.04 ebpf arbitrary read/write` 的分析的时候，换了一个以 VMware 和 GDB的环境进行调试。

# Environment

Host: Mac OS X , VMware Fusion

Guest: Ubuntu Linux 14.04 x64

## Step 1: Configure your host

第一步当然是要安装VMware 和安装相应内核的linux系统。当我们安装完之后，在虚拟机的目录下找到xxx.vmx文件，添加一行内容。
`debugStub.listen.guest64 = "1"` 如果是32位环境，将64进行替换。

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/linux-kernel-debug-01.jpg)

## Step 2: Configure your guest

我们首先得编译好相关的内核，关于内核编译的内容就不在这复述，我们需要编译完成的vmlinux文件，这个文件将作为符号信息最终将祭祀给GDB

## Step 3: Build and Connect GDB

由于mac os环境下的 `brew install` 的GDB不支持linux相关，所以我们得自己编译一个GDB，

```bash
wget http://ftp.gnu.org/gnu/gdb/gdb-8.1.tar.gz
tar xf gdb-8.1.tar.gz
cd gdb-8.1
./configure --build=x86_64-apple-darwin14.0.0 --target=x86_64-vfs-linux --with-python && make
make install
```

通过configure的设置，我们可以编译得到咱们想要的GDB模式。

mac的话，我们可以在 `/usr/local/bin`找到我们编译安装后的GDB

```
# swing @ swingdeMacBook-Pro in /usr/local/bin [17:18:19]
$ find ./ | grep gdb
.//gdb
.//gdbus-codegen
.//.gdb_history
.//x86_64-vfs-linux-gdb
.//gdbm_dump
.//gdbus
.//gdbmtool
.//gdbm_load
```

# Start Debugging

之后，我们只需要运行我们编译后的GDB版本，然后file vmlinux，加载符号信息，然后通过
`target remote :8864` ps ：32位替换64即可。
这样我们就可以开始咱们的调试之旅了。

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/linux-kernel-debug-02.png)

EOFCHECKSUM_OK
