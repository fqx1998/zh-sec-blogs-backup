---
title: href属性中/的不同作用
author: LynxFrost
blog_name: RF极客日志
blog_url: https://blog.itrf.cn/
source_url: https://blog.itrf.cn/posts/b272
published_at: '2025-11-09'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- href
- 编程技术
- 软件开发
- 前端开发
- 后端开发
- 算法设计
- 开源项目
- 个人博客
- 人工智能
- 大数据
- 云计算
- 移动应用开发
summary: href属性中/的不同作用
license: 版权归原作者所有
content_hash: sha256:92b8fd5f30c9f4d0fa1672ced6452cf7b7f96b3d46d964b5d61e1052a939f24e
---

> **原文标题**：href属性中/的不同作用
> **作者 / 博客**：LynxFrost（[RF极客日志](https://blog.itrf.cn/)）
> **原文链接**：<https://blog.itrf.cn/posts/b272>
> **发布日期**：2025-11-09 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[学习心得](/categories/%E5%AD%A6%E4%B9%A0%E5%BF%83%E5%BE%97/)[零碎知识](/tags/%E9%9B%B6%E7%A2%8E%E7%9F%A5%E8%AF%86/)LynxFrost2025-11-092026-01-28

# 首部/的作用

加/ 是根路径相对定位，不加/ 是当前路径相对定位，最终指向的 URL 会完全不同

## 1. 加 /：从网站根目录开始找

href=”/xxx” 中的 / 代表网站的根目录（比如 [https://www.example.com/）](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20v77yJ) ，不管当前页面在哪个层级，都会从根目录出发拼接路径。示例：

- 网站根目录：[https://www.example.com/](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20v)
- 当前页面 URL：[https://www.example.com/a/b/c.html](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYS9iL2MuaHRtbA)
- href=”/about” → 最终指向：[https://www.example.com/about](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYWJvdXQ)
- href=”/static/css/style.css” → 最终指向：[https://www.example.com/static/css/style.css](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vc3RhdGljL2Nzcy9zdHlsZS5jc3M)

## 2. 不加 /：从当前页面所在目录开始找

href=”xxx” 是相对于当前页面的 URL 路径拼接，相当于 “在当前文件夹里找目标资源”。示例（和上面同个网站、同个当前页面）：

- 当前页面 URL：[https://www.example.com/a/b/c.html](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYS9iL2MuaHRtbA) （当前目录是 /a/b/）
- href=”about” → 最终指向：[https://www.example.com/a/b/about](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYS9iL2Fib3V0)
- href=”static/css/style.css” → 最终指向：[https://www.example.com/a/b/static/css/style.css](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYS9iL3N0YXRpYy9jc3Mvc3R5bGUuY3Nz)

# 尾部/的作用

核心区别是是否默认指向 “目录” ，会影响服务器解析和最终跳转的 URL

## 1. 末尾加 /：表示 “这是一个目录”

当 URL 末尾带 / 时，浏览器和服务器会默认把它当作目录路径，优先查找目录下的默认索引文件（如 index.html、index.php 等）。示例：

- href=”[https://www.example.com/about/](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYWJvdXQv)“ → 服务器会去 about 目录下找默认索引文件（如 about/index.html）
- 若当前页面是 [https://www.example.com/a/](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYS8) ， href=”b/“ → 指向 [https://www.example.com/a/b/](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYS9iLw) （目录）

## 2. 末尾不加 /：表示 “可能是文件，也可能是目录”

末尾不带 / 时，服务器会先尝试当作文件路径查找；若找不到对应文件，会自动做 “重定向”—— 在末尾加上 /，再按目录查找默认索引文件。示例：

- href=”[https://www.example.com/about](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYWJvdXQ)“ → 服务器先找 about 文件，找不到就重定向到 [https://www.example.com/about/](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYWJvdXQv)
- 若当前页面是 [https://www.example.com/a/](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYS8) ， href=”b” → 先找 a/b 文件，找不到就重定向到 [https://www.example.com/a/b/](/safego/?u=aHR0cHM6Ly93d3cuZXhhbXBsZS5jb20vYS9iLw)
