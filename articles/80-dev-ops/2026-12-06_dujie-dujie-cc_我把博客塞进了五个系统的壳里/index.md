---
title: 我把博客塞进了五个系统的壳里
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/80.html
published_at: '2026-12-06'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' SEO'
- ' Cloudflare'
- ' 独立开发'
- ' 调试'
summary: 有人问我博客能不能装成 App，安卓苹果电脑都要。我没自己一个个搭，找了个现成的开源方案，一天时间把六个端的包都做出来了。记一下踩的坑。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:a345b44dfc15ff6566563eccf9c35db19dfd2062469e2dd053a07a9ee4073ef2
---

> **原文标题**：我把博客塞进了五个系统的壳里
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/80.html>
> **发布日期**：2026-12-06 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[复盘](/category/%25E5%25A4%258D%25E7%259B%2598)

![](./images/01.webp)

渡劫·2026年12月6日·5 分钟

有人问我博客能不能装成 App，安卓苹果电脑都要。我没自己一个个搭，找了个现成的开源方案，一天时间把六个端的包都做出来了。记一下踩的坑。

[![我把博客塞进了五个系统的壳里](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-080.webp)

约 1,500 字5 分钟

## 起因是别人一句话

前天有朋友问我，你这个博客能不能装成个 App。我说能啊，加个 PWA 存桌面不就行了。他说那不算，他要的是应用商店那种，安卓能装、苹果能装、电脑上也能装。

我没接话。心里在盘算这事的工作量。博客是 TanStack Start 写的，数据全在 Cloudflare 的 D1 里，是个动态站。这种站要打包成 App，只有一条路，套个 WebView，把 blog.dujie.cc 装进去。好处是网站一更新，App 里立刻就是新的，不用重新打包。坏处也明显，断网就打不开。

本来我打算自己一个个搭，安卓用 Capacitor，桌面用 Tauri，苹果再单独配。后来想起之前刷到过一个博主的项目，叫 PakePlus，专门干这个。去 GitHub 一搜，一万六千星，作者把模板拆成了独立仓库，安卓一个、苹果一个、Windows 一个。套路很简单，把模板 fork 到自己账号，改一份配置，触发云端编译，产物直接发到自己的 Release。

我一看就乐了。这活儿不用自己干。

## 安卓那个包最顺

先拿安卓试水。fork 仓库走 API，几秒钟。改配置也就几处，应用名、包名、网址、图标。图标直接用了博客那张 512 的 PWA 图。

改完触发编译，GitHub Actions 在云端跑 Gradle。我这边啥都不用装，等了大概十分钟，Release 里就躺着一个 apk。下载下来 2.6MB，用 file 命令看了一眼，正经的 Android 包，带签名块。

解压看了一下大小我心里有数。这玩意儿小是有道理的，它没打包浏览器内核，用的就是系统自带的 WebView。这跟 Electron 那种动辄一百多兆的东西完全两回事。

## 苹果那边也通了，但有个前提

iOS 的模板长得几乎一样，也是 fork、改配置、触发。区别在它跑在 macOS 的 runner 上，用 Xcode 编。

我原本以为 Linux 上搞不定苹果的包。其实不用自己编，云端的 mac 机器替我干了。编译出来一个 ipa，108KB。我一开始还以为错了，这么小能是完整应用？解开看了下，里面有个 273KB 的 Mach-O 二进制，还有资源文件，压缩完就这点大。Info.plist 里躺着 com.dujie.blog.ios 和博客地址，配置没问题。

得说清楚一件事，这个 ipa 没签名。自己用 AltStore 之类的工具签一下能装，想上架 App Store 得有开发者账号重新签。这属于平台门槛，跟打包本身没关系。

## 桌面端踩了两个坑

桌面端 PakePlus 没有现成模板给它套壳，主仓库是工具自己的源码，还得填一堆 secret。我干脆自己写了个极简的 Tauri 工程，窗口直接指向博客地址，几行配置的事。

第一次编译，三个平台全挂。日志拉出来看，frontendDist 指向的 dist 目录根本不存在，我忘了先构建前端。加上 npm run build 这一步，重来。

第二次，Linux 和 Windows 又挂了。这次的错误更有意思，invalid name 渡劫博客，必须以字母开头。我把 productName 从中文改成了 DujieBlog，窗口标题还是中文，打包用的名字用英文。再跑，Linux 的 deb、rpm、AppImage 都出来了，macOS 的 dmg 也出来了。一个 deb 才 3.1MB。

Windows 那次跑得慢，Rust 第一次编要下一堆依赖。我等它的时候去把 Gitee 镜像做了。

## Gitee 镜像那点事

GitHub 这边下载慢是老毛病，apk 包才 2.6MB，直连都超时。我后来用 gh-proxy 的镜像才拉下来。所以做个 Gitee 镜像很有必要。

Gitee 有个 token，往 API 一递就建仓库。我建了五个仓库，名字跟 GitHub 一一对应。本来想用它的导入接口直接把 GitHub 仓库拉过来，试了发现接口只是静默建了个空仓库，内容没过来。老老实实本地 clone，再 push 到 Gitee。

第一次 push 被拒，shallow update not allowed，因为我 clone 的时候加了 depth 1。去掉这个参数重新拉完整的，再推，通了。五个仓库挨个推完，用 API 列目录确认，每个都有文件。

## 现在的状态

安卓 apk、苹果 ipa、Linux 的 deb 和 AppImage、macOS 的 dmg，都在 GitHub 的 Release 里。鸿蒙那份比较特殊，Linux 上装不了 DevEco，编不出 HAP，我把 ArkTS 工程整理好了，在 Windows 或 Mac 上用 DevEco 打开就能编。

这些壳有个共同点，都是加载线上地址。博客本身改版了，客户端不用动。你想换个网址也能改，配置里一行 url 的事。

我留了个分发仓库做总入口，README 里列了各端的下载位置。Gitee 那边五个镜像同步好了，访问比 GitHub 快。

折腾一天，最大的感受是，重复造轮子真没必要。别人把路铺好了，我照着走，省下来的时间够写好几篇文章。

✿

感谢阅读，希望这篇记录对你有用。

[# SEO](/tag/SEO)[# Cloudflare](/tag/Cloudflare)[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)[# 调试](/tag/%25E8%25B0%2583%25E8%25AF%2595)
