---
title: MOSS语音合成
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/MOSS
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 本文介绍了如何在百度AI Studio上运行MOSS语音合成项目，包括修复typeguard组件更新导致的报错、环境配置步骤，并提供了预训练模型下载链接。
license: 版权归原作者所有
content_hash: sha256:5f769f5a8fc8b7ecaede06e61da1cc8cdb7a55fa1a96a39afce2bda177973f3d
---

> **原文标题**：MOSS语音合成
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/MOSS>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 效果展示

# 你需要准备的

百度账号
MOSS的语音数据

# 教程

1. 进入[项目地址](https://aistudio.baidu.com/aistudio/projectdetail/5003396)
2. **2023年3月16号typeguard组件更新，最新版本会导致程序报错。在安装环境步骤下面增加下列语句重新运行即可解决：**

   bash

   ```bash
   1!pip freeze | grep typeguard
   2!pip install typeguard==2.13
   ```

   ![MOSS-1](./images/01.webp)
3. 后面跟着视频教程执行即可

# 如果你没有MOSS的语音数据？

可以点击[这个链接(提取码:moss)](https://www.123pan.com/s/7eYKVv-Y6JmH)下载我训练好的模型，放在 inference 目录下解压，在第四步【选择实验模型】的选项中可以选择其他人的模型。（注:MOSS后面的编号是我的训练次数，20000次那个是反面例子）
