---
title: 获取内网与出口的 ip 地址
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2019/03/19/%E8%8E%B7%E5%8F%96ip
published_at: '2019-03-19'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- Linux
- Python
summary: 获取内网与出口的 ip 地址
license: 版权归原作者所有
content_hash: sha256:8c9cd6abfad351c101563c9c346fd5058ca7cd03ebf8ae2debcc67a204818663
---

> **原文标题**：获取内网与出口的 ip 地址
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2019/03/19/%E8%8E%B7%E5%8F%96ip>
> **发布日期**：2019-03-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

获取内网与出口的 ip 地址

## 内网 ip

> 1. 获取到的 ip 可能会有多个（比如 127.0.0.1 等等），结果用空格隔开

```coq
ifconfig | grep -A 1 "inet" | grep netmask | cut -d " " -f 2 | tr "\n" " "`
```

> 获取到的 ip 只有一个（不需要联网）

```llvm
python -c "import socket;print(socket.gethostbyname(socket.gethostname()))"
```

> 获取到的 ip 只有一个（需要联网）

```scss
python -c "import socket;print([(s.connect(('8.8.8.8', 53)), s.getsockname()[0], s.close()) for s in [socket.socket(socket.AF_INET, socket.SOCK_DGRAM)]][0][1])"
```

**通常 2 与 3 结合使用，利用 cmd1||cmd2 执行，即：执行 cmd1 失败时，执行 cmd2**

```inform7
python -c "import socket;print([(s.connect(('8.8.8.8', 53)), s.getsockname()[0], s.close()) for s in [socket.socket(socket.AF_INET, socket.SOCK_DGRAM)]][0][1])"||python -c "import socket;print(socket.gethostbyname(socket.gethostname()))"
```

## 出口 ip

当 {query} 为空时，就是自己的 ip，不为空时，则查询指定 ip/域名 的信息:

```vim
curl -s https://ip.cn/index.php?ip={query}
```

> update in: 2019-06-07 09:55:58

以上接口似乎失效了，换一个：

```armasm
curl -L tool.lu/ip
```

来呀快活呀

![](./images/01.webp)
