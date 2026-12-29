---
title: 有锁卡贴 iPhone 配合 Apple Watch 的一些问题
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2023/12/luckingi-phone
published_at: '2023-12-20'
archived_at: '2026-12-29'
category: 81-essays-life
tags:
- Fun
summary: 进行任何操作前建议备份数据 笔者仅分享使用体验, 不为提到的工具负责 自写下这篇博客时 笔者设备的版本信息 iOS 16.4 macOS 14.1 watchOS 9.6.2 iPhone 加载 IPCC / 激活时提示
license: 版权归原作者所有
content_hash: sha256:09ecba7f01c9a5992a4d91a626a7e8e001d83accceeeecbcf8aec2e39251fe68
---

> **原文标题**：有锁卡贴 iPhone 配合 Apple Watch 的一些问题
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2023/12/luckingi-phone>
> **发布日期**：2023-12-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

December 20, 2023

[#Fun](/tags/Fun/)

3 min read

目录

**进行任何操作前建议备份数据**

**笔者仅分享使用体验, 不为提到的工具负责**

| 自写下这篇博客时 | 笔者设备的版本信息 |
| --- | --- |
| iOS | 16.4 |
| macOS | 14.1 |
| watchOS | 9.6.2 |

# iPhone

### 加载 IPCC / 激活时提示

![](./images/01.webp)

这时需要使用 `Cowabunga` 这个[工具](https://cowabun.ga), `lite` 版本即可

`Cowabunga` 一般被称为 `小奶牛`, 因其有利用漏洞的能力, 所以不建议在第三方下载(更不建议下载修改版本), 如果条件限制只能在第三方下载, 也建议与官方软件包比对 `md5`

使用教程:

![](./images/02.webp)

1. 出现上图不着急点击 `好`, 打开设置到下图这个页面

![](./images/03.webp)

2. 点击 `仍要打开`

![](./images/04.webp)

3. 点击 `打开`

这么跟下来即可进入到 `Cowabunga Lite` App, 其他版本的 macOS 操作也类似

4. 使用数据线连接到电脑后, 会弹出信任此电脑之类的话, 按要求操作后点击 `Cowabunga Lite` 左上角的刷新即可看到自己的设备名称
5. 随后在 `Cowabunga Lite` 内选择下图中的选项

![](./images/05.webp)

6. 勾选截图中在右侧的唯一可选中的灰框(这里是因为我懒得链接自己手机截图, 所以按钮是灰色的), 同时勾选略下方的 `SkipSetup`, 选择左侧的 `Apply`, 过几秒钟你的手机将会重启, 如果没有重启, 是因为没有关闭手机的 `查找我的手机`, 去设置里面关闭即可, 需要的话在链接电脑的步骤结束后重新开启 `查找我的手机` 即可.

重启进入桌面后, 重新链接电脑, 重复上述 4,5 的过程一次, 但第 6 步中需要取消勾选 `SkipSetup`, 同时取消勾选图中的选项

![](./images/06.webp)

再次点击 `Apply`, 手机出现 Apple图标 时断开与电脑的链接, 即可恢复到正常 Sim 卡激活的状态, 而不是烦人的连接电脑提示

过程中,在此前没有过监管锁的设备出现监管锁也不要慌张, 取消勾选所有修改后点击 `Apply` 即可.

误区: 有 5G 不一定是 IPCC 卡成功

### 无法横屏? (卡 IPCC 导致 无法横屏, 但不代表无法横屏就是 IPCC 卡成功了)

这时需要强制注销 (个人理解为软重启), 以解除这些 debuff 而不掉 IPCC

---

# Apple Watch | 蜂窝版本 | 一号双终端的使用体验

开通位置:

打开 `Watch` App - `所有 Apple Watch` - 选择你的手表后点击 `完成` - `蜂窝网络` - `添加新号码`

**如果是使用有锁机来对国行蜂窝手表配置, 必须先让 `关于本机` 页面中 `SIM信息部分` 显示为你自己的运营商, 而不是 `Carrier`**

否则会提示:

![](./images/07.webp)

## 移动的 `一号双终端` (`eSim`) 服务目前每月 `10` 元, 不用的话记得让客服取消此服务，否则会持续扣费

### 能

接听/拔打 传统电话

接收/发送 iMessage

### 不能

接收/发送 传统短信
不能开通 `一号双终端` 的这张卡把拔出手机, 否则手表会失去 `eSIM` 服务

---

# Q & A

> Q: IPCC 是什么?
> A: iOS Carrier Profiles (IPCC) – iOS 运营商配置文件

> Q: 如何判断卡 IPCC 是否成功?
> A: 通过看 `关于本机` 页面中 `SIM信息部分` 显示为自己的运营商, 而不是 `Carrier`

> Q: 推荐买有锁吗?
> A: 不推荐

[#Fun](/tags/Fun/)

### Similar articles:

- [[CVE-2014-3529] Excel XXE](/2023/11/xxe/)
- [[WebSec 信息泄露] php eval 与 vim 的临时交换文件](/2023/08/php-eval/)
- [LG TV 和 Mac 的显示兼容问题(开启 4k@120hz 10bit)](/2023/07/lg4k120hz-in-m1/)
- [buuCTF WEB方向刷题(熟悉 Yakit)](/2023/07/buuctf-web/)
- [PWNable.kr 肥肠适合初学者](/2023/07/pwnablekr/)
