---
title: 什么时候该把活儿丢进队列，而不是塞进响应链路
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/102.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 渡劫博客和渡劫code拿 Cloudflare Queues + Cron 跑了大半年，异步通知、定时备份、死信重试都是咋整的，半夜告警踩的坑也一起唠了。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:71de979eb7f71771655a7b48f4929011e098573fa72983e45686158d22433162
---

> **原文标题**：什么时候该把活儿丢进队列，而不是塞进响应链路
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/102.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[Cloudflare](/category/Cloudflare)

![](./images/01.webp)

渡劫·2026年12月12日·10 分钟

渡劫博客和渡劫code拿 Cloudflare Queues + Cron 跑了大半年，异步通知、定时备份、死信重试都是咋整的，半夜告警踩的坑也一起唠了。

[![什么时候该把活儿丢进队列，而不是塞进响应链路](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-102.webp)

约 3,000 字10 分钟

评论通知发不出去、D1 忘了备份、AI 任务状态回写丢了，这些活儿本来就不该让用户在你的接口前面干等。这篇讲的是在 Cloudflare Workers 上用 Queues 和 Cron Triggers 把这类慢活、脏活挪出请求链路的实际做法，包括消息体超 128KB 直接抛错、定时任务被运行时提前回收、消费端一条坏消息毒死整批这些真会撞上的问题。下面这套配置在生产上跑了大半年，日均几万次投递，中间还有三次半夜告警的复盘，你可以直接拿去改自己的 wrangler.toml 和消费端。

## 什么时候该把活儿丢进队列，而不是塞进响应链路

**现象**。评论一入库要给博主发 Telegram 通知，渡劫code 的 AI 任务状态一变要广播给房间里所有 WebSocket 连接，D1 每天要导出备份，另外还有统计聚合、补文件元数据、缓存预热这些杂事。这些全挂在请求-响应链路上，用户就得跟着等。

**原因**。Workers 的执行模型就是请求进来、响应回去，越快越好。免费额度下每个请求只有 **10ms CPU 时间**，挂起等外部 I/O 不严格算进 CPU 不假，可把耗时的活儿塞进响应链路有三个麻烦。用户体感差，失败了没法重试（响应都返回了），外部服务一抖直接把接口本身拖垮。

**修复**。守一条规矩，**请求-响应链路里只做必须同步的事**。**「最终一致」的事全丢进队列，「定时」的事全走 Cron**。Worker 本体只读库、写库、返回，慢动作和重复劳动都外包出去。

**验证**。落到我们的业务上就是这四类，全都符合上面的划分。

- 新评论一入库，给博主发 Telegram 通知（调外部 API，可能超时）
- 渡劫code 的 AI 任务状态一变，得广播给房间里所有 WebSocket 连接（这部分走 DO，见 [Durable Objects 实时协作](durable-objects-realtime.html)）
- 每天 UTC 16:00 把 D1 导成 SQL 扔进 R2
- 各种脏活，统计聚合、补文件元数据、缓存预热

## 评论通知改成异步，Producer 和 Consumer 怎么写

**现象**。评论入库成功之后同步去调 Telegram，接口响应时间被外部 API 拖着走，网络一抖评论提交就失败。

**修复**。Producer 端只做投递。评论 Worker 里入库成功就投一条消息，几行就够。

TypeScript

```
// 评论 Worker：入库成功即投递，消息体只带摘要，别把整条评论塞进去
await env.NOTIFY_QUEUE.send({
  type: 'comment',
  slug,
  nickname,
  preview: content.slice(0, 100),
  ts: Date.now(),
});
```

Consumer 是另一个独立 Worker，绑同一个队列。

TypeScript

```
export default {
  async queue(batch: MessageBatch, env: Env) {
    for (const msg of batch.messages) {
      try {
        await handle(msg.body, env);
        msg.ack();
      } catch (err) {
        console.error('notify failed', msg.body, err);
        msg.retry(); // 单条重试，不拖累同批其他消息
      }
    }
  },
};
```

**验证**。评论接口的响应不再受 Telegram 影响，通知失败也只影响队列里那一条，不会把用户的提交打回去。

## 队列消费的四个坑，批量、ack、128KB 和 wall time

上面那段 Consumer 只是骨架，真跑起来还有四个数字要盯。

**批量投递**。`sendBatch` 一次最多 **100 条、总共 256KB**，高峰期还循环单发纯属瞎浪费。渡劫code 的 AI 任务收尾时用 `sendBatch` 一次性把所有状态变更推完。

**批量消费的 ack 策略**。`batch.ackAll()` 最省事，可同批里一条失败就拖着整批重试，重复副作用直接放大。我们按消息类型分组处理，异常的走单条 `retry()`。

**消息体上限 128KB**。渡劫code 早期把整个文件的 diff 塞进消息，超限了 `send()` 直接抛错，报错还不说人话，我蹲那排查了半天。现在定下的规矩是消息体只传 ID 和摘要，数据落 D1/R2，消费端要的时候再取回。

**消费端 wall time 上限 15 分钟**。一条消费调用里循环处理整批，碰上外部 API 集体超时就撞上限。我们的兜底是单条处理超时 **10 秒**，超了就 retry，下轮再来。

## Cron 定时任务被提前掐断、时区还算错了怎么办

**现象**。第一版备份脚本上线后，R2 里每天的文件都在，大小就 **3KB**，打开只有表头没数据。

**原因**。备份脚本没包 `ctx.waitUntil`。定时任务一触发，Worker 本体活儿干完了，运行时一看空闲直接给回收了，备份执行到一半就被掐断。

**修复**。Cron 写在 wrangler.toml 里，注意**只认 UTC 时间**。

TOML

```
name = "blog-cron"
main = "src/index.ts"

[triggers]
crons = ["0 16 * * *"]   # 每天 UTC 16:00 = 北京时间 00:00
```

TypeScript

```
export default {
  async scheduled(event: ScheduledEvent, env: Env, ctx: ExecutionContext) {
    // 关键：ctx.waitUntil 包住异步任务，否则 Worker 可能被提前挂起
    ctx.waitUntil(backupD1(env));
  },
};
```

**验证**。包上 `waitUntil` 之后备份才稳，R2 里的文件大小回到正常量级。

时区是第二个坑。Cron 只认 UTC，「每天凌晨备份」换成北京时间得写 `0 16 * * *`。我在文档里写「16 点」，把自己都绕晕过一回，后来干脆在 wrangler.toml 里加注释，把对应的北京时间标上，配置本身就是文档。

还有一点得记牢。**Cron 触发是分钟级尽力而为，不是精确闹钟**。高峰期可能延迟几十秒到几分钟，别拿它做「整点秒杀」这种强实时调度。我们备份晚几分钟完全没感觉，可你要拿 Cron 做准点抢购，建议再套一层兜底校验。

## D1 每天自动备份到 R2，链路怎么搭

**要解决的**。博客 D1 主库要有每天一份可恢复的 SQL 快照，还得能自动清理旧文件。

**做法**。Cron 触发 → 全表导出拼成 SQL → PUT 进 R2 → 再往 D1 的 `backups` 表记一条元数据。

TypeScript

```
async function backupD1(env: Env) {
  const tables = ['comments', 'likes', 'views', 'stats'];
  const chunks: string[] = [];
  for (const t of tables) {
    const { results } = await env.DB.prepare(`SELECT * FROM ${t}`).all();
    chunks.push(`-- ${t}: ${results.length} rows`);
    for (const row of results) {
      const vals = Object.values(row)
        .map((v) => (v === null ? 'NULL' : `'${String(v).replaceAll("'", "''")}'`))
        .join(',');
      chunks.push(`INSERT INTO ${t} VALUES (${vals});`);
    }
  }
  const sql = chunks.join('\n');
  const key = `backups/blog-${new Date().toISOString().slice(0, 10)}.sql`;
  await env.BUCKET.put(key, sql, { customMetadata: { bytes: String(sql.length) } });
  await env.DB.prepare(
    'INSERT INTO backups (key, bytes, created_at) VALUES (?, ?, datetime(\'now\'))'
  ).bind(key, sql.length).run();
}
```

**验证**。博客 D1 主库现在约 **12MB**（评论 3.2 万条、点赞 8 千条），导出的 SQL 约 **18MB**，整个备份耗时 **2–4 秒**，全在免费额度内。R2 那边每天新增 18MB，配个生命周期规则 90 天后自动删，峰值占用约 **1.6GB**，离 10GB 免费额度远得很。

备份文件带日期 key，恢复就一条 `wrangler d1 execute blog --file=backup.sql`。我们每季度做一次恢复演练。没演练过的备份等于没有备份，这话都说烂了，但真出事那天不至于抓瞎。

## 消息重复投递、失败堆进死信队列怎么办

Queues 的投递语义是 **at-least-once**，至少投一次，失败自动重试，再失败就进死信队列（DLQ）。配置长这样。

TOML

```
[[queues.consumers]]
queue = "notify-queue"
max_batch_size = 25
max_batch_timeout = 5
max_retries = 5
dead_letter_queue = "notify-dlq"
```

**同一条通知发两遍**。at-least-once 的意思就是重复不可避免。修复放在消费端做幂等，拿 KV 做去重键 `notify:sent:{messageId}`，TTL 24 小时，已经存在就直接 ack。KV 免费额度每天 1000 次写，去重这种场景刚好够。

**DLQ 配了没人看**。配了死信队列不看，等于白配。修复办法是 Cron 每天查 DLQ 深度，非零就发 Telegram 告警。上个月就靠这个抓到一个 Bot token 被吊销导致的静默失败，通知那边显示「发成功」，其实全进 DLQ 了。

**一条坏消息毒死整批**。最疼的一次事故是渡劫code 的任务回写消费端有个 bug，异常抛在 `ctx.waitUntil` 外面，整个 Worker 崩溃重启，同批 25 条消息全重试，副作用直接放大 5 倍。修的法子不只是补个 try/catch，是把**消费逻辑按消息粒度隔离**，一条坏消息不该毒死一整批，队列消费里这条最要命。

**重试间隔不用管**。它是内置的指数退避，约 **1s、5s、25s、125s、625s** 这么递推，改不了。对外部 API 临时的 5xx 挺友好，可碰上「永远失败」的消息就是白等，该盯的是 DLQ 深度，重试次数就是个纵深。

## Queues 免费额度怎么算，快撞线了怎么办

| 项目 | 免费额度 | 我们月用量 | 占比 |
| --- | --- | --- | --- |
| Queues 操作数 | 10 万次/月 | 约 4.7 万次（评论通知 + 任务状态） | 47% |
| Cron Triggers | 按 Worker 请求计 | 60 次/月（备份 + DLQ 巡检） | 忽略不计 |
| 备份 R2 存储 | 10GB | 约 1.6GB | 16% |
| 备份 R2 Class A 写 | 100 万次/月 | 30 次 | ≈0% |

唯一得留意的是 Queues 免费额度按「操作数」算，生产、消费、删除各算一次，**100 条消息走完一遍就是 300 次操作**。量快顶到额度时的预案有两条，合并通知（批量聚合后一条消息发多个收件人）和降频（非紧急的丢进小时级 Cron 批量处理）。我们评论通知日均 200 条，离上限还远，但这笔账得天天心里有数。

## 本地怎么联调队列，验重试该去哪

Shell

```
# 本地同时起 producer 和 consumer，队列走本地模式
npx wrangler dev --local

