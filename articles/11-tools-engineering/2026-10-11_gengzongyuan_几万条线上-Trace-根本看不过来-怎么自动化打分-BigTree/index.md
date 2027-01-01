---
title: 几万条线上 Trace 根本看不过来，怎么自动化打分？ · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/tri-tier-online-trace-auto-scoring
published_at: '2026-10-11'
archived_at: '2027-01-02'
category: 11-tools-engineering
tags: []
summary: 在搭建任何自动化评测流水线之前，先明确工程投入产出比的硬边界：
license: 版权归原作者所有
content_hash: sha256:b2656fb5f855bf4885414e6b5662a4b9fffc02e2562525e8c4a20cced9f7ee1a
---

> **原文标题**：几万条线上 Trace 根本看不过来，怎么自动化打分？ · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/tri-tier-online-trace-auto-scoring>
> **发布日期**：2026-10-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 几万条线上 Trace 根本看不过来，怎么自动化打分？

中文   AI Engineering  发布于 2026-10-11 · 约 11 分钟阅读

#Langfuse实战#Agent评测#可观测性

## 一、适用边界：什么时候该上三层评分漏斗，什么时候不该上？

在搭建任何自动化评测流水线之前，先明确工程投入产出比的硬边界：

- **何时不该上这套机制**：若应用仍处于早期原型验证期，日均线上请求不足 `100` 条，或业务验收标准尚未对齐，过早编写复杂的 LLM-as-a-Judge 提示词只会掩盖真实需求分歧。此时每天花 `20` 分钟在 Langfuse 后台直接精读 `30` 条原始 `Trace`，收益远高于自动打分。
- **何时必须上这套机制**：当生产流量跨入日均千级至万级规模，人工抽检覆盖率跌破 `0.2%`，且知识库更新、提示词微调与长尾边缘问法每小时都在触发静默退化。此时必须用低延迟、控成本、可溯源的自动化评分漏斗守住交付底线。

---

## 二、朴素反模式 vs Langfuse v4 生产级解法

### 01 · 洪流困局：全量裸调“1–10 综合总分”的双重陷阱

面对日均 `50,000` 条未标 `Trace`，最常见的反模式是写一段笼统的裁判 Prompt——“请从准确性、完整性、流畅度打 1 到 10 分”——并对线上流量做 `100%` 异步调用。这套做法很快会撞上两堵墙：一是**算力账单失控**，连空流、截断 JSON、漏引用废包也逐条塞进高价裁判模型陪跑；二是**复合均分掩盖红线幻觉**，礼貌工整的套话极易拿到 `8.6 / 10`高分，替 `0.0` 分的事实编造打掩护。

### 02 · 统一模型：`Score` 类型隔离与双粒度锚点绑定

依据 Langfuse 官方数据模型规范（`https://langfuse.com/docs/evaluation/scores/data-model`），平台将代码断言、模型裁判与人工审核统一收敛为 `Score` 运行证据实体：

- **数据类型各司其职（`dataType`）**：结构与红线硬断言用 `BOOLEAN`（`0` 或 `1`）；失败归因枚举（如 `hallucinated_fee`、`missing_citation`）用 `CATEGORICAL`（写 `stringValue` 直接分桶统计）；单责连续程度才用 `NUMERIC`。
- **双粒度关联锚点**：全局格式合规挂在根级 `traceId`；检索质量、上下文忠实度则精准绑定至具体子步骤 `observationId`（如生成节点 `obs_7c2`），并兼容 `sessionId` 与 `datasetRunId`。
- **三类来源自动隔离（`source`）**：系统严格区分 `API`（代码/SDK）、`EVAL`（托管模型评估）与 `ANNOTATION`（人工标注队列），杜绝人机分数混入同一平均数。

### 03 · 代码落盘：Python SDK v5 确定性 `score_id` 幂等覆盖

