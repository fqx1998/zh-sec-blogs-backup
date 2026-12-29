---
title: arch + niri + noctalia-shell安装记录 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2026/01/arch
published_at: '2022-05-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: arch + niri + noctalia-shell安装记录
license: 版权归原作者所有
content_hash: sha256:4cd73101611bc24913e2ef164b6f7cd5b6071258f9814983deb0bfc00e689759
---

> **原文标题**：arch + niri + noctalia-shell安装记录 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2026/01/arch>
> **发布日期**：2022-05-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章记录了作者在Arch Linux系统上安装Niri窗口管理器和Noctalia-shell桌面环境的完整过程。起因是旧笔记本硬盘空间不足，作者选择升级硬件并尝试新的桌面组合。安装Arch Linux过程顺利，随后配置Niri和Noctalia-shell也基本成功，整体桌面体验良好。然而，在尝试运行游戏《三角洲行动》时，由于游戏反作弊机制更新导致无法启动，成为此次尝试的主要遗憾。作者总结认为，对于不玩特定反作弊游戏或只玩已兼容Proton游戏的用户，Arch Linux搭配Niri和Noctalia-shell是值得推荐的组合。

arch + niri + noctalia-shell安装记录

> 本文只是记录非教程，教程见下方参考文献

仅以此文悼念出生未满一周便被安乐的Arch娘

# 起因

跟了我四年多的笔记本512G硬盘又双叒叕爆红了，又到了例行重装系统的时候了

但是这一次我直接选择买一块硬盘，虽然是这价格涨到天际的时候，一块1T PCIE3gen4

别问为什么是pcie3 因为是老电脑 1TB是因为没钱 请各位鸽鸽们打赏点吧

于是打算干脆装个arch + niri + noctalia-shell

反正网上说适配得不错了，一些软件的wayland水土不服也都有教程了

最重要的是，我刷到了linux steam-proton 跑三角洲的教程，我又正好是劳steam服玩家（这里记住下面要考）

# 安装arch

无他唯手熟耳，由于我有多次安装经验，第一次装在物理机上也是一次成功

教程[1](#user-content-fn-1)见下方参考文献

> 此教程[1](#user-content-fn-1)有个小坑，单系统物理机安装时需要注意分区时加上grub分区，作者写在另一个页面了

# 安装niri

这里跟的教程[2](#user-content-fn-2)，但是也没有完全跟着走，因为这里面有一些小坑

这里推荐把依赖都装好后直接在niri配置文件`~/.config/niri/config.kdl`里面加上

Shell

```sh
spawn-at-startup "qs" "-c" "noctalia-shell"
```

然后启动niri，你就能正常使用了图形化了

再根据noctalia-shell官方教程[3](#user-content-fn-3)配置属于自己的桌面环境

# 死因

根据B站和油管的相关视频配置三角洲，结果第一步就卒了

根本打不开，翻评论区才发现，三角洲ACE升级了，添加了完整性检测，替换成卡拉比丘ACE的方法失效了

如有大佬在linux上成功启动三角洲，请务必在评论区踢我

# 总结

如果你不玩游戏或只玩原生或已被proton支持且未被反作弊追杀的游戏（如永劫无间、CS2、LOL、MC等，瓦据说CachyOS做了反反作弊，可以看看是怎么实现的，也可以直接去用CachyOS，它是一个针对游戏进行了优化的Arch分支，也很推荐）

那么非常推荐使用ArchLinux或其分支，并推荐niri+noctalia桌面，除游戏外各方面体验已经非常好了，也比较容易上手了

# 图片展示

> 被QQ压缩了，原图是很清晰的

![niri展示](./images/01.webp)

niri展示

![edge in arch](./images/02.webp)

edge in arch

![winboat (lsw wsl翻版)](./images/03.webp)

winboat (lsw wsl翻版)

![三角洲你怎么这么坏.jpg](./images/04.webp)

三角洲你怎么这么坏.jpg

# 参考文献

## Footnotes

1. [archlinux简明指南](https://arch.icekylin.online/) [↩](#user-content-fnref-1) [↩2](#user-content-fnref-1-2)
2. [Niri安装与配置](https://www.sakimidare.top/posts/niri-manual/) [↩](#user-content-fnref-2)
3. [Noctalia-shell](https://docs.noctalia.dev/) [↩](#user-content-fnref-3)

[#linux](/tags/linux/) [#arch](/tags/arch/) [#wayland](/tags/wayland/) [#niri](/tags/niri/) [#noctalia](/tags/noctalia/) [#shell](/tags/shell/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2026/01/arch/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
