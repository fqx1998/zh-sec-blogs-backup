---
title: 多步 Agent 陷入死循环重试，怎么用调用树锁死爆炸半径？ · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/agent-retry-loop-blast-radius-breaker
published_at: '2026-10-25'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 不必过度设计的场景：步骤固定的两步流水线（正则提单号 → 单次只读查询 → 模板返回），循环上界恒为 1，常规超时与状态码监控足以兜底。
license: 版权归原作者所有
content_hash: sha256:d5a2ca1584a78383045c3af9c71dac42c1910c9770ffa1ea9c4253796d4f1ee6
---

> **原文标题**：多步 Agent 陷入死循环重试，怎么用调用树锁死爆炸半径？ · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/agent-retry-loop-blast-radius-breaker>
> **发布日期**：2026-10-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 多步 Agent 陷入死循环重试，怎么用调用树锁死爆炸半径？

中文   Architecture  发布于 2026-10-25 · 约 14 分钟阅读

#Langfuse实战#Agent评测#质量架构

---

## 一、适用边界：何时不必上调用树与熔断闸，何时不上必爆仓？

1. **不必过度设计的场景**：步骤固定的两步流水线（正则提单号 → 单次只读查询 → 模板返回），循环上界恒为 `1`，常规超时与状态码监控足以兜底。
2. **必须接入调用树 + 硬熔断的场景**：自主规划工具与入参的多步 **ReAct / Tool-Calling Agent**（查单退费、Text-to-SQL、巡检 Agent）。只要存在 `while not done` 且将报错栈回填进历史，一次字段变更或 `500` 故障就会在半分钟内烧穿百倍账单甚至误触高危写接口。

---

## 二、朴素反模式 vs Langfuse v4 生产级解法：八幕事故解剖

### 01｜单票雪崩：一次查单提问为何空转 24 轮烧穿 182k Token？

还原典型值班事故：用户仅提问一次「查订单 `ORD-8841` 发货状态」，SQL 工具因列名拼错返回 `ERROR 500`。无上限循环在 `28.4s` 内原地重试 **`24` 次**，单票烧穿 **`182,400`（`182.4k`）Token**。

为何重试 `24` 次，开销不是 `24` 倍而是近 **`99` 倍**？根源在于 **历史上下文二次方累积（O(N2)O(N^2)O(N2)）**：设基础上下文与每轮输出共 `1,850` Token，每轮失败都将约 `500` Token 的调用与报错栈追加进 `messages` 重发给下一轮：

∑k=124[1,850+500(k−1)]=44,400+138,000=182,400 Tokens\sum_{k=1}^{24} \bigl[1,850 + 500(k-1)\bigr] = 44,400 + 138,000 = 182,400 \text{ Tokens}k=1∑24​[1,850+500(k−1)]=44,400+138,000=182,400 Tokens

高达 **`75.7%`（`138k`）** 的算力全在重复阅读旧报错栈。只盯顶层接口延迟只能看到黑盒慢请求，拆不开内部失血点。

### 02｜树上捉鬼：Langfuse v4 嵌套调用树揪出两大死循环病灶

按 Langfuse v4 官方观测类型，Agent 轨迹应通过 `parentObservationId` 组织为四类语义节点：**`agent`**（控制流根单元）、**`span`**（解析/检索普通步骤）、**`generation`**（模型推理，含 prompt、Token 用量与美元成本）与 **`tool`**（外部工具调用与状态）。展开瀑布树即刻显影两大病灶：

1. **原地同错重试风暴**：相邻 `tool` 连续报 `ERROR 500`，且入参指纹 `args_sha256=9f3c81` 连续 `24` 次一字未改；
2. **单步输入滚雪球暴涨**：`generation` 输入从首轮 `1,600` 阶梯飙升至第 `24` 轮 `13,100`（`8.2×`）。

### 03｜权责红线：调用树负责照亮病灶，运行时负责物理拉闸

必须守住工程边界：**Langfuse 让死循环看得见，但绝不会替业务进程自动拉闸。** 完整调用树仅辅助排障，不自动保证回答质量或工具安全。硬熔断必须写在 `@observe(as_type="agent")` 循环内：实时累加 `step_count`、同参连错数与累计成本，触线时先写一条 **`guardrail`** 节点留存熔断原因，再立即跳出循环走降级兜底。

### 04｜面积推演：二次方雪崩积分 vs 双重硬闸门斩尾

