---
title: 猫佬的魔改脚本贴心食用教程
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/how2do/44.html
published_at: '2020-05-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Wankko Ree's Blog
summary: '[begin]首[/begin]先，打开Bilibili-LRHH by pjy612 on GitHub，给猫佬的项目点个Star{{doge}}好吧这步不是必须的。不过还是强烈建议看完GitHub的README.md！
  如何安装 1.选择镜像 选择镜像是一个重要的环节，这决定了你能否顺利安装脚本以及保证后续的更新…'
license: 版权归原作者所有
content_hash: sha256:d3223529a37ccce80065615524eea30a2a20ed1f3b2b7a908970c56ca806481d
---

> **原文标题**：猫佬的魔改脚本贴心食用教程
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/how2do/44.html>
> **发布日期**：2020-05-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

首先，打开[Bilibili-LRHH by pjy612 on GitHub](https://github.com/pjy612/Bilibili-LRHH)，给猫佬的项目点个**Star**

![bili_smilies](./images/01.png)

~~好吧这步不是必须的。~~**不过还是强烈建议看完GitHub的`README.md`！**

---

## 如何安装

### 1.选择镜像

**选择镜像是一个重要的环节，这决定了你能否顺利安装脚本以及保证后续的更新。**
点击下面几个镜像的其中一个，即可弹出脚本的安装页面。若镜像无法访问请选择其他镜像。

1. [GitHub](https://github.com/pjy612/Bilibili-LRHH)的[原始镜像](https://github.com/pjy612/Bilibili-LRHH/raw/master/Bilibili%E7%9B%B4%E6%92%AD%E9%97%B4%E6%8C%82%E6%9C%BA%E5%8A%A9%E6%89%8B-%E9%AD%94%E6%94%B9.user.js) `原始镜像，最快更新，移动网络可能无法连接`
2. [@这里是长江](https://space.bilibili.com/10133435)的[镜像](https://wkr.moe/Bilibili-LRHH/Bilibili%E7%9B%B4%E6%92%AD%E9%97%B4%E6%8C%82%E6%9C%BA%E5%8A%A9%E6%89%8B-%E9%AD%94%E6%94%B9.user.js) `每一小时与原始镜像同步一次`（5月中旬后无法正常安装和更新的问题已修复，请所有使用此镜像的同道重新安装一次。Orz，致歉！）
3. [@八蓝米科技丶官方号](https://space.bilibili.com/295109766)的[镜像1](https://files.8mi.tech/blrhh.user.js)、[镜像2](https://blrhh.home.8mi.tech:444/blrhh.user.js)
4. [186526](https://186526.xyz)的[镜像1](https://cdn186.cf/Bilibili%E7%9B%B4%E6%92%AD%E9%97%B4%E6%8C%82%E6%9C%BA%E5%8A%A9%E6%89%8B-%E9%AD%94%E6%94%B9.user.js)、[镜像2](https://cf.186526.xyz/Bilibili%E7%9B%B4%E6%92%AD%E9%97%B4%E6%8C%82%E6%9C%BA%E5%8A%A9%E6%89%8B-%E9%AD%94%E6%94%B9.user.js)、[镜像3](https://bd.cf.186526.xyz/Bilibili%E7%9B%B4%E6%92%AD%E9%97%B4%E6%8C%82%E6%9C%BA%E5%8A%A9%E6%89%8B-%E9%AD%94%E6%94%B9.user.js)

> 每个镜像都将脚本内的检查更新方式改为了镜像自身，防止因连不上原始镜像而无法自动更新或检查更新。
>
> > 不同镜像的脚本功能是一模一样的（当版本号相同时）

### 2.检查引用源可用性

安装完脚本后，请前往`Tampermonkey`的脚本编辑页面，在`14`、`15`行（可能有变动）找到如下两行的源。

```javascript
// @require      https://greasyfork.org/scripts/390500-bilibiliapi-plus/code/BilibiliAPI_Plus.js
// @require      https://js-1258131272.file.myqcloud.com/OCRAD.min.js
```

自己打开源的链接查看能否正常访问源，如未显示连接失败则表示源可用，用你测试可用的源替换掉脚本内置的源，然后保存。

#### greasyfork源（国外）

```javascript
// @require      https://greasyfork.org/scripts/38140-bilibiliapi/code/BilibiliAPI.js
// @require      https://greasyfork.org/scripts/44866-ocrad/code/OCRAD.js
```

#### github源（国外）

```javascript
// @require      https://raw.githubusercontent.com/SeaLoong/Bilibili-LRHH/master/BilibiliAPI.js
// @require      https://raw.githubusercontent.com/SeaLoong/Bilibili-LRHH/master/OCRAD.min.js
```

#### gitee源（国内）

```javascript
// @require      https://gitee.com/SeaLoong/Bilibili-LRHH/raw/master/BilibiliAPI.js
// @require      https://gitee.com/SeaLoong/Bilibili-LRHH/raw/master/OCRAD.min.js
```

#### 腾讯云源（国内）

```javascript
// @require      https://js-1258131272.file.myqcloud.com/BilibiliAPI.js
// @require      https://js-1258131272.file.myqcloud.com/OCRAD.min.js
```

#### jsDelivr源（国内）

```javascript
// @require      https://cdn.jsdelivr.net/gh/SeaLoong/Bilibili-LRHH/BilibiliAPI.js
// @require      https://cdn.jsdelivr.net/gh/SeaLoong/Bilibili-LRHH/OCRAD.min.js
```

### 3.测试脚本可用性

打开[死灵狸猫 的直播间](https://live.bilibili.com/21438956)，观察脚本是否开始正常运行，如未正常运行请检索下面的[`常见问题`](#toc-head-10)以获得解决办法。

## 常见问题

### 显示`OCRAD初始化失败`怎么办？

参照上面的[`如何安装`-`检查引用源可用性`](#toc-head-3)进行换源。

### 脚本完全不运行怎么办？

有如下几种情况都会导致你感觉到脚本完全不运行：

1. 脚本已经在其他直播间运行。
2. 脚本版本过旧导致的各种bug。
3. 脚本的核心JS文件未正确加载。
4. 脚本所在的直播间标签页曾经崩溃过。
5. 浏览器不兼容。

针对上述几种情况，有如下对应的解决办法：

1. 都已经挂在其他直播间运行了你还想怎样？想要用多开来大声告诉B站`我开了脚本`嘛？

   ![bili_smilies](./images/02.webp)

   如果想要换个直播间运行脚本，请先关闭当前正在运行脚本的直播间。
2. 参照上面的[`如何安装`-`选择镜像`](#toc-head-2)进行更新。
3. 参照上面的[`如何安装`-`检查引用源可用性`](#toc-head-3)进行换源。
4. 重启你的浏览器。
5. 更换浏览器，推荐如下：

   - Chromium 内核
     - Chrome `谷歌浏览器`
     - Cent Browser `百分浏览器`
     - 新版 Microsoft Edge

   其他未列出的浏览器未经测试，但不代表无法正常使用脚本，请自行测试。

### 脚本只能挂在指定直播间吗？

理论上是的，挂在指定直播间才能激活`BiliPush`功能，挂在其他直播间只会激活原版的功能，所以如果想要挂在其他直播间，请直接使用原版即可。

### 那我开着脚本的时候怎么看其他直播间嘛？

可以通过新建一个标签页来观看其他直播间。不会有人想不到吧？不会吧？不会吧？

![bili_smilies](./images/03.webp)

### 脚本挂着突然跳到某Vtuber直播间是啥情况？

这是脚本的`DD传送门`功能，主要用于在晚间高峰时段进行直播间人气分流。同时也用于向用户推荐Vtuber，如果觉得传送过去的Vtuber还可以的话，欢迎点个关注。
如果不想被传送之后的自动播放打扰的话，可以切换成Flash播放器并禁用Flash功能，或者将`live.bilibili.com`域名进行静音，方法为右键直播间标签页-`将这个网站静音`。

### 什么是bp(BiliPush)？

BiliPush是魔改的独有功能，由魔改作者自费掏钱租用服务器用于监控全站的礼物情况，并向用户实时推送礼物消息。此功能可以极大地弥补监听过少礼物不够或监听过多触发风控的情况。此功能相比于其他脚本的普通监听能获取到更多的礼物、亲密度。

### 什么是TP？

TP即指上面的`DD传送门`功能，TP一般为**动词**。

### 什么是DD？

DD是日语`誰でも大好き（Daredemo Daisuki）`的缩写，中文意思为`谁都最喜欢了`，可以理解为`博爱`

![bili_smilies](./images/04.png)

，通常指一个人在B站有许多名Vtuber的粉丝勋章或逛各个Vtuber直播间都跟回了家一样

![bili_smilies](./images/05.png)

。

---

最后，还有问题可以在底部评论区留言、直播间提问、加QQ群[673079949](https://jq.qq.com/?_wv=1027&k=u0FW74iy)（不是猫佬官方群，官方无群嗷）。
