---
title: 某盗版切水果小游戏破解
author: yring
blog_name: yring
blog_url: https://yring-me.com/
source_url: https://yring-me.com/2024/04/01/crack-fruit
published_at: '2024-03-31'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- reverse
- android
summary: 记录某盗版切水果小游戏充值破解
license: 版权归原作者所有
content_hash: sha256:370619eb79e0b27d6b51a1bc7e76d6feef1ca4e15623ade0c1e225cfa8cc24c4
---

> **原文标题**：某盗版切水果小游戏破解
> **作者 / 博客**：yring（[yring](https://yring-me.com/)）
> **原文链接**：<https://yring-me.com/2024/04/01/crack-fruit>
> **发布日期**：2024-03-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录某盗版切水果小游戏充值破解

简单运行下程序

![](./images/01.webp)

尝试购买会失败

![](./images/02.webp)

## doPaySuccess

Jadx打开，搜索字符串很容易定位到关键地方

![](./images/03.webp)

这里逻辑很清晰，支付成功调用`doPaySuccess(payId)`，失败则调用`doPayFalse(payId)`，取消也差不多`doPayCancel(payId)`，那么这里patch思路就比较清晰，即在smali代码里面，不管失败还是取消，都调用`doPaySuccess(payId)`，然后再把`this.falseTime++`啥的也给patch掉

![](./images/04.webp)

比如这样，可以仿照`payResultSuccess`里面进行处理，需要改一下参数寄存器。

![截屏2024-04-01 16.49.42](./images/05.webp)

其他相关变量也可以跟着改改。

当然还有一种更暴力的思路，即把`payResultSuccess`的全部smali代码完全复制进去。

patch完之后就是常规的重签名等操作.

重新安装查看

![](./images/06.webp)

可以发现，虽然还是会弹窗提示失败，但是道具已经增加。

## Pay

ok继续往下优化，查找支付的地方，交叉索引也很容易找到，

![截屏2024-04-01 17.10.23](./images/07.webp)

点击支付按钮的时候会触发函数`doBilling()`，函数`doBilling()`则是一些支付逻辑，成功则调用`payResultSuccess()`,那么patch思路就是直接调用此函数。

找到pay的地方，做如下patch。

![截屏2024-04-01 17.21.54](./images/08.webp)

然后只需要点击购买

![](./images/09.webp)

就能直接购买成功，没有失败的窗口。

而且这样修改之后，所有购买都一定会成功，包括解锁关卡什么的

![](./images/10.webp)

![截屏2024-04-01 17.25.28](./images/11.webp)

所有的关卡都能玩，所有的道具都能买，就相当于完全破解版了吧！
