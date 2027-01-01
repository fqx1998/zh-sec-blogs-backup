---
title: kubernetes-goat学习笔记
author: sumsec
blog_name: 像清水一般清澈透明 · SUMSEC
blog_url: https://sumsec.me/
source_url: https://sumsec.me/2022/kubernetes-goat-notes.html
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: SummerSec · 安全研究与笔记
license: 版权归原作者所有
content_hash: sha256:5df20ed29fc7b1881842b7710ab5621e3de64b93baf078cbad3c8c1efd04aa4c
---

> **原文标题**：kubernetes-goat学习笔记
> **作者 / 博客**：sumsec（[像清水一般清澈透明 · SUMSEC](https://sumsec.me/)）
> **原文链接**：<https://sumsec.me/2022/kubernetes-goat-notes.html>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Sensitive keys in codebases

在方法2的情况下，前提条件是可以访问pod，那就可以使用下面这条命令代替使用gitdump的方式。根据命令的执行结果，做一下命令的解读。

```
export POD_NAME=$(kubectl get pods --namespace default -l "app=build-code" -o jsonpath="{.items[0].metadata.name}")
```

**kubectl get pods –namespace default** 获取默认的命名空间
