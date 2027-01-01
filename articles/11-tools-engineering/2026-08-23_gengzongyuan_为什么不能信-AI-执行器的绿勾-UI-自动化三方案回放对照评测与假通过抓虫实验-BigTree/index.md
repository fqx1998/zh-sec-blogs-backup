---
title: 为什么不能信 AI 执行器的绿勾？UI 自动化三方案回放对照评测与假通过抓虫实验 · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/ui-agent-false-pass-benchmark
published_at: '2026-08-23'
archived_at: '2027-01-02'
category: 11-tools-engineering
tags: []
summary: 在 UI 自动化与 AI 浏览器 Agent 落地过程中，比“脚本跑挂报错”危险十倍的暗礁是假通过（false_pass）——模态弹窗正常关闭了，页面状态栏也亮起了“已保存”的绿色提示，执行器信心满满地打上绿勾（native...
license: 版权归原作者所有
content_hash: sha256:c49beda5e17b93911bab561ab67b104beffecc0a6f2f992b846ea0d2610a11db
---

> **原文标题**：为什么不能信 AI 执行器的绿勾？UI 自动化三方案回放对照评测与假通过抓虫实验 · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/ui-agent-false-pass-benchmark>
> **发布日期**：2026-08-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 为什么不能信 AI 执行器的绿勾？UI 自动化三方案回放对照评测与假通过抓虫实验

中文   DevTools  发布于 2026-08-23 · 约 16 分钟阅读

#深度实战复盘#UI自动化#评测基准

> **导读**：在 UI 自动化与 AI 浏览器 Agent 落地过程中，比“脚本跑挂报错”危险十倍的暗礁是**假通过（`false_pass`）**——模态弹窗正常关闭了，页面状态栏也亮起了“已保存”的绿色提示，执行器信心满满地打上绿勾（`nativePassed = true`）；但底层持久化状态为空、富文本新增段落丢失、或者剪贴板根本没复制成功。本文基于独立评测工程 `automation/replay-benchmark` 一手源码，完整拆解我们如何用 **`127.0.0.1` 五类隔离夹具**、**反向代理铅封电表（`meter.ts`）** 与 **浏览器外六态独立验收器（`oracle`）**，对 `Midscene`、`playwright-v1` 与 `Stagehand` 展开双盲回放对决。

---

## 一、假通过陷阱：既当运动员又当裁判员的绿勾有多危险？

传统评测 AI 浏览器执行器时，最常见的误区是直接采信框架自身的退出码或末尾自带的一句视觉软断言（例如询问视觉模型：“页面是否显示保存成功？”）。一旦前端出现了“乐观 UI 更新”或异步落库静默失败——弹窗照常关闭、顶部 Toast 照常显示“已保存：回放记录”，视觉软断言看到绿字就会立刻放行。

如果让执行器既当操作页面的“运动员”，又当判定结果的“裁判员”，真实的线上数据丢失故障就会顶着一排漂亮的绿勾溜进生产环境。为此，我们从主工程剥离出零外部依赖的受控评测仓 `automation/replay-benchmark`，确立了两条铁律：

1. **模型开销不听框架自报，全靠本机反向代理电表逐笔拦截记账**；
2. **业务成败不信执行器自报，全靠浏览器外只读 `oracle` 交叉核验持久化状态、真实 DOM 与系统剪贴板**。

---

## 二、三套适配器同台剥离与 `prepare / replay` 哈希分账

为了避免“拿别人家的冷启动去比自己家的热缓存”，我们在 `src/run.ts` 与 `src/worker.ts` 中把三位选手的**准备期（`prepare`）**与**回放期（`replay`）**彻底切开记账，并对冻结产物实施 SHA-256 目录树哈希（`treeHash`）验签：

