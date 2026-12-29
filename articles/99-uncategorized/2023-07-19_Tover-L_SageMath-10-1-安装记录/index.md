---
title: SageMath 10.1 安装记录
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/SageMath-10-1-Installation
published_at: '2023-07-19'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Crypto
- Linux
summary: 看到SageMath发布了10.1版，但没有了以前即下即用的binary版本，遂记录一下安装过程（Linux版本）.
license: 版权归原作者所有
content_hash: sha256:487175950be75506c151f0513211a5a9969a5ff332f01cfac9df54298224922a
---

> **原文标题**：SageMath 10.1 安装记录
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/SageMath-10-1-Installation>
> **发布日期**：2023-07-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

（2024.07.01更新：直接从[源码](https://github.com/sagemath/sage)编译可能是个更好的选择，不过不知道会不会对系统的环境有什么影响）

看到[SageMath](https://www.sagemath.org/)发布了10.1版，但没有了以前即下即用的binary版本，遂记录一下安装过程（Linux版本）。

首先需要下载几个工具

- Miniconda3：解决依赖问题和环境污染问题的，SageMath好像从9.6后就推荐用Conda解决依赖包的问题，然后就下架了binary…，下载地址：https://docs.conda.io/en/latest/miniconda.html
- Mambaforce：按照官网教程来即可：https://doc.sagemath.org/html/en/installation/conda.html
- SageMath 10.1的源码：如果只用官网的`mamba create`好像会依赖不全，所以我选择用源码再build一遍，下载地址：https://www.sagemath.org/download-source.html

懒人包：如果你是Linux 64bits的话

```shell
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
curl -L -O https://github.com/conda-forge/miniforge/releases/latest/download/Mambaforge-$(uname)-$(uname -m).sh
wget https://mirrors.aliyun.com/sagemath/src/sage-10.0.tar.gz
```

然后Miniconda3和Mambaforce下载下来的都是个安装脚本，直接运行然后按照引导安装即可

建议先安装Conda，安装完后需要激活一下`bashrc`，或者重启一下终端也行（其他shell的`source`换成对应的rc文件）

```shell
sh Miniconda3-latest-Linux-x86_64.sh
source ~/.bashrc
conda --version
```

如无意外应该可以运行`conda`了，但是终端执行命令会出现个烦人的`(base)`，可以参考[这里](https://blog.csdn.net/qq_42078965/article/details/104156628)解决：

```shell
echo "conda deactivate" >> ~/.bashrc
source ~/.bashrc
```

然后安装Mamba

```shell
sh Mambaforge-$(uname)-$(uname -m).sh
source ~/.bashrc
mamba --version
```

解压源码压缩包

```shell
tar xf ./sage-10.0.tar.gz
cd ./sage-10.0
```

在build之前先换一下Conda的源，可以参考[这里](https://blog.csdn.net/m0_52559040/article/details/130838584)，比如我换阿里的源，就把`~/.condarc`改成：

```shell
channels:
  - defaults
show_channel_urls: true
default_channels:
  - http://mirrors.aliyun.com/anaconda/pkgs/main
  - http://mirrors.aliyun.com/anaconda/pkgs/r
  - http://mirrors.aliyun.com/anaconda/pkgs/msys2
custom_channels:
  conda-forge: http://mirrors.aliyun.com/anaconda/cloud
  msys2: http://mirrors.aliyun.com/anaconda/cloud
  bioconda: http://mirrors.aliyun.com/anaconda/cloud
  menpo: http://mirrors.aliyun.com/anaconda/cloud
  pytorch: http://mirrors.aliyun.com/anaconda/cloud
  simpleitk: http://mirrors.aliyun.com/anaconda/cloud
```

最后就是按照官网[最下面的教程](https://doc.sagemath.org/html/en/installation/conda.html#using-conda-to-provide-all-dependencies-for-the-sage-library-experimental)一顿操作了，build的时候需要在`sage-10.0`目录下执行：

```shell
export SAGE_NUM_THREADS=16
./bootstrap-conda
mamba env create --file src/environment-dev.yml --name sage-dev
mamba activate sage-dev
./bootstrap
./configure --with-python=$CONDA_PREFIX/bin/python             \
              --prefix=$CONDA_PREFIX                             \
              $(for pkg in $(./sage -package list :standard:     \
                               --exclude rpy2                    \
                               --has-file spkg-configure.m4      \
                               --has-file distros/conda.txt); do \
                    echo --with-system-$pkg=force;               \
                done)
pip install --no-build-isolation -v -v --editable ./pkgs/sage-conf ./pkgs/sage-setup
pip install --no-build-isolation -v -v --editable ./src
sage -c 'print(version())'

mamba deactivate
```

PS：`SAGE_NUM_THREADS`可以根据自己电脑的线程数设置。然后最好分开执行，方便观察报错（虽然我这好像没报错

PPS：建议安装时使用“好”一点的网络（你懂的）

然后每次运行的时候都需要先`mamba activate`一下，执行完要`mamba deactivate`

```shell
mamba activate sage-dev
# run sage ... ...
mamba deactivate
```

~~其实有点麻烦，~~

如果想一键启动的话可以把以下脚本放到`PATH`的某个目录中，如果你电脑原本没sage的话甚至可以命名为`sage`，或者想区分版本的话命名`sage10`之类的，然后下面的`bash`需要换成你自己的shell

```bash
#!/usr/bin/env bash
source ~/mambaforge/etc/profile.d/conda.sh
source ~/mambaforge/etc/profile.d/mamba.sh
mamba activate sage-dev
sage $*
mamba deactivate
```

PS：那两行`source`主要用于解决mamba无法在shell脚本中运行的问题，参考[这里](https://github.com/conda/conda/issues/7980)

然后运行的时候执行`sage ...`或`sage10 ...`就好了，就是相比于之前的binary版本会多了conda/mamba的启动时间，建议需要多次执行脚本时还是用activate/deactivate的方式。
