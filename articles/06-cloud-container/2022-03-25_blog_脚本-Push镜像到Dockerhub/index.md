---
title: 【脚本】Push镜像到Dockerhub
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2022/03/%E3%80%90%E8%84%9A%E6%9C%AC%E3%80%91push%E9%95%9C%E5%83%8F%E5%88%B0dockerhub
published_at: '2022-03-25'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Docker
- 脚本
summary: 首先你要自己制作一个Docker镜像，这个就不再赘述了，相信各位都会了 COMMIT你的镜像，-p可选，为co…
license: 版权归原作者所有
content_hash: sha256:e30ad0571dffbf5b2a43076441fa1a5fd6e8882ef72db490334951d488cf8079
---

> **原文标题**：【脚本】Push镜像到Dockerhub
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2022/03/%E3%80%90%E8%84%9A%E6%9C%AC%E3%80%91push%E9%95%9C%E5%83%8F%E5%88%B0dockerhub>
> **发布日期**：2022-03-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

首先你要自己制作一个Docker镜像，这个就不再赘述了，相信各位都会了

1. COMMIT你的镜像，-p可选，为commit时暂停容器

   ```
   docker commit <容器ID> <镜像名:版本号>
   ```

   ![file](./images/01.png)
2. 登录你的Dockerhub
   按提示输入账号密码

   ```
   docker login
   ```
3. 修改规范你的镜像名
   规范为`<注册用户名/镜像名>`
   可以通过tag指令修改镜像名

   ```
   docker tag <旧镜像名> <新镜像名>
   ```
4. 推送至仓库，版本号可填latest，意思是最新的容器

   ```
   docker push <镜像名:版本号>
   ```

   ![file](./images/02.png)

   登录[Dockerhub](https://hub.docker.com/)就确认已经推送上了

   ![file](./images/03.webp)

   如果你在windows下，且有Docker on desktop，你可以通过这样操作登录，直接push

   ![file](./images/04.webp)

梅开二度：记得给Docker换源，不然慢死，参考脚本如下
[【脚本】Linux换源汇总](/2022/02/%E3%80%90%E8%84%9A%E6%9C%AC%E3%80%91linux%E6%8D%A2%E6%BA%90%E6%B1%87%E6%80%BB/)
