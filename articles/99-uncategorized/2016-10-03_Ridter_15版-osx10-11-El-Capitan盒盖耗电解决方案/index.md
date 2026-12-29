---
title: 15版 osx10.11 El Capitan盒盖耗电解决方案
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/osx10-11_weak_up_fix.html
published_at: '2016-10-03'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- osx
summary: 15版的macbook pro 更新El Capitan之后,每天电脑盒盖之后还耗费了挺多电，差不多一晚平均3%-5%，一直再想办法解决，也查看了好多方式，一直没有什么效果，经过多次尝试，终于解决了。妈妈再也不用担心电脑继续耗电了。所以现在分享一下这个方法。
  首先可以查看一下是什么在唤醒电脑：1syslog | gre...
license: 版权归原作者所有
content_hash: sha256:0d1999eb9ae0f088c0172fdfe9c93a67f356a66b7b1245a919f5bc9167871a25
---

> **原文标题**：15版 osx10.11 El Capitan盒盖耗电解决方案
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/osx10-11_weak_up_fix.html>
> **发布日期**：2016-10-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

15版的macbook pro 更新El Capitan之后,每天电脑盒盖之后还耗费了挺多电，差不多一晚平均3%-5%，一直再想办法解决，也查看了好多方式，一直没有什么效果，经过多次尝试，终于解决了。妈妈再也不用担心电脑继续耗电了。所以现在分享一下这个方法。

首先可以查看一下是什么在唤醒电脑：

```1c
syslog | grep -i "wake reason"
```

我的电脑晚上老是被 RTC (Alarm) 唤醒，差不多两小时一次。该怎么解决呢？ 很简单。

首先重启电脑进入Recovery。
`再重启听到开机的那个声音的时候，按住comman+R 直到苹果的图标出现`。

之后找到终端，然后输入以下命令：

```bash
csrutil disable
```

来禁止SIP，之后我们就可以修改一些系统的文件了。

之后重启电脑，打开终端：

```stylus
sudo vim /System/Library/LaunchDaemons/com.apple.mDNSResponder.plist
```

找到
`<string>/usr/sbin/mDNSResponder</string>`

之后插入

```applescript
<string>-NoMulticastAdvertisements</string>
```

最终的样子是这样的:

```dts
<array>
       <string>/usr/sbin/mDNSResponder</string>
       <string>-NoMulticastAdvertisements</string>
</array>
```

再次重启进入Recovery并打开终端开启SIP

```bash
csrutil enable
```

之后再重启就可以了。

再看看你的电脑的耗电吧。希望能帮到你！
