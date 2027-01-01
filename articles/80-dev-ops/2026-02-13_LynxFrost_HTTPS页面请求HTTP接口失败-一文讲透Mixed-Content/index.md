---
title: HTTPS页面请求HTTP接口失败？一文讲透Mixed Content
author: LynxFrost
blog_name: RF极客日志
blog_url: https://blog.itrf.cn/
source_url: https://blog.itrf.cn/posts/ceca
published_at: '2026-02-13'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- MixedContent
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
summary: 前端开发中，有一个高频踩坑场景：前端绑定域名后，HTTP 协议下请求后端 IP 接口一切正常，可一旦开启 SSL 切换为 HTTPS，接口就直接请求失败，控制台报出红色错误 —— 这不是代码 Bug，而是浏览器的安全限制，核心原因就是「Mixed
  Content（混合内容）」。
license: 版权归原作者所有
content_hash: sha256:56045b2763200482c164f1fe6c63c91e5d2e5a7b0f822df959e28a66c7266e38
---

> **原文标题**：HTTPS页面请求HTTP接口失败？一文讲透Mixed Content
> **作者 / 博客**：LynxFrost（[RF极客日志](https://blog.itrf.cn/)）
> **原文链接**：<https://blog.itrf.cn/posts/ceca>
> **发布日期**：2026-02-13 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[学习心得](/categories/%E5%AD%A6%E4%B9%A0%E5%BF%83%E5%BE%97/)[零碎知识](/tags/%E9%9B%B6%E7%A2%8E%E7%9F%A5%E8%AF%86/)LynxFrost2026-02-132026-02-13

# HTTPS页面请求HTTP接口失败？一文讲透Mixed Content

> 前端开发中，有一个高频踩坑场景：前端绑定域名后，HTTP 协议下请求后端 IP 接口一切正常，可一旦开启 SSL 切换为 HTTPS，接口就直接请求失败，控制台报出红色错误 —— 这不是代码 Bug，而是浏览器的安全限制，核心原因就是「Mixed Content（混合内容）」。

## 一、先明确核心概念：Mixed Content（混合内容）

首先厘清两个基础认知，避免混淆：

1. HTTPS 的本质

   HTTPS = HTTP + TLS（Transport Layer Security，传输层安全协议），相当于给 HTTP 传输的数据加了一层加密外套，防止数据被窃听、篡改，保障访问安全；而 HTTP 是明文传输，无任何加密保护。我们常说的「开启 SSL」，本质就是启用 HTTPS 加密。
2. Mixed Content（混合内容）的定义

   当 HTTPS 加密页面 中，请求了 HTTP 明文资源 时，就属于 Mixed Content（混合内容）。

   浏览器的安全逻辑：HTTPS 页面代表用户处于安全的加密环境，若此时请求 HTTP 明文接口，传输的数据会暴露在风险中，可能被抓包、篡改。因此，浏览器会强制拦截此类请求，这是无法通过后端配置绕过的硬规则。

浏览器控制台的标准报错：

```js
Mixed Content: The page at 'https://yourdomain.com' was loaded over HTTPS, but requested an insecure XMLHttpRequest endpoint 'http://your-server-ip:port/api'. This request has been blocked; the content must be served over HTTPS.
```

## 二、重点解答：HTTPS 页面能否请求 HTTP 接口？

结论：对于接口请求（fetch/axios/XHR），现代浏览器 100% 拦截，无生产可用的例外场景。

浏览器将 Mixed Content 分为两类，仅被动内容有极特殊情况：

- 被动内容（Passive Mixed Content）：如图片、CSS、字体，部分浏览器可能放行，但会标红警告，无实际生产意义；
- 主动内容（Active Mixed Content）：如接口请求、JS 脚本、XHR/fetch，所有现代浏览器（Chrome/Edge/Firefox 等）一律强制拦截，这也是我们踩坑的核心场景。

补充：手动关闭浏览器混合内容拦截（仅测试用），无法推广给普通用户，生产环境完全不可用。

## 三、最简单、一劳永逸的解决方案（Nginx 代理）

核心思路：让前端和接口「同域名、同 HTTPS」，彻底规避 Mixed Content 和跨域，无需修改后端代码。

### 最终实现效果

前端：[https://yourdomain.com](/safego/?u=aHR0cHM6Ly95b3VyZG9tYWluLmNvbQ) （HTTPS 加密，原域名）；

接口：[https://yourdomain.com/api](/safego/?u=aHR0cHM6Ly95b3VyZG9tYWluLmNvbS9hcGk) （同域名、同 HTTPS，通过 Nginx 代理到后端）。

### Nginx 核心配置（复制即用，替换实际信息）

```nginx
server {

listen 443 ssl;

server_name [yourdomain.com](https://yourdomain.com);  # 你的前端域名

# SSL 证书配置（复用前端证书，无需额外申请）

ssl_certificate /your-ssl-path/yourdomain.pem;

ssl_certificate_key /your-ssl-path/yourdomain.key;

# 前端静态资源配置（无需部署前端可删除）

location / {

root /your-frontend-path;

index index.html;

}

#核心：接口代理，转发 /api 请求到后端 HTTP 服务

location /api {

proxy_pass http://your-server-ip:your-server-port;  # 后端 IP + 端口

proxy_set_header Host $host;

proxy_set_header X-Real-IP $remote_addr;

}

}

# 可选：80 端口自动跳转 HTTPS，优化用户体验

server {

listen 80;

server_name [yourdomain.com](https://yourdomain.com);

return 301 https://hostrequest_uri;

}
```

### 前端代码修改（1 行搞定）

原写法（硬编码 HTTP 协议和 IP 地址，触发 Mixed Content 拦截）：

```js
fetch('http://your-server-ip:your-server-port/api/xxx')
```

修改后（使用相对路径，自动继承页面的 HTTPS 协议和域名，规避混合内容）：

```js
fetch('/api/xxx')
```

## 四、终极避坑口诀（记牢不踩坑）

1. HTTPS 页面只能请求 HTTPS 接口，否则触发 Mixed Content 拦截；
2. HTTP 页面可请求 HTTP/HTTPS 接口，无 Mixed Content 限制；
3. 跨域可通过后端 CORS 解决，Mixed Content 只能统一 HTTPS 协议；
4. 接口类主动内容，HTTPS 页面请求 HTTP 接口必失败，无例外。
