---
title: Self-VM 112复盘
author: qingheling
blog_name: LingMj
blog_url: https://qingheling.github.io/
source_url: https://qingheling.github.io/posts/Self-VM-112%E5%A4%8D%E7%9B%98
published_at: '2026-01-17'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- upload
summary: 难度-Low
license: 版权归原作者所有
content_hash: sha256:55c5e62f8b0e3b9ddacc6b34d0917510d7dd171abef0415cab1d9b5e14504d9e
---

> **原文标题**：Self-VM 112复盘
> **作者 / 博客**：qingheling（[LingMj](https://qingheling.github.io/)）
> **原文链接**：<https://qingheling.github.io/posts/Self-VM-112%E5%A4%8D%E7%9B%98>
> **发布日期**：2026-01-17 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

难度-Low

Posted  Jan 17, 2026

By

*3 min* read

Self-VM 112复盘

 Contents

Self-VM 112复盘

## 网段扫描

```
1
2
3
4
5
6
7
8
9
```

## 端口扫描

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
```

## 获取webshell

[![picture 0](./images/01.webp)](/../assets/images/26ade5d9dcb69ca9201f99eb50379e693bc9bade2d646c666244f2854ba9a70d.png)

> 看到是xml就估计前面是xxe随便选择一个payload即可，网站：https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/XXE%20Injection

[![picture 1](./images/02.webp)](/../assets/images/f77f92ec48ab3f1662031d3253a0f721b878c784772ef53a8cb61ee0773222f3.png)
 [![picture 2](./images/03.webp)](/../assets/images/e9b1585a6d47a438215db847b0bb6e097d94f066c1cd5e3674ac4bf9f1a31bd8.png)
 [![picture 3](./images/04.webp)](/../assets/images/ff1aabdd3335d083c9180b3f09caad29a678238837d5b2935b8ff00771111cca.png)

> 有密码提示是tuf:x:1000:1000:KQNPHFqG**JHcYJossIe:/home/tuf:/bin/bash

> 不过呢有2个**需要去匹配一下，也简单写个简单脚本就行

[![picture 4](./images/05.webp)](/../assets/images/e02accb696b0ad9716e757e6706dfdc7ad328c9a8231bdf786d59eee50f0bf9f.png)

> 用了最扯最朴素方法

[![picture 11](./images/06.webp)](/../assets/images/c59723319665f4e00d975c0330fbee7dc4cca1d50b6d955b8765cc50dde3608f.png)

[![picture 5](./images/07.webp)](/../assets/images/301e28be900ba27bdc8b6ee0a913f038d7570c0467b0ec9a7603211a618a7b58.png)

> 密码跑出来是KQNPHFqG6mJHcYJossIe

## 提权

[![picture 6](./images/08.webp)](/../assets/images/54b9df51c2fdf9437b5c0fb92bccf1494c9976e4bed5937eb332b22fce119e3c.png)

> 这里是预期解不过我没做，实现一手城南花的非预期，我称之为陋室方案

[![picture 7](./images/09.webp)](/../assets/images/19b9589cec1247b11c8d0ad1078383d0dd5711fca3e3efe13f7f58558937482a.png)

> 主要这个方案做出来的时候挺应这句诗的

[![picture 8](./images/10.webp)](/../assets/images/9d435ca58f92d998f2244e38ef633243d500dea74392e97a0c7b2d28758d8096.png)

> 这里有一个关于zabbix的文件，里面是有数据库凭证

> 但是可以看到并没有前端和后端所以这个我们需要利用tuf部署

[![picture 9](./images/11.webp)](/../assets/images/53410d5384e5474531e9e765dbdb67efab5a31b2e6f74cd72989a10fb3fb1467.png)

> 这里我们直接去网站：https://cdn.zabbix.com/zabbix/sources/oldstable/5.0/zabbix-5.0.8.tar.gz获取一下zabbix包然后构建部署前端

> 这个直接演示

[![picture 10](./images/12.webp)](/../assets/images/09d5f2f7cce005c33b0ba72d0c66fe7d06e542b4b43d57898599e580ce9c4158.png)

> 我本地有包，然后需要重新构建对于的数据库，直接利用凭证做

```
1
2
3
4
5
6
```

> 这是对应命令

> 然后有一个问题我直接用对于的web是存在php.ini的很多问题，但是依依修改问题太大，所以我这里自己构建了一个web-ui的这个如果需要直接上我的地址获取：

[![picture 12](./images/13.webp)](/../assets/images/eaeb1c7a9051f1ac64da2f408ddbfc242bcb62ef933c5be8d10b7b4d8ccd5b72.png)

> 到这里需要重启一下靶机

[![picture 13](./images/14.webp)](/../assets/images/b14dacde912a97680ea6a94ebdf595e11a8df4e10a1fbc2f49253a9137a6ad61.png)

> 重启完看到10051端口，就可以但是这个是后端，前端的话需要自己去web-ui启动

[![picture 14](./images/15.webp)](/../assets/images/ee2a625adc96d4966f0707034df1e7acd0328671f8ef8d1e71e2055d1d105e90.png)

> php -S 0.0.0.0:8080启动

[![picture 15](./images/16.webp)](/../assets/images/688d28783de72929788da98d2ca2c4d9c8259a0e40be6d0ac61e3438da799754.png)

> 默认密码都是Admin，zabbix

[![picture 16](./images/17.webp)](/../assets/images/c026bbc6bf231dc0e27062cb29c91d1476791455f559f9c7d3eef6c5b3790c23.png)

> 来到后端就简单了，去管理脚本部分构建，然后监控执行就行

[![picture 17](./images/18.webp)](/../assets/images/c8383abf967e583ece4faffbe48f3d74186eed1ac9839eb041cb8c089a961bdc.png)
 [![picture 18](./images/19.webp)](/../assets/images/e210a9e8889423671491622262f1f9d15502e5614a012c33a94a9df40ec0ae6e.png)
 [![picture 19](./images/20.webp)](/../assets/images/8d114f49d1770bf639709255e3419ac87fa04af3bac0d15cc680bb24d2eb7711.png)

> 连接即可

[![picture 20](./images/21.webp)](/../assets/images/7da625925c0b8d3df33dd868a56bca1fa4559fb7119788e01d20874a5150a38f.png)
 [![picture 21](./images/22.webp)](/../assets/images/e04f192c7b559855880e9debefcf2ccc0cf5d90a0e1404735040efa2daa9f6de.png)

> 到这里想必群里的群友都已经身经百战了，nmap的提权还是很简单的

[![picture 22](./images/23.webp)](/../assets/images/8d99f5c4f99ca411f0116adf4e8f067e0abc71f57258866cb10ee62a1d7413e9.png)

> 新版不是很好看

[![picture 23](./images/24.webp)](/../assets/images/377d10ea8f24ffd6703cbe402e0953229a738e0202cb76e14b248c6c04de722e.png)

> 先构建lue文件然后再输出

[![picture 24](./images/25.webp)](/../assets/images/dffe7fe4d51e392e5ab2202fa89bf024c1e572901f805b2f504a1334430ef2c6.png)

> 到这里就结束了

> userflag:
>
> rootflag:

[Self-VM](/categories/self-vm/)

[upload](/tags/upload/)

This post is licensed under  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  by the author.

Share
