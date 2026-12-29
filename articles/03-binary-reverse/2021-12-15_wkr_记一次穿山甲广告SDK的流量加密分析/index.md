---
title: 记一次穿山甲广告SDK的流量加密分析
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/674.html
published_at: '2021-12-15'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- AES
- 安卓逆向
- 穿山甲
summary: 本文章首发于微信公众号Th0r安全，如未授权禁止转载。 前言 穿山甲作为字节的两大广告投放平台之一，用户还是很多的，所以我正好在分析某个app时发现了host为api-access.pangolin-sdk-toutiao.com的广告流量，其数据是加密的，如下：
  request body： respons…
license: 版权归原作者所有
content_hash: sha256:0498bd0f00ac6e35c42659ca786cff3c3038e15e2b6176ba2fb981a2f705b8bc
---

> **原文标题**：记一次穿山甲广告SDK的流量加密分析
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/674.html>
> **发布日期**：2021-12-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 本文章首发于微信公众号[Th0r安全](https://mp.weixin.qq.com/s/QO1OFLKb-tyiiwtDJKCNbw "Th0r安全")，如未授权禁止转载。

## 前言

穿山甲作为字节的两大广告投放平台之一，用户还是很多的，所以我正好在分析某个app时发现了host为`api-access.pangolin-sdk-toutiao.com`的广告流量，其数据是加密的，如下：

request body：

![file](./images/01.webp)

response body：

![file](./images/02.webp)

这一看我就来劲了啊，要不试试看逆向学学大厂的加密思维？

## SDK 获取

所以既然是广告sdk，那么肯定有jar包能直接引用，所以就去穿山甲平台上注册了一下，然后在开发者平台里面找到了下载渠道，但是其提供的下载方式只有maven和直链两种，前者的仓库格式我不太熟，后者只提供了最新版的下载链接，和我们的目标并不一致，而且文件名还是hash的，没法手动改成旧版本的链接。

![file](./images/03.webp)

所以只能硬着头皮去看maven仓库了，打开`https://artifact.bytedance.com/repository/pangle`，发现有个`com`的子目录指向，点进去直接404了。

![file](./images/04.webp)

![file](./images/05.webp)

不过发现url并不是子目录展开，而是直接替换了当前目录，所以猜测可能是因为访问了`/pangle`而不是`/pangle/`造成的bug。

那么再访问`https://artifact.bytedance.com/repository/pangle/`去看看，发现目录结构能正常点击了，那么根据咱们的目标包名和版本找到了`aar`格式的下载链接`https://artifact.bytedance.com/repository/pangle/com/pangle/cn/ads-sdk-pro/4.0.1.9/ads-sdk-pro-4.0.1.9.aar`， 下载了解压得到如下一堆东西。

![file](./images/06.webp)

## Request 加密

先去最醒目的jar里康康代码。

直接全局搜索关键词`cypher`，发现只有一处是符合咱们发送的数据包内容的，直接进去康康。

![file](./images/07.webp)

![file](./images/08.webp)

调用堆栈并不复杂，就是函数名脱敏之后比较呆逼，而且还有函数重载比较影响思路。

大致就是`message`来自于`a(String str)`这个函数，其结果又来自于`"3"+a()+b()+a.a(str, b(), a(a(), 32))`，所以只要一段一段看过去就行。

首先是作为版本标识的`"3"`放在开头，没啥好说的，`a()+b()`的话大概率是两个定长的字符串用来传参，方便服务端解析最后一个核心参数。

先看看`a()`，就是调用`a(16)`，然后确保长度是`32`就算是生成成功了。

![file](./images/09.webp)

至于`a(16)`的话，就是生成指定长度的随机数据然后用`c.a(data)`去处理一下。

![file](./images/10.webp)

![file](./images/11.webp)

懒得看逻辑了，因为并不长所以直接python复现一下康康规律就行，试了一下应该就是个byte转hexstr。

![file](./images/12.webp)

所以结论就是`a()`生成了一个16字节的随机raw串并转成hexstr。

再去康康`b()`，实际上也就是生成了一个8字节的随机raw串并转成hexstr。

![file](./images/13.webp)

最后的str2，是`a.a(str, b, a2)`函数生成的，其中`b`就是上面`b()`生成的；`a2`就是上面`a()`生成好后再`a(..., 32)`处理一下，实际上就是`a[16：32]+a[0:16]`。

![file](./images/14.webp)

然后就是`a.a`这个函数了，跟进去看一下发现是`AES/CBC/PKCS5Padding`的经典加密，`b`当`iv`，`a2`当`key`。

![file](./images/15.webp)

所以这回所有逻辑都拎清楚了，最终的加密后的数据字符串就是`"3"+hexkey[16:32]+hexkey[0:16])+hexiv[0:16])+aes(data, hexkey, hexiv, "CBC", "PKCS5Padding")`。（需要注意的是，这里是把key和iv的hex字符串形式直接当成密钥和偏移量使用，而不是其raw值）

手动测试一下，成功解密。

![file](./images/16.webp)

## Response 解密

由于上面并未发现接收数据包的相关逻辑，于是猜测接收解密的代码在其他文件中，所以一个一个文件看过去，发现`assets`下还有一个压缩包，里面有`classes.dex`文件，那就打开康康代码。

![file](./images/17.webp)

发现三处用于获取`cypher`字段的代码，猜测是用来解密的。

![file](./images/18.webp)

![file](./images/19.webp)

![file](./images/20.webp)

看了几个发现调用的都是同一处解密代码，那基本上就不会有多种逻辑了，直接跟。

![file](./images/21.webp)

乍一看好像和发送加密时的一样啊，但是不知道为啥数据格式和发送不一样，是全base64的，没有hexstr。

尝试直接按加密的方式解密，还真成功了...

![file](./images/22.webp)

---

The End
