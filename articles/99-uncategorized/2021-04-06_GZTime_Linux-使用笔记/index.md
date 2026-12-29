---
title: Linux 使用笔记
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2021/72f09d66
published_at: '2021-04-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
- 学习
summary: Linux 使用笔记，仅作记录。
license: 版权归原作者所有
content_hash: sha256:b318bc62be2a43903b235c96dd56f93353321870548a8e24123c02cf90a02363
---

> **原文标题**：Linux 使用笔记
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2021/72f09d66>
> **发布日期**：2021-04-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

此文篇博客仅作使用记录，并不具有教程性质！

## 基础命令篇

- 从 Github 导入自己的 ssh 公钥
  `echo $(curl https://github.com/GZTimeWalker.keys) >> ~/.ssh/authorized_keys`

## Docker 篇

- 查看全部容器的 IP 地址

  ```bash
  docker inspect --format='{{.Name}} - {{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' $(docker ps -aq)
  ```
- Run [Asp.NET](https://Asp.NET) Core App with HTTPS

  ```bash
  docker run -it
          --rm
          -p 80:80 -p 443:443
          -e ASPNETCORE_URLS="https://+;http://+"
          -e ASPNETCORE_HTTPS_PORT=443
          -e ASPNETCORE_Kestrel__Certificates__Default__Password="{cert pwd}"
          -e ASPNETCORE_Kestrel__Certificates__Default__Path=/app/cert.pfx
          -v /home/www/gzctf/cert.pfx:/app/cert.pfx
          -v /home/www/gzctf/appsettings.json:/app/appsettings.json
          -v /home/www/gzctf/log/:/app/log/
          --name GZCTF -h GZCTF
          -d registry.cn-hangzhou.aliyuncs.com/gztime/gzctf:latest
  ```
