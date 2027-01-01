---
title: Cloudflare 免费 Analytics 能看什么，为什么不能拿它当告警源
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/106.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 一个人盯线上服务，挂了都没人喊一声，后来我整了套不花钱的监控，跑了一年没再失眠。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:b34a3d22fdba9fc1f4778fd30807cb92ebfc9940a0802ef016ae03eedec8f477
---

> **原文标题**：Cloudflare 免费 Analytics 能看什么，为什么不能拿它当告警源
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/106.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[运维](/category/%25E8%25BF%2590%25E7%25BB%25B4)

![](./images/01.webp)

渡劫·2026年12月12日·7 分钟

一个人盯线上服务，挂了都没人喊一声，后来我整了套不花钱的监控，跑了一年没再失眠。

[![Cloudflare 免费 Analytics 能看什么，为什么不能拿它当告警源](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-106.webp)

约 2,100 字7 分钟

有天早上起来一看，博客挂了一宿，评论丢了一条又一条，渡劫code 的用户会话全断，自己一点没察觉。一个人维护的项目没有 SRE 值班，挂了没人打电话，慢了没人提醒，谁在搞事更看不见。这篇讲的是怎么用 Cloudflare 免费额度加 Telegram 免费 Bot 搭一套月成本 0 元的监控，把「挂了能喊我一声，慢了能提个醒，谁在搞事也能看见」落到具体的 Worker、KV、状态页和告警策略上。如果你手里也是几个站点全靠自己盯，下面的配置和踩过的坑可以直接照搬。

## Cloudflare 免费 Analytics 能看什么，为什么不能拿它当告警源

**现象** 博客挂了一整宿没人发现，等自己打开页面才看见。

**原因** 后台其实有数据，但没有任何东西主动推给你，全靠人工偶遇。

**修复** Cloudflare 后台白送的东西，好多人压根没点开看过。

- **Workers Analytics**。Dashboard 里每个 Worker 的请求数、错误数、CPU 时间分布（P50/P99）、按 Colo（PoP）拆。还能用 GraphQL Analytics API 拉出来，塞进自己周报里。
- **Web Analytics（RUM）**。博客前端注一段 beacon 脚本，白拿 PV/UV/来源/设备/国家分布。不跨站跟踪、隐私友好，读者不用弹 Cookie 同意。
- **免费额度内的保留**。Workers Analytics 保留期有限（看趋势够，考古不够），长期数据定期用 API 导到 R2 存着。

我们自己的日常数字，博客日均 PV **2400**、UV **900**，Workers 全家桶日均请求 **3.1 万**，P99 CPU **4.2ms**（免费上限 10ms，还有点余量，但得盯着），错误率长期 <0.1%，超过 0.5% 我就人工插手。

**边界** Analytics 这玩意儿就用来**看趋势和容量**，它不是告警源。数据延迟好几分钟，拿它报警纯属马后炮。

## 买不起 statuspage.io，Cron 探测加 KV 的状态页怎么搭

**做法** 架构就一句话的事，**一个 Cron Worker 每 5 分钟把所有端点探一遍，结果写 KV，静态状态页读 KV 渲染**。

**探测清单** 8 个端点，就这几个。

1. 博客主站首页（CF Pages 端）
2. GitHub Pages 端、Gitee Pages 端（三端都得活着，见 [三端同步架构记](three-end-sync.html)）
3. 评论 API `/health`
4. 渡劫code 主站
5. DO 房间 ping（带 token 的探针请求，顺手测一下 DO 冷启动耗时）
6. D1 备份结果检查（看看前一天的备份文件有没有出现在 R2，见 [Queues + Cron 实战](workers-queue-cron-tricks.html)）

**结果怎么存** 写两个 KV key。`status:latest` 存当前各端点的状态 JSON，`status:history` 存环形数组，5 分钟一个点、留 30 天共 8640 条，序列化后约 600KB。KV 单 value 上限 25MiB，这点完全不用慌。

**状态页** 就是纯静态 HTML，JS 去 fetch `/status-data.json`（一个 Pages Function 读 KV 返回，带 60 秒 Cache-Control），渲染出 90 天 Uptime 热力图，长得跟 statuspage.io 似的，但它不要钱。

**成本** 8 端点 × 每天 288 次 = **2304 次请求/天**，全走 Workers 免费额度（10 万/天），占 2.3%。KV 写每天 288 次，免费额度 1000 次/天，占 29%。就这个数得盯着，端点清单可别再往上涨了。

## 探测跑起来了却误报不断，这几个坑怎么填

**KV 最终一致性。现象** 刚写完马上读，跨 PoP 可能读到旧值。

**修复** 状态页有 60 秒缓存，无所谓，但告警判断不能靠「读 KV」，直接在 Worker 内存里拿本次探测结果判断，KV 就是给页面看的。

**自监控悖论。现象** 探测 Worker 和状态页自己挂了咋办。

**修复** Telegram 告警走**心跳模式**，每 6 小时发一条「还活着」的静默消息，超过 6 小时没收到心跳，说明监控链自己出问题了。

**验证** Cloudflare 全球故障那天，Telegram 一条消息都不来，这静默本身就是警报，要的就是这个效果。

**探测超时得分级。现象** 第一版我全设成 5 秒，DO 探针天天误报「超时」。

**原因** 那就是正常的冷启动加跨区，不是真故障。

**修复** 普通端点 5 秒超时，DO ping 放宽到 10 秒。

## 半夜出事要让手机响，Telegram 告警机器人怎么写才不吵人

**修复** Telegram Bot，@BotFather 两分钟建好，代码二十行。

TypeScript

```
async function alert(env: Env, text: string) {
  await fetch(`https://api.telegram.org/bot${env.TG_TOKEN}/sendMessage`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({
      chat_id: env.TG_CHAT_ID,
      text,
      parse_mode: 'HTML',
      disable_web_page_preview: true,
    }),
  });
}
```

**告警策略比代码重要**，我给自己定了四条规矩。

1. **连续 2 次失败（10 分钟）才发**。单次网络抖动就别来烦我，半夜的告警必须值钱
2. **恢复了也得通知**，带上「持续了 X 分钟」，不然你分不清是真恢复了，还是探测自己挂了
3. **合成一条发**。同一轮探测里好几个端点挂了，就合成一条。CF 大面积故障时 8 个端点一起挂，8 条告警纯属噪音，1 条「CF 全局故障，8/8 端点不可达」才是信息
4. **每晚 23 点汇总**，当天异常多少条，没异常也发。连着收到「一切正常」，你才信它，真告警来了才不会当垃圾推送划走

**限额** 完全不用愁，Telegram 30 条/秒，个人监控一天顶多几十条。国内访问 api.telegram.org 不稳的朋友，平替是企业微信机器人 webhook（一条 URL 搞定）或者 Server酱（推微信），接口长得一模一样，改个 fetch 地址就完事。

**验证** 上个月 03:17，Telegram 弹出「api.dujie.cc 连续 2 次 502，耗时 1.8s」。D1 主库短暂写锁，把评论接口搞成 502 了。从告警到定位花了 10 分钟，早高峰前恢复了。这条告警，值回票价。

## 告警响了要马上看现场，wrangler tail 该怎么用

**现象** 只知道「挂了」不够，得看挂的那几分钟到底发生了什么。

- `wrangler tail`。实时日志流，调试神器，但有采样和限流，不适合 7×24 常开。我的用法是，告警触发了就开 10 分钟看看现场，看完关掉。
- **结构化日志**。一律 `console.log(JSON.stringify({ level, msg, requestId, ms }))`，tail 里直接 jq 过滤。纯文本日志搁边缘环境跟没有一样。
- **慢查询打点**。D1 查询超 200ms 记 warn 级日志，细节在 [D1 优化那篇](d1-sqlite-edge.html)。监控不光得知道「挂」，还得知道「慢」。
- **Logpush**。全量日志外推到 R2/S3 得花钱，免费版 tail 加 Analytics 对个人项目够用了，别为了用不上的持久化掏钱。

## 站点返回 200 就算健康吗，还得盯哪几个业务信号

**现象** 「站点 200」不代表「业务健康」，页面能打开、接口在吐血的情况太常见了。

**修复** 我另外还盯四个业务信号。

1. **Queues DLQ 深度**。非零就告警（通知在悄悄死掉）
2. **DO 在线房间数**。突然掉零，说明 WebSocket 通道出问题了，比用户反馈快多了
3. **D1 备份成功标记**。备份失败我列最高优先级，数据丢了，独立开发者就啥也没了
4. **R2 用量水位**。超过免费额度 80% 就预警，留点时间清理，别等账单找上门

全套 0 元，维护成本就那 300 行 Worker 代码。写完它的那个周末过后，我再没因为「挂了不知道」失眠过。

## 速查

| 遇到的问题 | 对应的解法 |
| --- | --- |
| 站点挂了没人知道 | Cron Worker 每 5 分钟探 8 个端点，结果写 KV，静态页渲染 90 天 Uptime 热力图 |
| 想拿 Analytics 当告警 | 不行，数据延迟好几分钟，它只适合看趋势和容量 |
| 告警判断读到旧状态 | 用 Worker 内存里本次探测结果判断，KV 只给页面看 |
| 监控链自己挂了没人发现 | Telegram 心跳，每 6 小时一条静默消息，超 6 小时没来就是警报 |
| DO 探针天天误报超时 | 普通端点 5 秒，DO ping 放宽到 10 秒 |
| 单次抖动就报警，半夜被吵 | 连续 2 次失败（10 分钟）才发，恢复也通知并带持续时长 |
| 大面积故障时告警刷屏 | 同一轮探测合成一条发 |
| 不确定告警还活着 | 每晚 23 点汇总，没异常也发 |
| 国内收不到 Telegram | 换企业微信机器人 webhook 或 Server酱，改个 fetch 地址 |
| 告警响了要查现场 | `wrangler tail` 开 10 分钟，看完关掉 |
| 日志没法过滤 | `console.log(JSON.stringify({ level, msg, requestId, ms }))` |
| 页面 200 但业务出问题 | 盯 Queues DLQ 深度、DO 在线房间数、D1 备份成功标记、R2 用量水位 80% |

✿

感谢阅读，希望这篇记录对你有用。
