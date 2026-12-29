---
title: Python技巧随笔
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/03/22/Python%E6%8A%80%E5%B7%A7%E9%9A%8F%E7%AC%94
published_at: '2024-03-22'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Python
summary: 'Python技巧随笔Magic识别文件类型。 12345import magicm=magic.Magic()file_path="example.txt"file_type=m.from_file(file_path)print(file_type)
  #ASCII text 检查远程文件类型： 123url="htt...'
license: 版权归原作者所有
content_hash: sha256:c0ca77825f4de37cab17845feabae29decc49c6ac982340032bfe93686e298f2
---

> **原文标题**：Python技巧随笔
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/03/22/Python%E6%8A%80%E5%B7%A7%E9%9A%8F%E7%AC%94>
> **发布日期**：2024-03-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Magic

识别文件类型。

```python
import magic
m=magic.Magic()
file_path="example.txt"
file_type=m.from_file(file_path)
print(file_type) #ASCII text
```

检查远程文件类型：

```python
url="http://example.com/file.zip"
mime_type=m.from_url(url)
print(mime_type)
```

自定义数据库：

```python
import magic
m=magic.Magic(magic_file="path/to/magic.mgc")
file_path="example.txt"
file_type=m.from_file(file_path)
print(file_type)
```

在magic.mgc数据库中，每一行这样写：

```
>0 string PK\003\004 Zip archive data
```

“>0”表示从文件开始处偏移量为0。

设置识别深度：

```python
import magic
m=magic.Magic(buffer_size=1024)
file_path="example.txt"
file_type=m.from_file(file_path)
print(file_type)
```

### win10toast

Windows10的右下角通知API接口：

```python
toaster=ToastNotifier()
toaster.show_toast("标题","内容",icon_path=None,duration=6,threaded=True)
while toaster.notification_active():
    time.sleep(0.1)
```
