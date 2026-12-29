---
title: Jrebel 反代激活
author: inkss
blog_name: 枋柚梓博客
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/89be439
published_at: '2018-09-08'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- JRebel
- JetBrains
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍 JRebel 的反代激活方法，包括所需工具（ilanyu/ReverseProxy、GUID 生成器等）、激活步骤及设置离线模式（180 天）等内容。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:f1bce2205a5923eb6c19bea3bc67649ab3b33667a117036ef507f7802ddaf055
---

> **原文标题**：Jrebel 反代激活
> **作者 / 博客**：inkss（[枋柚梓博客](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/89be439>
> **发布日期**：2018-09-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

JRebel 的社区激活取消了，不能用分享到脸书的方式激活插件了，有点桑心。搜索了一番激活方法，于此记录。

## 1 准备工具

- 在 [ilanyu/ReverseProxy](https://github.com/ilanyu/ReverseProxy) 下载工具，相应操作系统选择自己对应的版本。
- 在 [Online GUID Generator](/link.html?target=https://www.guidgenerator.com/online-guid-generator.aspx) 获取一串 GUID，记录之。
- IDEA 上在线下载 JRebel 插件。

## 2 激活

- 运行步奏一下载的程序（如果端口冲突参考 GitHub 文档使用帮助）。
- 修改本机 Hosts 文件，对于 Windows 目录为：`C:\Windows\System32\drivers\etc`

```shell
# 任意添加一个网站代理到本地回环上
127.0.0.1 omg.cc
```

- IDEA 中打开 JRebel 的激活界面。URL 处填写 `http://omg.cc:8888/你找的GUID`

## 3 以上

哦，记得将激活类型改为 work offline，离线 180 天，不然每次开还是有些麻烦的。
