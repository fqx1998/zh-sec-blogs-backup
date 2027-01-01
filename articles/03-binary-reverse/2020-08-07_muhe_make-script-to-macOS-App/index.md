---
title: make-script-to-macOS App
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2020/08/07/make-script-to-macOS-App
published_at: '2020-08-07'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- tools
summary: '0x00 : 需求主要是Ghidra这个东西，每次启动都要命令行 GhidraRun，太麻烦了，所以就想把这个启动脚本封装成一个macOS的APP，方便使用。'
license: 版权归原作者所有
content_hash: sha256:f6c0e30d548cc113813a1d120bb8de1543c4332e2ba7f8852ce7d54873c7ee25
---

> **原文标题**：make-script-to-macOS App
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2020/08/07/make-script-to-macOS-App>
> **发布日期**：2020-08-07 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 : 需求

主要是Ghidra这个东西，每次启动都要命令行 `GhidraRun`，太麻烦了，所以就想把这个启动脚本封装成一个macOS的APP，方便使用。

## 0x01 : 过程

直接使用了 [别人写好的appfiy.sh](https://gist.github.com/mathiasbynens/674099) ，我用的是原作者的，链接里的是二次开发的，其实本质是一样的。

```bash
#!/usr/bin/env bash

APPNAME=${2:-$(basename "${1}" '.sh')};
DIR="${APPNAME}.app/Contents/MacOS";

if [ -a "${APPNAME}.app" ]; then
4echo "${PWD}/${APPNAME}.app already exists :(";
4exit 1;
fi;

mkdir -p "${DIR}";
cp "${1}" "${DIR}/${APPNAME}";
chmod +x "${DIR}/${APPNAME}";

echo "${PWD}/$APPNAME.app";
```

因为macOS下app本质是一个目录，所以只需要按照特定的格式构建这个目录即可。

```bash
❯ cd /Applications/Ghidra.app
╭─    /Applications/Ghidra.app ·· ✔  at 12:51:35 
╰─
❯ ls
Contents Icon?
❯ tree .
.
├── Contents
│   └── MacOS
│       └── Ghidra
└── Icon\r
```

本来我是把ghrida的启动脚本直接放进来的，但是发现有一些目录的问题，索性直接绝对路径启动这个脚本好了(懒省事儿啊 hhh)

```bash
#!/usr/bin/env bash

#----------------------------------------
# Ghidra launch
#----------------------------------------

/Users/muhe/Tools/ghidra/ghidraRun
```

最后，图标可以先复制你想用的图片，然后对app右键，get info，点击信息栏上面的小图标，之后cmd+v就行了，也挺方便。

最后，就可以很舒服的启动了。

## 0x02 : 参考

[shell-script-mac-apps](https://mathiasbynens.be/notes/shell-script-mac-apps)
