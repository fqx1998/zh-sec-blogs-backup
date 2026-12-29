---
title: 第四章 windows实战-emlog
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/4583f0a
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:c409d422d19b6a992ac78d5f39513545933596062b93147f104ce5edec32ec3c
---

> **原文标题**：第四章 windows实战-emlog
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/4583f0a>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
通过本地 PC RDP到服务器并且找到黑客植入 shell,将黑客植入 shell 的密码 作为 FLAG 提交;
通过本地 PC RDP到服务器并且分析黑客攻击成功的 IP 为多少,将黑客 IP 作为 FLAG 提交;
通过本地 PC RDP到服务器并且分析黑客的隐藏账户名称,将黑客隐藏账户名称作为 FLAG 提交;
通过本地 PC RDP到服务器并且分析黑客的挖矿程序的矿池域名,将黑客挖矿程序的矿池域名称作为(仅域名)FLAG 提交;
```

远程连接，发现桌面有个`phpstudy`找到其中的`www`的目录。

![/posts/4583f0a/images/0faeddd22efc2287dc51d6563ed51054.png](./images/01.webp)

![/posts/4583f0a/images/b483742e029fc692ab2000ca8fd5cc74.png](./images/02.webp)

用D盾扫一下，查找到`shell.php`木马文件的位置

![/posts/4583f0a/images/1980b7936f2e8d3ede37cf9a8239faf2.png](./images/03.webp)

查看一下`shell.php`文件，默认密码`rebeyond`，

![/posts/4583f0a/images/f776b5e9edf6b86b671aacad72ca5cbe.png](./images/04.png)

第一问：flag{rebeyond}

去查找日志文件，发现Nginx的目录的大小为0，所以存在在Apache日志文件，打开日志文件，ctrl+f查找一下`shell.php`

![/posts/4583f0a/images/405da42893e994ecdfa4f383b3677519.png](./images/05.png)

发现ip为`192.168.126.1`多次利用`shell.php`进行代码执行或文件操作。
第二问：flag{192.168.126.1}

找出黑客隐藏的用户名称，检查靶机的用户组即可

![/posts/4583f0a/images/2459966c0ab5426f10c929d1322241c0.png](./images/06.webp)

发现可疑用户

![/posts/4583f0a/images/e41b749eac5be5257a8b2a59d1af3ce0.png](./images/07.webp)

第三问：flag{hacker138}

查找一下hacker用户下的文件

![/posts/4583f0a/images/28c6aba39891c59212bfbe1c630c3949.png](./images/08.webp)

反编译一下
[pyinstxtractor/pyinstxtractor.py at master · extremecoders-re/pyinstxtractor](https://github.com/extremecoders-re/pyinstxtractor/blob/master/pyinstxtractor.py)

![/posts/4583f0a/images/71d010f382f4d0cb8d12857b8504e899.png](./images/09.webp)

![/posts/4583f0a/images/1c1588f235c153ca4d9545ca1ccb06df.png](./images/10.webp)

010查看一下文件，找到了域名

![/posts/4583f0a/images/4fd4d166ef6a9294c00dabe0e4b002bd.png](./images/11.webp)

第四问：flag{wakuang.zhigongshanfang.top}
