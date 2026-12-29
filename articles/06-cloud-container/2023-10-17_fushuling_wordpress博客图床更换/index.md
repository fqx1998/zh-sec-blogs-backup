---
title: wordpress博客图床更换
author: fushuling
blog_name: fushulingのblog
blog_url: https://fushuling.com/
source_url: https://fushuling.com/index.php/2023/10/17/wordpress%E5%8D%9A%E5%AE%A2%E5%9B%BE%E5%BA%8A%E6%9B%B4%E6%8D%A2
published_at: '2023-10-17'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 之前博客图片都放本地的，而且我vps为了不备案买在国外的，图片加载贼慢，于是用腾讯云COS替换了本地图床 价格…
license: 版权归原作者所有
content_hash: sha256:55ac227f37cc45868c2ba9d4f26162e66c75a6b801b936ad973e7495c2585041
---

> **原文标题**：wordpress博客图床更换
> **作者 / 博客**：fushuling（[fushulingのblog](https://fushuling.com/)）
> **原文链接**：<https://fushuling.com/index.php/2023/10/17/wordpress%E5%8D%9A%E5%AE%A2%E5%9B%BE%E5%BA%8A%E6%9B%B4%E6%8D%A2>
> **发布日期**：2023-10-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

之前博客图片都放本地的，而且我vps为了不备案买在国外的，图片加载贼慢，于是用腾讯云COS替换了本地图床

![](./images/01.webp)

价格很便宜，一年也才不到十块钱，我图片之前加起来也就1g，然后按照规则创建存储桶。

接着在vps上打包wordpress的图片

```
zip -r uploads.zip /www/wwwroot/www.fushuling.com/wp-content/uploads
```

接着下载到本地解压，传到存储桶里

![](./images/02.webp)

在我们的存储桶里选择上传的图片可以复制对象地址

![](./images/03.webp)

我们之前本地的图片格式为：

```
https://fushuling.com/wp-content/uploads/2023/10/3-4-1024x519.png
```

而在存储桶里为：

```
https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/2023/10/3-4-1024x519.png
```

因此我们只要把https://fushuling.com/wp-content/uploads/全局替换为https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/即可，这里可以使用wordpress插件WPReplace

![](./images/04.webp)

替换文本即可

![](./images/05.webp)
