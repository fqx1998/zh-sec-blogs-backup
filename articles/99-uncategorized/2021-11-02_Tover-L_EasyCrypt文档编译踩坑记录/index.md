---
title: EasyCrypt文档编译踩坑记录
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/easy-crypt-tex
published_at: '2021-11-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Crypto
- Linux
- Latex
summary: 第一次见软件文档是要自己编译的 。。。
license: 版权归原作者所有
content_hash: sha256:33ec44d27c2e2db52b13777eac97d379420a1f034faf3067846ef9b6b59fd976
---

> **原文标题**：EasyCrypt文档编译踩坑记录
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/easy-crypt-tex>
> **发布日期**：2021-11-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

第一次见软件文档是要自己编译的 。。。

[EasyCrypt](https://github.com/EasyCrypt)据说是一个密码学的自动证明工具（因为我文档还没看，所以只能据说了），然后他的文档[在这](https://github.com/EasyCrypt/easycrypt-doc)，是latex的，有`obsolete/userman`和`refman`两个目录需要编译；根据里面的Makefile的描述，编译使用`latexmk`：

```sh
# e.g. ubuntu 18.04
sudo apt install latexmk
```

本来以为是`make`了以后就好了，没想到，很快啊，啪的一下就报错了，不过还好有报错信息，在`refman.log`/`userman.log`里，一看，不讲武德，缺包

![](./images/01.webp)

[网上](https://tex.stackexchange.com/questions/199798/unable-to-install-keyval-sty)查了一下，`latexmk`的包可以直接用包管理工具`tlmgr`安装，于是跟着走了一遍：

```sh
# actually, useless - -
tlmgr install collection-latex
```

然后就报错了`cannot setup TLPDB`

![](./images/02.webp)

根据[这里](https://tex.stackexchange.com/questions/137428/tlmgr-cannot-setup-tlpdb)的说法，需要先进行一些初始化：

```sh
tlmgr init-usertree
```

搞定后再运行，又叫我装一个`xzdec`：

![](./images/03.webp)

```sh
sudo apt install xzdec
```

装完后再运行，版本太高

![](./images/04.webp)

根据[这里](https://stackoverflow.com/questions/53401351/texlive-update-error-tlmgr-remote-repository-is-newer-than-local-2017-2018)的方法，换了个源：

```sh
tlmgr option repository ftp://tug.org/historic/systems/texlive/2017/tlnet-final
```

好不容易终于跑起来了，又报`updmap`需要`-sys`或者`-user`

![](./images/05.webp)

暴力解决：

```sh
alias updmap="updmap -user"
```

然后如无意外的话到这需要安装的依赖都搞定了，可以开始装包了。其实后来我才发现上面装的`collection-latex`是没啥用的- -：

```sh
tlmgr install fixme xkeyval imakeidx microtype bold-extra xcolor stmaryrd # dsfont
```

其中有个`dsfont`好像用`tlmgr`是装不上的，[解决方法](https://tex.stackexchange.com/questions/96873/how-to-install-dsfont-package)是用`apt`安装：

```sh
sudo apt-get install texlive-fonts-extra
```

到这里然后就可以`make`出一个pdf了，但还是报了一点错（`refman`为例）

![](./images/06.webp)

`find`了一下，这个文件在`_build`里，于是：

```sh
cp ./_build/tactics.idx ./
cp ./_build/refman.idx ./
```

再`make`的话应该没问题了（对`refman`来说）.

在编`obsolete/userman`的时候还有一个包`multind` 不能用`tlmgr`安装，于是直接网上下了个（在`obsolete/userman/`目录下）

```sh
wget https://ctan.org/tex-archive/macros/latex209/contrib/misc/multind.sty
```

附上我编的两个文档：

- [userman](https://drive.google.com/file/d/1otViR_FRCxrgoasiZP0qvvfS8m8i4kcy/view?usp=sharing)
- [refman](https://drive.google.com/file/d/1k5-_8IhkThgS-GzDKn1B0fDSNNKT9XVI/view?usp=sharing)
