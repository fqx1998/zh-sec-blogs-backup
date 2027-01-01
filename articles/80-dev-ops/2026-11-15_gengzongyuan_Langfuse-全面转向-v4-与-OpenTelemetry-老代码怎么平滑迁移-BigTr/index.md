---
title: Langfuse 全面转向 v4 与 OpenTelemetry，老代码怎么平滑迁移？ · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/langfuse-v4-opentelemetry-migration-guide
published_at: '2026-11-15'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 自托管升级至 Langfuse v4（v4.79+）后，不少团队看到旧接口返回 events_only 提示便误判服务宕机；也有人只改一个请求 URL、看到探针返回 204 或 401 就宣布“迁移完成”。本文基于...
license: 版权归原作者所有
content_hash: sha256:d1f6f71713bff10f74382980e78004e29e35c8a8d4e26197fab64981a6785fdc
---

> **原文标题**：Langfuse 全面转向 v4 与 OpenTelemetry，老代码怎么平滑迁移？ · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/langfuse-v4-opentelemetry-migration-guide>
> **发布日期**：2026-11-15 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Langfuse 全面转向 v4 与 OpenTelemetry，老代码怎么平滑迁移？

中文   Architecture  发布于 2026-11-15 · 约 12 分钟阅读

#Langfuse实战#OpenTelemetry#基础设施

> **导读**：自托管升级至 Langfuse v4（`v4.79+`）后，不少团队看到旧接口返回 `events_only` 提示便误判服务宕机；也有人只改一个请求 URL、看到探针返回 `204` 或 `401` 就宣布“迁移完成”。本文基于官方架构规范与事实审计边界，拆解 v4 反范式不可变单表 `observations` 的跃迁动因、两类旧路径的严格区分、Python SDK v5 / JS SDK v6 四步重构法，以及**受保护写入后同一 `trace_id` 原样回读**的验收铁律。

---

## 一、适用边界：改代码前先划清三条红线

启动客户端升级或自定义 OTLP 管道改造前，先明确三处工程边界：

1. **Python 与 JS/TS 优先升级官方新一代 SDK，而非手搓底层 OTLP 报文**：官方概览建议 Python（SDK v5）与 JS/TS（SDK v6）优先走原生重构 SDK，由其自动托管属性映射、`Context` 传播、媒体脱敏与批量导出；仅在 Go、Java、Rust 或统一 Collector 场景下才直连原生 OTLP HTTP 接口。
2. **严禁把“只改 URL”或“只加请求头”等同于 v4-ready**：v4 要求每一步操作均为结构合法的 OpenTelemetry Span（含合法 `trace_id`、`span_id`、起止时间与 `parent` 上下文），旧自定义 JSON 原样转发无法生效。
3. **缺受保护项目凭据时，实写状态必须诚实锁定 `BLOCKED`**：参考脚本过语法检查或免鉴权探针可达，均非落盘证据；未拿到当次新写入 `trace_id` 并完成回读前，严禁将工单标为已验收。

---

## 二、朴素反模式 vs Langfuse v4 生产级平滑迁移解法

### 01 · 存储跃迁：砍掉双表 `JOIN + FINAL`，单表扫描提速约 10 倍

Langfuse v4 重写写入链路的根因，在于千万级 Span 规模下的 OLAP 瓶颈：v3 将数据拆成 `traces` 主表与 `observations` 子表并允许行级可变更新，大盘聚合既要做高内存跨表 `JOIN`，又要跑昂贵的 ClickHouse `FINAL` 行级去重合并。v4 改为**反范式化不可变追加写（Immutable Append-Only）`observations` 单表**，零跨表连接、零 `FINAL` 归并，大项目看板查询实现约 **`10x`** 提速，倒逼写入侧全面统一为标准 OTel Span。

### 02 · 入口辨析：两类“旧路径”切忌混为一谈

排障记录必须严分三类端点，切忌笼统宣称“旧 API 一律返回 404”：

