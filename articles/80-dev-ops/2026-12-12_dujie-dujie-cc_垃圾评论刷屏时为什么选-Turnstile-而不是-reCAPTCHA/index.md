---
title: 垃圾评论刷屏时为什么选 Turnstile 而不是 reCAPTCHA
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/109.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 评论上线一周 47 条垃圾评论后，接入 Turnstile 的复盘：无感模式、IP 哈希灰度、3 秒超时 fail-open 进审核队列，全量后 8 周零垃圾，附五个真实踩坑。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:43d1788e693164964f3c3ee1e1c6caf891ee3cc1a4539e0880e1d2f7c6e61154
---

> **原文标题**：垃圾评论刷屏时为什么选 Turnstile 而不是 reCAPTCHA
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/109.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[Cloudflare](/category/Cloudflare)

![](./images/01.webp)

渡劫·2026年12月12日·9 分钟

评论上线一周 47 条垃圾评论后，接入 Turnstile 的复盘：无感模式、IP 哈希灰度、3 秒超时 fail-open 进审核队列，全量后 8 周零垃圾，附五个真实踩坑。

[![垃圾评论刷屏时为什么选 Turnstile 而不是 reCAPTCHA](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-109.webp)

约 2,700 字9 分钟

渡劫博客的评论系统上线第一周收到 47 条评论，点开全是博彩链接、英文药房广告加俄文乱码，唯一一条真人评论还是我自己测试时留的。给静态站加评论，人机校验绕不过去，但校验本身不能把真人挡在门外，也不能因为外部服务故障让评论功能跟着瘫掉。这篇用这个场景讲清楚遇到垃圾评论刷屏、Turnstile 接入、灰度放量和验证接口故障时具体怎么修、怎么验证，适合个人站或小团队给评论、表单这类有状态功能加风控时参考。

## 垃圾评论刷屏时为什么选 Turnstile 而不是 reCAPTCHA

**现象**。评论系统上线第一周收到 47 条评论，点开全是博彩链接、英文药房广告加俄文乱码。唯一一条真人评论，还是我自己测试的时候留的。

**原因**。没有有效的人机校验，脚本随便刷。

**修复**。市面上的方案其实就四类，先过一遍排除法。

| 方案 | 问题 |
| --- | --- |
| reCAPTCHA v2 | 九宫格图片点到怀疑人生，体验劝退 |
| reCAPTCHA v3 | 无感但依赖 Google 服务，国内访问不稳，隐私叙事也难看 |
| hCaptcha | 免费档可用，但国内节点同样不稳 |
| 自建（算术题/蜜罐） | 防不住脚本，只防得住最懒的脚本 |

Turnstile 的好处我总结成三条，免费额度对个人站约等于无限、国内能稳定访问 challenges.cloudflare.com、隐私叙事干净，用户不用背着 Google 生态那包袱。它有三种模式，Managed（自动决定要不要交互）、Non-interactive（几乎无感，跑一轮浏览器挑战）、Invisible（完全无感）。我们从 Non-interactive 起步。

**验证**。实测大部分真用户压根感觉不到校验的存在。

## 接入 Turnstile 时前端和后端各要做什么

**现象**。前端就是一个 script 加一个容器，Cloudflare 那边建个 widget 拿到 sitekey。后端在写进 D1 之前调一下 siteverify。

**原因**。token 是提交凭证，secret 必须留在服务端。

**修复**。建 widget 的时候有两个配置值得说。一是 Mode 选哪个，Managed 还是 Non-interactive，我们先用 Managed 灰度看了几天，后台统计里交互挑战出现得挺频繁，果断切到 Non-interactive，误伤率没啥可感知的变化。二是 Domains 白名单得精确到具体域名，别图省事填顶级域，不然别人把你的 sitekey 抠走用在别的站，你的风控数据全乱套。

HTML

```
<div id="cf-turnstile" data-sitekey="0x4AAAAAAA..." data-theme="auto"></div>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
```

提交的时候从 widget 里取 token，跟着评论表单一起 POST 给 Worker。

JavaScript

```
const token = turnstile.getResponse(); // 用户停留过久会是空串，见踩坑
const body = { nickname, email, content, "cf-turnstile-response": token };
await fetch("/api/comments", { method: "POST", body: JSON.stringify(body) });
```

后端在写进 D1 之前调一下 siteverify，这是唯一必须在服务端做的环节。

JavaScript

```
const form = new FormData();
form.append("secret", env.TURNSTILE_SECRET);
form.append("response", token);
if (request.ip) form.append("remoteip", request.ip);

const ac = new AbortController();
setTimeout(() = ac.abort(), 3000); // 3 秒超时，见 fail-open
const verify = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
  method: "POST", body: form, signal: ac.signal,
}).then(r => r.json());

if (!verify.success) return rejected(verify["error-codes"]);
```

secret key 只待在 Worker 环境变量里，这点没任何商量余地。把 secret 打进前端 bundle 这种事故，每年都有人在犯。

**验证**。验证成功才写进 D1，失败返回 rejected(verify["error-codes"])。

## 灰度开关怎么先放 10% 流量试水

**现象**。评论是站里的命脉功能，最怕的就是校验本身把真人挡门外。

**原因**。直接全量风险高，改配置还要重新部署会拖慢止损。

**修复**。我们做了个三级灰度开关，由 Workers 环境变量控制，改配置不用重新部署。

TypeScript

```
// wrangler.toml
// [vars] TURNSTILE_ROLLOUT = "10"   → 只对 10% 请求启用
//         TURNSTILE_ROLLOUT = "100" → 全量
//         TURNSTILE_ROLLOUT = "0"   → 紧急关闭（fail-open 态）
const rollout = Number(env.TURNSTILE_ROLLOUT ?? "0");
const enabled = rollout >= 100 || (rollout > 0 && hash(request.ip) % 100 < rollout);
```

分流用的是请求 IP 哈希取模，好处是同一个用户多次访问结果一致，不会这次让填下次不让。灰度节奏是三天一批。第 1-3 天放 10%，灰度组 0 垃圾，对照组照旧每天中招，说明 widget 本身在工作。第 4-6 天放 50%，盯失败率日志，确认没误伤真实提交。第 7 天起 100% 全量，对照组消失，全站受益。

**验证**。灰度期里对照组特别重要。没有对照组，你根本分不清垃圾变少是因为 Turnstile，还是垃圾本来这周就少。数据不会撒谎，但没设计过的数据会。

## Turnstile 验证接口故障时怎么 fail-open

**现象**。Turnstile 的 siteverify 是外部依赖，它超时、502、搞区域性故障，都不该让评论功能整体瘫掉。

**原因**。外部依赖的可用性不能等于评论功能的可用性。

**修复**。我们的策略分三层。验证接口 3 秒超时，拿 AbortController 硬切，超时就当未知。超时或者故障时 fail-open，评论照常写进 D1，但 status 强制设成 `pending`，进人工审核队列，不直接外显。故障必须留痕，fail-open 事件写日志加计数，超过阈值就告警，不然一次持续几个小时的静默故障，能给你攒出几百条待审。

TypeScript

```
try {
  const verify = await siteverify(token, ip);
  if (!verify.success) return reject(verify["error-codes"]);
  status = "approved";
} catch (err) {
  // Turnstile 不可用：放行但进审核，绝不让用户看到 500
  status = "pending";
  metrics.incr("turnstile_fail_open");
  console.warn("turnstile unavailable, fail-open:", err.message);
}
```

fail-open 和 fail-closed 咋取舍没有标准答案，得看评论的公开风险。我们这是技术博客、评论先审后发，所以放行进审核队列的代价，远比全员没法评论小得多。换成金融、政务那种场景，结论可能就反过来了。

告警走的是邮件。计数器每 5 分钟聚合一次，超了阈值（我们设的是 10 次）就发一封邮件，标题带站点名和触发次数。8 周里这封邮件就响了 2 次，都是验证接口短时超时、几分钟后自愈的那种。知道它响过，比它压根没响还让人踏实。

**验证**。故障时用户看不到 500，评论进 pending 队列。8 周里 fail-open 触发 2 次，pending 队列故障时短暂堆积，之后自愈。

## 灰度全量后怎么核对效果和误伤

**现象**。接入前周垃圾评论进 D1 的有 47 条，全量后是 0 条。真人评论周提交失败次数，全量后 1 次，是 token 过期，见下。fail-open 在 8 周里触发了 2 次，都是验证接口超时。admin 后台的 pending 队列日常为空，故障时短暂堆积。

**原因**。Turnstile 是主力，但不是唯一防线。

**修复**。关键词黑名单还在干活，博彩、casino 这类词直接拒。纵深防御的意思是，任何一层失效都不至于全盘崩。

**验证**。8 周零垃圾入库，这结果连我自己都有点意外。得坦白一下，关键词黑名单还在干活，Turnstile 是主力但不是唯一防线。

## 遇到 token 过期、重复提交和错误码时怎么修

**现象**。token 五分钟过期，用户打开评论区去吃了顿饭，回来一提交报 `timeout-or-duplicate`。token 一次性，提交失败后用户点重试，旧 token 直接失效，报 duplicate。错误码直接糊界面，用户看不懂。

**原因**。Turnstile token 有时效且一次性，失败路径没 reset 就会反复报错；错误码没翻成人话。

**修复**。

- 监听 `cf-turnstile` 的 expired 回调，自动 `turnstile.reset()`，再提示用户重试一次。所有失败路径都得先 reset 再允许二次提交。
- 错误码要翻成人话，`invalid-input-response` 给用户看的应该是校验已过期，请重试，而不是把原始错误码糊界面上。
- remoteip 别忘传，不传也能验证成功，但传了能让 Cloudflare 那边的风控信号更准，属于白捡的情报。
- 灰度时对照组别撤太早，我们本来定第 7 天全量，实际拖到第 10 天，就因为对照组数据还不够稳。

**验证**。用户能重试一次，错误提示可读，remoteip 让风控信号更准，对照组数据稳了再全量。

## 这套方案真正花时间的地方在哪

**现象**。Turnstile 接入本身的工程量小得惊人。

**原因**。真正花时间的是周边那些设计。

**修复**。灰度分流保证既不放任不管也不冒进，fail-open 保证外部故障不演变成功能事故，日志和计数保证故障发生过这件事看得见。评论系统是静态站上少有的有状态组件，值得拿有状态系统的标准去要求它。

**验证**。8 周零垃圾入库，fail-open 触发 2 次都能自愈。下一篇唠唠这套评论系统的[数据模型演化与三级状态机](comment-system-design.html)，看看 D1 里那张表是咋从一张裸表长成现在这样的。

## 速查时先对哪几条

| 问题 | 解法 |
| --- | --- |
| 垃圾评论刷屏，选什么方案 | Turnstile Non-interactive，免费额度对个人站约等于无限，国内能稳定访问 challenges.cloudflare.com，隐私叙事干净 |
| 前端怎么拿 token | script 加容器，提交时 turnstile.getResponse()，跟表单 POST 给 Worker |
| 后端怎么验 | Worker 环境变量存 secret，写 D1 前调 siteverify，3 秒超时 |
| 灰度怎么放量 | TURNSTILE_ROLLOUT 环境变量控制 0/10/100，IP 哈希取模，三天一批，第 7 天起全量，对照组拖到第 10 天 |
| 验证接口故障怎么办 | 3 秒 AbortController 超时，fail-open 写 D1 但 status 设 pending，计数超 10 次邮件告警 |
| token 过期或重复提交 | 监听 expired 回调自动 turnstile.reset()，所有失败路径先 reset 再允许二次提交 |
| 错误码怎么给用户看 | invalid-input-response 翻成校验已过期请重试，不糊原始错误码 |
| remoteip 要不要传 | 传，能让 Cloudflare 风控信号更准 |
| 效果怎么核对 | 接入前周垃圾 47 条，全量后 0 条，真人失败 1 次，fail-open 8 周 2 次 |

✿

感谢阅读，希望这篇记录对你有用。
