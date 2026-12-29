---
title: zxing解码时中文的问题
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/zxing%E4%B8%AD%E6%96%87%E8%A7%A3%E7%A0%81%E7%9A%84%E4%BF%AE%E5%A4%8D
published_at: '2023-04-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- zxing
- Python
- Qrcode
summary: tips python的zxing在解码中文的时候会UnicodeDecodeError 最近要配置了几个服务器的环境 打算记录一下这个问题 以便以后查看
license: 版权归原作者所有
content_hash: sha256:3ab47e2d3863704633c665b3ecc30a6ceb22cee30855f139623b594f2907a90f
---

> **原文标题**：zxing解码时中文的问题
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/zxing%E4%B8%AD%E6%96%87%E8%A7%A3%E7%A0%81%E7%9A%84%E4%BF%AE%E5%A4%8D>
> **发布日期**：2023-04-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-04-25，文中内容可能已过时。

tips

python的**zxing**在解码中文的时候会**UnicodeDecodeError**

最近要配置了几个服务器的环境 打算记录一下这个问题 以便以后查看

![image-20230425212809227](./images/01.webp)

经典的报错

网上能搜到解决办法

打开zxing的文件夹，修改`__init__.py`

应改代码的具体行数不固定，在`BarCode`类的`parse`函数

将

```python
raw = raw[:-1].decode()
parsed = parsed[:-1].decode()
```

修改为

```
try:
    raw = raw[:-1].decode()
    parsed = parsed[:-1].decode()
except UnicodeDecodeError:
    raw = raw[:-1].decode(encoding = 'gbk')
    parsed = parsed[:-1].decode(encoding = 'gbk')
```

> **注意缩进**

其实还是编码问题

不过还有一个问题，就是关于qrcode解码非可打印字符的问题

我一直没找到python的库，二进制数据解码出来总会损失一部分ascii码表外的字符

现在还是用的zbarimg
