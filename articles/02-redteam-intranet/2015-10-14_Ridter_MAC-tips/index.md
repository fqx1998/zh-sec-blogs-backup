---
title: MAC tips
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/MAC.html
published_at: '2015-10-14'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Red Team
- Hack
- 半吊子程序猿
- web
summary: 1.更新loacte库1sudo /usr/libexec/locate.updatedb 2.macport跟homebrew不兼容。卸载macport：12345678910111213sudo port -f uninstall
  installedsudo port clean allsudo rm -rf \/...
license: 版权归原作者所有
content_hash: sha256:e96bb5719d403036ff11d55f5ed9a274850262c37e731dd5689daaf3ca7da847
---

> **原文标题**：MAC tips
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/MAC.html>
> **发布日期**：2015-10-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

1.更新loacte库

```awk
sudo /usr/libexec/locate.updatedb
```

2.macport跟homebrew不兼容。
卸载macport：

```routeros
sudo port -f uninstall installed
sudo port clean all
sudo rm -rf \
/opt/local \
/Applications/DarwinPorts \
/Applications/MacPorts \
/Library/LaunchDaemons/org.macports.* \
/Library/Receipts/DarwinPorts*.pkg \
/Library/Receipts/MacPorts*.pkg \
/Library/StartupItems/DarwinPortsStartup \
/Library/Tcl/darwinports1.0 \
/Library/Tcl/macports1.0 \
~/.macports
```

3.开启转发：

```stylus
sysctl -w net.inet.ip.forwarding=1
```
