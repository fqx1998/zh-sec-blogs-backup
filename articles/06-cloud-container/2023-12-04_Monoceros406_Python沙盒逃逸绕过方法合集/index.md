---
title: Python沙盒逃逸绕过方法合集
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/12/04/Python%E6%B2%99%E7%9B%92%E9%80%83%E9%80%B8%E7%BB%95%E8%BF%87%E6%96%B9%E6%B3%95%E5%90%88%E9%9B%86
published_at: '2023-12-04'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- 沙盒逃逸
summary: Python沙盒逃逸绕过方法合集模块删除绕过模块删除删除方法： 1del __builtin__.__dict__['eval'] reload恢复： 12import importlibreload(__builtin__)
  模块修改修改方法： 1sys.modules['os']='not allowed' 恢复：...
license: 版权归原作者所有
content_hash: sha256:87c806e2b1f30145321573817a4118a04290e60610efb875ea84991621900543
---

> **原文标题**：Python沙盒逃逸绕过方法合集
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/12/04/Python%E6%B2%99%E7%9B%92%E9%80%83%E9%80%B8%E7%BB%95%E8%BF%87%E6%96%B9%E6%B3%95%E5%90%88%E9%9B%86>
> **发布日期**：2023-12-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 模块删除绕过

### 模块删除

删除方法：

```python
del __builtin__.__dict__['eval']
```

reload恢复：

```python
import importlib
reload(__builtin__)
```

## 模块修改

修改方法：

```python
sys.modules['os']='not allowed'
```

恢复：

```python
del sys.modules['os']
import os
os.system('ls')
```
