---
title: Adventure of the Dancing Men CaPoωo's Blog
author: capoo
blog_name: CaPoωo's Blog
blog_url: https://capoo.me/
source_url: https://capoo.me/ctf/hgame-mini-2025/hgame-mini-2025-misc/adventure-of-the-dancing-men
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: Adventure of the Dancing Men 附件是一张二维码，扫描识别后发现是摩斯密码 --- ...- - .-- --- -.-- ...-- --. .... .. -..- ... -.... --..
  .-. ... ..-. --.. ....- .-- . -......
license: 版权归原作者所有
content_hash: sha256:76fc570a76e20a624a23feac995df584b5da4c1d53422326fdf1d5be517ce5c2
---

> **原文标题**：Adventure of the Dancing Men CaPoωo's Blog
> **作者 / 博客**：capoo（[CaPoωo's Blog](https://capoo.me/)）
> **原文链接**：<https://capoo.me/ctf/hgame-mini-2025/hgame-mini-2025-misc/adventure-of-the-dancing-men>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Adventure of the Dancing Men

附件是一张二维码，扫描识别后发现是摩斯密码

— …- – .– — -.– …– –. …. .. -..- … -…. –.. .-. … ..-. –.. ….- .– . -…. .-.. .– ..-. –.. –.- -..- . –.. –.. .–. –. .. -.– -.. . — .-. .–. –. .- ….- … -…. — .— … ..-. ….. .-. .– .. –.. .-.. — –. ….. .. …- –. -. -.-. -. .–. -… -… ..-. — …– -.. -… -. ..- -..- –. –. -.– .-.. ..-

解密出来是

OVTWOY3GHIXS6ZRSFZ4WE6LWFZQXEZZPGIYDEMRPGA4S6MJSF5RWIZLOG5IVGNCNPBBFO3DBNUXGGYLU

应该是base32 解密之后是

| <uggcf://f2.ybyv.arg/2022/09/12/cden7QS4MxBWlam.cat> |  |
| --- | --- |

长得非常像是https被凯撒位移之后的样子，位移量为13，解码得到

<https://s2.loli.net/2022/09/12/pqra7DF4ZkOJynz.png>

是一个图床链接

![Adventure of the Dancing Men](./images/01.webp)

下载下来，拖进010 editor看看有没有藏东西，但是什么都没发现

这些小人非常像是一种 特殊符号字体（Dancing Men Cipher）
→ 出自《福尔摩斯探案集·跳舞的小人（The Adventure of the Dancing Men）》
这种密码由不同姿势的小人代表不同的字母，是一道经典的 形码隐写，很多 CTF misc 题都会拿它出题。

[Dancing Men Cipher – Sherlock Holmes Code – Online Decoder, Translator](https://www.dcode.fr/dancing-men-cipher)

用这个网站破译

![Adventure of the Dancing Men](./images/02.webp)

flag ClassicalCiphersAreSoFunnnnnnnnnnnnn

‍
