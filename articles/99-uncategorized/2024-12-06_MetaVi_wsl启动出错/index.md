---
title: wsl启动出错
author: MetaVi
blog_name: MetaVi
blog_url: https://metaviii.github.io/
source_url: https://metaviii.github.io/2024/12/wsl%E5%90%AF%E5%8A%A8%E5%87%BA%E9%94%99
published_at: '2024-12-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- wsl
summary: 'wsl启动出错启动出错如下： 123由于未安装所需的特性，无法启动操作。错误代码: Wsl/Service/CreateInstance/CreateVm/HCS/HCS_E_SERVICE_NOT_AVAILABLEPress
  any key to continue... 1.启用了 WSL 所需的功能可以以管理员身...'
license: 版权归原作者所有
content_hash: sha256:261e725c04de29bf317c925186590a14d3a5aa13506fa86ce62070c665034506
---

> **原文标题**：wsl启动出错
> **作者 / 博客**：MetaVi（[MetaVi](https://metaviii.github.io/)）
> **原文链接**：<https://metaviii.github.io/2024/12/wsl%E5%90%AF%E5%8A%A8%E5%87%BA%E9%94%99>
> **发布日期**：2024-12-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**启动出错如下：**

```
由于未安装所需的特性，无法启动操作。
错误代码: Wsl/Service/CreateInstance/CreateVm/HCS/HCS_E_SERVICE_NOT_AVAILABLE
Press any key to continue...
```

## 1.启用了 WSL 所需的功能

可以以管理员身份在powershell输入以下命令：

```
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

然后重启电脑，看wsl还能运行吗

我是运行了这个就好了，界面：

```
C:\Windows\System32>dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart

部署映像服务和管理工具
版本: 10.0.26100.1150

映像版本: 10.0.26100.2454

启用一个或多个功能
[==========================100.0%==========================]
操作成功完成。

C:\Windows\System32>dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart

部署映像服务和管理工具
版本: 10.0.26100.1150

映像版本: 10.0.26100.2454

启用一个或多个功能
[==========================100.0%==========================]
操作成功完成。
```

## 2.更新 WSL 核心

WSL 需要最新版本的核心来支持虚拟机实例。更新核心：

```
wsl --update
```

运行后检查版本

```
wsl --version
```

## 3.**检查虚拟化支持**

确保启用了虚拟化支持

## 4.**重置或重装 WSL**

实在不行重置 WSL：

```
wsl --unregister <你的发行版名称>
```

或者重装 WSL：

```
wsl --install
```

## 5.检查 Windows 服务

错误代码中提到 **HCS_E_SERVICE_NOT_AVAILABLE** 可能表明相关服务未运行：

按

```
Win + R
```

键，输入

```
services.msc
```

，检查以下服务是否已启动：

**Hyper-V Host Compute Service**

**Virtual Machine Management**

如果未启动，右键启动这些服务。
