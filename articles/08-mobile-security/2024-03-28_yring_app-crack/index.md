---
title: app-crack
author: yring
blog_name: yring
blog_url: https://yring-me.com/
source_url: https://yring-me.com/2024/03/29/sunxingzhe
published_at: '2024-03-28'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- reverse
- android
summary: 记录一次app逆向
license: 版权归原作者所有
content_hash: sha256:cc7b5ac05ad374803f136aad4c55d24dbf87b9238eb7f51d6fe3a99a6f95afab
---

> **原文标题**：app-crack
> **作者 / 博客**：yring（[yring](https://yring-me.com/)）
> **原文链接**：<https://yring-me.com/2024/03/29/sunxingzhe>
> **发布日期**：2024-03-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录一次app逆向

在吾爱上看见个easy的帖子，还有原app，故来尝试。原app是一个修改虚拟定位的程序。

打开程序，就要求输入卡号，而且还不能取消，点击试用也提示暂未开放。

![](./images/01.webp)

用Jadx打开，字符串搜索很容易定位到关键位置

![](./images/02.webp)

在这里面看到了user字段出现在`strpost`方法中，跟进此方法

![](./images/03.webp)

这里应该就是将卡号发送给远端，起到验证作用。

现在还需要验证虚拟定位逻辑写在哪，如果是在本地运算，那么想办法绕过这个卡号限制就能免费使用。通过断网实验可以知晓，此虚拟定位在本地实现。

那么现在只需要关掉一开始的那个窗口即可。

## frida

容易发现，这个load方法还是个静态方法，写一个frida验证

```js
function hookTest1(){
    var utils = Java.use("yz.local");
    utils.load.implementation = function(){
        console.log(hack);
    }
}

function main(){
    Java.perform(function(){
        hookTest1();
    });
}
setImmediate(main);
```

再使用命令`frida -U -f 包名 -l hook.js`启动脚本即可。

![](./images/04.webp)

成功进入。

## crack

那么这个crack就很简单了，直接改smali代码即可

![](./images/05.webp)

由于直接return-void即可，这里就直接使用MT管理器完成修改以及重签名等操作了。

ps：这个app还是比较简单的，没有混淆加密，也没有签名认证（