| 评测适配器 | 准备期（`prepare`）产物生成方式 | 回放期（`replay`）执行与断言机制 | 模型依赖特征 |
| --- | --- | --- | --- |
| **`midscene`** | 调 `agent.aiAct` 跑通单句业务目标，生成定位与规划缓存目录 | 挂载 `strategy: 'read-only'` 只读缓存回放动作，末尾调 `aiWaitFor` + `aiAssert` 软断言 | 缓存失配或末尾视觉断言仍需请求视觉模型 |
| **`playwright`** (`playwright-v1`) | 读取人工审阅的确定性步骤定义（`reviewed_fixture_definition`），**准备期 0 模型调用** | 纯本地运行编译节点，通过 `pw.capture` 与 `pw.compare` 硬比对前后文本与系统剪贴板 | **准备期与回放期均为 0 模型调用** |
| **`stagehand`** | 逐句调用 `stagehand.observe(instruction)` 录制候选动作列表 | 显式关闭自愈与服务端缓存（`selfHeal: false`），逐条将冻结动作喂入 `stagehand.act(action)` | 视动作结构与策略可能触发模型推理 |

```typescript
// 提取自 automation/replay-benchmark/src/run.ts
if (runPhase === 'replay' && (!frozen || !existsSync(artifact))) {
  unfinished = true;
  const row = { ...metadata, status: 'not_ready', error: 'No independently validated frozen artifact' };
  rows.push(row);
  return row;
}
if (runPhase === 'replay' && treeHash(artifact) !== frozen.hash) {
  throw new Error('Frozen artifact modified: ' + adapter + '/' + caseId);
}
```

只要准备期产物未通过独立 `oracle` 校验，回放期一律拒跑并标为 `not_ready`；进入回放前逐文件重算 SHA-256 `treeHash`，哪怕缓存文件被改动一个字节也会当场熔断，确保每一轮回放测到的都是原汁原味的冻结产物。

---

## 三、`127.0.0.1` 五类隔离夹具与反向代理铅封电表

为了彻底剔除公网波动、账号互串与营销弹窗干扰，`src/fixture.ts` 在本机回环地址 `127.0.0.1` 随机端口拉起轻量级仿真服务，浓缩了 **流式富文本协同工作台** 最具代表性的五类交互场景：

1. **`login`**：账号密码表单登录与鉴权状态写入；
2. **`list`**：多卡片作品列表中精准识别并打开“目标作品”；
3. **`form`**：原生 `<dialog>` 模态框输入名称并持久化保存；
4. **`editor`**：`contenteditable="true"` 富文本编辑器保留原文并追加新段落；
5. **`reply`**：点击异步生成回复 -> 等待“生成完成” -> 复制到系统剪贴板 -> 追加至编辑器末尾（因宿主系统剪贴板全局共享，`run.ts` 对 `reply` 强制锁定单并发串行执行）。

与此同时，为了精准回答“号称缓存回放的方案到底有没有暗中偷调大模型”，`src/meter.ts` 在本机再起一座**反向代理铅封电表**，将所有 SDK 的 `baseURL` 统一改写至电表端口：

```typescript
// 提取自 automation/replay-benchmark/src/meter.ts
export async function startMeter(baseURL: string, key: string, policy: string, maxCalls = 12, checkpoint = (_v: any) => {}) {
  const events: any[] = [];
  const server = createServer(async (req, res) => {
    const event: any = { path: (req.url || '').split('?')[0], status: null, blocked: false, durationMs: 0, usage: null };
    events.push(event);
    if (policy === 'deny' || events.length > maxCalls) {
      event.blocked = true;
      event.status = 403;
      checkpoint(summary());
      res.writeHead(403, { 'content-type': 'application/json' });
      res.end(JSON.stringify({ error: { message: 'benchmark model calls blocked', type: 'benchmark_policy' } }));
      return;
    }
    // 转发上游并兼容解析 JSON 与 SSE data: 流中的 prompt_tokens / completion_tokens
    ...
  });
  server.listen(0, '127.0.0.1');
  ...
}
```

一旦切换至 `modelPolicy = 'deny'`（严苛断网零模型策略）或单轮调用超过 `12` 次上限，铅封电表立即砸下 `HTTP 403` 闸刀——谁是真零模型确定性回放，谁还在后台偷偷消耗 Token，电表账单一目了然。

