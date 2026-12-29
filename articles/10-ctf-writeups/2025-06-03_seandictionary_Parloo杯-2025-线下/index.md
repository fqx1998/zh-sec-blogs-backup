---
title: Parloo杯 2025 线下
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/parloo-bei-2025-xian-xia
published_at: '2025-06-03'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Parloo
- WriteUp
- 应急响应
summary: 就是去济南旅游了，顺带打个比赛。因为不交wp所以后面有几道题队友就没写wp了，没有什么复现价值，各位师傅去找大神的wp看看吧，这里只归个档 Server1：密码未知 Server2：zgsf@456 Server3：zgsf@qwe
  root 密码皆为root WindowsPC：zhangqilingniubi 远程
license: 版权归原作者所有
content_hash: sha256:bf483eb59e7c744b9fee0dd49ef5ddf5851cbb9c9f385789a6645f00e8b6da1b
---

> **原文标题**：Parloo杯 2025 线下
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/parloo-bei-2025-xian-xia>
> **发布日期**：2025-06-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

就是去济南旅游了，顺带打个比赛。因为不交wp所以后面有几道题队友就没写wp了，没有什么复现价值，各位师傅去找大神的wp看看吧，这里只归个档

Server1：密码未知

Server2：zgsf@456

Server3：zgsf@qwe

root 密码皆为root

WindowsPC：zhangqilingniubi

远程桌面账号密码：administrator/rT4*6nB!7qw

修复Server2 GRUB

```
set root=(hd0,gpt2)
linux /boot/vmlinuz-6.11.0-25-generic root=/dev/sda2 ro
initrd /boot/initrd.img-6.11.0-25-generic
boot
```

进入终端后，永久修复

```bash
sudo su root
cd ~
grub-install /dev/sda
update-grub
```

## 应急响应

### 攻击者IP地址1（内网）| Sean

导出/var/log/auth.log查看外部的远程登陆请求

![](./images/01.webp)

发现此内网IP多次尝试登陆，确定为攻击者内网IP

flag{192.168.162.128}

### 攻击者IP地址2（公网）| Sean

![](./images/02.webp)

这个文件提取出来被火绒秒杀，扔沙箱找到外联地址111.170.148.147

![](./images/03.webp)

flag{111.170.148.147}

### 木马文件的md5 | Sean

在C:\Windows\system\a下找到和上题一样的同名文件，并且有1.bat控制启动

![](./images/04.webp)

扔沙箱发现MD5值不同，是两个文件，尝试该MD5，过了

flag{58D14B49AE060C19CC0E7B8F6CF54B8E}

### flag 2 | Sean

![](./images/05.webp)

flag{Hack_Base_area}

### flag 3 | Sean

看浏览器地址栏记录，被删掉了，虚拟机上找不到

![](./images/06.webp)

尝试访问得到

![](./images/07.webp)

flag{666hackis888999}

### flag 6 | Sean

server3下有很多数据库文件，在路径下/var/lib/mysql/userdb/users.ibd打开

![](./images/08.webp)

### flag 7 |

PC上取证大师搜索flag找到文件

![](./images/09.webp)

![](./images/10.webp)

### flag 8.1 | soap

![](./images/11.webp)

![](./images/12.webp)

base64解码

flag{farebneitghbestijyy}

### flag 8.2 | Sean

server2在路径下有该文件\boot\grub\hack.cfg

![](./images/13.webp)

flag{aabb_hongqih9}

### flag 9 |

windows回收站

flag{a1b2c3iamhack}

### flag 10 |

Server2 回收站有flag10

![](./images/14.webp)

## 勒索病毒

### 加密器的文件

![](./images/15.webp)
