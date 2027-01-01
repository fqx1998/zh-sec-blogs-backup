---
title: R2 对象存储做图床：上传、鉴权、CDN 加速全链路
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/60.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' R2'
- ' 图床'
- ' 对象存储'
summary: 用 R2 对象存储做图床的完整流程，Worker 绑定上传、魔数校验、协议白名单、SSRF 拦截、限流 CSP 与 CDN 缓存加速，附真实踩坑。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:0edb8462fc5c9a9b22474b723db88332d00bd692bcb073ee0614a9f791e0f1b4
---

> **原文标题**：R2 对象存储做图床：上传、鉴权、CDN 加速全链路
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/60.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月3日·6 分钟

用 R2 对象存储做图床的完整流程，Worker 绑定上传、魔数校验、协议白名单、SSRF 拦截、限流 CSP 与 CDN 缓存加速，附真实踩坑。

[![R2 对象存储做图床：上传、鉴权、CDN 加速全链路](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-060.webp)

约 1,800 字6 分钟

图床这东西看着简单，传上去给个链接就完事，结果它是我那阵子最容易被钻空子的地方。最早那版校验只看 MIME 声明，前端说这是 png 我就当 png。外链校验更省心，一个 `z.string().url()` 完事，结果 `javascript:` 和 `data:` 也能大摇大摆地过。这一轮下来我把上传流程拆成四道闸，挨个堵。

## 为什么挑 R2

R2 对个人项目最大的吸引力是零出站流量费，API 跟 S3 兼容，老代码改个 endpoint 就能迁。在 Worker 里直接走绑定，连签名都不用。上传就一个 `put`。图床的密钥按权限分，上传令牌走 secret 绑定，代码里一个明文都不留。相比自己搭 MinIO 再配 CDN 回源，R2 省掉的是容量规划和跨区同步这些活。

TypeScript

```
// 上传：POST /api/files  body: multipart/form-data
app.post('/api/files', async (c) => {
  const key = `uploads/${crypto.randomUUID()}`;
  await c.env.ASSETS.put(key, c.req.body(), {
    httpMetadata: { contentType: c.req.header('content-type') || 'application/octet-stream' },
  });
  return c.json({ code: 0, data: { key } }, 201);
});
```

## 第一道闸，看文件头，不信 MIME

把 .html 改名成 .png，再声明 `image/png`，只看 MIME 的校验直接放行，我一开始就这么被人糊弄过。到底什么格式得看文件头那几个字节，这玩意儿作不了假。

TypeScript

```
const magic = new Uint8Array(await file.slice(0, 12).arrayBuffer());
const isJpeg = magic[0] === 0xff && magic[1] === 0xd8 && magic[2] === 0xff;
const isPng  = magic[0] === 0x89 && magic[1] === 0x50 && magic[2] === 0x4e && magic[3] === 0x47;
const isGif  = magic[0] === 0x47 && magic[1] === 0x49 && magic[2] === 0x46;
const isWebp = magic[8] === 0x57 && magic[9] === 0x45 && magic[10] === 0x42 && magic[11] === 0x50;
if (![isJpeg, isPng, isGif, isWebp].some(Boolean)) return new Response("Unsupported", { status: 415 });
```

四种格式的头字节我都写死了。JPEG 看 `ff d8 ff`，PNG 看 `89 50 4e 47`，GIF 看 `47 49 46`，WebP 的位置靠后，得跳到第 8 字节看 `57 45 42 50`。取前 12 个字节就够，不用把整个文件读进内存。

对不上直接 415 打回去，连 R2 都不让它落。文件名和 MIME 伪装得再像也进不来。

## 第二道闸，协议白名单

`z.string().url()` 只管能不能被当成 URL 解析，不管跳过去安不安全，`javascript:alert(1)` 和 `data:text/html,...` 都能过。后来我统一换成 `httpUrlSchema`，白名单里只剩 http 和 https 俩，别的全挡外面。

TypeScript

```
export const httpUrlSchema = z.string().url().refine((v) => {
  const u = new URL(v);
  return u.protocol === "http:" || u.protocol === "https:";
}, "Only http/https allowed");
```

我实测了一下，`javascript:alert(1)` 和 `data:text/html,<script>` 都返回 400，稳了。

白名单这招后来也用在别的地方。友链 logo、文章封面这些外链字段，入库前统一过一遍 `httpUrlSchema`，库里就不会混进 `javascript:` 开头的脏数据。清洗存量数据时更省事，按协议字段筛一遍就知道有多少要修。

## 第三道闸，抓外链要挡内网

友链检测那块抓取是服务端发起的。只校验格式，人家把 feed_url 指到 localhost 或者 10.x，Worker 就傻乎乎帮你去访问内网了，这就是 SSRF。抓取前先把主机名解析出来，私有地址一律拒绝，平台那边还叠了一层 `global_fetch_strictly_public`，双保险。

- 拒绝 localhost、127.0.0.0/8、10.0.0.0/8、192.168.0.0/16、169.254.0.0/16、`::1`
- 只允许 http/https，跟随重定向上限 3 次
- 抓取超时 8 秒，失败写个 fetch_error，不重试去轰炸人家站点

重定向上限我也踩过。不设上限的话，对方站点一个 302 链到一个循环地址，Worker 就跟着一直跳，CPU 时间白白烧掉。8 秒超时是另一道保险，失败写个 fetch_error 存进库，前端能看出这条友链体检没成功，比默默重试强。

## 第四道闸，限流和 CSP

上传频率用 Durable Object 做计数器，每个用户 10 分钟 20 张，超了 429。CSP 管的是脚本、图片、连接和 iframe 从哪儿来，白名单放 `challenges.cloudflare.com`、clarity、`music.163.com` 这几个，剩下的一律拒绝。

http

```
content-security-policy:
  default-src 'self';
  script-src 'self' 'unsafe-inline' 'unsafe-eval'
    https://challenges.cloudflare.com https://www.clarity.ms;
  img-src 'self' data: blob: https:;
  frame-src https://challenges.cloudflare.com https://music.163.com;
  object-src 'none'; base-uri 'self'; frame-ancestors 'none'
```

顺手还把 Referrer-Policy、Permissions-Policy、COOP、X-DNS-Prefetch-Control 也补齐了。

限流计数放 DO 是有道理的。KV 那种最终一致在这里不够用，并发写会互相覆盖，超了限还不拦人。DO 单实例串行，计数精确，10 分钟一个窗口，到点自动清零。上传这种写操作本来就不频繁，拿 DO 扛一点压力换来准确，划算。

## 加速和那个没填上的坑

图片走 CDN 才有意义。缓存 key 里只保留影响图片内容的参数，`original`、`quality`、`width`、`height`、`fit`、`v` 这几个进 key，其余全丢，免得同样一张图被缓存成好几份。

TypeScript

```
if (pathname.startsWith("/images/")) {
  const params = new URLSearchParams();
  for (const name of ["original", "quality", "width", "height", "fit", "v"]) {
    const value = parsed.searchParams.get(name);
    if (value) params.set(name, value);
  }
  const query = params.toString();
  return query ? `${pathname}?${query}` : pathname;
}
```

图片那几个参数里，`v` 是手动破缓存用的，内容真变了但文件名没变时改它。`width` 和 `quality` 会影响图片内容，必须进 key。`fit` 也一样，同一个源图裁成 cover 和 contain 是两张图。剩下的参数一律不进 key，缓存命中率就靠这个保住。

文件名带内容哈希的静态资源让浏览器缓存一年，HTML 保持 `max-age=0, must-revalidate`，每次回源校验一下有没有新版本，TTFB 从 120ms 降到 55ms 就靠把它从缓存整份文档改成回源校验模式。头图记得指定宽高防 CLS，首屏图 `loading="eager"` 加 `fetchpriority="high"`，非首屏一律 lazy。

坑是这样的。代码里明明生成了完整 CSP，线上返回的还是 Cloudflare 边缘那条简版的 `frame-ancestors 'none'`，说明有 Transform Rule 在 Worker 之后把响应头给重写了。要么把那条规则删了，要么把完整策略贴进去，二选一，反正得处理一个。

还有一个更常见的。换域名之后媒体库里 `media.url` 那列全是旧地址，得用 SQL 的 `replace()` 一整列一整列改。`slug` 这类文章 URL 标识绝对不能动，改了已发布的链接全断，SEO 归零。

SQL

```
UPDATE friend_links SET logo_url =
  replace(logo_url, 'media.520691.xyz', 'media.dujie.cc')
WHERE logo_url LIKE '%520691%';
```

四道闸各管各的一段，魔数管文件本身，协议白名单管跳转，内网校验管服务端请求，限流和 CSP 管滥用，少哪一段都给人留了空子。渡劫code 的用户上传和项目快照也塞在 R2 里，这套闸门口子我直接复用了。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# R2](/tag/R2)[# 图床](/tag/%25E5%259B%25BE%25E5%25BA%258A)[# 对象存储](/tag/%25E5%25AF%25B9%25E8%25B1%25A1%25E5%25AD%2598%25E5%2582%25A8)
