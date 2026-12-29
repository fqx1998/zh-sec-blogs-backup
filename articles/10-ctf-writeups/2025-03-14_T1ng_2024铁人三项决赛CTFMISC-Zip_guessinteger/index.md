---
title: 2024铁人三项决赛CTFMISC-Zip_guessinteger
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/62470aa
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:5b40540cc82fae64c6cc815b1bf765ef4ed461f7a903190f5c1cb468c19d7c3b
---

> **原文标题**：2024铁人三项决赛CTFMISC-Zip_guessinteger
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/62470aa>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
ZIP包竟然加密了，快上我的暴力破解工具。难道我需要一个量子算力吗？能否使点巧力猜猜？
```

看到了`store`压缩方式，猜测需要明文攻击，而且压缩包名字较长大于12字符

```
echo -n 'breakthroughentry.txt' > 1.txt
```

bkcrack攻击部分明文，将明文`breakthroughentry.txt`写到1.txt中，偏移值为`30`，进行攻击

![/posts/62470aa/images/403ae6da5151acd9a07ec85d51df2f46.png](./images/01.webp)

```
./bkcrack -C zip_guessinteger.zip -c breakthroughentry.txt+flag.txt.zip -p 1.txt -o 30
```

![/posts/62470aa/images/150d4f3928cc5750a776975e0e07c0cc.png](./images/02.webp)

拿到key创建相同内容的压缩包

```
./bkcrack -C zip_guessinteger.zip -k 003e5ac3 885a9927 00c436d9 -U 123.zip
```

![/posts/62470aa/images/b2133c34090fdaad4d8173a9274a4476.png](./images/03.webp)

让我们研究`guessinteger`文件，在linux下缺少动态链接库，使用IDA看一下

![/posts/62470aa/images/e98d3b592903b6353bb1ba716852ab68.png](./images/04.png)

创建了一个名为 `breakthroughentry.txt` 的文件，并向其中写入一些鼓励性的消息。
直接拿出来，注意`/r/n`

```
Hi.boys and girs. good luck for you!
But this file contains no flag,you need to try more other methods.
but this file is a great milestone for your success!
Best wishes for you.
```

明文使用360压缩zip

![/posts/62470aa/images/c2a978b45a6a75ef8d771c6937629c5e.png](./images/05.webp)

拿到flag

![/posts/62470aa/images/7195efe5b1bb69f58a868634fa539821.png](./images/06.webp)
