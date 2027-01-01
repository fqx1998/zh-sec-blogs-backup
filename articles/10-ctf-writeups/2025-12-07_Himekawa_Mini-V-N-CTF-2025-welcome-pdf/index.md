---
title: Mini V&N CTF 2025 - welcome.pdf
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2025/12/minivnctf2025-welcomepdf
published_at: '2025-12-07'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- CTF
- WP
summary: 先放解题情况，其实解数是在预期之内的 Mini V&N CTF 2025 welcome.pdf WP 首先下载附件，zip 提示加密，里面有两个文件，分别是welcome.pdf和welcome.7z 第一步伪加密很简单，用010去压缩包尾部把全局方式位标记从09
  00改成00 00即可，两个文件都需要修复 随后解压...
license: 版权归原作者所有
content_hash: sha256:958f1f5d5a0358f6a0eba61b45c64515f5cfab6fb8bb01cb7ed0619c3a25819f
---

> **原文标题**：Mini V&N CTF 2025 - welcome.pdf
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2025/12/minivnctf2025-welcomepdf>
> **发布日期**：2025-12-07 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

先放解题情况，其实解数是在预期之内的

![20251207235334-2025-12-07-23-53-35](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251207235334-2025-12-07-23-53-35.png)

## Mini V&N CTF 2025 welcome.pdf WP

首先下载附件，zip 提示加密，里面有两个文件，分别是`welcome.pdf`和`welcome.7z`

![20251208000015-2025-12-08-00-00-16](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208000015-2025-12-08-00-00-16.png)

第一步伪加密很简单，用010去压缩包尾部把全局方式位标记从`09 00`改成`00 00`即可，两个文件都需要修复

![20251208000546-2025-12-08-00-05-46](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208000546-2025-12-08-00-05-46.png)

随后解压缩得到 pdf 和被加密的 7z 压缩包(这里选择了文件名加密，所以是看不到内容的)

![20251208000659-2025-12-08-00-06-59](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208000659-2025-12-08-00-06-59.png)

观察pdf，在十六进制编辑器下出现了不少`20`和`09`数据，可以推测是使用了pdf隐写

![20251208001427-2025-12-08-00-14-28](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208001427-2025-12-08-00-14-28.png)

这里补上相关的技术细节（来源于网络）

![20251208001214-2025-12-08-00-12-14](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208001214-2025-12-08-00-12-14.png)

需要使用一个pdf隐写的工具`wbStego4open`，官网：<https://www.bailer.at/wbstego/>

![20251208000831-2025-12-08-00-08-31](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208000831-2025-12-08-00-08-31.png)

直接使用空密码Decode可以得到一个字符串，是7z压缩包的密码：`fHsi9qhd#3`

![20251208001742-2025-12-08-00-17-43](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208001742-2025-12-08-00-17-43.png)

解压后得到四张JPG图片，`ku ming yuan yang`😮

![20251208001833-2025-12-08-00-18-33](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208001833-2025-12-08-00-18-33.png)

看到这个标志性的角应该就知道是汉信码了，把四张图用PS拼一下，得到完整汉信码

![20251208001905-2025-12-08-00-19-05](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208001905-2025-12-08-00-19-05.png)

但是由于深浅色对比反过来了，直接扫是扫不出来的，需要简单做一下处理(反向+拉高对比度)

![20251208002947-2025-12-08-00-29-47](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208002947-2025-12-08-00-29-47.png)

扫描得到前半flag`VNCTF{Un10n_7`

![qq_pic_merged_1765124924740-2025-12-08-00-28-57](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/qq_pic_merged_1765124924740-2025-12-08-00-28-57.jpg)

随后再对四张图片进行分析，StegSolve可以看到RGB各通道是有一点猫腻的，邻近像素之间有细微差异，并且部分通道有一定对称性

![20251208003130-2025-12-08-00-31-30](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208003130-2025-12-08-00-31-30.png)

LSB提取仍然是有原图片特征的，提取文本/数据也确实没有什么有价值的信息

![20251208003315-2025-12-08-00-33-15](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208003315-2025-12-08-00-33-15.png)

这时候是可以尝试盲水印的，可以使用watermarkH水印工具，提取发现每张图片的确有信息

> 盲水印算法可以有效抵抗模糊，图片覆盖，椒盐噪声，亮度变化，裁剪带来的影响，甚至连截图也能提取出水印
>
>
> ![20251208003938-2025-12-08-00-39-38](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208003938-2025-12-08-00-39-38.png)
>
>
> 四张图，每张图上有4个padding为2的Unicode，一共是16个，全部提取出来并手动补0

得到

```
\u0065\u0061\u0072\u006E\u005F\u0046\u0072\u0030\u0072\u006E\u0043\u004E\u0071\u0077\u0071\u007D
```

CyberChef解码得到后半段，拼成完整flag：`VNCTF{Un10n_7earn_Fr0rnCNqwq}`

![20251208004251-2025-12-08-00-42-51](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251208004251-2025-12-08-00-42-51.png)
