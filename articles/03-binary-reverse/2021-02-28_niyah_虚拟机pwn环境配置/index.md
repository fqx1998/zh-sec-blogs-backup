---
title: 虚拟机pwn环境配置
author: niyah
blog_name: -NIYAH-
blog_url: http://niyah.cn/
source_url: http://niyah.cn/CTF/%E8%99%9A%E6%8B%9F%E6%9C%BA%E9%85%8D%E7%BD%AE
published_at: '2021-02-28'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- PWN
- BUUCTF
- C语言
- DASCTF
- Das
- IDA
- IO_FILE
- LLVM
- PWNHUB
- UAF
- kernel
summary: '- 备份原来的源（一定要备份） - 更换源 - 将下列代码复制进去 - 更新，修复 - 安装 git - 安装 zsh - 安装 on-my-zsh - 配置 zsh - 安装插件 - 安装 powerline 字体 - 切换默认终端
  - 安装 pwndbg、pwngdb - 切换 gdb 默认插件'
license: 版权归原作者所有
content_hash: sha256:24b9f7f88f9894241659aaa2a7b9fdb38ac8efce91ada030e64a2a1e9cc596ce
---

> **原文标题**：虚拟机pwn环境配置
> **作者 / 博客**：niyah（[-NIYAH-](http://niyah.cn/)）
> **原文链接**：<http://niyah.cn/CTF/%E8%99%9A%E6%8B%9F%E6%9C%BA%E9%85%8D%E7%BD%AE>
> **发布日期**：2021-02-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 为防止自己犯病写的虚拟机 pwn 环境配置，大概适用 16.04-18.04
>
> ubuntu18.04 升级到 ubuntu20.04 千万不要选择删除旧软件😅😅😅😅
>
> 来源于网上各种教程

# [#](#基本环境) 基本环境

## [#](#更换国内源) 更换国内源

- 备份原来的源（一定要备份）

```sh
sudo cp /etc/apt/sources.list /etc/apt/sources_init.list
```

- 更换源

```sh
sudo gedit /etc/apt/sources.list
```

- 将下列代码复制进去

```sh
#  阿里源
deb http://mirrors.aliyun.com/ubuntu/ bionic main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ bionic-security main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ bionic-updates main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ bionic-proposed main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ bionic-backports main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu/ bionic main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu/ bionic-security main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu/ bionic-updates main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu/ bionic-proposed main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu/ bionic-backports main restricted universe multiverse
```

- 更新，修复

```sh
sudo apt-get update
sudo apt-get upgrade
sudo apt-get install build-essential
```

## [#](#安装python2) 安装 Python2

```sh
sudo apt install python2.7
```

## [#](#安装zsh) 安装 zsh

- 安装 git

```sh
sudo apt-get install git
```

- 安装 zsh

```sh
sudo apt-get install zsh
```

- 安装 on-my-zsh

```sh
wget https://gitee.com/mirrors/oh-my-zsh/raw/master/tools/install.sh

chmod +x install.sh

./install.sh
```

- 配置 zsh

```sh
ZSH_THEME="ys"
plugins=(git zsh-syntax-highlighting zsh-autosuggestions)
```

```sh
source .zshrc
```

- 安装插件

```sh
git clone https://github.com/zsh-users/zsh-syntax-highlighting.git ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-syntax-highlighting

git clone https://github.com/zsh-users/zsh-autosuggestions ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-autosuggestions
```

```sh
source .zshrc
```

- 安装 powerline 字体

```sh
git clone https://github.com/powerline/fonts
```

```sh
./install.sh
```

- 切换默认终端

```sh
chsh -s /usr/bin/zsh
```

# [#](#pwn环境) Pwn 环境

## [#](#执行一键安装脚本) 执行一键安装脚本

```sh
wget https://raw.githubusercontent.com/giantbranch/pwn-env-init/master/pwn_init_py2.sh
chmod +x pwn_init_py2.sh
sudo ./pwn_init_py2.sh
```

## [#](#安装libcsearcher) 安装 LibcSearcher

```sh
git clone https://github.com/lieanu/LibcSearcher.git
cd LibcSearcher
sudo python setup.py develop
```

## [#](#安装pwndbg-pwngdb) 安装 Pwndbg、Pwngdb

- 安装 pwndbg、pwngdb

```sh
git clone https://github.com/pwndbg/pwndbg
git clone https://github.com/scwuaptx/Pwngdb.git
cd pwndbg
sudo ./setup.sh
```

- 切换 gdb 默认插件

```sh
cd ~
cp ~/Pwngdb/.gdbinit ~/
gedit ~/.gdbinit
```

```sh
source ~/pwndbg/gdbinit.py
source ~/Pwngdb/pwngdb.py
source ~/Pwngdb/angelheap/gdbinit.py
```
