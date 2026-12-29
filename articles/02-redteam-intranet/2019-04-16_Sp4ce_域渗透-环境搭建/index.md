---
title: 域渗透-环境搭建
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/242f.html
published_at: '2019-04-16'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Pentest
summary: 记录下环境搭建
license: 版权归原作者所有
content_hash: sha256:eba9b86a7fdaabe0b43da2a5b380cf26bc93e1000b39cb1169ffd36185afe640
---

> **原文标题**：域渗透-环境搭建
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/242f.html>
> **发布日期**：2019-04-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录下环境搭建

# 搭建

## 准备5台服务器，笔者环境如下

> - 宿主机
>
> VMWare Esxi
>
> - 虚拟机
>
> 1. **Windows Server 2016 Datacenter (DC)**
>
> - IP:`10.16.11.17`
>
> 2. **Windows Server 2012 R2 Datacenter (DM)**
>
> - IP:`10.16.11.16`
>
> 3. **Windows Server 2008 R2 Datacenter (DM)**
>
> - IP:`10.16.11.15`
>
> 4. **Windows Server 2008 Datacenter (DM)**
>
> - IP:`10.16.11.18`
>
> 5. **Windows Server 2016 Datacenter (DM)**
>
> - IP:`10.16.11.19`

![1555317861908](./images/01.webp)

## 部署域控制器

### 修改DC机器名称

![1555397952068](./images/02.webp)

### 更改DC机器为静态的IP地址

![1555398172939](./images/03.webp)

### 安装角色

![1555398266622](./images/04.webp)

### 然后一路下一步

### 提升为域控制器

![1555398493945](./images/05.webp)

### 添加新林

![1555398627978](./images/06.webp)

### 设置林、域功能级别和还原模式密码(这里我配置的`123456q*`)

![1555398859326](./images/07.webp)

| **域功能级别** | **域控制器运行的操作系统** |
| --- | --- |
| Windows Server 2003 | Windows Server 2012 Windows Server 2008 R2 Windows Server 2008 Windows Server 2003 |
| Windows Server 2008 | Windows Server 2008 Windows Server 2008 R2 Windows Server 2012 Windows Server 2012 R2 Windows Server 2016 |
| Windows Server 2008 R2 | Windows Server 2008 R2 Windows Server 2012 Windows Server 2012 R2 Windows Server 2016 |
| Windows Server 2012 | Windows Server 2012 Windows Server 2012 R2 Windows Server 2016 |
| Windows Server 2012 R2 | Windows Server 2012 R2 Windows Server 2016 |
| Windows Server 2016 | Windows Server 2016 |

| 林功能级别 | 域控制器运行的操作系统 |
| --- | --- |
| Windows Server 2003 | Windows Server 2012  Windows Server 2008 R2  Windows Server 2008  Windows Server 2003 |
| Windows Server 2008 | Windows Server 2008 Windows Server 2008 R2 Windows Server 2012  Windows Server 2012 R2  Windows Server 2016 |
| Windows Server 2008 R2 | Windows Server 2008 R2 Windows Server 2012 Windows Server 2012 R2 Windows Server 2016 |
| Windows Server 2012 | Windows Server 2012 Windows Server 2012 R2 Windows Server 2016 |
| Windows Server 2012 R2 | Windows Server 2012 R2 Windows Server 2016 |
| Windows Server 2016 | Windows Server 2016 |

### 下一步可能会报错

![1555399686608](./images/08.webp)

点击确定

### 设置`NetBIOS`名称

![1555399767129](./images/09.webp)

### 设置相关文件保存路径

![1555399847947](./images/10.webp)

### 下一步

![1555399865562](./images/11.webp)

### 先决条件检查后安装

![1555399916776](./images/12.webp)

### 重启

![1555399985071](./images/13.webp)

### 重连域控服务器

![1555400178193](./images/14.webp)

### 安装成功

![1555400464798](./images/15.webp)

### 其他服务器加入该域

**10.16.11.15**

IP地址指向本地IP，DNS服务器地址需指向域控制器中的IP地址，单击【确定】

![1555400566074](./images/16.webp)

加入域

![1555401424324](./images/17.webp)

加入后提示如下

![1555401458667](./images/18.webp)

然后重启

![1555401470668](./images/19.png)

重连

![1555401827397](./images/20.webp)

![1555401872455](./images/21.webp)

**10.16.11.16**

改DNS

![1555401696318](./images/22.webp)

入域

![1555401727613](./images/23.webp)

填写域控的帐号密码

![1555401756555](./images/24.webp)

成功入域

![1555401771710](./images/25.webp)

重启

![1555401793089](./images/26.webp)

重连

![1555401926957](./images/27.webp)

![1555401970465](./images/28.webp)

**10.16.11.18**

改DNS

![1555402026565](./images/29.webp)

加入域

![1555402087632](./images/30.webp)

输入域控的帐号密码然后成功入域

![1555402124899](./images/31.webp)

**10.16.11.19**

改DNS

![1555404029164](./images/32.webp)

入域

![1555404275419](./images/33.webp)

加入域

![1555404289864](./images/34.webp)

重启

![1555404303100](./images/35.webp)

重连

![1555405589336](./images/36.webp)

![1555405687304](./images/37.webp)

至此，域环境搭建完毕

![1555405811454](./images/38.webp)