以轮次为横轴、单步上下文为纵轴，账单即阶梯曲线下方积分面积：无保护 `24` 轮围出 `182.4k` Token（约 `$0.91`）赤红雪崩区；切入 **`max_steps = 6`** 与 **单票 `$0.15 USD`（`30k` Token）** 双重硬闸后，轨迹最晚在第 `6` 步（`18.6k` Token，约 `$0.093`）截断，一刀削去 **`89.8%`** 失控长尾。

### 05｜擦除对决：盲目死磕错参 vs 结构化反馈与二次降级

朴素反模式把百行数据库异常栈原样塞回上下文，导致模型死磕错列名 `ord_id` 二十四次。生产正解分两步：一是裁剪报错，仅回传合法列名提示（如 `valid: ['order_id', 'status']`）给模型一次自愈机会；二是对 `(tool, args, err)` 算哈希，同错连撞满 **`2` 次** 立即停手，`180ms` 内切换确定性兜底摘要。

### 06｜长尾黑洞：千分之五死循环为何吞掉大盘 41% 总预算？

将 `10,000` 次线上运行投射至「步数 × Token」分布场：`99.5%` 正常工单中位 `P50` 仅 **`3` 步、`4.2k` Token**；而 **`0.5%`（`50` 单 `P99.9`）** 死循环打满 `24` 步叠加超大报错回填，竟生生吞掉全站 **`41%` 总账单**。只看平均步数（`3.1` 步）必被蒙蔽，必须盯紧 `P99.9` 分位斩尾。

### 07｜三锁合围：步数锁、美元硬预算与高危写工具确认护栏

生产级爆炸半径治理必须焊死三把硬锁：① `max_steps <= 6` 且同参连错 `<= 2`；② 单条 Trace 累计预算 `<= $0.15 USD`；③ 退费、改单、删数据等高危写工具强制过 Schema 校验 + 人工确认 `guardrail`。收尾严守 **v4 同号回读**：`/api/public/health 200` 仅为探针可达，必须在 `force_flush()` 后按同一 32 位 `trace_id` 回读核对 `type / name / parentObservationId / status`，确保孤儿节点清零。

### 08｜战情室收口：唯一动作

本期唯一动作：**调用树盯死同参重试与输入滚雪球，代码侧焊死步数、硬预算与写工具确认三把锁。** 锁死爆炸半径后，若换上新模型离线提了分，线上却变慢又变贵，到底切不切流量？下一篇专栏文章 拆解同集对照实验。

---

## 三、最小可复用代码：Python SDK v5 三锁硬熔断 Agent 循环

