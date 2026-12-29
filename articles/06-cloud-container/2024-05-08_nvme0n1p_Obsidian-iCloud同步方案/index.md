---
title: Obsidian iCloud同步方案
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/obsidian-sync-solution
published_at: '2024-05-08'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- 技术
- 教程
- 生活
summary: 被国内Notion的加载速度吓到了，于是决定抛弃Notion作为知识库。 这个博客的数据还是放在Notion上，但是打算把笔记放在离线的Obsidian上。虽然离线但是那么多设备不同步还是有点烦人。 我有两台需要记笔记的设备：一台Windows本一台iPad
  Air。 期望是通过一个同步的东西在这两个上同步，然后再找一...
license: 版权归原作者所有
content_hash: sha256:6734e6a4e7ac4a5d04b4f424ec478439ed816869a5c5a80bbcd63f0fd63a02bd
---

> **原文标题**：Obsidian iCloud同步方案
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/obsidian-sync-solution>
> **发布日期**：2024-05-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

被国内Notion的加载速度吓到了，于是决定抛弃Notion作为知识库。

这个博客的数据还是放在Notion上，但是打算把笔记放在离线的Obsidian上。虽然离线但是那么多设备不同步还是有点烦人。

我有两台需要记笔记的设备：一台Windows本一台iPad Air。

期望是通过一个同步的东西在这两个上同步，然后再找一个平台存放整体的数据。最开始的想法是直接用Obsidian Sync，但是每个月4$似乎有那么点贵~~ChatGPT/Claude/Perplexity：你说啥？~~

又想着用NAS，但是nas放在家里堆灰了很久，又隔着学校两千多公里，也没办法远程操作，甚至没有公网ip。于是只能作罢。

另外是用github，但是频繁的Git操作会让年末我的墙上多那么一点东西，感觉也不太好用。

最后想到了iCloud，正好是给iPad用完全ok，而且5个G应该问题不大（嗯

### iPad配置

需要注意的需要先在iPad上装好Obsidian，然后新建一个Vault，名字随便取，注意需要勾选`Store in iCloud` 选项。

### Windows配置

回到Windows设置好iCloud同步到某个文件夹，然后下载软件[FreeFileSync](https://freefilesync.org/)，进行设置。

打开如下界面，左边文件夹设置为本地的知识库路径，右边设置为iCloud同步文件夹中Vault的位置。

#### FreeFileSync设置

![](./images/01.webp)

打开设置界面，比较方法改成文件内容，减少工作量。

![](./images/02.webp)

过滤器中添加`.obsidian` 和`.git` ，防止同步杂项进入。

![](./images/03.webp)

同步方法是双向同步

![](./images/04.webp)

确定后保存配置文件，点击 文件-另存为批处理文件 保存批处理。

#### RealTimeSync设置

直接把刚才保存的东西拖到RealTimeSync中，点击文件-另存为保存一个启动脚本。

![](./images/05.webp)

将启动脚本创建一份快捷方式到`shell:startup` ，就能在开机时启动了。
