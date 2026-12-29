---
title: 7 月, 2023
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/07
published_at: '2023-12-28'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Flask
- Python
- Web
summary: 月度归档： 2023 年 7 月 - 正汰的学习笔记
license: 版权归原作者所有
content_hash: sha256:94743aa7ec6e8aca9b46c36e85d2458fa8f9699925cb1e7d526c2f0be55d5f6d
---

> **原文标题**：7 月, 2023
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/07>
> **发布日期**：2023-12-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这是一段简单的Flask代码 from flask import Flask app = Flask(__name__) @app.route("/") def index(): return "Hello World" app.run(debug=True) 我们开启了调试模式，与此同时控制台输出 > python test.py * Serving Flask app 'test' * Debug mode: on WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server …
