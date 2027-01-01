---
title: SageMath10.x最新版安装指引
author: HvAng
blog_name: HvAng's Nests
blog_url: https://hvang10.github.io/
source_url: https://hvang10.github.io/2024/11/07/SageMath10-x%E6%9C%80%E6%96%B0%E7%89%88%E5%AE%89%E8%A3%85%E6%8C%87%E5%BC%95
published_at: '2024-11-06'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Web-learn
summary: 前言(2024.11.7) 由于懒人安装在windows11上面，最高只能获取到Sagemath9.3的版本，在wsl2+ubuntu22.04上面最新的也才sagemath9.5好像，不会升级，有些exp跑不了，遂安装了Sagemath10.x版本
  在网上找了一圈，发现都没有教程是使用WSL2+ubuntu22.04...
license: 版权归原作者所有
content_hash: sha256:6f455dc377367f900000c1c0494fed4e10316cffafa96fff80847cd536b2569b
---

> **原文标题**：SageMath10.x最新版安装指引
> **作者 / 博客**：HvAng（[HvAng's Nests](https://hvang10.github.io/)）
> **原文链接**：<https://hvang10.github.io/2024/11/07/SageMath10-x%E6%9C%80%E6%96%B0%E7%89%88%E5%AE%89%E8%A3%85%E6%8C%87%E5%BC%95>
> **发布日期**：2024-11-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言(2024.11.7)

由于懒人安装在`windows11`上面，最高只能获取到`Sagemath9.3`的版本，在`wsl2+ubuntu22.04`上面最新的也才`sagemath9.5`好像，不会升级，有些`exp`跑不了，遂安装了`Sagemath10.x`版本

在网上找了一圈，发现都没有教程是使用`WSL2+ubuntu22.04+sagemath10.x`的，很多都是在`Arch Linux`里面装的

特此，安装好了，可以运行了，写下了这篇博客

闲来无事，去敲打了一下`Kimi`

```bash
SageMath 10.x 版本推荐使用 Arch Linux 的原因主要有以下几点：
维护良好且最新的SageMath包：从Sage 10.2开始，Arch Linux 提供了维护良好且最新的SageMath包，这意味着用户可以更容易地获得最新版本的SageMath，以及及时的安全更新和功能改进。
兼容性和支持：Arch Linux 对于 SageMath 的支持较好，社区活跃，能够及时解决与SageMath 相关的兼容性问题
滚动更新模型：Arch Linux 采用滚动更新模型，这意味着系统和软件包始终保持最新状态，这对于科研和开发人员来说是一个很大的优势，因为他们可以快速获得最新的软件和库

用户推荐：有用户因为个人使用体验良好而推荐在 Arch Linux 下安装 SageMath。他们可能觉得在 Arch Linux 下使用 SageMath 更为方便，尤其是在 WSL2 环境下。
从源代码安装的便利性：Arch Linux 的文档中提到，Sage源代码树包含符号链接，如果使用Windows行结束而不是UNIX行结束，构建将无法工作。这表明在Arch Linux（一个UNIX-like系统）上从源代码安装SageMath更为便利

包管理器支持：SageMath 可以从各种发行版获得，并且可以由包管理器安装。Arch Linux 的包管理器 pacman 使得安装和更新 SageMath 变得简单

综上所述，Arch Linux 提供了最新的SageMath包、良好的社区支持、滚动更新模型以及从源代码安装的便利性，这些因素共同使得它成为运行 SageMath 10.x 版本的推荐选择
```

我的评价是，`Arch Linux`能用**最新版！**
本来是想参考[师兄](https://tover.xyz/p/SageMath-10-1-Installation/)的，发现还是做不到啊，死在了`conda`上，原因未知

# 安装wsl2+Arch Linux

`wsl2`的安装的话，参考网上的教程，一大堆

然后，在微软商城下载`Arch WSL`，打开之后就是用户名密码的配置
非默认系统的情况下，`wsl -d Arch`进入`Arch Linux`

`wsl --list`可以看到当前有什么`适用于 Linux 的 Windows 子系统分发`
设为默认子系统，可以将`Arch`换成别的，比如`Ubuntu-22.04`
`wsl --set-default Arch`

# 配置pacman

(很强大的包管理器)
配置pacman镜像源，也就是换源(因为自身的源太慢了，或者因为是国外的，用不了，得换成国内的镜像源，比如阿里源、清华源等)
`sudo su`进入`root`模式
`vim /etc/pacman.d/mirrorlist`
在顶部增加

```bash
Server = https://mirrors.ustc.edu.cn/archlinux/$repo/os/$arch
Server = https://mirrors.tuna.tsinghua.edu.cn/archlinux/$repo/os/$arch
Server = http://mirrors.aliyun.com/archlinux/$repo/os/$arch
```

配置`pacman key`，输入以下命令

```bash
pacman-key --init
pacman-key --populate archlinux
pacman -Sy archlinux-keyring
```

更新系统`pacman -Syyu`

配置`archlinuxcn`镜像源，`vim /etc/pacman.conf`，增加以下内容：

```bash
[archlinuxcn]
Server = https://mirrors.ustc.edu.cn/archlinuxcn/$arch
Server = https://mirrors.tuna.tsinghua.edu.cn/archlinuxcn/$arch
```

安装`archlinuxcn`的`key`：`pacman -Sy archlinuxcn-keyring`

# 安装sage

`sudo pacman -Sy sagemath`
**请耐心耐心再耐心等待，好几个G呢！！！**
运行`sage`，看看是否安装成功

![](./images/01.webp)

可以看到都是最新版，这下好玩了
如果需要管理`sage`，它的文件路径是`Arch\usr\lib\python3.12\site-packages\sage`

# 安装JupyterLab(推荐)

`sudo pacman -S jupyterlab`

# 在JupyterLab中启动Sage

`sage -n jupyterlab --allow-root`
按道理来说不指定浏览器，你点击它之后会自动跳到默认浏览器的，但是我这里跳到了`Edge`浏览器，不是我默认的火狐浏览器

也懒得改了，直接浏览器输入`http://localhost:8888/lab`
通常我们是不记指令的，那么我们来搞一个`bash`脚本快速启动，其实就是把这条指令丢进去
在工作目录下，比如我的`/mnt/d/desktop`

```bash
sudo su
vim sage.sh
# 输入以下两行的内容

#!/bin/bash
sage -n jupyterlab --allow-root
```

保存退出之后

```bash
# 赋予执行权限
chmod +x sage.sh
# 启动
./sage.sh
```

所以，平时我们需要使用`sagemath`的时候，在我们的工作目录下面`./sage.sh`即可启动

# 导入一些库

```bash
# sudo pacman -S python-<package_name> [python-<package_name>]
# 温馨提示：有的库没法安装是因为Arch里边没有而已，整个pip并用pip3安装即可
sudo pacman -S python-gmpy2 python-pycryptodome python-pwntools python-tqdm
```

后续还有`python`其他的库需要安装，可以参考上面的格式`python-xxxx`，也可以去整个`pip`，目前来说这些是够了的(只打ctf crypto方向，应该够)，好像它内置就挺多了的

最舒服的就是，你在`windows`下面下载的`pwntools`，可能过了一阵子，等你又安装了别的什么什么东西，可能是一些依赖项冲突了，会导致你`from pwn import *`无法使用

所以我的解决方案是在`Linux`里面下载`pwntools`(环境隔绝)，在`Linux`里面执行`python`脚本就好了，就像这里`Arch Linux`的`pwntools`就不会起冲突，可以正常使用

有的萌新可能第一次接触`crypto`方向的容器题，可能有点难上手，现提供一个板板

密码学方向环境题(通俗一点来说，就是打远程)的交互脚本模板如下

```py
from pwn import *
# 连接服务
p = remote('host', port)
# 记录调试信息
context(arch='amd64', os='linux', log_level='debug')
# 接收服务器端的信息，识情况而选
a = p.recvline()
p.recvlines(n)
p.recvall()
p.recv(n)   # 接收n字节
p.recvuntil(delim)  # 一直接收，直到delim为止
# 发送信息给服务器端，识情况而选
p.send(string)
p.sendafter(string,payload) # 接收到string后发送
p.sendline(string)    #   末尾有 \n
p.sendlineafter(string,payload)
# 保持交互
p.interactive()
```

需要注意的是接收和发送的数据类型都是字节数据，比如`b'hello'`

# 安装flatter(可以加速格基规约)

```bash
sudo pacman -S gmp mpfr eigen base-devel gcc git cmake
git clone https://github.com/keeganryan/flatter.git
cd flatter
mkdir build && cd ./build
cmake -DCMAKE_INSTALL_PREFIX=/usr ..
make
sudo make install
sudo ldconfig #这个可以不输入
```

`flatter -h`查看是否能正常使用

# 代码补全功能

路径：`Setting->Setting Editer->Code Completion`

![](./images/02.webp)

感觉函数解释是不需要的，有点碍眼睛

![](./images/03.webp)

测试运行

# 2025.9.7续

## cuso(copper solver)

[github链接](https://github.com/keeganryan/cuso)

确保前面的`flatter`可用，要是`flatter -h`不正常，重新再弄一次即可(我就重新弄了一次)
还需要`msolve`

```bash
git clone https://github.com/algebraic-solving/msolve
sage -sh
cd msolve
./autogen.sh
./configure
make
make check
make install
```

`msolve- v`检查一下

```bash
git clone https://github.com/keeganryan/cuso.git
sage -sh
cd cuso/
sudo pacman -S python-pip
pip install . --break-system-packages
```

**sage脚本**运行一下`from cuso import find_small_roots`试试，看看是否可以正常运行

```bash
relations: 关系式
bounds: 界限
modulus: 模数
modulus_multiple: 模数的幂次
modulus_lower_bound: 模数的最低
```

再**具体**的用法可参考
[http://n1gh7ma12e.cn/2025/08/25/Crypto常用工具篇/](http://n1gh7ma12e.cn/2025/08/25/Crypto%E5%B8%B8%E7%94%A8%E5%B7%A5%E5%85%B7%E7%AF%87/)

这篇**wp**也多次使用到了**cuso**
<https://languag3.github.io/2025/08/25/nss4th>

## 再补充一个

比如[MT19937](https://github.com/JuliaPoo/MT19937-Symbolic-Execution-and-Solver)，这种可以直接导入的包(放在**同一目录下**)

```py
import sys
# https://github.com/JuliaPoo/MT19937-Symbolic-Execution-and-Solver
sys.path.append('MT19937-Symbolic-Execution-and-Solver-master/source')

from MT19937 import MT19937
```

# 参考

[https://shinichicun.top/posts/arch下的sage安装/](https://shinichicun.top/posts/arch%E4%B8%8B%E7%9A%84sage%E5%AE%89%E8%A3%85/)
<https://zhuanlan.zhihu.com/p/633782050>
[http://n1gh7ma12e.cn/2025/08/25/Crypto常用工具篇/](http://n1gh7ma12e.cn/2025/08/25/Crypto%E5%B8%B8%E7%94%A8%E5%B7%A5%E5%85%B7%E7%AF%87/)
