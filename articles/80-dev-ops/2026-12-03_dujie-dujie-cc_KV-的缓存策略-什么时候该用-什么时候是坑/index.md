---
title: KV 的缓存策略：什么时候该用、什么时候是坑
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/59.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' KV'
- ' 缓存'
- ' 限流'
summary: Cloudflare KV 缓存策略实战，最终一致性与 60 秒生效、限流计数、页面缓存、TTL 与主动清 key，讲清楚什么时候该用 KV、什么时候它会咬人。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:a4d2133248c4be09ee1c6dd038d141bc60c39d8f870dbe6b9de85a76688fa72f
---

> **原文标题**：KV 的缓存策略：什么时候该用、什么时候是坑
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/59.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月3日·6 分钟

Cloudflare KV 缓存策略实战，最终一致性与 60 秒生效、限流计数、页面缓存、TTL 与主动清 key，讲清楚什么时候该用 KV、什么时候它会咬人。

[![KV 的缓存策略：什么时候该用、什么时候是坑](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-059.webp)

约 1,800 字6 分钟

KV 是 Cloudflare 边缘最容易上手的东西，一个 `put` 一个 `get`，看着两行代码就完事。真用起来才发现，它的一致性模型会咬人。写完最长约 60 秒才全球生效，同一个 key 并发写还可能互相覆盖。这篇按我的用法分一遍，哪些数据放心交给 KV，哪些一放进去就开始出问题。

渡劫code 五种原语的分工我先摆一下。Workers 无状态，跑全部 API 入口。KV 管配置和限流。D1 管关系数据。R2 管大文件。Durable Objects 管单点协调。分层按一致性和延迟要求来，越强一致、越靠近数据库的层越贵，也就越该少用。

## KV 只适合读多写少

渡劫code 五种原语的分工里，KV 管的是配置和限流计数。特性开关、IndexNow key、评论接口的访客指纹计数都在这。它的定位很清楚，读多写少，秒级延迟能忍，丢几次写入也不心疼。浏览量、点赞数这种要精确的数据，一律不进 KV。

特性开关这类数据尤其适合 KV。改一个 flag，全球节点最长 60 秒后陆续生效，用户基本感知不到，也不用你推一次发布。代价就是你没法拿它做即时开关，灰度到一半想立刻回滚，靠 KV 做不到。

## 限流计数怎么写

评论接口按访客指纹计数，`expirationTtl` 到点自动清零，过期逻辑自己都不用写。

TypeScript

```
async function rateLimit(env: Env, key: string, limit = 2, windowSec = 60) {
  const k = `rl:${key}`;
  const used = Number((await env.CACHE.get(k)) || '0');
  if (used >= limit) return false;
  await env.CACHE.put(k, String(used + 1), { expirationTtl: windowSec });
  return true;
}
```

这里有个边界我后来较真过。TTL 必须覆盖整个滑动窗口，差一点窗口就漏。测试全绿、看着显然对的逻辑，对着分钟桶公式手推一遍才发现差了几秒。凡是涉及窗口、并发、时间的代码，人得手推一遍边界，这步省不了。

限流这块还有个选型问题。per-IP 限流靠 KV 跨实例计数，写接口 60 秒 30 次，超了就 429。计数本身丢一两次无所谓，大不了多放一个请求进来，所以 KV 够用。真要卡死次数的场景，比如计费，得换 D1 或 DO 那种强一致的存储。

## 服务端页面缓存，用 remember 包一层

博客有一层服务端 KV 缓存，页面数据读出来先走它。源码里封了个 `remember`，取到就 `schema.safeParse` 验一下，验不过当没命中重新拉，写完用 `executionCtx.waitUntil` 丢到后台，不卡响应。

TypeScript

```
export async function remember<T extends z.ZodTypeAny>(
  context: BaseContext & { executionCtx: ExecutionContext },
  key: CacheKey,
  schema: T,
  fetcher: () => Promise<z.infer<T>>,
  options: { ttl?: Duration } = {},
): Promise<z.infer<T>> {
  const { ttl = "1h" } = options;
  const serializedKey = serializeKey(key);

  const stored = await context.env.KV.get(serializedKey, "json").catch((err) => {
    console.error(JSON.stringify({ message: "kv store remember get failed", key: serializedKey, error: String(err) }));
  });

  if (stored !== null && stored !== undefined) {
    const result = schema.safeParse(stored);
    if (result.success) return result.data;
  }

  const data = await fetcher();
  if (data === null || data === undefined) return data;

  context.executionCtx.waitUntil(put(context, key, JSON.stringify(data), { ttl }));
  return data;
}
```

TTL 默认一小时，按 `ms` 工具换算成秒传给 `expirationTtl`。`get` 和 `put` 都包了 catch，KV 抖动的时候记一条 JSON 日志然后返回 null，不把整个页面拖垮。

## CDN 缓存和 KV 缓存是两层

这层得单独说。缓存能分三层看，每层策略完全不一样，混着用准出事。源站构建产物带内容哈希，文件名变了内容才变，这是永久缓存的前提。CDN 层缓存 HTML 和静态资源，命中了源站压力就是零，TTFB 看用户到边缘的距离。浏览器层靠 Cache-Control 控制，决定用户二次访问能不能秒开。CDN 那层的规矩就一句，HTML 短缓存，静态资源永久缓存。响应头是这么配的。

纯文本

```
# HTML 协商缓存，永远确认有没有新版
Cache-Control: public, max-age=0, must-revalidate

# /assets/* 带内容哈希，永久缓存
Cache-Control: public, max-age=31536000, immutable
```

KV 那层管的是服务端渲染用的数据，跟 CDN 没关系。换域名那一周我栽过一回，数据库里旧域名全改干净了，前台友链 logo 和文章封面还是旧的。CDN 缓存清了没用，换 UA 也没用。最后是服务端的 KV 里 `system` 这个 key 存着站点配置，`posts:list:*` 缓存着文章列表含封面，TTL 没过期就一直吐旧数据。

Python

```
for k in keys:
    if k == 'system' or ':posts:list:' in k:
        requests.delete(f".../storage/kv/namespaces/{KV}/values/{k}")
```

数据库和缓存是两套数据。改完数据库必须同步清 CDN 和 KV，不然你以为改好了，用户看到的还是旧的。

## 什么时候 KV 是坑

把几条摆一起。精确计数别放 KV，并发写会覆盖，浏览量走 D1 的 UPSERT。写完立刻要读到新值的场景别放 KV，60 秒的最终一致性够你喝一壶。把它当主力缓存刷新手段也会难受，有人用 `app.css?v=a1b2c3` 这种版本参数破缓存，好处是简单，坏处是有些 CDN 对带参 URL 缓存策略不统一，`immutable` 也不一定生效。版本参数只配当文件名 hash 的补充，不是缓存效率的主力。

还有个手抖的坑。手动改构建产物里的 CSS，文件名没变、CDN 没刷，线上就是改了没生效。永远走构建流程，万不得已才 Purge Everything，那玩意儿会把热数据一块清掉，属于核武器。

测量上也别被数字骗了。Lighthouse 跑的是 Lab 数据，模拟干净机器和稳定 4G，真实用户的字段数据方差能到两三倍。缓存策略改完 Lab 分涨了，真实 P75 未必跟着动，得看 Cloudflare Web Analytics 的分布。每轮只改一个变量，改完复测，不然涨了也不知道是哪个起的作用。

KV 用对了很省心，用错了就是一堆查不出来的脏数据。我的笨办法就一条，写之前先问这数据丢几次行不行、晚 60 秒行不行，两个都能忍再放进去。渡劫code 的限流桶和特性开关都搁在 KV 里，就图它便宜又不用管过期。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# KV](/tag/KV)[# 缓存](/tag/%25E7%25BC%2593%25E5%25AD%2598)[# 限流](/tag/%25E9%2599%2590%25E6%25B5%2581)
