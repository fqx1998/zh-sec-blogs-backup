---
title: 3 月, 2022
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2022/03
published_at: '2023-03-28'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Docker
- 脚本
- CTFd
- Web
- 渗透
- 面试
- SQLI
summary: 月度归档： 2022 年 3 月 - 正汰的学习笔记
license: 版权归原作者所有
content_hash: sha256:eb685a0e95ca359a3ecd16423a228091f3f17557e6604d48233aecb27d23aa6a
---

> **原文标题**：3 月, 2022
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2022/03>
> **发布日期**：2023-03-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

首先你要自己制作一个Docker镜像，这个就不再赘述了，相信各位都会了 COMMIT你的镜像，-p可选，为commit时暂停容器 docker commit 登录你的Dockerhub 按提示输入账号密码 docker login 修改规范你的镜像名 规范为 可以通过tag指令修改镜像名 docker tag 推送至仓库，版本号可填latest，意思是最新的容器 docker push 登录Dockerhub就确认已经推送上了 如果你在windows下，且有Docker on desktop，你可以通过这样操作登录，直接push 梅开二度：记得给Docker换源，不然慢死，参考脚本如下 【脚本】Linux换源汇总
