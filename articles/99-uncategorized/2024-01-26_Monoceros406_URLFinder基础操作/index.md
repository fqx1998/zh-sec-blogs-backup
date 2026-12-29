---
title: URLFinder基础操作
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/26/URLFinder%E5%9F%BA%E7%A1%80%E6%93%8D%E4%BD%9C
published_at: '2024-01-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 渗透测试
summary: URLFinder基础操作用途查找隐藏在页面或js中的敏感或未授权api接口。 常用参数 -u 目标URL -s 显示指定状态码，all全部 -m 默认1正常抓取 2深入抓取（url只深入一层防抓偏） 3安全深入抓取（过滤delete、remove等敏感路由）
  -f 从文件中批量读取URL抓取 -o 结果导出csv文件...
license: 版权归原作者所有
content_hash: sha256:ab84d8e56d0dfd64fecda5601d59981ba15c79d6b60a5c6ba91021e577c19c52
---

> **原文标题**：URLFinder基础操作
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/26/URLFinder%E5%9F%BA%E7%A1%80%E6%93%8D%E4%BD%9C>
> **发布日期**：2024-01-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 用途

查找隐藏在页面或js中的敏感或未授权api接口。

## 常用参数

- -u 目标URL
- -s 显示指定状态码，all全部
- -m 默认1正常抓取 2深入抓取（url只深入一层防抓偏） 3安全深入抓取（过滤delete、remove等敏感路由）
- -f 从文件中批量读取URL抓取
- -o 结果导出csv文件

## 常见用法

```bash
URLFinder -u http://www.baidu.com -s all -m 2
URLFinder -u http://www.baidu.com -s 200,403 -m 2
URLFinder -s all -m 2 -f url.txt -o .
```