- **旧自定义批量写入端（`/api/public/ingestion`）**：官方自定义迁移指南讨论的 legacy 入口，接收早期私有批次事件；
- **自托管 v4 `events_only` 下的旧路径（`/api/public/traces` 与 `/api/public/observations`）**：现场探针返回 `events_only` 迁移提示——这**绝非服务宕机**，而是表明旧路径不再承担主写入职责；
- **v4 原生 OTLP 主入口（`POST /api/public/otel/v1/traces`）**：基于 OTLP over HTTP，配合项目 Basic Auth 与版本请求头承载新流量。

### 03 · 四步升级栈：Python SDK v5 / JS SDK v6 平滑重构

存量业务代码无需推翻重来，按四层架构栈逐级替换：

1. **建单例**：用 `get_client()` 初始化基于 OTel `TracerProvider` 的客户端，锁死服务端与 SDK 版本；
2. **自动嵌套**：用 `@observe()` 或 `start_as_current_observation(...)` 取代手工建子 Span；
3. **属性贯穿**：用 `propagate_attributes(...)` 向整棵调用子树自动压入 `user_id`、`session_id`、`tags` 与 `metadata`；
4. **刷盘与回读**：短进程退出前调用 `flush()` / `shutdown()`，按当次 `trace_id` 回读验真。

### 04 · 双域推演：单表顺序直扫与 `Context` 自动穿透

上下双域协同消除了两端的历史包袱：服务端免除双表 `JOIN + FINAL` 阻塞，按分区顺序直扫 `observations` 单表；客户端靠 OpenTelemetry `ContextVar` 垂直贯穿 `agent → retriever → generation` 多层调用，彻底告别因漏传参数引发的断链孤岛。

### 05 · 代码并排切片：终结手传 `trace.span` 与语法假象

旧写法为了不断链，被迫在每个业务函数签名里强塞 `parent_span` 参数。切到 Python SDK v5 后，函数回归纯净业务入参，外层套 `propagate_attributes` 即可。同时严守审计红线：**无凭据参考脚本通过 `py_compile` 语法检查，只证明语法合法，绝不代表已完成线上实写落盘。**

### 06 · 自定义 OTLP 契约：双请求头防 10 分钟缓冲延迟

Go、Java 或独立 Collector 直连 `/api/public/otel/v1/traces` 时必须满足三项要求：

- 携带受保护管理的 **`Authorization: Basic <base64(pk:sk)>`**（仓库与画面仅留安全占位符）；
- 必带 **`x-langfuse-ingestion-version: 4`**：按官方文档口径（非本地 SLA 实测），直发 OTLP 若漏带该头，数据最多或出现**约 10 分钟**缓冲延迟；
- 校验 `Content-Type`（Protobuf/JSON）及每条 Span 的完整上下文。

### 07 · 验收红线：为何 `204`、`401` 与 `health 200` 绝不算迁完？

严防拿表层探针充当迁移验收：`OPTIONS 204` 仅证预检可达，`POST 401` 仅证认证门存在，`health 200`（如 `4.79.0`）仅代表采样时刻存活（均属 `sampled-pass`）。真正的 **`e2e-verified`** 必须闭环六要素：**锁定版本 → 占位凭据 → 脱敏载荷与请求头 → 发送响应、拿到 `trace_id` 并执行 `flush/shutdown` → 在 v4 读取同一 `trace_id` 核对名称/父子/时间/输入输出 → 记录采样时间、commit 与回读时间**（防把历史旧记录误当新运行）。

### 08 · 迁移收口

认准 `events_only` 路标，走完四步 OTel 升级并用同 `trace_id` 回读封账，客户端迁移才算闭环。但紧接着在发布切流时：为什么容器 `/api/public/health` 明明返回 `200`，流量切过去瞬间却全线报错？下一篇专栏文章 将拆解存活（Liveness）与六层依赖就绪（Readiness）探针陷阱。

---

## 三、最小可复用 Python SDK v5 迁移与 OTLP 契约片段

以下示例统一使用公开安全占位符，演示四步平滑升级与短进程刷盘：