线上异步评估队列常因网络抖动发生超时重投。若每次重试都新增一条记录，ClickHouse 统计分母就会被重复记账污染。通过 Python SDK v5 调用 `create_score`（写入端点 `POST /api/public/scores`）时，传入由「目标锚点 + 维度名 + 规则版本」拼接的确定性 `score_id`（如 `f"{trace_id}:json_valid:v2"`），消费重试只会原地幂等覆盖（Upsert），并同步留存 `comment` 理由与规则版本号。

### 04 · 三层漏斗：硬规则拦截、正交裁判与反向故障定位

生产级自动评分应拆解为三层计量筛网：

1. **Tier 1 确定性代码硬闸门**：`100%` 流量跑亚毫秒级、`$0` 大模型成本的 JSON Schema、非空长度与引用存在性断言；`BOOLEAN = 0` 当场短路落盘。
2. **Tier 2 分层抽样正交模型裁判**：对过关样本分层抽样，拆开独立单责量表；当 `context_faithfulness` 判为 `0.0` 时，因分数直挂 `obs_7c2` 节点，排障链路会自动反向标红故障生成步。
3. **Tier 3 人工标注队列**：把低忠实度与多裁判分歧样本送入 `Annotation Queue` 专家终审并沉淀黄金回归集。

### 05 · 剖开假象：非补偿门禁终结“高文采幻觉”

以一条退费咨询工单为例：检索原文写明“特价票退改收取 20% 手续费”，生成节点却输出“7 天内可免费退改”。笼统总分被客气措辞拉高至 `8.6` 假绿灯；切开正交剖面后，`fluency_style = 9.5`、`context_faithfulness = 0.0`、`failure_taxonomy = "hallucinated_fee_waiver"` 立即暴露。线上门禁必须执行**非补偿铁律**：事实红线一旦挂零，严禁被流畅度平均抵消，直接触发 `BLOCK` 告警。

### 06 · 裁判校准：用专家金标收敛量具误差棒

必须守住方法论边界：**LLM-as-a-Judge 只是带假阳性/假阴性误差棒的量具，绝非免检真理。** 未校准的裁判普遍存在冗长偏见与尺度漂移，初始人机一致性 Cohen’s κ\kappaκ 常在 `0.58` 徘徊。需借助 `Annotation Queue` 积累 `100–200` 条领域专家金标，将宽泛打分收敛为清晰判据，逐轮校准至示意 κ≥0.80\kappa \ge 0.80κ≥0.80（如 `0.84`），并坚持高低分样本双向定期抽查。

### 07 · 成本账本：`100% → 15% → 1%` 分层配比

按日均 `50,000` 条 `Trace`核算：Tier 1 全量硬检边际模型成本为 `$0`；Tier 2 对常规流量按 `15%` 采样、对高危路由与超时点踩单 `100%` 必审（共约 `7,500` 条），较全量盲调立省约 `85%` 裁判 Token 开支；Tier 3 仅取 `1%`（约 `500` 条）疑难单进人工队列精审，实现成本与信噪比双控。

---

## 三、最小可复用 Python SDK v5 幂等三层打分代码

