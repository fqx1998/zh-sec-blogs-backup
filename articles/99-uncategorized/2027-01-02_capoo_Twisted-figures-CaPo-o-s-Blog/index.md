---
title: Twisted figures CaPoωo's Blog
author: capoo
blog_name: CaPoωo's Blog
blog_url: https://capoo.me/
source_url: https://capoo.me/ctf/hgame-mini-2025/hgame-mini-2025-misc/twisted-figures
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: Twisted figures 一张无法正常显示的图片 用010打开提示宽高可能存在错误 使用万能脚本爆破出宽高 import binascii import struct misc = open("twisted_figures.png",
  "rb")...
license: 版权归原作者所有
content_hash: sha256:2de66a5e7892a1f7113f1ec7e25b492d28ad5f4c6f21e407e8b520f46aa4b9b0
---

> **原文标题**：Twisted figures CaPoωo's Blog
> **作者 / 博客**：capoo（[CaPoωo's Blog](https://capoo.me/)）
> **原文链接**：<https://capoo.me/ctf/hgame-mini-2025/hgame-mini-2025-misc/twisted-figures>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Twisted figures

一张无法正常显示的图片 用010打开提示宽高可能存在错误

![Twisted figures](./images/01.webp)

使用万能脚本爆破出宽高

```python
import binascii
import struct

misc = open("twisted_figures.png", "rb").read()

for i in range(1024):
    data = misc[12:16] + struct.pack('>i', i) + misc[20:29]
    crc32 = binascii.crc32(data) & 0xffffffff
    if crc32 == 0xCC64E9C9:
        print(i)
        print("hex:" + hex(i))
```

![Twisted figures](./images/02.webp)

修改宽高

得到一张充满16进制字符的图片 并且识别到PNG标头 使用ORC识别并导出
​

![Twisted figures](./images/03.webp)

VIDAR{Ocr_c4n_b1_Us4fu1!}

‍
