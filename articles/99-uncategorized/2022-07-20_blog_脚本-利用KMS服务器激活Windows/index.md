---
title: 【脚本】利用KMS服务器激活Windows
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2022/07/%E3%80%90%E8%84%9A%E6%9C%AC%E3%80%91%E5%88%A9%E7%94%A8kms%E6%9C%8D%E5%8A%A1%E5%99%A8%E6%BF%80%E6%B4%BBwindows
published_at: '2022-07-20'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 脚本
summary: 此处省略KMS服务器搭建，有需要的自行研究，一般仅为企业使用 激活Windows 首先，以管理员权限运行Pow…
license: 版权归原作者所有
content_hash: sha256:8c022ec8bf3799c633ba0731e4e3d8ccdb58206e873e76d2dd5427ee2a003bbf
---

> **原文标题**：【脚本】利用KMS服务器激活Windows
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2022/07/%E3%80%90%E8%84%9A%E6%9C%AC%E3%80%91%E5%88%A9%E7%94%A8kms%E6%9C%8D%E5%8A%A1%E5%99%A8%E6%BF%80%E6%B4%BBwindows>
> **发布日期**：2022-07-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

此处省略KMS服务器搭建，有需要的自行研究，一般仅为企业使用

### 激活Windows

首先，以**管理员权限运行PowerShell**，如果不会的话请右键你的Windows图标

![file](./images/01.webp)

内填入你的KMS激活服务器地址

```bash
slmgr /skms <HOST>
```

寻找一个对应版本的密钥

```bash
slmgr -ipk XXXXX-XXXXX-XXXXX-XXXXX-XXXXX
```

立刻激活

```bash
slmgr /ato
```

以下是一句话命令

```bash
slmgr /skms <HOST> & slmgr -ipk XXXXX-XXXXX-XXXXX-XXXXX-XXXXX & slmgr /ato
```

### 激活Office

```bash
cd C:/SoftwareMicrosoft/Office/Office16
```

随后执行

```bash
cscript ospp.vbs /sethst:<HOST>
```

同即，设置激活验证服务器地址为
Office与Windows不同不会自动激活，需要再补一条命令

```bash
cscript ospp.vbs /act
```

以下是一句话命令

```bash
cd [Office安装根目录下的OfficeXX目录地址] & cscript ospp.vbs /sethst:<HOST> & cscript ospp.vbs /act
```

看到如下反馈即激活成功

```bash
<Product activation successful>
```

### 批量注册密钥

[Windows通用批量许可证密钥](https://docs.microsoft.com/zh-cn/windows-server/get-started/kms-client-activation-keys)
[Office2019/2016通用批量许可证密钥](https://docs.microsoft.com/zh-cn/DeployOffice/vlactivation/gvlks)
[Office2013通用批量许可证密钥](https://docs.microsoft.com/zh-cn/previous-versions/office/dn385360(v=office.15))
[Office2010通用批量许可证密钥](https://docs.microsoft.com/zh-cn/previous-versions/office/office-2010/ee624355(v=office.14))
