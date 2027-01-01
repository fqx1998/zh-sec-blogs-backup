---
title: 做小程序的注意：PC 端这三个坑，别等用户投诉才知道
author: 青萍叙事
blog_name: 青萍叙事
blog_url: https://blog.lusyoe.com/
source_url: https://blog.lusyoe.com/article/miniprogram-pc-limits
published_at: '2026-11-25'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- 微信小程序 PC 端
- INVALID_PLATFORM
- 小程序虚拟支付
- 小程序客服
- 小程序分享
- 电脑端小程序
- 博客
summary: 青萍生图在电脑端微信打开后，客服点不开、转发拉不起好友列表、升级会员直接报 INVALID_PLATFORM。这篇记录三个坑的实际表现、官方文档的说法和它们之间的差距，也给出为什么最后不做逐端适配，而是检测到 PC 就拦下来、用明确文案把用户引导回手机，并附上
  platform 的完整判断值和一张 PC 端能力对照表。
license: 版权归原作者所有
content_hash: sha256:0514f16892eea2a97f2db367fade35540e02d872c50723bf0b8f57b052b7101a
---

> **原文标题**：做小程序的注意：PC 端这三个坑，别等用户投诉才知道
> **作者 / 博客**：青萍叙事（[青萍叙事](https://blog.lusyoe.com/)）
> **原文链接**：<https://blog.lusyoe.com/article/miniprogram-pc-limits>
> **发布日期**：2026-11-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[微信](/categories/%E5%BE%AE%E4%BF%A1/)[小程序](/tags/%E5%B0%8F%E7%A8%8B%E5%BA%8F/)[微信开发](/tags/%E5%BE%AE%E4%BF%A1%E5%BC%80%E5%8F%91/)[踩坑总结](/tags/%E8%B8%A9%E5%9D%91%E6%80%BB%E7%BB%93/)青萍叙事2026-11-25

# 前言

青萍生图的用户里，有一部分是在电脑上打开的。

要么在微信 PC 端收到别人发的小程序卡片，要么从网页、公众号文章里跳进来。我一开始觉得是好事，多一个入口。

直到陆续有人反馈：客服点了没反应，转发发不出去，升级会员弹一句 INVALID_PLATFORM。

三件事在不同模块，凑到一起才看清是同一个原因：电脑端微信把界面渲染出来了，但有些动作它没打算让你在这儿完成。

我最后的处理不是逐个去修，而是在这三个入口统一加判断，检测到电脑就拦下来，引导用户回手机。

![微信小程序 PC 端三个动作在手机和电脑上的表现对比](./images/01.webp)

# 官方文档里没有一份“PC 不支持清单”

动手前我先去找清单，想一次把要适配的列全。翻完发现官方没有这个页面。

PC 小程序接入指南讲的全是它多支持了什么：键盘事件、拖入文件、添加到桌面、大屏双栏。支付单独占一节，说提供二维码和推送至手机两种方式。

哪些不能做，散在别处。一是 API 文档顶部的平台标注，`wx.requestPayment` 标着“微信 Windows 版：支持”“微信 Mac 版：支持”；二是开放社区里运营的回复。

API 标注有个坑：它只说明这个接口在客户端上能调，不代表背后的交互能完成。三十来个常用接口翻下来，绝大多数都标着支持。

真正不能做的，只能一个个撞。我撞到的是这三个。

# 坑一：客服点了没反应

客服入口用的是 `wx.openCustomerServiceChat`，基础库 2.19.0 起支持，文档标了“微信 Windows 版：支持”。

手机上点一下直接起会话窗口。电脑上点下去，界面上没反应，也没有任何提示。

参数按文档传的，版本也够。去翻社区才发现，老的 `open-type="contact"` 在 PC 微信 4.0.6 之后成片失效，一堆人问同一个现象：升级前能打开，升级后打不开。

运营的回复是，会话窗口由客户端拉起，PC 端和手机不是一套链路，建议改用新接口。可我已经用的是新接口。

文档标的“支持”，指的是接口能调。会话窗口能不能起来是另一回事，这两件事在手机上是一回事，在电脑上不是。

客服不是高频功能，为它在 PC 上打通链路不划算。我改成 PC 上不调接口，点客服直接弹一句“电脑端暂不支持在线客服，请用手机微信打开小程序联系我们”。

# 坑二：转发拉不起好友列表

手机上点转发会弹好友列表，选人发出去。电脑上点同一个位置，列表出不来。

我先怀疑 `onShareAppMessage` 写错了。查了代码，函数在，title 和 path 都正常，手机上分享出去的卡片也能打开。

顺手把 PC 端菜单翻了一遍，只有“转发给朋友”一项，没有朋友圈，没有复制链接。

朋友圈是 Beta 能力，官方文档写明暂只支持 Android；复制链接在 Windows 和 Mac 客户端都不可用，社区运营回复过。

所以 PC 端的分享，名义上有转发，实际拉不起选人界面。我把入口藏掉了，页面上直接写“分享给好友请在手机上操作”。

这里没什么可调的，分享依赖客户端的好友选择器，小程序这边改不了。

# 坑三：升级会员报 INVALID_PLATFORM

三个里最耗时的。

会员升级走小程序虚拟支付，接口是 `wx.requestVirtualPayment`。电脑上点下去，收银台没起来，回调里拿到一句：

```
requestVirtualPayment:fail INVALID_PLATFORM
```

我先查错误码。官方那张表从 -15001 排到 -15021，参数、单号、签名、session_key、道具未发布、限频，写得很细。

没有 INVALID_PLATFORM。

![INVALID_PLATFORM 在客户端层被拦截，不在虚拟支付业务错误码表里](./images/02.webp)

它不是业务层返回的。业务层的错误都有负数错误码，这个字符串是客户端在更外面拦下来的：当前这个平台，不给开收银台。

Mac 的原因官方社区有明确回复：iOS 渠道的虚拟支付支持 iPhone、iPad，Mac 设备 Apple 暂未支持，可以引导用户在 Mac 端扫码，再到手机上完成支付。

Windows 不一样。官方文档写的是适用于 Android、HarmonyOS 和 Windows，基础库 2.19.2 起支持。按文档，Windows 能付。

但我这边确实也收到了 Windows 的 INVALID_PLATFORM。同一份代码，Mac 上必现，Windows 不是每台都这样，差别在客户端版本和基础库。

可以继续往下钻，按版本号做兼容分支。我没走。

就算某个 Windows 版本能付，PC 端的支付也是残的：只有二维码和推送至手机两种方式，用户还是得掏手机扫一下或者去确认，二维码五分钟过期，扫码的账号还得和电脑端登录的一致。

电脑端从头到尾都不是一个能独立完成支付的端。

# 最后我选择拦，而不是修

第一步，把判断写对。

`platform` 的合法值里除了 `windows` 和 `mac`，还有 `ohos_pc`，只判 `windows` 会漏掉 Mac 和鸿蒙 PC。

```javascript
const PC_PLATFORMS = ['windows', 'mac', 'ohos_pc']

function isPC() {
  const { platform } = wx.getSystemInfoSync()
  return PC_PLATFORMS.includes(platform)
}
```

第二步，三个入口都过一遍。支付最重要，PC 上不调接口，直接弹提示：

```javascript
function startUpgrade(plan) {
  if (isPC()) {
    wx.showModal({
      title: '请到手机上完成升级',
      content: '电脑端暂不支持支付，请用手机微信打开青萍生图完成会员升级。',
      showCancel: false
    })
    return
  }
  // 正常走签名、拉起收银台
}
```

客服入口改成弹提示，分享按钮在 PC 上直接不渲染。

第三步，服务端也拦一道。前端拦得住正常用户，拦不住直接调接口的。下单接口识别到 PC 来源就返回明确的提示，不要生成一个永远付不掉的单。

前端把 platform 一起带上去，服务端校验一次。这个值能伪造，但这里防的是脏订单，不是攻击。

上线后的变化很直接：PC 端不再弹失败，用户点升级会看到一句人话，知道该去哪儿。

# PC 端能力对照表

把踩到的和查到的整理成一张表，做类似判断可以直接对。

| 能力 | PC 端表现 | 说明 |
| --- | --- | --- |
| 浏览、登录、查订单 | 正常 | 绝大多数接口都标了 Windows 支持 |
| 普通微信支付 | 可用但绕路 | 二维码支付或推送至手机，二维码 5 分钟有效 |
| 虚拟支付 | Mac 不可用 | iOS 渠道只支持 iPhone、iPad |
| 客服会话 | 不稳定 | 接口标支持，会话窗口不一定起得来 |
| 转发给好友 | 拉不起选人界面 | 依赖客户端好友选择器 |
| 分享到朋友圈 | 没有入口 | Beta，仅 Android |
| 复制链接 | 不可用 | Windows / Mac 客户端均不支持 |
| 添加到桌面 | 仅 Windows | Mac 不支持 |
| 大屏自定义导航栏 | 不支持 | PC 需要拖拽区域 |
| Mac 基础库 | 最高 v3.3.5 | 3.x 版 Mac 微信 |

前两行和后面几行的差别挺说明问题：PC 端不是接口缺了一大片，是几个需要客户端深度参与的动作断了。判断一个功能要不要在 PC 上支持，先看它依不依赖客户端的原生交互。

# FAQ

**Q：PC 端小程序能调 `wx.requestPayment` 吗？**

能。两种方式：展示二维码让用户手机扫，或者推送支付到手机确认。开发者不用额外适配，交互由客户端处理。

**Q：`INVALID_PLATFORM` 是签名算错了吗？**

不是。错误码表里没有这个词，签名错误对应 -15005 和 -15006。它是客户端层返回的，含义是当前平台不提供这个支付通道。

**Q：怎么判断当前是不是 PC 端？**

`wx.getSystemInfoSync().platform` 返回 `windows`、`mac`、`ohos_pc` 都算 PC。也可以用 UA 判断，PC 的 UA 里带 `MiniProgramEnv/Windows`。

# 参考链接

- [PC 小程序接入指南](https://developers.weixin.qq.com/miniprogram/dev/framework/pc/)
- [wx.requestVirtualPayment](https://developers.weixin.qq.com/miniprogram/dev/api/payment/wx.requestVirtualPayment.html)
- [虚拟支付：企业、个体户](https://developers.weixin.qq.com/miniprogram/dev/platform-capabilities/business-capabilities/virtual-payment.html)
- [wx.openCustomerServiceChat](https://developers.weixin.qq.com/miniprogram/dev/api/open-api/service-chat/wx.openCustomerServiceChat.html)
- [wx.getSystemInfoSync](https://developers.weixin.qq.com/miniprogram/dev/api/base/system/wx.getSystemInfoSync.html)
- [官方社区：mac 设备上虚拟支付报 fail INVALID_PLATFORM](https://developers.weixin.qq.com/community/minihome/doc/000a60d8528f606348d40a72b6b000)
- [官方社区：PC 端小程序客服按钮打不开](https://developers.weixin.qq.com/community/develop/doc/000c42840346104364c3c0a8a63400)
- [官方社区：分享按钮为什么是灰色的](https://developers.weixin.qq.com/community/develop/doc/0006e24d438f98c61893cb99666400)
