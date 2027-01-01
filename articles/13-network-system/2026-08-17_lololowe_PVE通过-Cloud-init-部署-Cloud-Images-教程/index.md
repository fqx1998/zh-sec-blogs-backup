---
title: PVE通过 Cloud-init 部署 Cloud Images 教程
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/posts/aae9
published_at: '2026-08-17'
archived_at: '2027-01-01'
category: 13-network-system
tags:
- 计算机网络
- TCP
- lololowe
- 渗透测试
- 网络安全
summary: 这篇文章详细介绍了在PVE平台上利用Cloud-Init技术部署Ubuntu 24.04云镜像的完整流程。文章首先说明Cloud-Init相比传统ISO安装方式的优势，即可以通过网页或命令快速完成登录密码和网络配置等初始化工作，极大节省虚拟机部署时间。随后给出从华为云和中科大镜像源下载Ubuntu
license: 版权归原作者所有
content_hash: sha256:d9db3f76eac72207b4879c30bf11dc958276d612744b91001d4e43a573afd780
---

> **原文标题**：PVE通过 Cloud-init 部署 Cloud Images 教程
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/posts/aae9>
> **发布日期**：2026-08-17 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[环境配置](/categories/%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE/)[Linux](/tags/Linux/)[PVE](/tags/PVE/)lololowe2026-08-172026-08-17

# 1. 前言

在PVE中使用Cloud-Init，相比传统的ISO镜像创建虚拟机，然后等虚拟机开机后再调整登录信息、IP配置的方式，Cloud-Init可以通过网页或者命令来快速初始化虚拟机的登录密码，网络配置等信息，极大节省了虚拟机初始化的时间。

[引用地址

![favicon](./images/01.webp)

官方文档

proxmox](/go.html?url=aHR0cHM6Ly9wdmUucHJveG1veC5jb20vd2lraS9DbG91ZC1Jbml0X1N1cHBvcnQ)

# 2. 下载Cloud Images镜像

推荐用现成的 Cloud Images镜像，自带了Cloud-Init 软件包，并且**省去了系统安装过程**。

这里以Ubuntu 的 24.04 Minimal 云镜像部署模板为例：

```bash
# 1. 进入 PVE 存储 ISO 的标准目录
cd /var/lib/vz/template/iso

# 2. 下载 24.04 LTS Minimal 最小化镜像（253MB），二选一
curl -O https://mirrors.huaweicloud.com/repository/ubuntu-cloud-images/minimal/daily/noble/current/noble-minimal-cloudimg-amd64.img  # 清华大学镜像
curl -O https://mirrors.ustc.edu.cn/ubuntu-cloud-images/minimal/releases/noble/release/ubuntu-24.04-minimal-cloudimg-amd64.img  # 中科大镜像
```

# 3. 部署模板

在PVE 的 Web UI 中创建虚拟机，注意操作系统选“**不使用任何介质**：

![alt text](./images/02.webp)

删除默认添加的磁盘：

![alt text](./images/03.webp)

创建完成后，将下载好的镜像导入到刚创建的 107 号虚拟机，并存入 local 存储空间中：

```bash
qm importdisk 107 noble-minimal-cloudimg-amd64.img local --format qcow2
```

导入完成后回到Web UI，新增“**未使用的磁盘**”

![alt text](./images/04.webp)

新增后的磁盘大小只有3.5GB左右，为了保证模板的精简小巧，建议在克隆后的虚拟机上再进行磁盘扩容。

新增**串行端口**和**CloudInit设备**：

![alt text](./images/05.webp)

在选项中编辑**引导顺序**，将scsi0启用并置顶：

![alt text](./images/06.webp)

配置Cloud-Init，配置root和密码，开启DHCP(或者指定静态IP)，SSH公钥为可选项，完成后点击“**重新生成镜像**”

![alt text](./images/07.webp)

控制台中开启虚拟机，使用刚配置的root密码登录：

![alt text](./images/08.webp)

# 4. 个性化定制

模板虚拟机开机之后，便可以对模板进行个性化定制，比如换源以及预装一些软件包。之后通过模板创建的虚拟机，开机后都能自带这些定制功能。

这里演示换源和预装nmap，物理机中运行`qm terminal 107`进入模板虚拟机的命令行，粘贴以下命令：

```bash
bash <(curl -sSL https://linuxmirrors.cn/main.sh)
apt install nmap -y
```

![alt text](./images/09.webp)

定制完成后，将模板虚拟机关机，将其转换成模板：

![alt text](./images/10.webp)

成为模板后将无法开机，只能通过模板来克隆新的虚拟机并继承模板所有定制功能:

![alt text](./images/11.webp)

模板创建完成后，Cloud Images镜像也就可以删除了：

```bash
rm /var/lib/vz/template/iso/noble-minimal-cloudimg-amd64.img
```

# 5. 克隆模板

克隆模板有**完整克隆**和**链接克隆**两种方式：

![alt text](./images/12.webp)

推荐使用默认的链接克隆方式，比完整克隆要快并且空间占用小。

克隆完成后推荐对新虚拟机进行磁盘扩容：

![alt text](./images/13.webp)

也可以和模板一样，在Cloud-init配置中自定义相关参数：

![alt text](./images/14.webp)

新虚拟机开机后，继承了模板安装的nmap:

![alt text](./images/15.webp)
