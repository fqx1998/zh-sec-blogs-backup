---
title: 第一章 应急响应-webshell查杀
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/f51da71
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:8245a6d3fe5da7fecc01b1c1ba9c2ce39dea135844e89685d7ebc90a6d310559
---

> **原文标题**：第一章 应急响应-webshell查杀
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/f51da71>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
靶机账号密码 root xjwebshell
1.黑客webshell里面的flag flag{xxxxx-xxxx-xxxx-xxxx-xxxx}
2.黑客使用的什么工具的shell github地址的md5 flag{md5}
3.黑客隐藏shell的完整路径的md5 flag{md5} 注 : /xxx/xxx/xxx/xxx/xxx.xxx
4.黑客免杀马完整路径 md5 flag{md5}
```

ssh连接，尝试手动查询
进入/var/www/html目录

```gdscript3
cd /var/www/html
```

由于查询内容为webshell，所以文件后缀为.php，文件中应该会有eval()函数，构造命令

```
find ./ -name "*.php" | xargs grep "eval"
```

xargs命令通常与管道命令一起使用。例如，可以使用_find_命令查找文件，然后使用xargs将查找到的文件列表作为_rm_或其他命令的参数。

![/posts/f51da71/images/0fa1997e24682dec374fd848d022171f.png](./images/01.webp)

发现所给的三个文件中都符合要求，逐个排查

![/posts/f51da71/images/4204d5540267a93314f360b10b9206ca.png](./images/02.webp)

在gz.php中找到了第一问flag
1：flag{027ccd04-5065-48b6-a32d-77c704a5e26d}
还是这个文件，其中有一个key值

![/posts/f51da71/images/e25778c19b15f3a48605b282108c8a2b.png](./images/03.webp)

具体代表什么不清楚，尝试进行搜索

![/posts/f51da71/images/adcf48b5aa32511ccd38726464ee62da.png](./images/04.webp)

发现是哥斯拉，所以找到哥斯拉在github的地址（[BeichenDream/Godzilla: 哥斯拉](https://github.com/BeichenDream/Godzilla))进行md5得到第二问结果

```
echo -n "https://github.com/BeichenDream/Godzilla" |md5sum |cut -d " " -f1
```

2：flag{39392de3218c333f794befef07ac9257}
接下来继续分析剩下的可疑文件，

![/posts/f51da71/images/5d337ffd3267617fa14d315dedcbdd6c.png](./images/05.webp)

发现在`ls`时，`.Mysqli.php`文件并没有显示，`ls -lah`命令显示出了隐藏文件。所以隐藏的Shell的路径为`/var/www/html/include/Db/.Mysqli.php`

```gdscript3
echo -n "/var/www/html/include/Db/.Mysqli.php" |md5sum |cut -d " " -f1
```

3：flag{aebac0e58cd6c5fad1695ee4d1ac1919}

最后一个查找免杀码的完整路径。首先先了解一下PHP免杀一般的手段，字符串异或、base、rot13等。对base编码进行查找

```
find ./ -name "*.php" | xargs grep "base64"
```

![/posts/f51da71/images/029ce49952797a1b5d469506cbee1e8b.png](./images/06.webp)

根据路径，md5，拿到flag

```gdscript3
echo -n "/var/www/html/wap/top.php" |md5sum |cut -d " " -f1
```

4：flag{eeff2eabfd9b7a6d26fc1a53d3f7d1de}
