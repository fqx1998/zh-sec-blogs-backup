---
title: Cloud-Init 初始化自己的云镜像
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2025/03/cloud-init-%E5%88%9D%E5%A7%8B%E5%8C%96%E8%87%AA%E5%B7%B1%E7%9A%84%E4%BA%91%E9%95%9C%E5%83%8F
published_at: '2025-03-26'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Linux
- 工具
summary: 在制作Cloud Init云镜像之前，我们需要下载一份打包好的空的云镜像，镜像一般选用bios+cloudin…
license: 版权归原作者所有
content_hash: sha256:a80effd28b4b7ca9afe35a06e60ad4d3f40de0b10a08e58922c2780a7ab4e799
---

> **原文标题**：Cloud-Init 初始化自己的云镜像
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2025/03/cloud-init-%E5%88%9D%E5%A7%8B%E5%8C%96%E8%87%AA%E5%B7%B1%E7%9A%84%E4%BA%91%E9%95%9C%E5%83%8F>
> **发布日期**：2025-03-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在制作Cloud Init云镜像之前，我们需要下载一份打包好的空的云镜像，镜像一般选用bios+cloudinit+qcow2标签的

Ubuntu：[http://cloud-images.ubuntu.com/releases](http://cloud-images.ubuntu.com/releases/)
Debian：<https://cloud.debian.org/images/cloud/>
CentOS：<https://cloud.centos.org/centos/>
Alpine：<https://dl-cdn.alpinelinux.org/alpine/v><版本号>/releases/<架构>/

### 一、导入云镜像

首先我们需要导入我们的云镜像，以PVE为例

```shell
$ qm importdisk 101 ubuntu24.04.qcow2 local --format=qcow2
```

### 二、进入系统/挂载系统盘

方法一：在大多数情况cloud init均为disable_root状态，但是为了避免新增用户影响，我们可以先用root登陆VNC再手动允许root登陆

```shell
$ vi /etc/ssh/sshd_config.d/60-cloudimg-settings.conf
PasswordAuthentication yes
PermitRootLogin yes
```

方法二：直接挂载qcow2到目录，直接修改相关配置

```shell
$ qemu-nbd --connect=/dev/nbd0 /var/lib/vz/images/401/vm-401-disk-0.qcow2
# 查看虚拟磁盘分区
$ fdisk -l /dev/nbd0
# 挂载对应盘符
$ mount /dev/nbd0p1 /qemu
$ df -h /qemu
```

### 三、修改Cloud Init配置

修改主要配置，允许Root，允许密码登陆，修改软件源

```yaml
$ vi /etc/cloud/cloud.cfg
# 允许Root
disable_root: false
# 允许密码登陆
ssh_pwauth: true
# 修改Ubuntu/Debian/CentOS源
  package_mirrors:
    - arches: [i386, amd64]
      failsafe:
        primary: http://mirrors.0e7.cc/ubuntu
        security: http://mirrors.0e7.cc/ubuntu
    - arches: [arm64, armel, armhf]
      failsafe:
        primary: http://mirrors.0e7.cc/ubuntu-ports
        security: http://mirrors.0e7.cc/ubuntu-ports
    - arches: [default]
      failsafe:
        primary: http://mirrors.0e7.cc/ubuntu-ports
        security: http://mirrors.0e7.cc/ubuntu-ports
# 修改Alpine源
  apk_repos:
    alpine_repo:
      base_url: http://mirrors.0e7.cc/alpine
      community_enabled: true
      version: v3.20
```

添加自定义配置，如在sshd_config中允许密码登陆（有些云镜像会默认关闭，即使在上一步打开了也灭用），运行自定义程序等（我这里默认给pip/conda换源，安装qemu-guest-agent）

在cfg文件开头的#cloud-config时扫描配置文件需要的，不可以缺少

```yaml
$ vi /etc/cloud/cloud.cfg.d/0e7.cfg
#cloud-config
write_files:
  - path: /etc/ssh/sshd_config
  append: true
  content: |
  PermitRootLogin yes
packages:
  - qemu-guest-agent
runcmd:
  - mkdir -p /root/.pip
  - curl -o /root/.condarc http://mirrors.0e7.cc/script/dot_condarc
  - curl -o /root/.pip/pip.conf http://mirrors.0e7.cc/script/dot_pip
  - curl -o /bin/simple_relayer_cli http://mirrors.0e7.cc/script/simple_relayer_cli
  - chmod +x /bin/simple_relayer_cli
  - systemctl enable qemu-guest-agent.service --now
# - rc-update add qemu-guest-agent default
```

### 四、清除Cloud Init缓存

仅方法一需要清空缓存

```shell
$ cloud-init clean
$ rm -rf /var/lib/cloud/instances/
$ rm -rf /var/lib/cloud/instance
$ rm -rf /var/lib/cloud/data/
$ rm -rf /var/log/lastlog
# 这里还可以清理再细致点，我就不喜欢清理所以用了方法二
$ history -c && history -w && init 0
```

方法二仅需取消挂载即可

```shell
$ umount /qemu
$ qemu-nbd --disconnect /dev/nbd0
```

### 五、挂载Cloud Init盘符

修改相关用户密码配置，开机即可

![](./images/01.webp)
