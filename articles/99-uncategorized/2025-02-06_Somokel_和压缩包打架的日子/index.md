---
title: 和压缩包打架的日子
author: Somokel
blog_name: 温婳霂
blog_url: https://somokel.github.io/
source_url: https://somokel.github.io/2025/02/06/%E5%92%8C%E5%8E%8B%E7%BC%A9%E5%8C%85%E6%89%93%E6%9E%B6%E7%9A%84%E6%97%A5%E5%AD%90
published_at: '2025-02-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- CTF
summary: 每次看见解压缩包的代码都头疼，我包要打赢它的啊。
license: 版权归原作者所有
content_hash: sha256:4ee0195c5abfeb493ac1bb8f590599f57bc1cb2f2cdee4ff558e6502c369045b
---

> **原文标题**：和压缩包打架的日子
> **作者 / 博客**：Somokel（[温婳霂](https://somokel.github.io/)）
> **原文链接**：<https://somokel.github.io/2025/02/06/%E5%92%8C%E5%8E%8B%E7%BC%A9%E5%8C%85%E6%89%93%E6%9E%B6%E7%9A%84%E6%97%A5%E5%AD%90>
> **发布日期**：2025-02-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Lv 1.解单个压缩包到压缩包所在目录。

```
import os
import zipfile

zip_path = ""
password = ""
extract_dir = os.path.dirname(zip_path)  # 获取 zip 文件所在目录
with zipfile.ZipFile(zip_path, 'r') as zip_ref:   #打开压缩包
	zip_ref.extractall(path=extract_dir,pwd=password.encode())   #解压压缩包
```

### Lv2.循环解压缩包套娃到当前目录(压缩包内仅有1个文件)。

```
import os
import zipfile

filename = ""
output_folder = ""
while 1:
	with zipfile.ZipFile(filename, 'r') as zip_ref:   #打开压缩包
        zip_ref.extractall(extract_to) #解压压缩包
        filename = zip_ref.namelist()[0]   #获得压缩包内文件的名字
    if 'zip' not in filename:
    	break

```
