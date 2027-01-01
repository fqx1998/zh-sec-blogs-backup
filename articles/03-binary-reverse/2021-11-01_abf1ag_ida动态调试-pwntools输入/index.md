---
title: ida动态调试+pwntools输入
author: abf1ag
blog_name: ABf1ag's blog
blog_url: https://abf1ag.github.io/
source_url: https://abf1ag.github.io/2021/11/01/ida-dong-tai-diao-shi-pwntools-shu-ru
published_at: '2021-11-01'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 因为网上没有太多关于这方面的博客并且也都有些简单了(对于我这种人来说并不算太友好)，所以本篇记录了我一些踩坑的地方，同时也会写的尽量详细一点。 首先在找到dbgsrv文件夹，将其中的linuxserver/64放入到linux中。在linux中查看linuxserve/64有无执行权限，如果没有使用如下命令
  在linu...
license: 版权归原作者所有
content_hash: sha256:5205fb759a20a5752780b4fd38861e81e366175d0f515069735e26a69c86ef19
---

> **原文标题**：ida动态调试+pwntools输入
> **作者 / 博客**：abf1ag（[ABf1ag's blog](https://abf1ag.github.io/)）
> **原文链接**：<https://abf1ag.github.io/2021/11/01/ida-dong-tai-diao-shi-pwntools-shu-ru>
> **发布日期**：2021-11-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### ida动态调试+pwntools输入

因为网上没有太多关于这方面的博客并且也都有些简单了(~~对于我这种人来说并不算太友好~~)，所以本篇记录了我一些踩坑的地方，同时也会写的尽量详细一点。

### ida远程调试

首先在找到dbgsrv文件夹，将其中的linux_server/64放入到linux中。在linux中查看linux_serve/64有无执行权限，如果没有使用如下命令

```
sudo chmod 777 ./linux_serve/64
```

在linux上执行./linux_serve/64,如下图

![image-20211101170431707](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/7d2a60f75ed11.png)

接着我们打开ida，在菜单栏找到debugger

![image-20211101165937408](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/7c6bdb8ccb704.png)

我们选择`Remote linux debugger`

![image-20211101170102888](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/f98420d9726cc.png)

紧接着我们**在程序中下上断点**。

![image-20211101170351244](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/cdc21521af137.png)

然后点击debugger中的Start process，会跳出来如下弹窗

![image-20211101170929794](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/14fda3877812f.png)

然后就会运行到断点处：

![image-20211101171050294](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/031de6f194898.png)

**如果断点下在输入函数后，需要我们先进行输入，才能到达断点处。**

![image-20211101171241305](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/ac1816d2d6452.png)

但我们有时候需要输入不可显示字符才能使程序继续下去，所以我们需要使用pwntools来输入不可显示字符。

### pwntools输入

我们需要首先在linux中安装socat、expect、pwntools，使用apt-get即可安装。

接着创建一个idaIOtool.sh，将如下代码复制到文件中

```
#!/usr/bin/expect -f
spawn socat tcp-listen:10001,reuseaddr,fork EXEC:./CrazyVM,pty,raw,echo=0
spawn python2
send "from pwn import *\n"
send "io=remote('127.0.0.1',10001)\n"
interact
```

**代码中 `./CrazyVM` 需要替换成自己的程序名**。

运行linux_server64

![image-20211101172157875](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/ba36aaad16bcf.png)

运行idaIOtool.sh

![image-20211101172341129](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/265bf037be5e3.png)

打开ida在debugger中找到Attach to process，找到运行的程序。点击ok即可调试。

![image-20211101172858732](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2023/02/07/1392d72c489e9.png)

这样我们就可以使用pwntools输入不可显示字符了。
