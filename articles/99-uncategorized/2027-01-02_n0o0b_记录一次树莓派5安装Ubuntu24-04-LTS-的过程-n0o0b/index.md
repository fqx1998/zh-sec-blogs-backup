---
title: 记录一次树莓派5安装Ubuntu24.04(LTS)的过程 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/f4176323-c452-4c09-aeed-fcb3222c0f51
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 记录一次树莓派5安装Ubuntu24.04(LTS)的过程 工具 ☑ 树莓派5
license: 版权归原作者所有
content_hash: sha256:6f7dc2b9c3634279d27c2de12afa7aed1c757258801540c4bff83d7f74f33c61
---

> **原文标题**：记录一次树莓派5安装Ubuntu24.04(LTS)的过程 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/f4176323-c452-4c09-aeed-fcb3222c0f51>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 记录一次树莓派5安装Ubuntu24.04(LTS)的过程

- ## 工具
- ☑ 树莓派5
- ☑ PCIe转M.2扩展板(NVMe接口)
- ☑ SSD固态硬盘(NVMe接口)
- ☑ m.2(NVMe)硬盘盒
- ☑ 网线
- ## 坑

  1. 使用咸鱼上捡的垃圾SSD,树莓派不识别

     ![NVMe报错](https://oss.n0o0b.com/img/202407052223736.jpg)
  2. ~~使用Raspberry Pi Imager烧录Ubuntu24.04后初始化系统失败~~，导致后续无法登录进入系统

     > 后发现使用Raspberry Pi Imager也可以

     ![系统初始化失败](https://oss.n0o0b.com/img/202407052226907.jpg)
  3. 使用balenaEtcher烧录失败

     ![烧录失败](https://oss.n0o0b.com/img/202407052227764.png)
- ## 解决方案

  - 使用DiskGenius删除所有分区并新建分区，文件类型选择FAT32

    > [DiskGenius下载地址](https://pan.baidu.com/s/1H8RGBLEgHJTelLsvy3dfaQ)

    ![屏幕截图 2024-07-06 162052](https://oss.n0o0b.com/img/202407061624801.png)
  - F8保存，选是，并格式化分区

    ![屏幕截图 2024-07-05 181035](https://oss.n0o0b.com/img/202407061627432.png)
  - ~~由于树莓派官方烧录器烧录该系统会导致系统初始化失败~~，因此我们使用balenaEtcher

    > 下载地址：[balenaEtcher - Flash OS images to SD cards & USB drives](https://etcher.balena.io/#download-etcher)
    >
    > [ubuntu24.04(LTS)树莓派镜像下载地址](https://cdimage.ubuntu.com/releases/24.04/release/ubuntu-24.04-preinstalled-desktop-arm64+raspi.img.xz)
    >
    > 后发现使用Raspberry Pi Imager亦可

    ![屏幕截图 2024-07-05 173730](https://oss.n0o0b.com/img/202407061637383.png)
  - 然而balenaEtcher烧录img.xz压缩格式会导致烧录失败，所以先解压镜像再进行烧录

    ![屏幕截图 2024-07-05 174033](https://oss.n0o0b.com/img/202407061637432.png)
  - 根据官方教程从SSD启动是要改设置的(需要在raspiOS里面改)

    > sudo rpi-eeprom-config --edit
    >
    > 修改BOOT_ORDER=0xf416
    >
    > 添加PCIE_PROBE=1
    >
    > 保存退出重启
  - 但是测试发现没有必要修改，添加*PCIE_PROBE=1*，仅仅改变启动顺序，SSD优先于SD卡，因此非必要无需修改，拔掉SD卡即可直接进入SSD系统，类似于BOIS启动
  - 插上SSD后，**联网**开机进入系统初始化界面，**一定要联网**，倘若设置完成后出现以下画面即成功

    ![MVIMG_20240705_175008](https://oss.n0o0b.com/img/202407061805475.jpg)
- ## 总结

  初始化问题的解决受到[Ubuntu 24.04 LTS Raspberry Pi 5. NVMe install Fix](https://www.youtube.com/watch?v=2qkqCB8x2nM)启发，写到最后才发现应该是联网的问题，也算是插网线误打误撞成功了，测试发现官方烧录器也是可以的。

  反反复复烧了几十遍系统吧，从kali到raspiOS再到ubuntu，从烧录系统到点亮屏幕再到点亮系统，踩了不少坑，不过终究还是解决了。

  ![MVIMG_20240705_180011](https://oss.n0o0b.com/img/202407061836608.jpg)
