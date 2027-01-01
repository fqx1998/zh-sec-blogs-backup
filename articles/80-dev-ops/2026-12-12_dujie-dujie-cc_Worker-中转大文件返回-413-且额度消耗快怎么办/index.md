---
title: Worker 中转大文件返回 413 且额度消耗快怎么办
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/104.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 传个大文件老报 413，Worker 中转那套走不通，后来改成浏览器直连 R2 的预签名上传，踩了一串坑，咋整的全唠在这了。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:631091aa04f02de5ff9011d1556b21a6d579fe2b628ef82a00f5c3d47f3a5d5f
---

> **原文标题**：Worker 中转大文件返回 413 且额度消耗快怎么办
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/104.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[Cloudflare](/category/Cloudflare)

![](./images/01.webp)

渡劫·2026年12月12日·10 分钟

传个大文件老报 413，Worker 中转那套走不通，后来改成浏览器直连 R2 的预签名上传，踩了一串坑，咋整的全唠在这了。

[![Worker 中转大文件返回 413 且额度消耗快怎么办](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-104.webp)

约 3,000 字10 分钟

渡劫code 的工作区要支持代码片段、图片、打包产物上传时，第一版很容易走 Worker 中转，浏览器 POST 给 Worker，Worker 再 PUT 进 R2。这个方案上线两周就会撞上 Cloudflare 账户 Free/Pro 计划下 100MB 的请求体上限，大文件直接 413，流量和 CPU 时间还会走两遍。这篇围绕 R2 S3 API 预签名直传，讲清楚 Worker 怎么只当签发机构、浏览器怎么直接 PUT、CORS 和签名报错怎么区分、中文文件名怎么编码、对象和元数据怎么对账。读者能照着把大文件上传从 Worker 中转切到浏览器直连 R2，并在报错时知道先查哪一层。

## Worker 中转大文件返回 413 且额度消耗快怎么办

**现象** 浏览器 POST 给 Worker，Worker 再 PUT 进 R2，上线两周就撞墙。大文件直接 413，传稍微大点的就炸。

**原因** Cloudflare 账户在 Free/Pro 计划下请求体上限 100MB。中转等于流量走两遍，免费额度里的 CPU 时间也白烧，传几个大文件就见底了。

**修复** 切到 R2 S3 API 预签名直传，Worker 只当签发机构，数据一个字节都不从它那过。文件大小分流上，50MB 以下走预签名 PUT，超过走分片。

**验证** 看大文件 PUT 不再返回 413，Worker 侧不再承接文件体。

## 传文件的三条路怎么选，Worker 中转、预签名 PUT 还是 Multipart

**现象** 工作区要传代码片段、图片、打包产物，三条路都能传，但上限和复杂度不一样。

**原因** Worker 中转简单、可校验内容、能直接写元数据，硬伤是请求体 100MB 上限和流量与 CPU 双倍计费。预签名 PUT 让浏览器直连 R2，Worker 只签个名，需处理 CORS、签名细节，单次 PUT 上限 5GB。Multipart 支持超大文件、可断点续传，但三接口编排（initiate/part/complete）复杂度高。

**修复** 按下面这张表选。

| 方案 | 优点 | 硬伤 | 适用场景 |
| --- | --- | --- | --- |
| Worker 中转 | 简单、可校验内容、能直接写元数据 | 请求体 100MB 上限；流量与 CPU 双倍计费 | <10MB 的小文件、内部工具 |
| 预签名 PUT 直传 | 浏览器直连 R2；Worker 只签个名 | 需处理 CORS、签名细节；单次 PUT 上限 5GB | 10MB–5GB，绝大多数场景 |
| Multipart 分片 | 支持超大文件、可断点续传 | 三接口编排（initiate/part/complete）复杂度高 | >5GB 或弱网环境 |

**验证** 10MB–5GB 的绝大多数场景先走预签名 PUT，超过 5GB 或弱网环境再上 Multipart。先用 50MB 以下文件验证预签名 PUT 链路。

## Worker 怎么签发预签名 URL，X-Amz-Expires 和 signQuery 怎么设

**现象** 浏览器要直接 PUT 到 R2，需要 Worker 先签出一个带权限和过期时间的 URL。

**原因** R2 兼容 S3 API，用 aws4fetch 库，专为 Workers 设计，基于 Web API，不用 Node 环境。密钥用 R2 API Token，权限限定到对象读写 + 指定 bucket，不要拿主账号密钥。

**修复** 在 Worker 里签发。size 超过 50 * 1024 * 1024 直接返回 413 too_large。key 服务端生成，做用户前缀隔离 + UUID 防猜测 + 文件名编码。

TypeScript

```
import { AwsClient } from 'aws4fetch';

const r2 = new AwsClient({
  accessKeyId: env.R2_ACCESS_KEY_ID,
  secretAccessKey: env.R2_SECRET_ACCESS_KEY,
  service: 's3',
  region: 'auto', // R2 固定 auto
});

// POST /api/upload/presign
app.post('/api/upload/presign', async (c) => {
  const user = await auth(c); // JWT 会话，见边缘安全实践
  const { filename, size } = await c.req.json();

  if (size > 50 * 1024 * 1024) return c.json({ error: 'too_large' }, 413);

  // key 服务端生成：用户前缀隔离 + UUID 防猜测 + 文件名编码
  const key = `workspaces/${user.id}/${crypto.randomUUID()}/${encodeURIComponent(filename)}`;

  const url = new URL(
    `https://${env.CF_ACCOUNT_ID}.r2.cloudflarestorage.com/${env.R2_BUCKET}/${key}`
  );
  // 过期时间走查询参数，单位秒，SigV4 上限 7 天
  url.searchParams.set('X-Amz-Expires', '900'); // 15 分钟

  const signed = await r2.sign(new Request(url, { method: 'PUT' }), {
    aws: { signQuery: true },
  });

  return c.json({ url: signed.url, key });
});
```

`X-Amz-Expires` 是拼在 URL 上的查询参数再签名，不是 `sign()` 的选项。aws4fetch 的 README 示例就是这么写。第一版照着找了个不存在的 API 参数，折腾了半小时。`signQuery: true` 的时候只有 host 头进签名，返回的 URL 里是 `X-Amz-SignedHeaders=host`，后面那些坑根儿都在这儿。过期时间走查询参数，单位秒，SigV4 上限 7 天，这里设 900 即 15 分钟。

**验证** 先用 curl 同源直传验签名，先别上浏览器。

## 浏览器直接 PUT 怎么带上传进度且不手动设 Content-Type

**现象** 前端拿到预签名 URL 后要直接 PUT 文件，还要显示进度。

**原因** fetch 不方便给上传进度，XHR 的 `xhr.upload.onprogress` 可以。

**修复** 用 XHR PUT，不要手动设 `Content-Type`，让浏览器按 `file.type` 自动加。

TypeScript

```
function uploadFile(file: File, presignUrl: string, onProgress: (p: number) => void) {
  return new Promise<void>((resolve, reject) => {
    const xhr = new XMLHttpRequest();
    xhr.open('PUT', presignUrl);
    // 注意：不要手动设 Content-Type，让浏览器按 file.type 自动加
    xhr.upload.onprogress = (e) => e.lengthComputable && onProgress(e.loaded / e.total);
    xhr.onload = () => (xhr.status === 200 ? resolve() : reject(new Error(`HTTP ${xhr.status}`)));
    xhr.onerror = () => reject(new Error('network'));
    xhr.send(file);
  });
}
```

**验证** `xhr.status === 200` 算成功，失败看 HTTP 状态或 network。传成功之后，前端再回调自己的 API，把 key、大小、类型写进 D1 的 `files` 表。对象存储和元数据必须分两步，后面的元数据一致性坑就是这么埋下的。

## CORS 没配导致浏览器 PUT 报 No 'Access-Control-Allow-Origin' 怎么办

**现象** 浏览器跨域 PUT 到 R2，bucket 没配 CORS 就报 `No 'Access-Control-Allow-Origin'`。

**原因** R2 bucket 没有下发允许来源、方法和头的 CORS 策略。

**修复** 用 wrangler 下发 CORS。

Shell

```
npx wrangler r2 bucket cors put dujiecode-files --file cors.json
```

JSON

```
{
  "rules": [{
    "allowedOrigins": ["https://dujiecode.com"],
    "allowedMethods": ["PUT", "GET"],
    "allowedHeaders": ["*"],
    "exposeHeaders": ["ETag"],
    "maxAgeSeconds": 3600
  }]
}
```

**验证** 配完再用浏览器跨域 PUT，不再报 `No 'Access-Control-Allow-Origin'`。

## CORS 报错和签名报错分不清怎么办

**现象** 签名错了，浏览器报的居然也是 CORS 错误。上传链路里的坑一个接一个，这个最容易误判。

**原因** 403 响应没带 CORS 头，浏览器把底下的错误吞了，显示成跨域失败。

**修复** 按口诀排查，先用 curl 同源直传验签名，再上浏览器测跨域。同源 curl 能过、浏览器挂，那是 CORS 的事。curl 都挂，就是签名的事。

**验证** 用同一个预签名 URL 先 curl 再浏览器，按结果分流。

## 签名只签 host 时 Content-Type 怎么处理

**现象** 签名时把 `Content-Type` 签进去，浏览器 PUT 时没带或带了不一样的值，R2 直接返回 `SignatureDoesNotMatch`。

**原因** `signQuery` 只签 host，`Content-Type` 不在签名范围内时两边对不上。

**修复** 定的策略是不签 `Content-Type`，浏览器按文件类型自动加，R2 存下来的 content-type 照样是对的。代价是没法拿签名约束类型，类型校验就挪到自己的 API 层做，按文件扩展名加 magic number 双校验。

**验证** 上传后检查 R2 对象的 content-type，API 层再验扩展名和 magic number。

## 中文文件名进 key 后返回 403 怎么修

**现象** 用户传“测试报告.docx”，前端直接把原始文件名拼进 key 去签名，SigV4 对路径编码敏感得要命，浏览器自动编一次、签名算一次，两边对不上就 403。

**原因** 原始文件名参与 key 生成，编码结果和签名计算不一致。

**修复** key 一律服务端生成，文件名 `encodeURIComponent` 之后当 key 的一部分，原始文件名另外存进 D1 元数据表。下载的时候服务端重新签个 GET 预签名 URL，`Content-Disposition` 里把原始文件名带上。前端压根碰不到 key 的生成逻辑，这坑就没了。

**验证** 用中文名文件走一遍上传和下载，403 消失，下载文件名正确。

## 预签名 URL 的泄漏面怎么收敛

**现象** URL 会出现在浏览器网络面板、前端日志，甚至用户截图里。

**原因** 预签名 URL 本身就是可用的上传凭证。

**修复** 上缓解三件套，过期 15 分钟，够慢网把 50MB 传完；key 带 UUID 随机段，猜不到相邻文件；访问日志不记完整 query string。真敏感的场景，像合同、身份证件，正解就是 bucket 私有 + 下载也走签名 GET，一秒都不公开。

**验证** 检查过期后 URL 失效，日志里没有完整 query string，敏感 bucket 不是公开读。

## 对象上传成功但写 D1 失败出现孤儿对象或幽灵记录怎么办

**现象** PUT 成功、写 D1 失败的那一瞬间，系统里就多个孤儿对象。反过来先写元数据后传失败，就是幽灵记录。

**原因** 对象存储和 D1 元数据是两步写，不是原子操作。

**修复** 取舍是先传对象、再写元数据，用户能感知到完成态。再配一个每天跑的 Cron 对账，扫 R2 里超过 24 小时没有对应 D1 记录的对象，删掉。删除走先删记录、再删对象，免得记录没了对象还杵在那儿。

**验证** 看 Cron 对账结果，孤儿对象被清掉，删除流程不留幽灵记录。

## 预签名直传到底省了多少，怎么用数据验证

**现象** 渡劫code 工作区现在的样子，R2 存储 4.2GB、对象 1.1 万个、日均上传 120 次、日均下载 900 次。切预签名直传前后的对比见下表。

**原因** Worker 中转时上传下载都走 Worker，请求数和免费额度占用都高。预签名直传后 Worker 只剩签发和下载代理。

**修复** 切到预签名直传，按文件大小分流。

| 指标 | Worker 中转（前） | 预签名直传（后） |
| --- | --- | --- |
| Workers 日均请求 | 约 3.1 万（含上传下载） | 约 4000（只剩签发和下载代理） |
| 免费额度占用 | 31% | 4% |
| 单文件大小上限 | 100MB（硬顶） | 5GB（R2 单 PUT 上限） |
| 上传成功率 | 96.2%（413 + 超时） | 99.7% |

**验证** R2 免费额度是 10GB 存储/月、Class A（写）100 万次/月、Class B（读）1000 万次/月。我们 Class B 月均 27 万次，占 2.7%。直传最省的地方其实是 Workers 请求数，从 31% 降到 4%，等于给免费额度续了命。上传成功率从 96.2% 到 99.7%，这个属于意外之喜，413 和 Worker 超时这两类错误直接归零。

## 速查，几条铁律怎么记

拢共就一句话，**Worker 当签发机构，别当搬运工**。三条铁律，key 服务端生成还做用户前缀隔离、Content-Type 不签进签名、文件名先编码再进 key。CORS 先配再测，签名用 curl 同源验，元数据和对象分开靠 Cron 对账。

| 问题 | 解法 |
| --- | --- |
| Worker 中转大文件 413 | 切预签名 PUT，Worker 只签发，50MB 以下直传，超过走分片 |
| 三条上传路线选型 | <10MB 用 Worker 中转，10MB–5GB 用预签名 PUT，>5GB 或弱网用 Multipart |
| 签发参数写错 | `X-Amz-Expires` 拼 URL 查询参数，`signQuery: true`，注意只签 host |
| 浏览器 PUT 没进度 | 用 XHR 的 `xhr.upload.onprogress`，不要手动设 `Content-Type` |
| CORS 报 No 'Access-Control-Allow-Origin' | 用 wrangler 下发 CORS，允许来源、PUT/GET、头 |
| CORS 和签名报错分不清 | 先 curl 同源验签名，再浏览器测跨域 |
| Content-Type 导致 SignatureDoesNotMatch | 不签 Content-Type，类型校验放 API 层做扩展名加 magic number |
| 中文文件名 403 | key 服务端生成，文件名 `encodeURIComponent`，原始名存 D1 |
| 预签名 URL 泄漏 | 15 分钟过期，key 带 UUID，日志不记完整 query，敏感 bucket 私有 |
| 孤儿对象或幽灵记录 | 先传对象再写元数据，每天 Cron 对账删 24 小时孤儿，删除先删记录再删对象 |

✿

感谢阅读，希望这篇记录对你有用。
