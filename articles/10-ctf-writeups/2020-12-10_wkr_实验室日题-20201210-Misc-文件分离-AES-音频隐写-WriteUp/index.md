---
title: '[实验室日题][20201210][Misc]文件分离 AES 音频隐写 WriteUp'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/dayattack/421.html
published_at: '2020-12-10'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- AES
- CTF
- WriteUp
- 文件分离
- 日题
- 音频隐写
summary: WriteUp 下载题目附件，得到一个压缩包，解压得到JM.png、Look_at_the_file_ending.wav、win-win.zip。 JM.png拖进010，发现报错，快进到png的模板文件尾，发现89 50
  4E 47，经典的png文件头，那就把把下面的手工提出来呗，得到JM-2.png。 把JM-2...
license: 版权归原作者所有
content_hash: sha256:09bc5dba609d32f3e9732211b8f4b45af243b29aef4f26329ed39ddf14c418ce
---

> **原文标题**：[实验室日题][20201210][Misc]文件分离 AES 音频隐写 WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/dayattack/421.html>
> **发布日期**：2020-12-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## WriteUp

下载题目附件，得到一个压缩包，解压得到`JM.png`、`Look_at_the_file_ending.wav`、`win-win.zip`。

`JM.png`拖进`010`，发现报错，快进到`png`的模板文件尾，发现`89 50 4E 47`，经典的png文件头，那就把把下面的手工提出来呗，得到`JM-2.png`。

把`JM-2.png`拖进`010`，发现还是报错，快进到`png`的模板文件尾，发现`50 4B`，经典的zip文件头，那就把把下面的手工提出来呗，得到`JM-3.zip`。

解压`JM-3.zip`，得到`aes.png`，这不就是`JM-2.png`嘛，crc都一模一样...

把`Look_at_the_file_ending.wav`拖进`010`，发现报错，快进到`wav`的模板文件尾，发现文本`key=U2FsdGVkX1/nSQN+hoHL8OwV9iJB/mSdKk5dmusulz4=`，结合上面的`aes`当文件名，那就是aes加密没跑了。

因为没找到其他的aes参数，所以应该是默认参数，那就去`CaptfEncoder`里解密呗，`aes.png`的图片内容`Tokyo`当作密码，得到明文`CCGandGulu`。

用`CCGandGulu`当密码解压`win-win.zip`，得到`Ending.wav`，拖进`010`发现抱错，但是文件尾没啥问题，所以应该是模板的锅，没正确识别，只是误报了。

那么猜测音频隐写，用`SilentEye`提取试试，发现直接提取出flag了。

## flag

> `MRCTF{Th1s_is_the_3nd1n9}`
