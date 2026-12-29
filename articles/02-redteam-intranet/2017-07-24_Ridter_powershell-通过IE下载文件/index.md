---
title: powershell 通过IE下载文件
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/Downloader_byIE.html
published_at: '2017-07-24'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Red Team
- Hack
- 半吊子程序猿
- web
summary: 12345678910111213141516171819202122$ie = New-Object -Com internetExplorer.Application$ie.Navigate("https://site.com/somefile")#------------------------------#Wa...
license: 版权归原作者所有
content_hash: sha256:e77f3bae0b394b930446fd97f540cef203d9da65dfac5be3d859f06814ef3c2f
---

> **原文标题**：powershell 通过IE下载文件
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/Downloader_byIE.html>
> **发布日期**：2017-07-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```stylus
$ie = New-Object -Com internetExplorer.Application
$ie.Navigate("https://site.com/somefile")

#------------------------------
#Wait for Download Dialog box to pop up
Sleep 5
while($ie.Busy){Sleep 1}
#------------------------------

#Hit "S" on the keyboard to hit the "Save" button on the download box
$obj = new-object -com WScript.Shell
$obj.AppActivate('Internet Explorer')
$obj.SendKeys('s')

#Hit "Enter" to save the file
$obj.SendKeys('{Enter}')

#Closes IE Downloads window
$obj.SendKeys('{TAB}')
$obj.SendKeys('{TAB}')
$obj.SendKeys('{TAB}')
$obj.SendKeys('{Enter}')
```

原文：[戳我](http://sqlpowershellstuff.blogspot.co.uk/2015/11/automatically-saving-file-in-ie.html)
