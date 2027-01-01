---
title: 多人实时协作该选轮询、无状态 Worker 还是 Durable Objects
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/105.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 几人共享一个浏览器终端，输入实时广播、断线补发历史——核心是让全球连接共享同一份有序状态。200 行最小实现、hibernation 把 DO 时长费从 8 刀降到 1 刀、三次翻车复盘与单实例规模边界实测。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:6073fa7d71eca891b559cfcbc1d0a42bb6e7a1cdbed466bb4b238693fc4cddfc
---

> **原文标题**：多人实时协作该选轮询、无状态 Worker 还是 Durable Objects
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/105.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[Cloudflare](/category/Cloudflare)

![](./images/01.webp)

渡劫·2026年12月12日·9 分钟

几人共享一个浏览器终端，输入实时广播、断线补发历史——核心是让全球连接共享同一份有序状态。200 行最小实现、hibernation 把 DO 时长费从 8 刀降到 1 刀、三次翻车复盘与单实例规模边界实测。

[![多人实时协作该选轮询、无状态 Worker 还是 Durable Objects](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-105.webp)

约 2,700 字9 分钟

几个人同时连一个终端会话，A 敲的命令 B 要立刻看到，输出广播给所有人，断线重连还能回放历史。这类实时协作功能真正卡人的地方不是 WebSocket 怎么连，而是让散在全球的连接共享同一份有序状态。这篇用 Durable Objects 的最小实现做底，把选型、省钱、广播和重连上的坑一个个拆开，读者能拿到一套能直接落地的房间模型，也能知道每个故障出现时该改哪一行。

## 多人实时协作该选轮询、无状态 Worker 还是 Durable Objects

**现象** 协作式终端的本质是一个权威真相源加 N 个订阅者。浏览器里打开分享链接，几个人同时连一个终端会话，A 敲的命令 B 实时看到，输出广播给所有人，断线重连还能回放历史。

**原因** 候选方案一个个枪毙，死法各不相同。

| 方案 | 死法 |
| --- | --- |
| 前端轮询 D1/KV | 延迟秒级，KV 免费读额度 10 万/天被几百个房间轮轰炸 |
| 无状态 Worker 里广播 | WebSocket 连到哪个实例纯随机，A 和 B 大概率不在同一实例，消息根本传不过去 |
| 自建 WebSocket 服务器 | 独立开发者没有 24 小时在线的机器，宕机全断，违背边缘架构初衷 |
| Durable Objects | 单实例、同地域、持久化存储、WebSocket 原生支持，唯一全都要的 |

**修复** 选 Durable Objects。DO 的模型刚好就是房间本身，一个房间 ID 对应一个 DO 实例，实例单线程串行执行，所有消息按顺序处理，天生不用应用层加锁。每个实例自带持久化存储，历史回放也不用另找地方。门槛是 DO 要 Workers Paid 订阅（$5/月起），免费计划用不了。

**验证** 模型对得上就不需要额外补丁。房间 ID 建实例，消息进同一个串行队列，历史留在实例自带的 storage 里，不用在应用层加锁，也不用外挂 KV 或 D1 存回放。

## 一个终端房间最小能跑起来需要哪些配置

**现象** 要从零搭一个能连的终端房间，浏览器打开分享链接就能连，断线重连能补历史。

**原因** 需要三块东西。wrangler.toml 里声明 DO 绑定和迁移，DO 类处理 WebSocket 升级和消息，普通 Worker 路由层按房间 ID 拿 DO stub 转发。

**修复** 先在 wrangler.toml 里把绑定和迁移声明好。

TOML

```
[[durable_objects.bindings]]
name = "TERMINAL_ROOM"
class_name = "TerminalRoom"

[[migrations]]
tag = "v1"
new_classes = ["TerminalRoom"]
```

DO 类本体。注意这里用的是 WebSocket hibernation API（`state.acceptWebSocket` + 类方法处理器），不是 `addEventListener`。区别就在后面最值钱的优化。

TypeScript

```
export class TerminalRoom {
  constructor(private state: DurableObjectState, private env: Env) {}

  async fetch(request: Request) {
    const url = new URL(request.url);
    const roomId = url.pathname.split('/').pop();
    if (!roomId) return new Response('missing room', { status: 400 });

    if (request.headers.get('Upgrade') !== 'websocket') {
      return new Response('expected websocket', { status: 426 });
    }

    const pair = new WebSocketPair();
    const [client, server] = Object.values(pair);

    // acceptWebSocket：纳入 hibernation 管理，附上用户标签
    this.state.acceptWebSocket(server);
    server.serializeAttachment({ joinedAt: Date.now(), roomId });

    // 新房客先补发历史（storage 里的滚动缓冲区）
    const history = (await this.state.storage.get<string[]>('history')) ?? [];
    for (const line of history.slice(-100)) server.send(line);

    this.broadcast({ type: 'presence', count: this.state.getWebSockets().length });
    return new Response(null, { status: 101, webSocket: client });
  }

  // 休眠友好的事件处理器：实例被逐出后由运行时唤醒再回调
  async webSocketMessage(ws: WebSocket, msg: string) {
    const event = JSON.parse(msg);
    // 串行保证：同一房间同时只有一个事件在处理，无需应用层锁

    // 先广播后落盘：实时性优先，容忍最后几条丢失
    this.broadcast(event);

    const history = (await this.state.storage.get<string[]>('history')) ?? [];
    history.push(msg);
    await this.state.storage.put('history', history.slice(-500)); // 环形缓冲
  }

  async webSocketClose(ws: WebSocket) {
    this.broadcast({ type: 'presence', count: this.state.getWebSockets().length });
  }

  private broadcast(msg: unknown) {
    const data = JSON.stringify(msg);
    for (const ws of this.state.getWebSockets()) {
      if (ws.readyState === WebSocket.OPEN) ws.send(data);
    }
  }
}
```

路由层从普通 Worker 进来，按房间 ID 拿 DO stub。

TypeScript

```
const id = env.TERMINAL_ROOM.idFromName(roomId);
const stub = env.TERMINAL_ROOM.get(id);
return stub.fetch(request); // 转发 WebSocket 升级请求
```

前端就是标准 WebSocket，断线重连时带上 `lastSeq` 补发就行。

**验证** 整套最小实现不到两百行，真能撑起 `2–8` 人的协作。新房客连上会先收到最近 100 行历史，前端断线重连带 `lastSeq` 补发。

## 房间空着 DO 还在计时长费怎么办

**现象** 第一版没用 hibernation，用的是 `ws.addEventListener('message')` 那套。上线一周看账单，DO 的 Duration GB-s 曲线是 24 小时不间断的阶梯。房间空着的时候 DO 实例也不释放，按活跃时长一直计费，月账 $8 多。

**原因** 连接挂着就算活跃时长，空闲房间没有逐出机制。

**修复** 开 hibernation。DO 没消息就被逐出内存，WebSocket 连接交给运行时托管，空闲时长不计费、只按请求计费。代码层面换成 `state.acceptWebSocket` 和类方法处理器。

**验证** 同样流量，时长费降到 $1 出头。

## 开了 hibernation 后在线人数错乱怎么办

**现象** 第一版在 constructor 里初始化 `this.users = new Map()`，休眠唤醒后变成空 Map，在线人数直接错乱。

**原因** 实例被逐出后，构造函数里的内存状态全丢。

**修复** 连接列表用 `state.getWebSockets()` 取，用户信息用 `ws.serializeAttachment()` 挂在连接上，啥都别放实例字段。

**验证** 唤醒后连接数和连接上的标签仍然拿得到，不依赖实例字段。

## hibernation 模式下还能用 addEventListener 吗

**现象** 休眠中的连接再 `addEventListener` 直接抛错。

**原因** 这是运行时硬约束，不是代码风格问题。事件必须走类方法处理器（`webSocketMessage`/`webSocketClose`/`webSocketError`）。

**修复** 把消息、关闭、错误处理都写成 DO 类的方法，不要给 ws 挂监听。

**验证** 代码里搜不到 `addEventListener`，休眠唤醒后消息仍能进 `webSocketMessage`。

## 历史缓冲区太大写不进 DO 存储怎么办

**现象** DO 存储单条有上限，key 2KB、value 128KB。把整个历史塞一个 value 会超。

**原因** 单条 value 上限就是 128KB，历史越滚越大。

**修复** 把历史缓冲区切成 `log:{seq}` 一条条存，key 小、value 小，用 `storage.list({ prefix: 'log:', limit: 100, reverse: true })` 分页回放，别拿一个 value 塞整个历史。

**验证** 回放按 prefix 分页读，单条不超 128KB，key 不超 2KB。

## 用户粘贴一大段文本发送失败怎么办

**现象** WebSocket 消息上限 1MiB。终端输出天然小，但用户粘贴一大段文本时前端得先截断，不然发送失败，报错还不明确。

**原因** 单条消息超过 1MiB。

**修复** 前端发送前先截断。

**验证** 发送前检查消息长度，超过上限就截断，不再等运行时抛不明确的错。

## 一个 tail -f 房间把消息配额打满怎么办

**现象** 早期每条终端输出都广播，某个跑着 `tail -f` 的房间一秒 50 条输出 × 6 个连接 = 每秒 300 条消息，DO CPU 和消息配额一起飘红。

**原因** 逐条广播，没有合帧。

**修复** 前端做 100ms 合帧，多条输出合成一帧渲染，服务端按帧广播。

**验证** 输出量直接降一个数量级。终端的实时感来自合帧后的跟手，不是逐字节。

## DO 迁移时重连风暴怎么处理

**现象** 有一次 DO 迁移（运行时升级），同房间 6 个连接一起断了，客户端立马重连，6 个请求同时打到还在迁移的实例，前几个失败又触发客户端更快重试，差点给自己打成 DDoS。

**原因** 客户端没有退避，失败后重试更急。

**修复** 客户端重连加指数退避加随机抖动（1s、2s、4s，±500ms 抖动），服务端迁移期间返回 503 让客户端退避，别弹报错。

**验证** 重试间隔拉开，迁移窗口内不会堆请求。

## 重连补发丢了几行历史怎么办

**现象** 断线重连补发是基于 `lastSeq` 的，但先广播后落盘这个顺序，意味着广播成功、落盘前崩了几条就丢了。用户一看输出中间缺了一行。

**原因** 落盘没有带 seq，崩溃窗口里的消息补不回来。

**修复** 落盘也带上 seq，补发时从存储读，接受最多丢最后一条。

**验证** 看补发边界。终端场景用户能理解，协作文档场景就不能这么将就。

## 一个 DO 能带多少连接，什么时候该分片

**现象** 规模上来后，单个 DO 实例会不会扛不住，什么时候该拆。

**原因** 先看实测数据，单个终端房间 DO。并发 WebSocket 稳定 `100+`，我们线上房间 `2–8` 人，从没摸到上限。广播扇出 100 连接 × 每秒 10 帧 = 每秒 1000 次 send，DO CPU 占用约 15%，没啥压力。存储增长一个活跃房间每天约 2MB 日志，配 7 天保留（alarm 定时清 `log:` 前缀的旧 key）。

**修复** 再往上扩，别硬扛单实例。正解是按房间 ID 分对象。DO 的 `idFromName` 就是天然分片键，一万个房间就是一万个独立实例，各自串行、互不干扰。真会撞墙的是「一个房间里一万人」那种场景（比如直播弹幕），那会儿该上的是 fan-out 专型架构，不是 DO。

**验证** 单房间 100+ 连接、每秒 1000 次 send 时 DO CPU 约 15%，线上 2–8 人房间没摸到上限。真正需要换架构的是一房间一万人，不是多房间。我们渡劫code 是协作工具不是直播间，DO 的甜点区刚好全覆盖。

顺带一提，AI Agent 的房间跟终端房间共用同一套 DO 框架，就是消息类型不一样。Agent 循环的状态机细节在 [AI 编程工作台架构](ai-coding-agent.html) 里展开，这篇只讲实时通道本身。

## 速查表

| 问题 | 解法 |
| --- | --- |
| 多人实时协作选型 | 用 Durable Objects，单实例串行加持久化存储，避开轮询、无状态 Worker 广播、自建服务器 |
| 最小房间怎么搭 | wrangler.toml 声明绑定和迁移，DO 类用 `state.acceptWebSocket`，路由层用 `idFromName` 拿 stub |
| 空房间还在计时长费 | 开 WebSocket hibernation，空闲不计费，只按请求计费 |
| 休眠唤醒后在线人数错乱 | 连接用 `state.getWebSockets()`，用户信息用 `ws.serializeAttachment()`，别放实例字段 |
| 休眠连接挂 addEventListener 抛错 | 事件走类方法 `webSocketMessage`/`webSocketClose`/`webSocketError` |
| 历史缓冲区写不进存储 | 切 `log:{seq}` 单条存，用 `storage.list` 分页回放，守住 key 2KB、value 128KB |
| 粘贴大段文本发送失败 | 前端发送前截断，单条 WebSocket 消息上限 1MiB |
| tail -f 把消息配额打满 | 前端 100ms 合帧，服务端按帧广播 |
| DO 迁移触发重连风暴 | 客户端指数退避加 ±500ms 抖动，服务端迁移期返回 503 |
| 重连补发丢尾巴 | 落盘带 seq，补发从存储读，接受最多丢最后一条 |
| 单 DO 容量边界 | 100+ 连接、每秒 1000 次 send 约 15% CPU，按房间 ID 分片，一房间一万人换 fan-out |

✿

感谢阅读，希望这篇记录对你有用。
