---
title: 第一章 应急响应- Linux入侵排查
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/40589cd
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:f565fe3e98ef2b1aa559befb0e79a2f71163e1f9004468899d26574dbd6c8b60
---

> **原文标题**：第一章 应急响应- Linux入侵排查
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/40589cd>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
账号：root 密码：linuxruqin
ssh root@IP
1.web目录存在木马，请找到木马的密码提交
2.服务器疑似存在不死马，请找到不死马的密码提交
3.不死马是通过哪个文件生成的，请提交文件名
4.黑客留下了木马文件，请找出黑客的服务器ip提交
5.黑客留下了木马文件，请找出黑客服务器开启的监端口提交
```

进入`/var/www/html`目录，列出文件

```gdscript3
cd /var/www/html && ls -lah
```

![/posts/40589cd/images/a73a3e5022c968b41f1336548bf048d1.png](./images/01.png)

看到`1.php`，直接读取查看

![/posts/40589cd/images/fd5e702232124705e63f77532e700865.png](./images/02.webp)

木马。密码为`1`
第一问：flag{1}

寻找不死马密码，`grep`和`find`分别对`.php`文件中的`eval`函数进行查找

```
find ./ -name "*.php" | xargs grep "eval"
```

![/posts/40589cd/images/76530a486e40307d8facc014b52443cf.png](./images/03.webp)

发现存在在`shell.php`文件中，使用了md5进行加密，
[md5在线解密破解,md5解密加密](https://www.cmd5.com/default.aspx)

![/posts/40589cd/images/757ff86dea6ab0917b264d492dd3b98d.png](./images/04.webp)

第二问：flag{hello}

判断生成不死马的文件，发现`index.php`文件有`$code`函数，生成不死马
第三问：flag{index.php}

找出木马ip，Linux下一般的木马后缀为`.elf`文件，在一开始的时候，该路径下有一个`shell(1).elf`文件，sftp传回本地，上传到微步云沙盒中分析

![/posts/40589cd/images/d5052413b65ff71d0a855bdc947e2698.png](./images/05.webp)

拿到ip
第四问：flag{10.11.55.21}

给与样本权限，然后打开另一个终端，

```
screen -S 1
1
chmod 777 'chmod(1).elf'
ctrl+a+d

netstat -antlp | more
```

![/posts/40589cd/images/4605098c1267a005b7fe35fd6b1341a9.png](./images/06.webp)

恶意ip开启的端口为3333
第五问：flag{3333}
