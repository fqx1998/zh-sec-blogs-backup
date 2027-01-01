---
title: 给新生做的2025XSWCTF复现（杂项篇）
author: AlexD
blog_name: Alex
blog_url: https://alexdkfighter.github.io/
source_url: https://alexdkfighter.github.io/2026/10/22/%E7%BB%99%E6%96%B0%E7%94%9F%E5%81%9A%E7%9A%842025XSWCTF%E5%A4%8D%E7%8E%B0%EF%BC%88%E6%9D%82%E9%A1%B9%E7%AF%87%EF%BC%89
published_at: '2026-10-21'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- 新手入门
summary: '题目地址： CTFblog-challenge/2025XSWCTF at main · alexdkfighter/CTFblog-challenge 已经上传github了，如果没在群里拿到压缩包可以直接去下载。 ✋😭✋
  flag: 1XSWCTF{B4$E100_1S_S0_1N73R3$71N9} Ravi师傅...'
license: 版权归原作者所有
content_hash: sha256:f30592caf1f4cacdb1437d0038b665386821257960f3a046164b443d60b89286
---

> **原文标题**：给新生做的2025XSWCTF复现（杂项篇）
> **作者 / 博客**：AlexD（[Alex](https://alexdkfighter.github.io/)）
> **原文链接**：<https://alexdkfighter.github.io/2026/10/22/%E7%BB%99%E6%96%B0%E7%94%9F%E5%81%9A%E7%9A%842025XSWCTF%E5%A4%8D%E7%8E%B0%EF%BC%88%E6%9D%82%E9%A1%B9%E7%AF%87%EF%BC%89>
> **发布日期**：2026-10-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 题目地址：

[CTFblog-challenge/2025XSWCTF at main · alexdkfighter/CTFblog-challenge](https://github.com/alexdkfighter/CTFblog-challenge/tree/main/2025XSWCTF)
已经上传github了，如果没在群里拿到压缩包可以直接去下载。

## ✋😭✋

flag:

```
XSWCTF{B4$E100_1S_S0_1N73R3$71N9}
```

Ravi师傅的题目，就是简单的base100循环解码三次即可。

## ResNet

flag:

```
XSWCTF{0NnX_1S_7h3_m0S7_P0w3rFUL_f0rm47}
```

Ravi师傅的题目，考察ONNX结构
wp如下：

- 用netron加载模型，可以看到有一些层的名字不对劲。

  全部找出来：`VVBUWlFDezB` `La1VfMVBfN2` `UzX2owUDdfT` `TB0M29DUklf` `YzBvajQ3fQ`

  看着就像base64，拼接一下再解码，得到 `UPTZQC{0KkU_1P_7e3_j0P7_M0t3oCRI_c0oj47}`

  凯撒密码枚举一下就出来了

## 哈基米

flag:

```
XSWCTF{HAh4HaH4J1jiJlj1m1MiM1Ml}
```

也是Ravi师傅的，wp如下：

- 打开flag.txt可以发现长度不对劲，零宽字符解密之后可以得到 `哈基米方言：20d7816c-b293-407f-abe3-68fbc91d0d8b`
- 哈基密文加密器有两个版本，其中只有v1有哈基米方言，<https://lhlnb.top/hajimi/base64>
- 循环解密两次即可得到flag

## 认识一下SCNU吧

flag：

```
XSWCTF{SCNU_1S_7H3_OnLy_211_1N_Gd}
```

同样是Ravi师傅的，wp：

- binwalk找到文件末尾的加密压缩包，包含flag.txt和plaintext两个文件

  stegslove打开图片，可以看到Alpha plane 0中有个二维码，内容为 `plaintext：W0W_Y0U_f0UND_th3_PL4iNt3Xt`

  这里给出了plaintext文件的内容，且加密算法为ZipCrypto，提示使用明文攻击

  使用bkcrack进行攻击，即可得到flag

  `.\bkcrack.exe -C .\1D3E4.zip -p .\1.txt -c plaintext`

  `.\bkcrack.exe -C .\1D3E4.zip -c flag.txt -k 16dfa261 e63d4d2d 236c4c2c -d ./flag.txt`
