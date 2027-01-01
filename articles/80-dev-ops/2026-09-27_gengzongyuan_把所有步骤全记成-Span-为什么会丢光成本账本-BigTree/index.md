---
title: 把所有步骤全记成 Span，为什么会丢光成本账本？ · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/span-vs-generation-cost-ledger
published_at: '2026-09-27'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 接入 Langfuse v4（原生 OpenTelemetry 内核 Python SDK v5）时，若团队图省事给检索、外部接口、护栏与大模型推理函数一律套上无参 @observe()，SDK 会默认写成通用 a...
license: 版权归原作者所有
content_hash: sha256:944cddcd7cb8352330d18e349537fb1456c57fb9d632b55589147879ce93f4f7
---

> **原文标题**：把所有步骤全记成 Span，为什么会丢光成本账本？ · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/span-vs-generation-cost-ledger>
> **发布日期**：2026-09-27 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 把所有步骤全记成 Span，为什么会丢光成本账本？

中文   Architecture  发布于 2026-09-27 · 约 11 分钟阅读

#Langfuse实战#成本治理#可观测性

> **导读**：接入 Langfuse v4（原生 OpenTelemetry 内核 Python SDK v5）时，若团队图省事给检索、外部接口、护栏与大模型推理函数一律套上无参 `@observe()`，SDK 会默认写成通用 `as_type="span"`，导致 `model`、`usage_details`、`cost_details` 与 `completion_start_time`（`TTFT`）四列全部留空——哪怕线上跑满 `100,000` 次请求，成本账本依旧显示 `$0.00`。本文拆解 v4 六类核心 Observation 分工、父子嵌套纪律与最小可复用代码。

---

## 一、适用边界：何时不必强拆多类型 Observation？

动手改造埋点前，先明确三处工程边界：

1. **单轮无工具的极简批处理脚本**：离线脚本若只调一次模型接口做分类，无检索也无工具调用，直接保留单条 `GENERATION` 即可，强套多层父子容器只会增加 `2~3` 倍行数开销。
2. **禁止拿 Observation 类型替代答案质量分**：类型化遥测只管**执行耗时与成本归因**；即便 `GENERATION` 账单完备，也**绝不代表回答内容正确**，质量真值必须接入 `LF-06` 评分漏斗写入 `Score`。
3. **禁止为界面美观伪造调用层级**：两个顺序平铺函数若无真实包裹调度，切勿硬套空壳父节点，否则并发上下文切换时会污染 `parentObservationId`。

一旦进入包含检索、外部接口重试、安全护栏与多步推理的生产级 RAG / Agent 链路，显式声明 Observation 类型就是必选底座。

---

## 二、朴素反模式 vs Langfuse v4 生产级解法

### 01 · 零元盲账悖论：十万次调用为何算不出半毛钱？

典型线上盲区极具迷惑性：监控面板显示过去一天已上报 `100,000` 条记录，起止耗时条一应俱全；可打开成本看板，模型总开销却停在 **`$0.00`**，词元明细一片空白。根源正是所有函数头顶被无差别复制了裸 `@observe()`，真正烧钱的模型调用被降格成了无计费栏的普通步骤。

### 02 · 字段剖面：统称 `Observation` 与子类 `span` 的分野

在 Langfuse v4 数据模型中，**`Observation` 是追踪树内所有执行单元的顶层统称**（对应 ClickHouse 反范式化不可变单表 `observations`），而小写的 **`span` 只是具体子类型之一，专用于解析、路由等普通胶水逻辑**。把模型推理错记成 `span` 会直接丢掉四组核心列：`model`（型号与参数）、`usage_details`（输入/输出/缓存词元）、`cost_details`（美元折算）以及 `completion_start_time`（流式首字延迟 `TTFT`）。

### 03 · 六型分工栈：按“这一步到底做了什么”各归其位

生产链路最核心的是六类标准语义分工：

- **`agent`**：多步编排与动态控制流父容器，界定由谁决定下一步路由；
- **`retriever`**：向量或 BM25 检索，聚焦 `top_k`、召回块数与检索耗时；
- **`tool`**：外部 HTTP / SQL / 函数调用，紧盯状态码、超时与重试次数；
- **`generation`**：LLM 推理专属账本（向量化用 `embedding`），独占模型名、词元、单价、`TTFT` 与 `prompt` 版本关联；
- **`guardrail`**：输入脱敏或输出结构校验，记录 `PASS / BLOCK` 拦截结论；
- **`span`**：回归纯内存拼装、格式解析等胶水步骤。

### 04 · 父子嵌套拓扑：严格跟着真实调度走

调用树的边由 `parentObservationId` 串联。Python SDK v5 借助 OpenTelemetry `ContextVar` 自动继承活跃父节点：根部 `agent` 发起请求，内部按真实执行序依次挂载 `guardrail`、`retriever`、`tool` 与 `generation`，无需手工硬编码父子层级。

### 05 · 动态重染推演：秒拆 1.8s 慢工具与 `$0.042` 贵生成

审视同一笔 `2.90s` 请求：五步全是灰色 `span` 时只能对着总耗时盲猜；按职责重染为语义树后，外部 CRM 接口重试两次吃掉 **`1.80s`**（占 `62%` 耗时，零词元消耗），而下游 `generation` 烧掉 **`$0.042`**。降延迟找 `tool`，控预算找 `generation`。

### 06 · 代码声明与同 ID 回读验真