```python
import json
import os
from langfuse import Langfuse

os.environ.setdefault("LANGFUSE_PUBLIC_KEY", "pk-lf-example")
os.environ.setdefault("LANGFUSE_SECRET_KEY", "sk-lf-example")
os.environ.setdefault("LANGFUSE_BASE_URL", "https://langfuse.example.org")

lf = Langfuse()

def run_tri_tier_scoring(
    trace_id: str,
    gen_obs_id: str,
    raw_output: str,
    contexts: list[str],
    faithfulness_judge_fn,
) -> dict[str, object]:
    # Tier 1: 100% 确定性代码硬断言 (<1ms, $0 LLM Token)
    try:
        data = json.loads(raw_output)
        valid = int(bool(data.get("answer")) and bool(data.get("citations")))
    except json.JSONDecodeError:
        valid = 0

    lf.create_score(
        trace_id=trace_id,
        score_id=f"{trace_id}:json_citation_valid:v2",  # 确定性幂等主键
        name="json_citation_valid",
        value=valid,
        data_type="BOOLEAN",
        comment="rule_v2: valid JSON answer with non-empty citations",
    )
    if valid == 0:
        lf.flush()
        return {"verdict": "BLOCKED_TIER1"}

    # Tier 2: 正交单责裁判，直挂生成子节点 gen_obs_id
    res = faithfulness_judge_fn(answer=data["answer"], contexts=contexts)
    lf.create_score(
        trace_id=trace_id,
        observation_id=gen_obs_id,
        score_id=f"{gen_obs_id}:context_faithfulness:v3",
        name="context_faithfulness",
        value=float(res["score"]),
        data_type="NUMERIC",
        comment=f"rubric_v3 | {res['reason'][:160]}",
    )
    lf.create_score(
        trace_id=trace_id,
        observation_id=gen_obs_id,
        score_id=f"{gen_obs_id}:failure_taxonomy:v3",
        name="failure_taxonomy",
        string_value=str(res["category"]),
        data_type="CATEGORICAL",
        comment="rubric_v3 taxonomy",
    )
    lf.flush()  # 退出前刷盘，并用 GET /api/public/v3/scores?traceId=... 同 ID 回读验真
    return {"verdict": "PASS" if res["score"] > 0.0 else "BLOCK_FAITHFULNESS_ZERO"}
```

---

## 四、双面成本与失效边界账本

| 评估层级 / 机制项 | 覆盖配比与开销 | 解决的核心盲区 | 失效边界与验真红线 |
| --- | --- | --- | --- |
| **Tier 1 代码硬断言（`BOOLEAN`）** | `100%` 全量，`< 1 ms`，`$0` 模型成本 | 秒拦空流、坏 JSON 与漏引用废包 | 仅校验语法结构，无法识别“格式合法的事实胡编” |
| **Tier 2 正交裁判（`NUMERIC` / `CATEGORICAL`）** | `15%` 分层抽样 + 异常全审 | 拆离文采与忠实度，直挂 `observation_id` 定位坏节点 | 带冗长偏见误差棒；未完成专家金标校准前不可当免检真理 |
| **Tier 3 人工标注队列（`ANNOTATION`）** | `1%` 分歧与低分边缘样本 | 沉淀领域金标，将κ\kappaκ 从 `0.58` 校准至 `0.84` | 吞吐有限且标注员间存在主观方差，需配书面量表盲审 |
| **读写闭环与幂等门禁** | 写 `POST /api/public/scores`；读 `GET /api/public/v3/scores` | 固定 `score_id` 避免异步重试污染分母 | **`2xx` 写入响应不等于模型质量已证明**，必跑同 ID 回读核对 |

---

## 五、工程收束

面对万级线上 `Trace`，真正可靠的解法从来不是一个包治百病的“总分提示词”，而是结构化的正交证据链。明天回到工位即可落地的唯一动作：废除笼统综合分，按 `BOOLEAN / CATEGORICAL / NUMERIC` 拆开正交维度，绑定确定性 `score_id` 与故障子节点 `observation_id`，并用同一 `trace_id` 经 `/api/public/v3/scores` 回读核对。

质量漏斗立稳后，新的生产难题接踵而至：月底大模型账单突然暴涨，怎么查清钱到底烧在哪个业务功能、哪类缓存穿透上？下一篇专栏文章 我们将深入拆解 FinOps 分级计价与 `TTFT` 延迟账本。

 [← 上一篇

随手测两条觉得稳了，为什么上线还是踩同一个坑？](/posts/golden-dataset-paired-experiments/) [下一篇 →

月底大模型账单暴涨，怎么查清钱烧在哪个功能上？](/posts/llm-finops-cost-attribution-ledger/)
