---
title: HTB入门靶机及环境配置
author: Kwansh_RL
blog_name: Kwansh_RL's blog
blog_url: https://3a0.top/
source_url: https://3a0.top/p/htb%E5%85%A5%E9%97%A8%E9%9D%B6%E6%9C%BA%E5%8F%8A%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE
published_at: '2025-11-12'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- Cyberspace Security
- CTF
- Web Security
- AI Security
- Penetration Testing
- Offensive
- 靶机
- HTB
summary: 煮波是穷逼，start point中非VIP的题解都在下面了(哭)
license: 版权归原作者所有
content_hash: sha256:ae8456925fcc0a5a864c4cf0fb5a64988b124e6fdcdf5d0b29c82899c9238bd9
---

> **原文标题**：HTB入门靶机及环境配置
> **作者 / 博客**：Kwansh_RL（[Kwansh_RL's blog](https://3a0.top/)）
> **原文链接**：<https://3a0.top/p/htb%E5%85%A5%E9%97%A8%E9%9D%B6%E6%9C%BA%E5%8F%8A%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE>
> **发布日期**：2025-11-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 网络环境配置

pwnbox太吃经济了，所以我使用openvpn

这个直接配置好，点击下载，然后在kali中

```bash
openvpn /../../the path you save your vpnfile
```

不知道为什么，可能我这里封控比较严重，udp协议的ovpn文件是连接不上的，所以我使用了TCP协议的ovpn文件(确实会更稳定些)
看不懂的就去看文档
[HTB_VPN文档](https://help.hackthebox.com/en/articles/5185687-introduction-to-lab-access)

## Starting-Point

这些靶机都是VeryEasy的难度，所以我这里也是简单一写，因为我这个人有很强烈的精神洁癖，要是做事不从头做到尾，就会觉得这件事情我做的很失败，所以我会在这里写一下我打这些VeryEasy靶机的过程(可惜黑五我也没钱氪靶机)

### 靶机Meow

没什么好说的，不会打的去搜别人的

### 靶机Fawn

是个小鹿，想到了🦌
主要就是讲FTP的匿名链接，这个也很基础，不说

靠，打完了发现其实都没啥好说的，就是后面那个redis的redis-cli我确实没接触过，这个的靶机也很简单，算了不写了，有点浪费时间