```python
import hashlib
import json
import os
from dataclasses import dataclass
from langfuse import Langfuse, get_client, observe, propagate_attributes

# 安全占位符（严禁硬编码真实密钥、Authorization 头或内网地址）
os.environ.setdefault("LANGFUSE_HOST", "https://langfuse.example.org")
os.environ.setdefault("LANGFUSE_PUBLIC_KEY", "pk-lf-example")
os.environ.setdefault("LANGFUSE_SECRET_KEY", "sk-lf-example")

Langfuse()
WRITE_TOOLS = {"issue_order_refund", "delete_order_record"}

@dataclass
class StepOutcome:
    done: bool
    tool_name: str
    canonical_args: str
    tokens_used: int
    error_code: str | None = None
    answer: str = ""

@observe(as_type="guardrail", name="agent_circuit_breaker")
def record_guardrail_gate(reason: str, step: int, total_tokens: int) -> dict:
    return {"blocked": True, "reason": reason, "step": step, "total_tokens": total_tokens}

@observe(as_type="tool", name="sql_order_lookup")
def execute_tool(tool_name: str, args: dict, human_approved: bool) -> tuple[str | None, str]:
    if tool_name in WRITE_TOOLS and not human_approved:
        record_guardrail_gate("write_requires_human_approval", step=0, total_tokens=0)
        return "GUARDRAIL_WRITE_BLOCKED", "Write tool requires human approval token."
    if "ord_id" in args:  # ：回传精简字段提示而非百行异常栈
        return "SQL_400_COLUMN", "Unknown col 'ord_id'; valid: ['order_id', 'status']"
    return None, json.dumps({"order_id": args.get("order_id"), "status": "SHIPPED"})

@observe(as_type="generation", name="planner_llm_step")
def call_planner_llm(history: list[dict], step: int) -> StepOutcome:
    bad_args = json.dumps({"ord_id": "ORD-8841"}, sort_keys=True)
    used = 1850 + 500 * (step - 1)  # ：模拟历史追加引发的上下文抬升
    err, obs = execute_tool("sql_order_lookup", {"ord_id": "ORD-8841"}, human_approved=False)
    history.append({"step": step, "obs": obs[:140]})
    return StepOutcome(False, "sql_order_lookup", bad_args, used, error_code=err)

@observe(as_type="agent", name="order_copilot_agent")
def run_guarded_agent(
    user_id: str,
    query: str,
    max_steps: int = 6,
    max_same_err: int = 2,
    budget_usd: float = 0.15,
) -> dict:
    history: list[dict] = [{"role": "user", "content": query}]
    total_tokens, same_err_streak, last_sig = 0, 0, ""

    with propagate_attributes(user_id=user_id, session_id="sess_lf10_demo"):
        for step in range(1, max_steps + 1):
            out = call_planner_llm(history, step)
            total_tokens += out.tokens_used
            est_usd = total_tokens * 5e-6  # 参考单价：$5 / 1M tokens
            if out.done:
                return {"status": "ok", "answer": out.answer, "tokens": total_tokens}
            if out.error_code:
                raw = f"{out.tool_name}:{out.canonical_args}:{out.error_code}".encode()
                sig = hashlib.sha256(raw).hexdigest()[:12]
                same_err_streak = same_err_streak + 1 if sig == last_sig else 1
                last_sig = sig
            if same_err_streak >= max_same_err:
                record_guardrail_gate(f"same_err>={max_same_err}:{last_sig}", step, total_tokens)
                break
            if est_usd >= budget_usd:
                record_guardrail_gate(f"usd_cap_hit:${est_usd:.3f}", step, total_tokens)
                break
        else:
            record_guardrail_gate(f"max_steps_hit:{max_steps}", max_steps, total_tokens)

        return {
            "status": "degraded_fallback",
            "answer": "实时查单接口繁忙，已生成工单摘要并转人工专员跟进。",
            "tokens": total_tokens,
            "trace_id": get_client().get_current_trace_id(),
        }

if __name__ == "__main__":
    res = run_guarded_agent("u_demo_10", "帮我查订单 ORD-8841 的发货状态")
    get_client().force_flush()  # 退出前必刷盘，再用同 trace_id 回读核验父子节点
    print(json.dumps(res, ensure_ascii=False))
```

---

## 四、双面成本与失效边界账本

| 治理维度 | 收益表现 | 隐性代价与生产失效边界（必须设防） |
| --- | --- | --- |
| **步数与连错硬熔断** | 单票失控消耗从 `182.4k` 压至 `4.2k~18.6k` Token，削去约九成浪费 | **`max_steps` 一刀切误伤长任务**：多跳分析合法需要 `8~12` 步，应按意图分级配置上限。 |
| **嵌套调用树观测** | `agent -> generation / tool / guardrail` 还原父子链与分步成本 | **完整树不等于质量或安全证明**：不能自动证明无幻觉、写操作无越权或全分支已采样。 |
| **异常尾部全留存** | 正常 `3` 步流量可降采样，节省存储成本 | **随机采样漏抓 `0.5%` 死循环**：凡触发 `ERROR` 或 `guardrail` 熔断必须 `100%` 留存。 |
| **刷盘与同号回读** | 核验 `type / name / parentObservationId / status` 清零孤儿节点 | **`/health 200` 假绿灯**：探针存活绝不替代本轮同一 `trace_id` 的写入与回读验真。 |

---

## 五、收束

没装运行时断路器的多步 Agent，就像裸奔的高压配电柜——平时均值看似温和，一条畸形参数死循环就能靠二次方堆栈雪崩烧穿预算。用 **Langfuse v4 调用树**照亮原地重试风暴，再用**步数连错锁、单单美元硬预算与写工具确认护栏**锁死爆炸半径，Agent 才算真正具备生产资格。下一篇专栏文章：新模型提分却变慢变贵，同集对照实验怎么拍板？

评测不是排名，是决策证据。

 [← 上一篇

全量裸采生产流量，怎么躲开合规暴雷与存储天价账单？](/posts/production-pii-masking-dual-sampling/) [下一篇 →

新模型提分却变慢变贵，同集对照实验怎么拍板？](/posts/multi-model-tradeoff-experiment-gate/)