# 实时看消费端日志（生产）
npx wrangler tail notify-consumer --format=pretty
```

本地模式队列不落远端，一重启就清空，拿来开发联调挺好。**坑在重试行为**，本地队列的重试跟线上不完全一样，本地重试更快、DLQ 行为也有差。要验重试和死信逻辑，建议用 `wrangler dev --remote` 打一个专用测试队列，别拿生产队列练手。

## 速查

| 遇到的问题 | 怎么处理 |
| --- | --- |
| 慢活塞在响应链路，用户干等、失败无法重试 | 最终一致的事进队列，定时的事走 Cron，Worker 本体只读写库和返回 |
| 评论通知调外部 API 超时 | 入库成功只 `send` 一条消息，通知交给独立 Consumer Worker |
| 高峰期逐条 send 浪费额度 | 用 `sendBatch`，一次最多 100 条、256KB |
| 同批一条失败拖累全部 | 按消息类型分组，异常走单条 `retry()`，别轻易 `ackAll()` |
| 消息体超 128KB，`send()` 抛错 | 只传 ID 和摘要，数据落 D1/R2，消费时再取 |
| 整批处理撞 15 分钟 wall time | 单条处理超时 10 秒，超了就 retry 下一轮 |
| Cron 备份文件只有表头 | `scheduled` 里用 `ctx.waitUntil` 包住异步任务 |
| 定时时间算错 | Cron 只认 UTC，`0 16 * * *` 是北京时间 00:00，配置里写注释 |
| 拿 Cron 当精确闹钟 | 分钟级尽力而为，强实时场景另加兜底校验 |
| 同一条通知发两遍 | 消费端幂等，KV 去重键 `notify:sent:{messageId}`，TTL 24 小时 |
| DLQ 配了没人看 | Cron 每天查深度，非零就发 Telegram 告警 |
| 一条坏消息让整批重试 | 消费逻辑按消息粒度隔离，异常别抛到 `ctx.waitUntil` 外面 |
| Queues 额度快超 | 记住生产、消费、删除各算一次，合并通知、降频批处理 |
| 本地验不了重试和 DLQ | `wrangler dev --remote` 打专用测试队列 |

几条日常规矩收个尾。响应链路只留同步逻辑，消息体压在几 KB 以内，消费端按消息粒度隔离再做好幂等。做到这几条，Worker 凌晨三点自己备份去，你睡你的觉。

✿

感谢阅读，希望这篇记录对你有用。
