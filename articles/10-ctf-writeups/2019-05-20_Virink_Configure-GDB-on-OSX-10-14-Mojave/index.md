---
title: Configure GDB on OSX 10.14 (Mojave)
author: Virink
blog_name: Index - Virink's Blog
blog_url: https://virink.github.io/
source_url: https://virink.github.io/2019/05/20/configure_gdb_on_osx_mojave.html
published_at: '2019-05-20'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- Virink
- 技术博客
- CTF
- Writeup
- 代码审计
- AUDIT
- debug
- osx
- gdb
summary: Virink的小站,记录杂文与分享一些技术文章
license: 版权归原作者所有
content_hash: sha256:9e9653c87579a070a0632519c5f517ce60736f2f072b5a5c3d9fe9d331817f46
---

> **原文标题**：Configure GDB on OSX 10.14 (Mojave)
> **作者 / 博客**：Virink（[Index - Virink's Blog](https://virink.github.io/)）
> **原文链接**：<https://virink.github.io/2019/05/20/configure_gdb_on_osx_mojave.html>
> **发布日期**：2019-05-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## GBD

GNU gdb (GDB) 8.3
Copyright (C) 2019 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.

## Install

`brew update && brew install gdb`

## Create a Certificate

- Open Keychain Access
- In the menu, open Keychain Access > Certificate Assistant > Create a certificate

![Certificate Assistan](https://virzz-img.dongzt.cn/15583467814415.jpg)

- Give it a name
  - Identity type: Self Signed Root
  - Certificate type: Code Signing
  - Check: let me override defaults

![Give it a name](https://virzz-img.dongzt.cn/15583468245004.jpg)

- Continue until it prompts you for: “Specify a location for…”
- Set Keychain location to **System**
- Create a certificate and close assistant.

![Specify a location for...](https://virzz-img.dongzt.cn/15583468626596.jpg)

- Find the certificate in System keychains, right click it > get info (or just double click it)
- Expand Trust, set Code signing to always trust

![Trust](https://virzz-img.dongzt.cn/15583470028068.jpg)

- Restart taskgated in terminal: `killall taskgated`
- Enable root account:
  - Open System Preferences
  - Go to User & Groups > Unlock
  - Login Options > “Join” (next to Network Account Server)
  - Click “Open Directory Utility”
  - Go up to **Edit > Enable Root User**

## Sign and entitle the gdb binary

Create a *gdb-entitlement.xml* file

```
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>com.apple.security.cs.debugger</key>
    <true/>
</dict>
</plist>
</pre>
```

`codesign --entitlements gdb-entitlement.xml -fs gdb-cert $(which gdb)`

## Refresh the system’s certificates and code-signing data

Run `sudo killall taskgated`

Maybe you can reboot your computer!

## Troubleshooting / further diagnosis

On 10.12 (Sierra) or later with SIP, you need to run this:

`echo "set startup-with-shell off" >> ~/.gdbinit`

Other commands

```
chmod 755 gdb
chgrp admin gdb
```

## Finish

> [PermissionsDarwin](https://sourceware.org/gdb/wiki/PermissionsDarwin)
