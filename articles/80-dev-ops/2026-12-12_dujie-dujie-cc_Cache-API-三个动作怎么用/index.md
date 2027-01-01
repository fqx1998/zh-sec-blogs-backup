---
title: Cache API 三个动作怎么用
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/124.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: Worker Cache API 让动态页面秒开的做法。用 caches.open、match、put 把整份 HTML 缓到边缘，讲清 cache key 设计、clone 响应体、跳过缓存的条件和分钟桶失效策略，代码取自真实源码。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:a97f4034f1807902f19f3da9afd7b02ca612d3a01e14a4e459dd6fa53813a049
---

> **原文标题**：Cache API 三个动作怎么用
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/124.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·8 分钟

Worker Cache API 让动态页面秒开的做法。用 caches.open、match、put 把整份 HTML 缓到边缘，讲清 cache key 设计、clone 响应体、跳过缓存的条件和分钟桶失效策略，代码取自真实源码。

[![Cache API 三个动作怎么用](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-124.webp)

约 2,400 字8 分钟

想让 Worker 渲染的动态页面也快速打开，只给静态资源加缓存是不够的，整份 HTML 也得放到边缘节点。这篇讲的就是用 Cloudflare Cache API 缓存页面 HTML 时最常遇到的几个问题。什么时候会用到这些内容？页面由 Worker 现场查 D1、拼好再返回 HTML，打开一页全部是 MISS，还不想靠 Purge Everything 手动清缓存时。看完能知道 key 怎么拼、响应体为什么必须 clone、哪些请求要跳过缓存、页面缓存和 KV 数据缓存怎么配合，以及失效怎么做才不会把热数据一起清掉。

## Cache API 三个动作怎么用

**现象** 每个请求都进 Worker 查 D1，边缘缓存完全不起作用。

**原因** 页面 HTML 没被当成可缓存资源写进 Cache API。Worker 里只需要三类动作，打开、匹配、写入。

**修复** 用 `caches.open("default")` 拿 CacheStorage 实例，用 `cache.match(cacheKey)` 找现成副本，找不到就渲染，渲染完 `cache.put` 写回去。命中分支长这样。

TypeScript

```
const cache = await caches.open("default");
if (canUsePageCache) {
  const hit = await cache.match(cacheKey);
  if (hit) {
    const headers = new Headers(hit.headers);
    headers.set("X-Worker-Cache", "HIT");
    return new Response(hit.body, {
      status: hit.status,
      statusText: hit.statusText,
      headers,
    });
  }
}
```

写回去那段放在请求快结束的地方。

TypeScript

```
const snapshot = finalResponse.clone();
const headers = new Headers(snapshot.headers);
headers.set("Cache-Control", "public, max-age=300");
headers.set("X-Worker-Cache", "MISS");
const toCache = new Response(snapshot.body, {
  status: snapshot.status,
  headers,
});
this.ctx.waitUntil(cache.put(cacheKey, toCache));
```

**验证** 第一次请求返回 `X-Worker-Cache: MISS`，紧接着再请求同一地址应该看到 `HIT`。

## 写缓存后浏览器拿到空响应怎么办

**现象** 缓存写进去了，但返回给浏览器的页面是空的。

**原因** 响应体只能读一次。直接把 `finalResponse.body` 交给 `put`，等会儿返回给浏览器的时候 body 已经被消费掉，只剩个空壳。

**修复** `clone` 必须在写缓存之前做，上面那段代码里的 `finalResponse.clone()` 就是这个作用。另外写入挂到 `waitUntil` 上，别让访客等这次落盘。

**验证** 检查 MISS 那次请求的响应体是否完整，同时确认缓存里已经存在副本。

## 列表页筛选参数怎么进 key

**现象** 同一个内容被拆成很多份副本，命中率上不去。

**原因** 页面的 query 参数全量进了 key，广告点击带的 utm 参数也各算一份。

**修复** 列表页的筛选参数得一个个挑出来，其余的丢掉。

TypeScript

```
if (normalizePathname(pathname) === "/posts") {
  const params = new URLSearchParams();
  const tagName = parsed.searchParams.get("tagName");
  const categoryName = parsed.searchParams.get("categoryName");
  const uncategorized = parsed.searchParams.get("uncategorized");
  if (tagName) params.set("tagName", tagName);
  if (categoryName) params.set("categoryName", categoryName);
  if (uncategorized === "true") params.set("uncategorized", "true");
  const query = params.toString();
  return query ? `${pathname}?${query}` : pathname;
}
```

只留 tagName、categoryName、uncategorized 这三个，utm 一律不进 key。同一个内容对应一个副本，命中率才上得去。首页的 `page` 参数同理，第 1 页归到不带参数。

**验证** 带 utm 的链接和干净链接应命中同一份副本。

## 新内容发布后多久可见

**现象** 文章发了，边缘还是旧页面，不知道什么时候能更新。

**原因** 副本没有和构建、时间挂钩，旧 key 一直有人读。

**修复** 再套一层版本和分钟桶。

TypeScript

```
const bucket = Math.floor(Date.now() / 60_000);
const keyUrl = new URL(workersCacheKey(url), url.origin);
keyUrl.searchParams.set("__b", `${__BUILD_ID__}.${bucket}`);
```

构建号进 key，一部署 key 全变，旧副本没人读。桶按分钟切，一分钟里最多一次 SSR。副本本身给 5 分钟 TTL 兜底，可真正决定新内容什么时候可见的是桶，发文章后最多一分钟。

**验证** 发布后等过一分钟再请求，key 里的 `__b` 变了就说明新副本生效。

## 哪些请求不该进页面缓存

**现象** 登录用户的评论区信息被缓存给了别人，或者爬虫版本和普通访客版本互相串。

**原因** 没有在写入前判断请求资格。

**修复** 登录态、爬虫、非 GET、接口和后台，这五类一律跳过。

TypeScript

```
const hasSession = /session_token/i.test(cookie);
const canUsePageCache =
  request.method === "GET" &&
  !hasSession &&
  !isCrawler &&
  policy.cache === "public" &&
  !url.pathname.startsWith("/api") &&
  !url.pathname.startsWith("/admin");
```

登录态那条是为了防止评论区把 A 的用户信息缓存给 B。爬虫那条有另一层原因，它们拿到的是补过正文的 HTML，跟普通访客那份不一样，混进同一个 key 会串味。写缓存前还要检查 `set-cookie`，带这个头的响应不写。

缓存策略本身也分公私。公开页面带 `Cache-Tag`，后台和接口直接删掉这个头，响应头换成 `private, no-store, no-cache, must-revalidate`。

**验证** 带 session cookie 请求一次，响应里不应出现 `X-Worker-Cache: HIT`。

## 页面缓存之外还要不要数据缓存

**现象** 页面缓存 MISS 时，热门文章的阅读数、标签列表这类读多写少的数据还是反复查 D1。

**原因** 页面缓存省掉的是 SSR，管不到数据层。

**修复** 用 KV 的 `remember` 兜一层。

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

  const stored = await context.env.KV.get(serializedKey, "json").catch((err) =>
    console.error(
      JSON.stringify({
        message: "kv store remember get failed",
        key: serializedKey,
        error: String(err),
      }),
    ),
  );

  if (stored !== null && stored !== undefined) {
    const result = schema.safeParse(stored);
    if (result.success) {
      return result.data;
    }
  }

  const data = await fetcher();
  if (data === null || data === undefined) return data;

  context.executionCtx.waitUntil(
    put(context, key, JSON.stringify(data), { ttl }),
  );
  return data;
}
```

读出来先用 zod 过一遍 schema，校验失败就当没命中，重新取。写回还是走 `waitUntil`，默认 TTL 一小时。这层跟页面缓存各管一摊。页面缓存命中时 Worker 都不执行，数据缓存没机会上场。页面缓存 MISS 的时候，它替 D1 挡掉重复查询。

**验证** 同一份数据连续请求两次，第二次不应再打到 D1。

## 命名空间和逻辑 key 怎么拼

**现象** 发布后旧数据还在被读到，逐个删又删不干净。

**原因** 数据 key 没有版本隔离。

**修复** 带 namespace 的条目在 KV 里存的是 `ver:命名空间` 指向的版本号，真正的数据 key 拼成 `v<版本号>:逻辑key`。发布之后 bump 一下版本号，旧数据自然读不到，不用挨个删。逻辑 key 本身是数组拼出来的。

TypeScript

```
export function serializeKey(key: CacheKey): string {
  if (typeof key === "string") return key;
  return key
    .map((k) => {
      if (k === null || k === undefined) return "_";
      return String(k);
    })
    .join(":");
}
```

`null` 和 `undefined` 统一变成下划线，免得不同写法拼出同一个字符串。这跟页面 key 里塞构建号是一个思路，都靠换 key 让旧副本失效。

**验证** bump 版本号后，旧逻辑 key 应查不到数据。

## 内容更新后怎么精准失效

**现象** 改一篇文章要清整个缓存，热数据跟着一起没了。

**原因** 失效粒度太粗，只有 Purge Everything 一条路。

**修复** 按 tag 清，每篇帖子有自己的 tag。

TypeScript

```
export function purgeOptionsFor(
  reason: PublicCacheReason | "all",
  params: { slug?: string; slugs?: string[] },
): WorkersCachePurgeTarget {
  if (reason === "all") {
    return { purgeEverything: true };
  }
  if (reason === "site-config.changed") {
    return { tags: [HTML_TAG] };
  }
  if (reason === "friend-links.changed") {
    return { tags: [FRIEND_LINKS_TAG] };
  }
  if (params.slug) {
    return { tags: [POSTS_TAG, postCacheTag(params.slug)] };
  }
  return { tags: [POSTS_TAG] };
}
```

改一篇文章只清这篇文章和列表相关的 tag，站点配置变了只清 html 那一组。Purge Everything 留给人肉兜底。批量清 tag 的时候还切了片，一次最多 100 个，免得单次 purge 太重。

**验证** 改一篇文章后，只有对应 post tag 的副本失效，其余页面仍是 HIT。

## 几个容易判断错的点

**写缓存前必须 clone。** 直接拿 body 会把返回给浏览器的响应体掏空。

**爬虫请求补过正文之后不能进普通访客的缓存。** 两份内容不一样。

**副本的 TTL 和 key 的分钟桶口径要分开看。** TTL 只兜底。

`set-cookie` **一出现就不写。** 否则登录态会串。

**先确认请求有没有资格进缓存，再谈命中率。** 用 `curl` 测出来全是 DYNAMIC 的那种假象，很容易误判。

`X-Worker-Cache` **不能当唯一命中指标。** 这个头只在 Worker 真的执行时才会出现，边缘直接 HIT 的请求到不了 Worker，这个头就看不到。两个头一起看才稳。

## 速查

| 问题 | 解法 |
| --- | --- |
| 页面全是 MISS | 用 `caches.open("default")` + `match` + `put` 缓存整份 HTML |
| 浏览器拿到空响应 | 写缓存前先 `finalResponse.clone()`，写入挂 `waitUntil` |
| 命中率低 | key 只留 tagName、categoryName、uncategorized，utm 丢掉，首页第 1 页归到无参数 |
| 发布后旧页面不更新 | key 里塞 `__BUILD_ID__` 和分钟桶，TTL 只做兜底 |
| 登录态或爬虫内容串味 | 登录态、爬虫、非 GET、`/api`、`/admin` 一律跳过，带 `set-cookie` 不写 |
| 页面 MISS 时 D1 压力大 | KV `remember` 加 zod 校验，默认 TTL 1h |
| 旧数据删不干净 | namespace 存版本号，key 拼成 `v<版本号>:逻辑key`，发布 bump |
| 改一篇文章清了全站 | 按 tag 失效，单次最多 100 个 |
| 命中指标误判 | `X-Worker-Cache` 只在 Worker 执行时出现，和边缘缓存头一起看 |

✿

感谢阅读，希望这篇记录对你有用。
