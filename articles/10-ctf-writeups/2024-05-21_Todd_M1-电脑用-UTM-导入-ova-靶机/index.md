---
title: M1 电脑用 UTM 导入 ova 靶机
author: Todd
blog_name: 去找Todd
blog_url: https://blog.findtodd.com/
source_url: https://blog.findtodd.com/2024/05/21/note-2024-05-21-M1-%E7%94%B5%E8%84%91%E7%94%A8-UTM-%E5%AF%BC%E5%85%A5-ova-%E9%9D%B6%E6%9C%BA
published_at: '2024-05-21'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Hexo Theme Keep
summary: 把生命浪费在美好的事物上
license: 版权归原作者所有
content_hash: sha256:2c787d1ec374e4c2af03ba2e527fd3605fad21d25d4e1d78cdd99b1f3ac3fa8f
---

> **原文标题**：M1 电脑用 UTM 导入 ova 靶机
> **作者 / 博客**：Todd（[去找Todd](https://blog.findtodd.com/)）
> **原文链接**：<https://blog.findtodd.com/2024/05/21/note-2024-05-21-M1-%E7%94%B5%E8%84%91%E7%94%A8-UTM-%E5%AF%BC%E5%85%A5-ova-%E9%9D%B6%E6%9C%BA>
> **发布日期**：2024-05-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 背景

用 M1 好几年了，一直用 x86 的机器跑 Virtual Box，才能跑靶机。M1 的 Mac 上用 UTM 跑 kali。
总归不方便，最近发现大家用 UTM 跑靶机，虽然麻烦了点，但是还是可以用的。

# 步骤

## 把下载的 ova 换成 qcow2

参考： <https://www.xmodulo.com/convert-ova-to-qcow2-linux.html>
ova 其实是个归档文件，解压之后有个 vmdk 文件，这个文件是虚拟机的硬盘文件，我们需要把这个文件转换成 qcow2 格式。

```bash
qemu-img convert -O qcow2 input.vdi output.qcow2
```

## 导入 UTM

大概的步骤如下:

- 新加一个虚拟机
- 选 Emulate 模拟
- Custom里的 Other
- 勾上 Skip ISO boot 点 Continue
- 默认的不动，内存和 CPU 可以自己调整
- 硬盘大小无所谓，反正一会不用。
- 剩下除了名字，其他直接下一步
- 点了 Save 后，多了一个虚拟机，右键 Edit
- System 里面可以勾选 Force Multicore 强制多核，听说能快一些
- QEMU 中 UEFI Boot 取消勾选
- Network 里面设置网卡，我用的 Bridge， 和 Virtio-net-pci
- Drives 里，删掉默认的 IDE Drive
- New一个新的 Import ，选择刚才转好的 qcow2 文件
- 保存 & 运行

参考视频：

来源：[https://github.com/utmapp/UTM/discussions/2521](https://github.com/utmapp/UTM/discussions/2521/)
