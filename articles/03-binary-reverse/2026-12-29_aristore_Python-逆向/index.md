---
title: Python 逆向
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/PythonReverse
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 使用PyInstaller解包与pycdc和uncompyle6反编译Python可执行文件的逆向方法。
license: 版权归原作者所有
content_hash: sha256:8fd720a5c90b9c74b29f5de974788b2140b76630721e94893e88c15738328b45
---

> **原文标题**：Python 逆向
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/PythonReverse>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# PyInstaller Extractor

1. 下载[pyinstxtractor](https://github.com/extremecoders-re/pyinstxtractor/releases)
2. 把pyinstxtractor.py和待解包应用放在同一目录下，在该目录运行下面的命令

bash

```bash
1python pyinstxtractor.py {应用名}.exe
```

例如：

bash

```bash
1python pyinstxtractor.py flag.exe
```

# 反编译

如果 pyc 文件版本 > Python 3.8 ，选择 pycdc
如果 pyc 文件版本 <= Python 3.8 ，选择 uncompyle6

## pycdc

1. 安装 pycdc

bash

```bash
1pip install pycdc
```

2. 在该目录运行下面的命令

bash

```bash
1pycdc {你需要反编译的文件名}.pyc >{反编译后的Python代码文件名}.py
```

例如：

bash

```bash
1pycdc flag.pyc >flag.py
```

## uncompyle6

1. 安装 uncompyle6

bash

```bash
1pip install uncompyle6
```

2. 在该目录运行下面的命令

bash

```bash
1uncompyle6 {你需要反编译的文件名}.pyc >{反编译后的Python代码文件名}.py
```

例如：

bash

```bash
1uncompyle6 flag.pyc >flag.py
```
