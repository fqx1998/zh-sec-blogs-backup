---
title: Python代码保护技术
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/12/09/Python%E4%BB%A3%E7%A0%81%E4%BF%9D%E6%8A%A4%E6%8A%80%E6%9C%AF
published_at: '2023-12-09'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: Python代码保护技术Oxyry Python Obfuscatorhttps://pyob.oxyry.com/ Stegosaurushttps://github.com/AngelKitty/stegosaurus 先检查最多可包含的Payload字节数：
  1stegosaurus example.py -r...
license: 版权归原作者所有
content_hash: sha256:417068dbf38cc4b1c631fa6c332bc6847873adf3867715f8c373f5d045610ce7
---

> **原文标题**：Python代码保护技术
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/12/09/Python%E4%BB%A3%E7%A0%81%E4%BF%9D%E6%8A%A4%E6%8A%80%E6%9C%AF>
> **发布日期**：2023-12-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Oxyry Python Obfuscator

<https://pyob.oxyry.com/>

## Stegosaurus

<https://github.com/AngelKitty/stegosaurus>

先检查最多可包含的Payload字节数：

```bash
stegosaurus example.py -r
```

写入Payload：

```python
stegosaurus example.py -s --payload "xxx"
```

也可以是十六进制：

```bash
stegosaurus example.py -s --payload "\xeb\x2a\x5e\x89\x76"
```

解密：

```bash
stegosaurus example.pyc -x
```

## pyc_obscure

<https://github.com/c10udlnk/pyc_obscure>

Python字节码花指令构造：通过JUMP_ABSOLUTE跳过无意义字节，但无意义字节仍会被反汇编器处理，导致报错。

```python
from pyc_obscure import Obscure
obs=Obscure('test.pyc')
obs.basic_obscure()
obs.write_pyc('obs_test.pyc')
```

解决方法：将这些语句patch为“\x09\x00\x09\x00”。

## Onelier-izer

安装：

```bash
pip install onelinerizer
```

使用方法：

```bash
echo "def f(x):\n    print x\nf(4)" > sandbox.py
onelinerizer sandbox.py --debug
onelinerizer sandbox_ol.py
```

或代码：

```python
from onelinerizer import onelinerize
onelinerize("def f(x):\n    print x\nf(4)")
```
