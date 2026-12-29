---
title: 利用Cloudflare配置github加速镜像站
author: piiick
blog_name: piiick的博客
blog_url: https://piiick.github.io/
source_url: https://piiick.github.io/2024/10/25/%E5%88%A9%E7%94%A8Cloudflare%E6%90%AD%E5%BB%BAgithub%E5%8A%A0%E9%80%9F%E9%95%9C%E5%83%8F%E7%AB%99
published_at: '2024-10-24'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 缘由：发现不开代理网站的打开速度太慢了，加载速度也慢，刚好手里有域名，所以配置一个github加速镜像站。 参考：教程 | 使用 CloudFlare 搭建 Github 加速镜像站 - 知乎 (zhihu.com) 准备：
  注册一个国内可访问域名 注册Cloudflare账号 https://dash.cloudfl...
license: 版权归原作者所有
content_hash: sha256:291629d1e6c671049ae79259f12686ac881eb9d46046e5fea1bb84e660e77d37
---

> **原文标题**：利用Cloudflare配置github加速镜像站
> **作者 / 博客**：piiick（[piiick的博客](https://piiick.github.io/)）
> **原文链接**：<https://piiick.github.io/2024/10/25/%E5%88%A9%E7%94%A8Cloudflare%E6%90%AD%E5%BB%BAgithub%E5%8A%A0%E9%80%9F%E9%95%9C%E5%83%8F%E7%AB%99>
> **发布日期**：2024-10-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 缘由：

发现不开代理网站的打开速度太慢了，加载速度也慢，刚好手里有域名，所以配置一个github加速镜像站。

参考：[教程 | 使用 CloudFlare 搭建 Github 加速镜像站 - 知乎 (zhihu.com)](https://zhuanlan.zhihu.com/p/667256401)

### 准备：

1. 注册一个国内可访问域名
2. 注册Cloudflare账号 <https://dash.cloudflare.com/>

### 1.将腾讯云域名解析到我的github.io

![](./images/01.webp)

### 2.配置Worker

![](./images/02.webp)

点击Create

![](./images/03.webp)

Create Worker

![](./images/04.webp)

此处名字可以随意写

![](./images/05.webp)

点击Deploy部署

![](./images/06.webp)

点击Edit Code

![](./images/07.webp)

更换代码

```dts
https://xxxx 位置写你要镜像的网站的网站
```

```javascript
const TELEGRAPH_URL = 'https://xxxx';

addEventListener('fetch', event => {
  event.respondWith(handleRequest(event.request))
})

async function handleRequest(request) {
  const url = new URL(request.url);
  url.host = TELEGRAPH_URL.replace(/^https?:\/\//, '');

  const modifiedRequest = new Request(url.toString(), {
    headers: request.headers,
    method: request.method,
    body: request.body,
    redirect: 'follow'
  });

  const response = await fetch(modifiedRequest);
  const modifiedResponse = new Response(response.body, response);

  // 添加允许跨域访问的响应头
  modifiedResponse.headers.set('Access-Control-Allow-Origin', '*');

  return modifiedResponse;
}
```

点击右上角Deploy部署

退回，打开这个Worker-》setting

![](./images/08.webp)

Add一个Domain

选择Custom domain

![](./images/09.webp)

添加之前腾讯云的域名解析，我的是blog.piiick.top

等待解析，之后就可以访问了。

### 结语：

感觉访问是快了不少，但是我的图片显示还是很慢，因为和博客一起上传了，后面有时间整个图床吧。
