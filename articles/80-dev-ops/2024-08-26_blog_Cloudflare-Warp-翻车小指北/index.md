---
title: Cloudflare Warp 翻车小指北
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/how-to-setup-cloudflare-warp
published_at: '2024-08-26'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 胶拟如何安装并设置Cloudflare Warp-Cli
license: 版权归原作者所有
content_hash: sha256:68c9ed779805d99264a37671c9733f599a90e8498205a3119606fde6bb511fad
---

> **原文标题**：Cloudflare Warp 翻车小指北
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/how-to-setup-cloudflare-warp>
> **发布日期**：2024-08-26 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Nyan~ 大家晚上好捏, 今天博客宕机惹 vw (因为系统升级)

升级过程中, systemd-resolved 莫名其妙被卸载惹, 害得本喵小破服务器差点霉法上网 ~~不过这不是重点~~

之后发现我的 Warp 客户端怎么没有了 ( ┭┮﹏┭┮ ) , 经过CloudflareWarp的官网 one.one.one.one 指引, 再次找到了 [Warp软件源](https://pkg.cloudflareclient.com/)

接下来让猫猫傻眼的事情发生惹: 咦惹, 本喵的Debian Trixie还霉写着支持

……经过一番折腾, 下载到 CloudflareWarp 安装包, 安装~~(然后不出意外的出意外惹)~~, 发现本喵WarpCli的破设置怎么掉惹

由于害怕咱小服务器被恶意第三方脚本霍霍, 自己重新倒腾了一下设置, 笨猫又觉得自己学废惹 于是在此刻下记录 `(*>﹏<*)′喵~

======    🐾 🐾 🐾 不太优雅的分隔线 🐾 🐾 🐾    ======

安装过程: 略 >_<

查看当前客户端注册状态: `warp-cli registration show`

注册客户端: `warp-cli registration new`

and ……如果不出意外的话, ssh应该会断掉 原因是CloudflareWarp默认开启的是虚拟网卡, 如果需要修改为“仅代理模式”(监听某个特点Socks端口) 还需要切Warp的工作模式

如果不想刚连上Warp就要紧急VNC救机的话, 请务必先切换工作模式哦

切换工作模式: `warp-cli mode <模式>` 可选的模式有: `warp` `doh` `warp+doh` `dot` `warp+dot` `proxy` `tunnel_only` (本喵因为要设置为“仅代理模式”使用, 故执行 `warp-cli mode proxy` )

此时聪明的你肯定发现, 咱还没设置Socks的监听端口呢, 所以设置Socks的监听端口命令是什么捏? ~~才不告诉你呢, 雜魚~~~ 使用 `warp-cli proxy port <端口>` 就可以设置好啦~ 是不是很方便 ♡

喵……到这里其实设定就结束了哦, 停止连接 和 开启连接 的命令分别是 `warp-cli connect` `warp-cli disconnect` 不要搞忘喵 wv

### !!!警告!!!

本篇博文提供的信息仅供参考，作者不对因使用本博文内容而产生的任何法律后果负责。请务必遵守当地法律法规，勿用于非法用途。

---

附件:  X86架构: [CloudflareWarp_224.6.497-1_amd64.deb](https://github.com/HanaKDev/HanaKDev.github.io/raw/attachment/cloudflare-warp_2024.6.497-1_amd64.deb) ARM架构: [CloudflareWarp_224.6.497-1_arm64.deb](https://github.com/HanaKDev/HanaKDev.github.io/raw/attachment/cloudflare-warp_2024.6.497-1_arm64.deb)

补登记的附加信息:

从 2024年9月开始, warp-cli 的 `warp-cli teams-enroll-token` 可能已不再有效, 取而代之的是 `warp-cli registration token` 用法与之前的 teams-enroll-token 相同；此外 MASQUE Protocol 已全平台上线, 有需要的企业或部门可以开启这个实验性质的功能 大家晚安,meow~ [at 2024年9月10日]
