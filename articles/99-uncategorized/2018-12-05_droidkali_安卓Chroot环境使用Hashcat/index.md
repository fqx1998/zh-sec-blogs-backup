---
title: 安卓Chroot环境使用Hashcat
author: droidkali
blog_name: 纯真's Blog
blog_url: https://droidkali.github.io/
source_url: https://droidkali.github.io/2018/12/05/android-chroot-hashcat.html
published_at: '2018-12-05'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Deploy
- Chroot
summary: 纯真's Blog
license: 版权归原作者所有
content_hash: sha256:fa0418e0f2add1ad7012cdb95656e5a7e15c4eb4a139fcc1e21af8c0035ede27
---

> **原文标题**：安卓Chroot环境使用Hashcat
> **作者 / 博客**：droidkali（[纯真's Blog](https://droidkali.github.io/)）
> **原文链接**：<https://droidkali.github.io/2018/12/05/android-chroot-hashcat.html>
> **发布日期**：2018-12-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 0x00 环境要求

·已安装Chroot Linux的安卓手机一部

·可靠的的互联网连接

### 0x01 更新软件源并安装相关依赖

```
apt update && apt install git boinc-client-opencl opencl-headers firmware-qcom-media u-boot-qcom qbzr qcomicbook clinfo
```

### 0x02 下载源码仓库

```
git clone https://github.com/hashcat/hashcat.git
```

### 0x03 切换进源码目录并注册OpenCL Headers

```
cd hashcat && git submodule update --init
```

### 0x04 编译安装

```
make && make install
```

### 0x05 运行测试

```
hashcat -I && hashcat -m 2500 -b
```

![test](./images/01.webp)

感谢群友 ***@至尊天下*** 提供技术支持！
