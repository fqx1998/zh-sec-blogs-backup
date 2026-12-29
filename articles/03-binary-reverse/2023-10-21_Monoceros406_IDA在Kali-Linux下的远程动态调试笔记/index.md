---
title: IDA在Kali Linux下的远程动态调试笔记
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/21/IDA%E5%9C%A8Kali-Linux%E4%B8%8B%E7%9A%84%E8%BF%9C%E7%A8%8B%E5%8A%A8%E6%80%81%E8%B0%83%E8%AF%95%E7%AC%94%E8%AE%B0
published_at: '2023-10-21'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: IDA在Kali Linux下的远程动态调试笔记一、安装Kali Linux已经安装过的最好重装一个，下Vmware镜像就行。 二、配置服务器在IDA目录下的dbgsrv文件夹中有linux_server和linux_server64两个文件。在虚拟机中找个地方放起来，并给权限：
  12chmod a+x ./linux...
license: 版权归原作者所有
content_hash: sha256:6d063253be405b78e0e6e3e4bc0aa58ab64f5788d267f19e0141b5cd810eb14f
---

> **原文标题**：IDA在Kali Linux下的远程动态调试笔记
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/21/IDA%E5%9C%A8Kali-Linux%E4%B8%8B%E7%9A%84%E8%BF%9C%E7%A8%8B%E5%8A%A8%E6%80%81%E8%B0%83%E8%AF%95%E7%AC%94%E8%AE%B0>
> **发布日期**：2023-10-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一、安装Kali Linux

已经安装过的最好重装一个，下Vmware镜像就行。

## 二、配置服务器

在IDA目录下的`dbgsrv`文件夹中有`linux_server`和`linux_server64`两个文件。在虚拟机中找个地方放起来，并给权限：

```bash
chmod a+x ./linux_server
chmod a+x ./linux_server64
```

然后利用以下命令查看Kali Linux的IP地址并记住：

```bash
ifconfig
```

把要被调试的程序放入虚拟机，并记住位置。该程序也要给权限。

运行服务器，注意32位运行`linux_server`，64位运行`linux_server64`。看到Kali开始监听。

## 三、配置IDA

打开需要调试的程序，在上方工具栏下拉框中找到`Remote Linux debugger`调试器。设置断点，按F9进入调试。

出现对话框，第一空中填Kali Linux中要被调试的程序的路径，第二空中同上，第三空填该程序的目录（即去掉文件名）。在主机名中填入Kali Linux的IP地址，端口号默认。

点击确认，开始动调。
