---
title: 【Note】SCP文件传输命令
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2019/12/26/articles/2019/12/26/1577350330050.html
published_at: '2019-12-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Note
- 小笔记
summary: SCP文件传输命令从本地将文件（夹）传输到服务器123$ scp -r [localFile_path] [server_username]@[server_ip]:[server_filePlace_path]# e.g.
  $ scp -r ~/Download/testFolder/ root@192.168.1....
license: 版权归原作者所有
content_hash: sha256:bd9e948f7896dc41e92c96513cfa2f410a97cf01596787fb42f7183e933857f9
---

> **原文标题**：【Note】SCP文件传输命令
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2019/12/26/articles/2019/12/26/1577350330050.html>
> **发布日期**：2019-12-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# SCP文件传输命令

## 从本地将文件（夹）传输到服务器

```shell
$ scp -r [localFile_path] [server_username]@[server_ip]:[server_filePlace_path]
# e.g.
$ scp -r ~/Download/testFolder/ [email protected]:/root
```

## 将服务器上的文件（夹）传输到本地

```shell
$ scp -r [server_username]@[server_ip]:[server_file_path] [localFilePlace_path]

# e.g.
$ scp -r [email protected]:/root ~/Download/
```
