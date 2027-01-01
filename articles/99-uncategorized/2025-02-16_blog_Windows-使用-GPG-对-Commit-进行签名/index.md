---
title: Windows 使用 GPG 对 Commit 进行签名
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/sign-git-commit-with-gpg-under-windows
published_at: '2025-02-16'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 喵喵喵?标题没想好其实qaq1.前往GpG4Win网站下载GpG4Win安装程序2.安装GpG4Win(安装的时候一定要勾选Kleopatra喵，咱需要使用这个工具来创建、管理证书)3.如果还没有安装Git的话,还需要再安装Git哦,如果已经提前安装好惹,就要检查一下环境变量哦
  也就是需要把Gpg4Win的安装路径,移...
license: 版权归原作者所有
content_hash: sha256:609df898d12c64192f9953f74fcf0bf9ac93678069d9be893e7b2cb77572669e
---

> **原文标题**：Windows 使用 GPG 对 Commit 进行签名
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/sign-git-commit-with-gpg-under-windows>
> **发布日期**：2025-02-16 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

喵喵喵? 标题没想好其实 qaq

1. 前往 [GpG4Win 网站](https://gpg4win.org/get-gpg4win.html) [下载 GpG4Win安装程序](https://gpg4win.org/thanks-for-download.html)

2. 安装 GpG4Win (安装的时候一定要勾选Kleopatra喵，咱需要使用这个工具来创建、管理证书)

![Gpg4Win-Component-Installation-Selection-Interface.png](./images/01.webp)

3. 如果还没有安装Git的话, 还需要再安装Git哦, 如果已经提前安装好惹, 就要检查一下环境变量哦

![Gpg4Win-Edit-the-Windows-System-Environment-Variables.png](./images/02.webp)

   也就是需要把 Gpg4Win 的安装路径, 移动到 Git 安装路径上面, 此时如果重新打开 Windows命令提示符执行 `where gpg.exe` 就会看到 Gpg4Win 提供的 gpg 程序在 Git 提供的的 gpg 程序上面啦 (默认情况下系统将会使用找到的第一个 gpg 程序)

![Gpg4Win-where-gpg-Command-Execution-Result.png](./images/03.webp)

4. 然后咱们就要打开 Kleopatra 程序开始操作惹

先开始填写用户名和邮箱 (建议勾选使用密码保护密钥喵)

![Gpg4Win-Kleopatra-Create-KeyPair-01.png](./images/04.webp)

如果需要不限制过期时间, 还要额外操作一下哦

![Gpg4Win-Kleopatra-Create-KeyPair-02.png](./images/05.webp)

5. 创建密钥成功之后就要去 Git 里配置惹

先执行 `gpg --list-secret-keys --keyid-format=long`

![Git-Setting-Up-GpgSign-01.png](./images/06.webp)

可以看到 sec   ed25519/XXXXXXXXXXXXXXXX 2025-05-08 [SC] 类似的输出

然后需要设置它为默认 git 签名密钥的话, 执行 `git config --global user.signingkey XXXXXXXXXXXXXXXX`

还要再默认开启喵 `git config --global commit.gpgSign true`

备注: 如果提示 No secret key 的话, 需要执行 `git config --global gpg.program "<GPG程序路径>"` 哦 ("<GPG程序路径>" 即是指第三步中看到的Gpg4Win提供的 gpg 程序路径, 拿本喵举例的话, 这条命令就应该是 `git config --global gpg.program "D:\Applications\GnuPG\bin\gpg.exe"` )

参考自  <https://www.liesauer.net/blog/post/sign-git-commit-with-gpg-under-windows.html>