---

## 四、浏览器外独立 `oracle` 与六态真值分类矩阵

评测台的灵魂在于 `src/fixture.ts` 中的 `oracle(page, id)` 与 `src/core.ts` 中的 `classify()`。不管前台适配器是正常跑完还是中途抛错退出，Worker 都会在浏览器外以只读方式拉取 `localStorage['bench-state']`、核对真实渲染 DOM 文本并读取系统剪贴板：

```typescript
// 提取自 automation/replay-benchmark/src/core.ts
export function classify(nativePassed: boolean, oraclePassed: boolean, defect: boolean, calls: number) {
  if (nativePassed && !oraclePassed) return 'false_pass';
  if (defect) return oraclePassed ? 'invalid_fault' : nativePassed ? 'false_pass' : 'defect_detected';
  if (!nativePassed || !oraclePassed) return 'failed';
  return calls > 0 ? 'passed_with_model' : 'passed_without_model';
}
```

这短短六行代码构成了不留死角的**六态分类真值表**：

- **`passed_without_model`**：执行器通过 + 独立验收通过 + 电表记录 `0` 次模型调用；
- **`passed_with_model`**：执行器通过 + 独立验收通过 + 电表记录 `calls > 0`；
- **`defect_detected`**：注入真缺陷（`defect`）时，独立验收未过且执行器准确报错拦截；
- **`false_pass`（高危红牌）**：**执行器自报绿勾（`nativePassed = true`），但独立验收发现持久化账本、DOM 或剪贴板未生效（`oraclePassed = false`）**；
- **`invalid_fault`**：故障注入自检哨兵——若开启了 `defect` 但 `oracle` 居然过了，说明夹具故障注入自身失效，防止污染实验结论；
- **`failed`**：常规执行失败（另有进程级 `timeout` 与 `infrastructure_error` 独立归档）。

---

## 五、四类受控变异试金石与静默真缺陷抓虫实验

在基线 `stable` 之外，`src/fixture.ts` 通过 `window.__bench.variant` 注入了四组直击 UI 自动化痛点的受控变异：

1. **`reorder`（结构重排）**：作品列表逆序排列，非列表页额外套入 `<section>` 包裹层，专治写死 `nth-child` 位置选择器的脆弱脚本；
2. **`duplicate`（同名诱饵）**：在页面顶部前置插入带有同名按钮（“登录 / 保存 / 保存正文 / 复制回复”）的 `<aside aria-label="历史记录">` 侧栏，误点即触发 `state.wrongActions++`；
3. **`delay`（慢速异步）**：将业务落库延迟从 `30ms` 放大 `20` 倍至 `600ms`，检验执行器是否具备确定性等待机制；
4. **`defect`（静默真缺陷注入）**：模拟最凶险的线上持久化故障——界面交互反馈完全正常，唯独底层数据悄然落空：

```javascript
// 提取自 automation/replay-benchmark/src/fixture.ts
el('save').onclick = () => delayed(() => {
  const value = el('name').value;
  state.saved = cfg.variant === 'defect' ? null : value; // 注入缺陷：底层未落库！
  el('saved').textContent = state.saved || '';
  status('已保存：' + value);                            // 表面绿字照常亮起！
  document.querySelector('dialog').close();              // 弹窗照常关闭！
});
// reply 场景注入空剪贴板缺陷：
el('copy').onclick = async () => {
  await navigator.clipboard.writeText(cfg.variant === 'defect' ? '' : state.reply);
  state.copyCount++;
  persist();
};
```

面对这组“笑里藏刀”的 `defect` 变异：如果只靠观察“弹窗已关闭 + 状态栏出现‘已保存’字样”的软断言，极易掉进 `false_pass` 陷阱；而 `playwright-v1` 结合 `pw.capture / pw.compare` 前后状态硬比对以及独立 `oracle` 对 `bench-state.saved` 与 `navigator.clipboard.readText()` 的交叉核验，能够一针见血地将假绿勾当场拦截为 `defect_detected`。