```python
import os
from langfuse import get_client, observe, propagate_attributes

os.environ["LANGFUSE_HOST"] = "https://langfuse.example.org"
os.environ["LANGFUSE_PUBLIC_KEY"] = "pk-lf-example"
os.environ["LANGFUSE_SECRET_KEY"] = "sk-lf-example"

lf = get_client()  # Step 1: OTel TracerProvider 单例

@observe(as_type="retriever", name="kb_lookup")
def retrieve_docs(query: str) -> list[str]:
    # Step 2: 零侵入签名，自动挂载于当前活跃父节点
    return ["v4 单表 observations 零 FINAL 直扫", "OTLP 须带 version: 4"]

@observe(as_type="agent", name="migration_agent")
def run_upgrade_helper(query: str, user_id: str, session_id: str) -> dict:
    # Step 3: 向整棵子树自动透传 user_id / session_id / tags
    with propagate_attributes(
        user_id=user_id,
        session_id=session_id,
        tags=["lf16-otel", "sdk-v5"],
        metadata={"commit": "sha-example"},
    ):
        docs = retrieve_docs(query)
        with lf.start_as_current_observation(
            as_type="generation",
            name="draft_answer",
            model="gpt-4.1-mini",
            input={"query": query, "docs": docs},
        ) as gen:
            ans = "走完四步 OTel 升级并按同一 trace_id 回读验真。"
            gen.update(output=ans, usage_details={"input": 260, "output": 52})
        return {"trace_id": lf.get_current_trace_id(), "reply": ans}

if __name__ == "__main__":
    out = run_upgrade_helper("收到 events_only 怎么改？", "u_demo", "s_demo")
    lf.flush()     # Step 4: 排空内存批次缓冲
    lf.shutdown()  # 安全关闭后台导出线程
    print(f"verify_same_trace_id={out['trace_id']}")
```

其他语言原生 OTLP/HTTP 导出器最小请求头契约（安全占位符）：

```yaml
otlp_traces_endpoint: "https://langfuse.example.org/api/public/otel/v1/traces"
headers:
  Authorization: "Basic <base64(pk-lf-example:sk-lf-example)>"
  x-langfuse-ingestion-version: "4" # 官方文档口径：漏带该头最多或延迟约 10 分钟
```

---

## 四、双面成本与失效边界账本

| 审计维度 | 旧版写入 / 误判反模式 | Langfuse v4 + OTel 方案 | 失效边界与对策 |
| --- | --- | --- | --- |
| **OLAP 查询性能** | 双表跨表 `JOIN` 加 `FINAL` 去重卡顿 | 不可变单表 `observations` 顺序直扫 | 反范式冗余上下文字段，须配对象存储与 TTL 治理 |
| **旧路径告警判读** | 混谈 `/ingestion` 与 `/traces` 或误判宕机 | 严分旧自定义入口与 `events_only` 迁移提示 | 不同旧 SDK 行为不完全一致，须按锁定版本核对官方升级页 |
| **调用树上下文** | 层层手塞 `parent_span`，漏传即断成孤立根 | OTel `ContextVar` + `propagate_attributes` 自动贯穿 | 跨线程/跨进程异步派发须拷贝上下文或透传 `traceparent` |
| **原生 OTLP 时效** | 漏带 `x-langfuse-ingestion-version: 4` | 双请求头配完整合法 OTel Span | 最多约 10 分钟缓冲属官方文档口径；退出未 `flush` 仍会丢包 |
| **迁移验收裁定** | 凭 `204 / 401 / health 200` 或语法通过报喜 | 受保护写入 → 刷盘消费 → 同一 `trace_id` 回读对账 | 缺项目 Key 必标 `BLOCKED`，禁拿历史旧截图充当新运行证据 |

---

## 五、工程收束

Langfuse v4 用不可变单表 `observations` 解开跨表 `JOIN + FINAL` 枷锁，客户端用原生 OpenTelemetry 与 `propagate_attributes` 终结手工传参债。守住**“迁移信号不等于链路跑通，探针可达不等于同 ID 回读”**边界，升级才能零幻觉封账。

 [← 上一篇

离线实验跑完就手工合并？怎么用四道 CI 门禁锁死发版底线？](/posts/four-ci-release-gates-for-llm-evals/) [下一篇 →

健康检查接口返回 200，为什么切流量瞬间还是全挂？](/posts/beyond-health-200-traffic-cutover-verification/)
