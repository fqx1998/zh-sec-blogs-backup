---
title: Self-Hosted Remote
author: Yolo の Blog
blog_name: Yolo の Blog
blog_url: https://www.yo1o.top/
source_url: https://www.yo1o.top/posts/%E6%8A%98%E8%85%BE%E8%AE%B0/self-hosted-remote
published_at: '2026-12-02'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- Yolo
- CTFer
- SRC
- cve
- agent
- pentest
summary: 自行搭建远程控制，计划VPS中转与局域网直连并行
license: 版权归原作者所有
content_hash: sha256:66d051111ffc78177b82fcf82d78917ec163e7fbb8519381e7ed74b2ffafa1cd
---

> **原文标题**：Self-Hosted Remote
> **作者 / 博客**：Yolo の Blog（[Yolo の Blog](https://www.yo1o.top/)）
> **原文链接**：<https://www.yo1o.top/posts/%E6%8A%98%E8%85%BE%E8%AE%B0/self-hosted-remote>
> **发布日期**：2026-12-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 目录

热爱本身不求回报，但被看见的热爱能走得更远。

![微信 · 扫码赞助](./images/01.webp)

微信

![支付宝 · 扫码赞助](./images/02.webp)

支付宝

![以太坊 (ETH) · 扫码赞助](./images/03.webp)

以太坊 (ETH)

0%

![](./images/04.webp)

### 站点统计

已运行 52 天

最近更新于18 天前

累计记录 14.9k 字

已运行 52 天

思维导图

1. [文章列表](/posts/)
2. ›折腾记 (1)[ctf-study2](/categories/ctf-study/)[wp-vault1](/categories/wp-vault/)[wp-vault/ctf21](/categories/wp-vault/ctf2/)[折腾记1](/categories/%E6%8A%98%E8%85%BE%E8%AE%B0/)
3. ›此文章

# Self-Hosted Remote

2026年12月2日·[#折腾记](/categories/%E6%8A%98%E8%85%BE%E8%AE%B0/)[远程控制](/archive/?tag=%E8%BF%9C%E7%A8%8B%E6%8E%A7%E5%88%B6)/[DIY](/archive/?tag=DIY)·1154 字 6 分钟

浏览量加载中... 分享  朗读

最后更新于 2026-12-02，部分内容可能已过时

人工编写

自行搭建远程控制，计划VPS中转与局域网直连并行

## Backgrounds

> 再见 UU，你好 RustDesk!

UU远程开始收费了哎，网上说，免费版本完全足够使用，只是降了一点点帧率啥的

本来我还是可以接受的，因为我也就远程用电脑写写报告啥的，并不玩游戏。但是我没想到，他们居然把外设键鼠给剪掉了

我平时的使用场景是：笔记本放宿舍里充电，同时还插着网线，我到外面只需要带个平板以及对应的蓝牙键鼠，用起来特别舒服

由于外设部分功能要氪金，对于目前还是学生党的我，感觉这笔支出似乎有点点性价比不高，因此我打算自建远控环境，结合现有条件，我是这样想的：我有一台4g4h的国内VPS，带宽倒也不是太高，但是保守估计效果不差，因此使用VPS中转会作为我远控环境的核心；然后嘛，我平时大多都在学校里，电脑和平板是可以都连校园网的，这玩意是局域网，我连打洞都不需要，直接局域网内远控，效果肯定更好，不过考虑到校园网的稳定问题，因此我计划校园网连接作为远控的第一优先级，如果不好使就回退到VPS

搜集了好多篇相关文章以及视频评测，使用开源项目[RustDesk](https://github.com/rustdesk/rustdesk)的性价比似乎更高

## VPS deploy

使用Docker管理吧，但是在启动服务前，得先配置点安全组，否则客户端连不上或打不了洞

- `TCP 21115-21119`
- `UDP 21116`

将`docker-compose.yml`写好,在这里，我同时配置`hbbs`(ID/信令服务)与`hbbr`(中继服务)

```dockerfile
services:  hbbs:    container_name: rustdesk-hbbs    image: rustdesk/rustdesk-server:latest    command: hbbs -r <你的VPS公网IP>:21117 -k _    volumes:      - ./data:/root    network_mode: "host"    restart: unless-stopped
  hbbr:    container_name: rustdesk-hbbr    image: rustdesk/rustdesk-server:latest    command: hbbr -k _    volumes:      - ./data:/root    network_mode: "host"    restart: unless-stopped
```

显示更多显示更少

使用命令：`docker compose up -d`启动容器

![](./images/05.webp)

dockercompose

这里的公钥Key读完备用，我们在本地配置`rustdesk`的时候，要用

## host deploy

开始配置本地主机设备，它的作用是被控端，这一步倒是轻松，我只需要去官网下载，[传送门](https://github.com/rustdesk/rustdesk/releases/latest)

安装好后，按照下面的步骤配置中继服务器

![](./images/06.webp)

rustdesk

我们只需要填写ID服务器、中继服务器还有Key，前两个空只需要填中转VPS的公网IP，Key的话，就填那个公钥内容即可

上一步配置好后，我们顺手开启固定密码并勾选允许IP直接访问

![](./images/07.webp)

固定密码

![](./images/08.webp)

IP

这样做，方便我们在外面可以无人值守连入

最后比较关键的一点就是防火墙放行`RustDesk`

![](./images/09.webp)

firewall

似乎默认是放行的，但是这一步还是得确认一下

## client deploy

好啦，本地被控端基本上弄完了，接下来去配置下我的平板

![](./images/10.webp)

平板

这里的内容和我上面给被控端的完全一致，倒是可以选择用右上角的导入导出处理

![](./images/11.webp)

id

到最后一步了，我们只需要回到主页，连接这个ID即可，对应的密码是我们前面配置好的固定密码

![](./images/12.webp)

ID

最后来看看延迟信息

![](./images/13.webp)

延迟

看得出来，这个延迟相当优秀，而且屏幕帧率也很高，键鼠我也试过了，使用起来几乎没有延迟的感觉

好啦，几乎配置ok了，最后，我再试试局域网连接

只需要在主页原本的那个输入对方ID的位置输入我本地电脑在局域网里的IP地址即可

因为我是Windows设备，在命令行里运行`ipconfig`即可，找到合适的IP后，直接用固定密码连接

令我惊喜的是，局域网p2p确实要比中转VPS延迟还要低

![](./images/14.webp)

wifi

就这样吧，用起来也挺舒服的，尤其是我将两个配置卡片都保存下来，随点随用

对了，有个细节需要考虑，就是局域网IP可能会变！这是我无法固定的，毕竟我手里没有校园网路由器后台权限，无法做**MAC地址静态绑定**，所以哦，VPS中继这个方案算是100%可以正常运行的，如果是追求更低的延迟或节省服务器流量啥的，那么我们可以通过VPS方案获取校园网新分配的IP，然后重新配置局域网方案

![](./images/15.webp)

2

这篇记录文到这里结束咯

> 再见 UU，你好 RustDesk!

[SSTI study](/posts/ctf-study/ssti_study/)[CTF2 pwn 刷题小记](/posts/wp-vault/ctf2/pwn/)

### 评论区

目录文章评论

日历音乐主题

展开回顶部加友链

[ 音乐 ]

### 音乐

暂未播放

0:00/0:00

暂无歌词

找不到相关结果。

[ contents ]

[ 全部文章 ]

- 折腾记
- [Self-Hosted Remote](/posts/折腾记/self-hosted-remote/ "Self-Hosted Remote")
- ctf-study
- [SSTI study](/posts/ctf-study/ssti_study/ "SSTI study")
- [BlockChain Reentrancy](/posts/ctf-study/blockchain_reentrancy/ "BlockChain Reentrancy")
- wp-vault
- ctf2
- [CTF2 pwn 刷题小记](/posts/wp-vault/ctf2/pwn/ "CTF2 pwn 刷题小记")