代码侧只需在装饰器或上下文块显式传入 `as_type`。验收切忌只看 `/api/public/health 200` 假绿灯：短进程退出前必须调 `force_flush()`，拿到当次 32 位十六进制 `trace_id`，回读核对 `type`、`parentObservationId` 与 `usage_details`。

### 07 · ClickHouse 单表正交归因

Langfuse v4 用不可变单表 `observations` 取代了 v3 昂贵的跨表 Join 与 `FINAL` 去重。类型归位后，查账单直接筛 `WHERE type = 'GENERATION'` 聚合成本，查雪崩直接筛 `WHERE type = 'TOOL'` 看错误率与 `P99` 耗时。

### 08 · 验收收口与下期热切提示词悬念

当 `generation` 揪出烧钱又答偏的重型提示词后，难道每次改一句话都要重走代码打包发版吗？下一篇专栏文章 将用不可变版本号与 `production` 标签打通零发版原子热切。

---

## 三、最小可复用 Python SDK v5 多类型观测片段

以下示例采用公开安全占位符，演示单次请求串联五类节点并完成刷盘回读准备：

```python
import os
from langfuse import get_client, observe

os.environ["LANGFUSE_HOST"] = "https://langfuse.example.org"
os.environ["LANGFUSE_PUBLIC_KEY"] = "pk-lf-example"
os.environ["LANGFUSE_SECRET_KEY"] = "sk-lf-example"

lf = get_client()

@observe(as_type="agent", name="ticket_orchestrator")
def handle_support_ticket(user_query: str) -> dict:
    with lf.start_as_current_observation(
        as_type="guardrail", name="input_pii_guard", input=user_query
    ) as guard:
        guard.update(output={"verdict": "PASS"})

    with lf.start_as_current_observation(
        as_type="retriever", name="kb_hybrid_search", input={"query": user_query, "top_k": 6}
    ) as ret:
        chunks = ["签收 7 天内可退换", "定制商品不支持无理由退货"]
        ret.update(output={"hit_count": len(chunks), "chunks": chunks})

    with lf.start_as_current_observation(
        as_type="tool", name="crm_order_lookup", input={"order_id": "ORD-demo"}
    ) as tool_obs:
        order_ctx = {"status": "DELIVERED", "http_status": 200, "retry_count": 0}
        tool_obs.update(output=order_ctx)

    with lf.start_as_current_observation(
        as_type="generation",
        name="draft_customer_reply",
        model="gpt-4.1-mini",
        model_parameters={"temperature": 0.2},
        input={"query": user_query, "chunks": chunks, "order": order_ctx},
    ) as gen:
        reply = "您的标准商品可在签收 7 天内申请退换。"
        # 若上游未返回词元用量，切勿填 0，应在 metadata 标注 usage_status="unknown"
        gen.update(
            output=reply,
            usage_details={"input": 1840, "output": 312, "cache_read_input_tokens": 1024},
        )

    return {"trace_id": lf.get_current_trace_id(), "reply": reply}

if __name__ == "__main__":
    res = handle_support_ticket("刚收到的订单能退货吗？")
    lf.force_flush()  # 排空 BatchSpanProcessor 内存缓冲
    print(f"verify_trace_id={res['trace_id']}")
    # 随后按该 trace_id 调 GET /api/public/v2/observations 核对 type 与 usage_details
```

---

## 四、双面成本与失效边界账本

| 审计维度 | 朴素全 `span` 反模式 | v4 六型显式观测方案 | 失效边界与工程对策 |
| --- | --- | --- | --- |
| **成本可见性** | `$0.00` 盲账，词元列全空 | `generation` 自动核算分级单价与缓存折扣 | 私有部署开源模型须在后台注册自定义 `Model Price` 规则，否则美元列仍为空 |
| **慢请求拆解** | 接口超时与模型慢解码混作一团 | `tool` 抓重试，`generation` 拆 `TTFT` | 流式输出须在首包抵达时记录 `completion_start_time`，否则无法分离首字延迟 |
| **并发树完整性** | 手工传参易断链错挂 | OTel `ContextVar` 自动透传父节点 ID | 多线程池并发调用须显式传递 `copy_context()`，防止子节点退化为孤立根 |
| **序列化开销** | 节点粗放且高价值字段缺失 | 单次请求约写 `4~8` 条记录 | 避免在高频纯内存循环内滥建 `span`；大文本检索载荷由 v4 异步落盘对象存储 |
| **质量外推边界** | 无账单亦无质量依据 | 精确证明模型调用与成本发生 | **有 `GENERATION` 记录绝不等于回答正确**；未写入 `Score` 前不得宣称准确率达标 |
| **闭环验真等级** | 仅凭 `/health 200` 误判跑通 | `force_flush()` + 同 `trace_id` 回读 | Worker 异步写 ClickHouse 有秒级延迟，验收脚本应带退避重试核对落盘字段 |

---

## 五、工程收束

把 Observation 类型选准，实则是为大模型系统的每次线上执行建立科目分明的复式总账：**编排归 `agent`，检索归 `retriever`，外部接口归 `tool`，合规拦截归 `guardrail`，词元账单归 `generation`**。账目算清后，下一篇专栏文章 推进提示词热切换时，每次版本迭代的成本与延迟收益才真正有据可查。

 [← 上一篇

并发日志滚成一团，为什么人肉翻行救不了线上排障？](/posts/async-concurrency-waterfall-debugging/) [下一篇 →

改一句提示词就要重走代码发版，怎么破？Langfuse v4 版本快照与零阻塞热切实战](/posts/prompt-version-snapshot-zero-downtime/)
