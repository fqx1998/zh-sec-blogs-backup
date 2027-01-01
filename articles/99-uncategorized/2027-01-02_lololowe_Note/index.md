---
title: Note
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/note/index.html
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- lololowe
- 计算机网络
- 渗透测试
- 网络安全
summary: '快速创建HTTP服务器： 1234python2 -m SimpleHTTPServer 80python3 -m http.server 80php -S 0.0.0.0:80npx http-server -p 80 随机生成字符串：
  123openssl rand -h # 查看帮助op'
license: 版权归原作者所有
content_hash: sha256:8988a4f494fcf7ecc9b03ecefbde8c3528f374798412a1706fa3fcd4522913f8
---

> **原文标题**：Note
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/note/index.html>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

快速创建HTTP服务器：

```bash
python2 -m SimpleHTTPServer 80
python3 -m http.server 80
php -S 0.0.0.0:80
npx http-server -p 80
```

随机生成字符串：

```bash
openssl rand -h  # 查看帮助
openssl rand -hex 10  # 生成10字节的hex
openssl rand -base64 10  # 生成10字节的base64
```
