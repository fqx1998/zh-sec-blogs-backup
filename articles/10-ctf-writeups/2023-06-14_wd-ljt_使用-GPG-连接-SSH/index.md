---
title: 使用 GPG 连接 SSH
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0614/1000.html
published_at: '2023-06-14'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: Windows 此处介绍的方法需要 gpg 2.4.0 以上版本，可通过 gpg --version 检查，以 …
license: 版权归原作者所有
content_hash: sha256:3ebcbc5bdc27eb0b0272b13c937834ccedcf3491caffbe52300ebb04c65376c2
---

> **原文标题**：使用 GPG 连接 SSH
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0614/1000.html>
> **发布日期**：2023-06-14 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2023-06-14
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
6221 阅读

## Windows

此处介绍的方法需要 gpg 2.4.0 以上版本，可通过 `gpg --version` 检查，以下版本仍需`wsl-ssh-pageant`等方法，可自行检索

本文假设你已经创建好了 Authenticate 用途的 subkey，可参考[本文](https://www.wd-ljt.com/post/1104/914.html)或自行检索

在 `%AppData%\gnupg\gpg-agent.conf` 中写入一行:

`enable-win32-openssh-support`

运行 `gpg --list-keys --with-keygrip` 获取 [A] Subkey 的 keygrip（`Keygrip =` 后的内容）

在 `%AppData%\gnupg\sshcontrol` 中写入你的 keygrip，以 LF 换行符的空行结尾

删除或设置 `SSH_AUTH_SOCK` 环境变量为 `\\.\pipe\openssh-ssh-agent`

重启 gpg-agent:

`gpg-connect-agent killagent /bye
gpg-connect-agent /bye`

有 `connection to the agent established` 的提示即可

运行 `ssh-add -L` 可获取对应的公钥

---

gpg agent 并不会开机自启，可在任务计划中（win+r，taskschd.msc）创建自启任务，触发器填写登录时

"C:\Program Files (x86)\GnuPG\bin\gpgconf.exe"

--launch gpg-agent

![](./images/01.webp)

## Linux

`echo enable-ssh-support > ~/.gnupg/gpg-agent.conf`

按照上文同样的方法填写 ~/.gnupg/sshcontrol

修改 ~/.bashrc（或~/.zshrc），添加下列内容

```
export SSH_AUTH_SOCK=$(gpgconf --list-dirs agent-ssh-socket)
gpgconf --launch gpg-agent
```

THE END

xml version="1.0" standalone="no"?

1

分享

二维码

xml version="1.0" standalone="no"?
 海报

使用 GPG 连接 SSH

Windows
此处介绍的方法需要 gpg 2.4.0 以上版本，可通过 gpg --version 检查，以下版本仍需wsl-ssh-pageant等方法，可自行检索
本文假设你已经创建好了 Authe……

![](./images/02.webp)

[2023 数字中国创新大赛网络数据安全产业人才挑战赛 数据安全 数据分析 敏感数据泄露识别 Writeup](https://www.wd-ljt.com/post/0404/984.html)

[<<上一篇](https://www.wd-ljt.com/post/0404/984.html)

[Yubikey 5C NFC 探索之旅](https://www.wd-ljt.com/post/0614/897.html)

[下一篇>>](https://www.wd-ljt.com/post/0614/897.html)

文章目录

关闭

目 录
