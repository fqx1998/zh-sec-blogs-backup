---
title: 服务器玩耍笔记
author: 3zureus
blog_name: 3zureusの小屋
blog_url: https://azureussimu.github.io/
source_url: https://azureussimu.github.io/2023/12/31/%E6%9C%8D%E5%8A%A1%E5%99%A8%E7%8E%A9%E8%80%8D%E7%AC%94%E8%AE%B0
published_at: '2023-12-30'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Linux
- 碎碎念
summary: 总结了一下这学期学到关于后端的些知识
license: 版权归原作者所有
content_hash: sha256:902745ca58c8f6dc8b40ad9e32786e81b99a9a3fb1092eb8c6e0c012723fa1db
---

> **原文标题**：服务器玩耍笔记
> **作者 / 博客**：3zureus（[3zureusの小屋](https://azureussimu.github.io/)）
> **原文链接**：<https://azureussimu.github.io/2023/12/31/%E6%9C%8D%E5%8A%A1%E5%99%A8%E7%8E%A9%E8%80%8D%E7%AC%94%E8%AE%B0>
> **发布日期**：2023-12-30 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

部署了两个服务端，一个软工的，一个web的（捏妈妈的前端课程还要写后端）

都是springboot写的，反倒是学会了一个自己的图床的搭建。。。

写完打包成jar，丢到服务器上就行，然后执行

```cmd
aurora@aurora-vm-208:~/WebFuckFinal$ jar -xf StoryDragon-4.0-SNAPSHOT.jar
aurora@aurora-vm-208:~/WebFuckFinal$ java org.springframework.boot.loader.JarLauncher
```

就跑起来了，楽。
