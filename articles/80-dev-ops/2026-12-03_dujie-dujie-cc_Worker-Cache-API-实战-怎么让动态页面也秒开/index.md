---
title: Worker Cache API 实战：怎么让动态页面也秒开
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/68.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' Workers'
- ' SSR'
- ' Cache API'
summary: Worker Cache API 让动态页面秒开的做法。用 caches.open、match、put 把整份 HTML 缓到边缘，讲清 cache key 设计、clone 响应体、跳过缓存的条件和分钟桶失效策略，代码取自真实源码。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:cdc9435515b2692fbb7777f7dc376d0c6c90515b8b2e616ecbe9b426d622261b
---

> **原文标题**：Worker Cache API 实战：怎么让动态页面也秒开
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/68.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月3日·6 分钟

Worker Cache API 让动态页面秒开的做法。用 caches.open、match、put 把整份 HTML 缓到边缘，讲清 cache key 设计、clone 响应体、跳过缓存的条件和分钟桶失效策略，代码取自真实源码。

[![Worker Cache API 实战：怎么让动态页面也秒开](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-068.webp)

约 1,800 字6 分钟

博客是 Worker 渲染的，每打开一页都要查 D1，拼完再吐 HTML。这种动态页面想秒开，光给静态资源加缓存没用，得把整份 HTML 也放到边缘。Cloudflare 的 Cache API 就干这件事，核心就三个动作，打开、匹配、写入。代码不多，坑集中在 key 和响应体上。

## 三个动作撑起一层缓存

Worker 里用 `caches.open("default")` 拿一个 CacheStorage 实例，再用 `cache.match(cacheKey)` 找现成副本，找不到就渲染，渲染完 `cache.put` 写回去。下面是博客里真实的命中分支。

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

写回去那段在请求快结束的地方。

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

响应体只能读一次。直接把 `finalResponse.body` 交给 `put`，等下返回给浏览器的就是个空壳，`clone` 必须在写缓存之前做。写入挂到 `waitUntil` 上，别让访客等这次落盘。

## key 决定命中率

列表页的筛选参数得一个个挑出来，其余的丢掉。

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

留 tagName、categoryName、uncategorized 这三个，广告点击带来的 utm 参数一律不进 key。同一个内容对应一个副本，命中率才上得去。首页那页的 `page` 参数同理，第 1 页归到不带参数。

再套一层版本和分钟桶。

TypeScript

```
const bucket = Math.floor(Date.now() / 60_000);
const keyUrl = new URL(workersCacheKey(url), url.origin);
keyUrl.searchParams.set("__b", `${__BUILD_ID__}.${bucket}`);
```

构建号进 key，一部署 key 全变，旧副本没人读。桶按分钟切，一分钟里最多一次 SSR。副本本身给 5 分钟 TTL 兜底，可真正决定新内容什么时候可见的是桶。我接受这个延迟，发文章后最多一分钟。

## 哪些请求不许进缓存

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

登录态、爬虫、非 GET、接口和后台，这五类一律跳过。登录态那条是为了防止评论区把 A 的用户信息缓存给 B。爬虫那条有另一层原因，它们拿到的是补过正文的 HTML，跟普通访客那份不一样，混进同一个 key 会串味。写缓存前还检查了 `set-cookie`，带这个头的响应不写。

缓存策略本身也分公私。公开页面带 `Cache-Tag`，后台和接口直接删掉这个头，响应头换成 `private, no-store, no-cache, must-revalidate`。

## 页面之下还有一层数据缓存

页面缓存省掉的是 SSR，数据缓存省掉的是 D1 查询。热门文章的阅读数、标签列表这种读多写少的东西，我用 KV 的 `remember` 兜一层。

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

读出来先用 zod 过一遍 schema，校验失败就当没命中，老老实实重新取。写回还是走 `waitUntil`，默认 TTL 一小时。这层跟页面缓存各管一摊，谁也替不了谁。页面缓存命中时 Worker 都不执行，数据缓存没机会上场；页面缓存 MISS 的时候，它替 D1 挡掉重复查询。

命名空间那块也有讲究。带 namespace 的条目在 KV 里存的是 `ver:命名空间` 指向的版本号，真正的数据 key 拼成 `v<版本号>:逻辑key`。发布之后 bump 一下版本号，旧数据自然读不到，不用挨个删。逻辑 key 本身是数组拼出来的。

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

## 失效别靠 Purge Everything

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

每篇帖子有自己的 tag，改一篇文章只清这篇文章和列表相关的 tag。站点配置变了只清 html 那一组。Purge Everything 留给人肉兜底，那玩意儿会把热数据一块儿清掉。批量清 tag 的时候还切了片，一次最多 100 个，免得单次 purge 太重。

## 踩坑记录

这一节大部分是从源码注释里抄来的，写这段代码的人把坑留在旁边了。第一条，写缓存前必须 `clone`，注释原话是直接拿 body 会把返回给浏览器的响应体掏空。第二条，爬虫请求补过正文之后不能进普通访客的缓存，两份内容不一样。第三条，副本的 TTL 和 key 的分钟桶口径要分开看，TTL 只兜底。第四条，`set-cookie` 一出现就不写，否则登录态会串。

我自己加的一条经验是，先确认请求有没有资格进缓存，再谈命中率。用 `curl` 测出来全是 DYNAMIC 的那种假象，我已经踩过一回。

还有个口径问题。`X-Worker-Cache` 是我自己打的头，只在 Worker 真的执行时才会出现。边缘直接 HIT 的请求到不了 Worker，这个头就看不到。拿它当唯一的命中指标会误判，两个头一起看才稳。

动态页面秒开没什么神奇参数。把 HTML 当成可缓存资源来对待，再把 key、失效、跳过条件这三件事安排明白，就够了。现在这套跑在渡劫博客上，Worker 渲染加边缘缓存。想拿个能直接改的起点，渡劫code 里同一套 Workers 加 D1 加 KV 的环境打开网页就有。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# Workers](/tag/Workers)[# SSR](/tag/SSR)[# Cache API](/tag/Cache%2520API)
