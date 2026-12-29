---
title: 【2022春节】52破解解题领红包之番外篇 WriteUp
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/708.html
published_at: '2022-02-15'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- JS动态调试
- 抓包
- 流量分析
summary: 拿到题目，给了.saz和.wacz的网络数据包存档，那肯定是选择.saz啦，毕竟君Fiddler本当上手。 导入一看，很明显是需要把这个m3u8视频给解出来，而/api/drm/这个drm命名一看就是key，所以思路就多起来了：
  如果是标准m3u8加密算法，那么Fiddler开个自动回复然…
license: 版权归原作者所有
content_hash: sha256:670e5bd682fa6cdfd704ac1ade8207cc6cd78a43b8badf6aff2efd9f39486d80
---

> **原文标题**：【2022春节】52破解解题领红包之番外篇 WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/708.html>
> **发布日期**：2022-02-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

拿到题目，给了`.saz`和`.wacz`的网络数据包存档，那肯定是选择`.saz`啦，毕竟君`Fiddler`本当上手。

![file](./images/01.webp)

导入一看，很明显是需要把这个`m3u8`视频给解出来，而`/api/drm/`这个`drm`命名一看就是key，所以思路就多起来了：

1. 如果是标准`m3u8`加密算法，那么`Fiddler`开个自动回复然后`N_m3u8DL_CLI`一把梭。
2. 如果是写在`js`里的加密算法，那么`Fiddler`开个自动回复然后尝试播放。

但是思路一很快就被否决了，因为我看了下`key`是32字节的，但是标准算法是16字节的。

![file](./images/02.webp)

所以那就按思路二来吧。

由于数据包是`https`的，但是域名本身并不存在SSL证书，所以即使开了自动回复也不能正常访问，那么咱给数据包全选然后拉到自动回复里，右键`导出所有`，存起来然后把里面的`https://52tube.mmxxii/`全给替换成`https://www.baidu.com/`这种实际存在SSL证书的域名，任何导入回去就行。

![file](./images/03.webp)

![file](./images/04.webp)

![file](./images/05.webp)

开启自动回复，浏览器直接访问`https://www.baidu.com`，尝试播放发现报错。

![file](./images/06.webp)

于是猜测可能跟上面那个`/api/drm/`数据包有关系，因为那个数据包有一个`h`参数，但是似乎是随机生成的，我尝试访问产生的值和存档里并不一样。

![file](./images/07.webp)

![file](./images/08.webp)

那么就去控制台断点看看吧，看一下这个数据包的调用堆栈，从后往前依次看过去，找找哪个是提交参数的地方。

![file](./images/09.webp)

结果很明显，调用堆栈顶部的那个就是。

![file](./images/10.webp)

在`h`参数那边下个断点，看看`e`变量处理前后是啥关系。

![file](./images/11.webp)

很明显，就是把数据转成十六进制字符串而已，那么追前面去看看`e`的数据源头在哪，尝试改成存档里的应该就行。

![file](./images/12.webp)

`e`果然就是个随机生成的，而且`e`就是源头，那就不怕没改全面漏掉其他地方了，直接写个`js`给`e`赋值就行。

```javascript
let i=0;
e[i++]=0x7b;
e[i++]=0x10;
e[i++]=0x31;
e[i++]=0x1e;
e[i++]=0x6e;
e[i++]=0x31;
e[i++]=0x0f;
e[i++]=0x0d;
e[i++]=0xf0;
e[i++]=0x68;
e[i++]=0xd9;
e[i++]=0xed;
e[i++]=0xe1;
e[i++]=0x04;
e[i++]=0x75;
e[i++]=0xa8;
```

![file](./images/13.webp)

视频成功加载，在`00:12`成功拿到flag。

![file](./images/14.webp)

> `flag{like_sub_52tube}`

---

The End
