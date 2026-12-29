---
title: EasyCrypt编译安装踩坑记录
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/easy-crypt-install
published_at: '2021-11-04'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
- Linux
summary: 这里的EasyCrypt指的是那个密码学的辅助证明工具.
license: 版权归原作者所有
content_hash: sha256:64804d4e28e545851aa8dc7084cfa392ae8309161aabc865c04bcebdf182253d
---

> **原文标题**：EasyCrypt编译安装踩坑记录
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/easy-crypt-install>
> **发布日期**：2021-11-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这里的[EasyCrypt](https://github.com/EasyCrypt/easycrypt)指的是那个密码学的辅助证明工具.

其实他的github上说明已经挺详细的了，但还是会有一点坑，记录一下.

PS：据说里面有个`script`目录里有安装脚本的（不过我没试过，逃）

首先安装包管理工具`opam`：

```sh
# e.g. ubuntu 18.04
sudo add-apt-repository ppa:avsm/ppa
sudo apt-get update
sudo apt-get install ocaml ocaml-native-compilers camlp4-extra opam

opam init
eval `opam config env`
```

克隆github上的仓库：

```sh
git clone https://github.com/EasyCrypt/easycrypt.git
cd easycrypt
```

指定编译器（`ocaml`?）版本，就是仓库的`README`的“Via OPAM”对应的第0点，但上面指定的版本是个变量`$OVERSION`，这里应该换成跟他一样的`4.07.0`，不然会有奇怪的错误（不过其实`4.07.0`以上的好像也行，像我如果还要编`EasyUC`的话就需要`4.08.0`）；然后后面第1点没啥问题，就一起写了：

```sh
opam switch create easycrypt 4.08.0
opam pin -yn add easycrypt https://github.com/EasyCrypt/easycrypt.git
```

第2点的话据说在`opam=2.1.0`及以上的版本已经不需要`depext`了，所以可以忽略；第三点的话需要注意`alt-ergo`的版本要跟他的`2.4.0`一样（在“Note on Prover Versions”里有说- -）：

```sh
opam install --deps-only easycrypt
opam pin alt-ergo 2.4.0
```

然后第4点的`z3=4.8.10`和`cvc4=1.8`其实是要自己安装的，对应的github上都有release，注意版本就好，然后加到`path`中（这里我直接放`bin`里了）：

```sh
# z3
wget https://github.com/Z3Prover/z3/releases/download/z3-4.8.10/z3-4.8.10-x64-ubuntu-18.04.zip
# unzip and cd ...
ln -s /path/to/z3-4.8.10-x64-ubuntu-18.04/bin/z3 /path/to/bin

# cvc4
wget https://github.com/CVC4/CVC4/releases/download/1.8/cvc4-1.8-x86_64-linux-opt
chmod +x ./cvc4-1.8-x86_64-linux-opt
ln -s /path/to/cvc4-1.8-x86_64-linux-opt /path/to/bin
```

然后`why3 config`一下，没报错的话就没啥问题了：

```sh
why3 config detect
```

![](./images/01.webp)

接着就可以愉快地`make`了，在`make`的时候会报两个错，都是跟`Option`相关的，根据[这里](https://stackoverflow.com/questions/9914219/where-can-i-find-the-ocaml-option-module)的说法，`Option`改名为`BatOption`了，打开报错的文件把“Option”改成“BatOption”就好（比如我编的版本是`src/ecHiGoal.ml: 695`和`src/ecTheoryReplay.ml: 839`），都改完后再`make`就没啥问题了；

然后`make install`是可以指定目录的，比如我装在`~/.local`里（已经加到`path`里的）就不用`sudo`了：

```sh
# change Option to BatOption
make
make check
make examples

make PREFIX=~/.local install
easycrypt --help
```

如果能运行的话就是安装成功了；

另外说一下`easycrypt`后面接文件运行时有时会没有输出的（特别是如果证明是对的话），所以需要获取它的返回值，用`echo $?`，或者：

```sh
if easycrypt path/to/xxx.ec; then echo yes; else echo no; fi
```

![](./images/02.webp)

![](./images/03.webp)

**Links：**

- https://github.com/EasyCrypt/easycrypt
- https://github.com/alleystoughton/EasyTeach
- https://github.com/easyuc/EasyUC/
- https://tover.xyz/p/easy-crypt-tex/
