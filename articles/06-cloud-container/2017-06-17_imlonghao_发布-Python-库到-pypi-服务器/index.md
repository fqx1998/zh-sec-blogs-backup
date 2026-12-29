---
title: 发布 Python 库到 pypi 服务器
author: imlonghao
blog_name: imlonghao
blog_url: https://imlonghao.com/
source_url: https://imlonghao.com/13.html
published_at: '2017-06-17'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 首先，你需要一个 setup.py 文件
license: 版权归原作者所有
content_hash: sha256:0bbce8636a16b1feb5d8afc91a0fac9e511da134bc787498a84b8f0f5efcca2f
---

> **原文标题**：发布 Python 库到 pypi 服务器
> **作者 / 博客**：imlonghao（[imlonghao](https://imlonghao.com/)）
> **原文链接**：<https://imlonghao.com/13.html>
> **发布日期**：2017-06-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 准备

首先，你需要一个 `setup.py` 文件

这是我一个程序中的例子：[portstat](https://github.com/imlonghao/portstat)

```python
from setuptools import setup, find_packages
from os import path
from codecs import open

here = path.abspath(path.dirname(__file__))

with open(path.join(here, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='portstat',
    version='0.0.3',
    keywords=('port', 'monitor', 'traffic'),
    url='https://github.com/imlonghao/portstat',
    license='Apache License 2.0',
    author='imlonghao',
    author_email='fbi@fastmail.com',
    description='A simple port traffic monitor',
    long_description=long_description,
    packages=find_packages(),
    platforms='any',
    entry_points={
        'console_scripts': [
            'portstat=portstat.portstat:main'
        ]
    }
)
```

## 发布

```
python setup.py bdist_egg
python setup.py sdist
python setup.py register
python setup.py sdist upload
```

## 测试服务器

```
python setup.py register -r "https://testpypi.python.org/pypi"
python setup.py sdist upload -r "https://testpypi.python.org/pypi"
```

安装的话就是通过-i 参数指定服务器

```
pip install -i "https://testpypi.python.org/pypi" portstat
```
