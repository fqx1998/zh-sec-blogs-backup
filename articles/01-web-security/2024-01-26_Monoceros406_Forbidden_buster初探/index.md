---
title: Forbidden_buster初探
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/26/Forbidden-buster%E5%88%9D%E6%8E%A2
published_at: '2024-01-26'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 渗透测试
summary: Forbidden_buster初探基本方法利用各种技术方法和Header测试绕过401、403访问控制限制。 1forbidden_buster -u http://example.com 常用参数 -u | –url 待测Web应用程序完整URL路径
  -m | –method 测试方法 默认GET -H | –he...
license: 版权归原作者所有
content_hash: sha256:0bea214c8f392e6e9b99af49af95ab707084647650d15cdd2aa760d2c714456a
---

> **原文标题**：Forbidden_buster初探
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/26/Forbidden-buster%E5%88%9D%E6%8E%A2>
> **发布日期**：2024-01-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 基本方法

利用各种技术方法和Header测试绕过401、403访问控制限制。

```bash
forbidden_buster -u http://example.com
```

## 常用参数

- -u | –url 待测Web应用程序完整URL路径
- -m | –method 测试方法 默认GET
- -H | –header 添加一个自定义Header
- -d | –data 向请求体中添加数据 支持JSON
- -p | –proxy 使用代理
- –include-api API模糊测试
- –include-unicode Unicode模糊测试 速度慢
- –include-user-agent User-Agent模糊测试 速度慢

## 进阶方法

```bash
forbidden_buster --url "https://example.com/api/v1/secret" --method POST --header "Authorization: Bearer XXX" --data '{\"key\":\"value\"}' --proxy "http://proxy.example.com" --include-api --include-unicode
```
