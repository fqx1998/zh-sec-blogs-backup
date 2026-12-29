---
title: Windows Subsystem for Android使用教程&体验
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/c622f34f
published_at: '2021-10-21'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- Android
- Windows
summary: 使用方法 必须要Windows 11才能用（ 商店链接:https://www.microsoft.com/store/productId/9P3
license: 版权归原作者所有
content_hash: sha256:aa45c4b2aaa6fc86ef96d7227040c06ff02c21057d63f0b8b0f73c45dd26426b
---

> **原文标题**：Windows Subsystem for Android使用教程&体验
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/c622f34f>
> **发布日期**：2021-10-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 使用方法

必须要Windows 11才能用（

商店链接:`https://www.microsoft.com/store/productId/9P3395VX91NR`

下载地址:[这里](https://store.rg-adguard.net/)

![image-20211021190339461](./images/01.webp)

image-20211021190339461

选择 `Slow Channel`,下载最大的那个

![image-20211021190531291](./images/02.webp)

image-20211021190531291

下载后打开Powershell,运行 `add-appxpackage 文件路径`

![image-20211021190709616](./images/03.webp)

image-20211021190709616

然后即可在你的开始菜单中发现设置

![image-20211021190807028](./images/04.webp)

image-20211021190807028

安装软件的话是用 `adb`连接然后旁加载，可以选择几个合适的软件商店如oppo等，然后便可自己安装应用.

### 体验

用了接近一天，我的感受极差。因为不支持GPU，所以游戏性能≈0，而且只要打开一些稍微占用率高一些的软件~~（如QQ）~~就会闪退。

然后再跑了个分，可以压制865，但是对888等今年的旗舰U还是不足（这其实怪我的CPU太拉了）

![img](./images/05.webp)

img

#### 关于游戏

毕竟不支持GPU，游戏自然就是带不动的。。（当然如果i9也不一定不行）

### 总结

最近各大厂商都发现了微软的优势，分别推出了生态互联的解决方案，但是效果微乎其微。因为Windows 和 Android 中间本来就隔着许 多差异，所以，解铃还须系铃人，只有微软加入这个联合过程，才能更快的融合。

但是微软的这个想法是好的，苹果的生态早已打通，微软只有和Google抱团取暖，分别借助它们两个的市场份额，~~才能对抗谷歌~~，希望以后微软能做出一些更人性化的调整~~（然而他的目标并不是中国）~~

### 补充

群友发现，

![](./images/06.webp)

所以其实WSA只是WSL2的一个副产物（？

最后放上图中的几个链接

<https://www.amd.com/en/support/kb/release-notes/n-rad-win-wsl-support>

<https://www.intel.com/content/www/us/en/download/19344/intel-graphics-windows-11-dch-drivers.html>

<https://developer.nvidia.com/cuda/wsl/download>
