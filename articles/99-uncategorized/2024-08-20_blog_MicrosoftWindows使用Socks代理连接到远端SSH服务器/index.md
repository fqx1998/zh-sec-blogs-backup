---
title: MicrosoftWindows使用Socks代理连接到远端SSH服务器
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/connecting-to-ssh-server-via-socks5-in-windows
published_at: '2024-08-20'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 本喵希望在 GitBash / Windows控制台 和 VSCode 之间共用相同的Socks代理服务器。经过一番寻觅，本喵通过使用 connect.exe 成功配置了代理。希望这篇文章能帮助到同样遇到问题的小伙伴们喵~ 🐾
license: 版权归原作者所有
content_hash: sha256:8e23f01732aa9aeee167c7d590a516452ad075b1fefcdeea20f9fa01e3c33bf9
---

> **原文标题**：MicrosoftWindows使用Socks代理连接到远端SSH服务器
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/connecting-to-ssh-server-via-socks5-in-windows>
> **发布日期**：2024-08-20 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Windows上的SSH与Socks

一起玩耍吧！🐾🐾

---

缘起:

本喵希望在 GitBash / Windows控制台 和 VSCode 之间共用相同经由 `~/.ssh/ssh_config` 设置的Socks代理服务器。

寻觅:

在网络上搜寻到以下指示:

在 `~/.ssh/ssh_config` 里写入:

```
Host <HOSTNAME>
    ServerAliveCountMax 5
    ServerAliveInterval 30
    ProxyCommand nc -X 5 -x <SOCKS5-HOST>:<PORT> %h %p
```

嗯~ 不错, 如果在安装Git时选择了默认的 `Use bundled OpenSSH + Use MinTTY` 的Windows机器上这样修改并且仅使用GitBash连接的话, 大概率是不会有问题的 wv ~~反正本喵在师兄的电脑上试过惹,GitBash没翻车~~ ~~(信不信由拟,哼~)~~

![选择Git使用的SSH客户端程序](./images/01.webp)

![设置GitBash使用的终端模拟器](./images/02.webp)

挑战:

但本喵好巧不巧, 选的是 `Use external OpenSSH + Use Windows' default console window` , 然后~~不出意外的~~寄了。不论咱是用的GitBash还是WindowsCmd, 都会报同样的错误: (VSCode默认使用 `%SystemRoot%\System32\OpenSSH\ssh.exe` ~~所以也还是寄~~)

```
ssh <USER>@<HOST>
CreateProcessW failed error:2
posix_spawnp: No such file or directory
```

所以得找到更适合Windows体制的 `ssh_config` 写法, 经由本喵爪爪一顿扒拉之后在Qiita的[一篇文章](https://qiita.com/umorigu/items/4907187e9f1934ce6b88)找到了正确的的答案。

解局:

以下是笨猫找到的解法:

```
Host <HOSTNAME>
    ServerAliveCountMax 5
    ServerAliveInterval 30
    ProxyCommand <absolutely-path-to-CONNECT.EXE> -S <SOCKS5-HOST>:<PORT> %h %p

    # 这是笨猫给的示例以及相关说明:
    # 如果文件绝对路径带有空格,请注意
    # - 按照Qiita里文章作者的说法,我们应该使用不带空格的短文件名+'/'作为路径分隔符
    # - 事后发现直接用英文双引号'"'括起来也是可行的,那猫主子们就随便选自己喜欢的写法吧 >_<
    # ProxyCommand D:/PROGRA~2/Git/mingw64/bin/connect.exe -S <SOCKS5-HOST>:<PORT> %h %p
    # ProxyCommand "D:\Program Files\Git\mingw64\bin\connect.exe" -S <SOCKS5-HOST>:<PORT> %h %p
```

---

後日談:

Qiita看到的文章中，没想到还会在2021年用短文件名; 本喵也想表示 "2024惹，怎么还有杂鱼被空格文件名坑到喵q(≧▽≦q)~"

打爆本喵也不会和拟讲，安装Git4Win的时候路径不要带空格或者直接写MinGW的bin路径到PATH里就没这么多问题啦
