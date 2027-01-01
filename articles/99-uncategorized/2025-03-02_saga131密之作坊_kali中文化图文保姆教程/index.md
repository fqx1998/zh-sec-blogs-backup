---
title: kali中文化图文保姆教程
author: saga131密之作坊
blog_name: saga131密之作坊
blog_url: https://saga131.github.io/
source_url: https://saga131.github.io/2025/03/02/kali%E4%B8%AD%E6%96%87%E5%8C%96%E5%9B%BE%E6%96%87%E4%BF%9D%E5%A7%86%E6%95%99%E7%A8%8B
published_at: '2025-03-02'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 虚拟机教程
summary: 最近在准备出一个简单的nc密码题目，先水一篇简单的kali中文化
license: 版权归原作者所有
content_hash: sha256:750e4ea90f3732e8dd28182d288e12fa5b5c0c083c085ef444e8bc1690454283
---

> **原文标题**：kali中文化图文保姆教程
> **作者 / 博客**：saga131密之作坊（[saga131密之作坊](https://saga131.github.io/)）
> **原文链接**：<https://saga131.github.io/2025/03/02/kali%E4%B8%AD%E6%96%87%E5%8C%96%E5%9B%BE%E6%96%87%E4%BF%9D%E5%A7%86%E6%95%99%E7%A8%8B>
> **发布日期**：2025-03-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在准备出一个简单的nc密码题目，先水一篇简单的kali中文化

# kali中文化图文教程

演示用的虚拟机和kali：

![image-20250302103253858](./images/01.webp)

### 步骤一

启动命令行

![image-20250302103407992](./images/02.webp)

### 步骤二

输入

```cmd
sudo dpkg-reconfigure locales
```

![image-20250302103554002](./images/03.webp)

进入界面

![image-20250302103625626](./images/04.webp)

### 步骤三（重点）

用方向键将浮标移动到zh_CN.UTF-8 UTF-8，然后**按空格选中**

![image-20250302103835192](./images/05.webp)

再按tab键选中确定键，按回车

![image-20250302103953832](./images/06.webp)

### 步骤四

选中zh_CN.UTF-8 UTF-8，然后按tab选中确定回车

![image-20250302104037437](./images/07.webp)

出现这种就算成功了

![image-20250302104133683](./images/08.webp)

然后重启一下kali就行了

小tip：重启开机后，会提示你要不要将系统文件夹名称从英文改成中文例如Desktop $\to$ 桌面，建议是最好别改，不然输入命令时还要来回切换中英文。