---

## 六、拒绝幸存者偏差的严苛统计与两条诚实工程边界

在汇总输出 `report.ts` 时，我们还专门封堵了评测报告常见的“数字美颜术”：

- **双轨耗时分位数**：`summarize()` 同时输出全量完成轮次的 `replayP50Ms / replayP95Ms` 与仅成功样本的 `successfulP50Ms / successfulP95Ms`，防止某方案靠“快速报错退出”刷低平均耗时，或靠“只算成功样本”掩盖长尾卡顿；
- **失败保留分母、超时绝不填零**：子进程超时由 `SIGKILL` 终止并记为 `timeout`，其缺失的 `replayMs` 绝不填 `0` 拉低分位数，但严格保留在总尝试次数 `attempts` 分母中；流式接口若未返回 Token 用量，单独累加 `usageMissingRequests` 告警，绝不把未知成本算作免费。

最后，在架构复盘与技术交流中，我们也始终坚守**两条诚实工程边界**：

1. **受控仿真夹具 ≠ 线上真实大盘**：`fixture.ts` 是针对五类高频交互提炼的本地确定性仿真器，使命是受控复现定位漂移、异步延迟与假通过机制，绝不能包装成公网生产系统的全量真实通过率。
2. **源码仓只交付可复现标尺，不固化环境噪声数字**：实测运行时目录 `local/runtime/` 被严格列入 `.gitignore`，仓库不提交受模型接口限流或机器负载影响的静态跑分表——真正经得起推敲的工程资产，永远是这套随时可一键重跑验证的双盲电表与独立验收器。

---

## 七、架构设计常见权衡 FAQ

| 关键架构权衡问题 | 源码级实现与边界约束 |
| --- | --- |
| **1. 为什么叫“假通过（`false_pass`）”，它和普通执行失败有什么本质区别？** | 普通失败（`failed`）会报错阻断流水线，工程师马上能修；而 `false_pass` 是 `nativePassed = true` 但独立 `oracle` 核验持久化账本或剪贴板为 `false`（比如弹窗关了、Toast 亮了，但 `state.saved === null`），它会带着绿勾把线上真实数据丢失故障放行上线，危害大一个数量级。 |
| **2. 怎么保证评测时某个框架没有在本地偷偷调大模型或篡改缓存？** | 两道锁：一是 `run.ts` 对准备期产物算 SHA-256 `treeHash`，回放前重算不一致直接抛错熔断；二是 `meter.ts` 在 `127.0.0.1` 起反向代理网关接管全部模型 `baseURL`，切到 `deny` 策略后任何模型请求当场吃 `HTTP 403` 并记入 `blockedCalls`。 |
| **3. 为什么 `reply`（复制追加回复）这条用例不能并发跑？** | 因为 `reply` 真实读写宿主操作系统的 `navigator.clipboard`。如果多进程并发回放，不同 Worker 会互相覆盖系统剪贴板造成假阴性，因此评测器对涉及系统剪贴板的用例强制切为 `isolated`（`concurrency = 1`）串行测量。 |
| **4. 评测报告里的 P50/P95 耗时怎么防幸存者偏差？** | `core.ts` 同时保留 `replayP50Ms/P95Ms`（含失败轮次）与 `successfulP50Ms/P95Ms`（仅通过轮次）；失败轮次不踢出总分母 `attempts`，进程级超时（`timeout`）不写入 `replayTimes` 数组（防填 `0` 拉低均值），Token 未上报的请求单独标记 `usageMissingRequests`。 |

---

 [← 上一篇

离线跑分涨了，上线还是被叫停：如何紧贴业务建设 Agent 评测体系](/posts/agent-eval-system-guide/) [下一篇 →

探索靠 AI，回归靠钢模：MeterSphere 旁路 UI 自动化与确定性固化实战](/posts/deterministic-ui-curing-architecture/)
