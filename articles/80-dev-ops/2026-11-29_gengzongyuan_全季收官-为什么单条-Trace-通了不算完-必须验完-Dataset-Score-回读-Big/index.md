---
title: 全季收官：为什么单条 Trace 通了不算完，必须验完 Dataset Score 回读？ · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/end-to-end-dataset-score-readback-closure
published_at: '2026-11-29'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 在 Langfuse 界面看到第一条绿灯 Trace，常让团队误以为评测工程已经闭环。等到拉起 200 道回归题做发版门禁时，网关偶发超时漏掉 20 道长上下文难例，其余 180 道简单题全对，朴素脚本竟输出 ...
license: 版权归原作者所有
content_hash: sha256:60e38b07dd4af32dc16fa07a63797fc98ed56e4deccb09d68611a0edc8c5387e
---

> **原文标题**：全季收官：为什么单条 Trace 通了不算完，必须验完 Dataset Score 回读？ · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/end-to-end-dataset-score-readback-closure>
> **发布日期**：2026-11-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 全季收官：为什么单条 Trace 通了不算完，必须验完 Dataset Score 回读？

中文   AI Engineering  发布于 2026-11-29 · 约 11 分钟阅读

#Langfuse实战#评测契约#可观测性

在 Langfuse 界面看到第一条绿灯 `Trace`，常让团队误以为评测工程已经闭环。等到拉起 `200` 道回归题做发版门禁时，网关偶发超时漏掉 `20` 道长上下文难例，其余 `180` 道简单题全对，朴素脚本竟输出 `100.0% PASS`——既漏了十分之一分母，也没察觉队列重试把部分题目重复打了两遍分。

作为《三分钟看懂一次评测 · 第三季》第 21 期收官篇，本文基于 **Langfuse v4（v4.79+）官方数据模型与 Python SDK v5（OpenTelemetry 底座）**，走完从单点追踪走向可复核发版证据的合龙工序：**冻结 `Dataset` 快照 → `item.run()` 绑定运行与调用树 → 确定性 `score_id` 幂等写分 → 同标识 API 回读核准完整分母**，并收束全季 21 期四大工程支柱。

---

## 一、适用边界：何时不必搬出重型四实体回读对账门禁？

1. **单笔线上客诉排障**：目标只是定位某次具体请求的检索切片或工具入参，直接按 `LF-01 / LF-02` 用 32 位 `trace_id` 回读单棵调用树即可，无需创建实验 `run`。
2. **早期提示词草稿试探**：连固定输入与参考标准尚未成型时，强建冻结 `Dataset` 只会增加维护成本。
3. **缺少受保护凭据的离线预演**：没有真实项目 Public/Secret Key 时，任何示意 JSON、`HTTP 401` 或 `/api/public/health 200` 都不能替代同轮写入与回读证据，此时 `Dataset run`、`Score` 写入、回读与比较结论必须诚实停在 **`BLOCKED`**。

---

## 二、单条假闭环反模式 vs Langfuse v4 四实体幂等回读与全季收束

### 01｜单条幻觉：一条绿灯 `Trace` 为何远不算发版证据？

`LF-01` 单条回读仅证单笔上报可达。扩展到批量发版回归时，缺血缘约束会爆发三处静默坏账：① **孤儿追踪**：未挂载 `DatasetItem` 与运行标识，无法回查预期答案；② **重试重分**：漏传确定性 `score_id`，队列重投刷出双倍高分扭曲均值；③ **漏分母冒充满分**：`200` 题漏掉 `20` 道超时题却按 `180/180` 报出满分——在门禁中，**漏跑绝不等于通过（`missing != pass`）**。

### 02｜四实体血缘总线：对齐 v4 实验读写路径与官方 `source` 枚举

真闭环靠四级实体互锁，并严格遵守官方契约：

- **冻结条件**：固定 `Dataset` 版本、Prompt `label`、模型参数、SDK/评估器版本与 commit，变一项即开新 `run`。
- **创建 `run` 路径**：据官方 Experiments 数据模型，创建新运行走 **SDK（`item.run()` / `run_experiment`）、UI 或 OTel**；**没有创建新 experiment run 的公开 REST 端点**，旧 `POST /api/public/dataset-run-items` 已废弃。失败样本也必须绑定状态原样留痕。
- **确定性 `Score` 与三类来源**：新代码走 SDK `create_score(..., score_id=...)`（`POST /api/public/scores`）。Score 分 `NUMERIC / CATEGORICAL / BOOLEAN / TEXT` 四类，底层 `source` 仅自动设为 **`API` / `EVAL` / `ANNOTATION`** 三值，代码规则、自动裁判与人工标注严禁混成一个数字。

### 03｜对账剖面：刮开 `100%` 假绿灯与 `2.0x` 分母放大镜

刮开表层 `100.0%` 报表：先凭 `run_id:item_id:metric:ver` 幂等覆盖清空 `+14` 行重试脏分；再用 `2.0x` 放大镜核验分母，一旦回读样本数出现 `180 != 200`，整轮直接判为 **`UNSCORABLE / BLOCKED`**。

### 04｜终验合龙：对账天平配平点亮全季 21 期四象限飞轮

推演台上，左盘为冻结题库预期数 `200`，右盘为 `flush()` 后按同一 `run_id` 实测回读数。首轮 `180/200` 压偏横梁触发 `BLOCKED`；补齐重跑达成 `200 == 200` 配平后，中心主销钉落锁，正式点亮全季四大工程象限飞轮。

### 05｜验收脚本：九行核心逻辑打通写入、刷盘与 v4 回读

按 v4 API 迁移映射，实验与运行项回读统一走 **`GET /api/public/experiments`** 与 **`/experiment-items`**，评分回读统一走 **`GET /api/public/v3/scores`**。退出前必调 `lf.flush()` 排空缓冲，再用同一 `run_id` 断言 `预期题数 == 关联 Trace 数 == 唯一 Score 数`。

### 06｜分母矩阵：`200 × 3` 正交拆维对账与结论外推红线

先逐题核清输入、输出、各维 `Score`、错误与时间戳，再分列汇总 `BOOLEAN`、`CATEGORICAL` 与 `NUMERIC`。切记：**平均分只描述当前这组冻结样本与这套口径，绝不能外推写成“模型全面更好”**。

### 07｜全景蓝图：第三季 21 期四大工程支柱总收束

全季 21 期至此完整咬合为四层架构栈：

1. **可观测与语义成本底座（`LF-01..03, 07`）**：单条回读、并发瀑布图、五类语义 `Observations`、FinOps 缓存分级单价与 `TTFT` 拆账。
2. **版本、回归集与评分飞轮（`LF-04..06, 08, 11, 12`）**：Prompt 标签热切、冻结 `Dataset`、三层评分漏斗、显隐式反馈、帕累托选型与 15 分钟免疫 SOP。
3. **生产治理、熔断与 CI 门禁（`LF-09, 10, 15`）**：出口 `mask` 脱敏降采样、Agent 双熔断与四道门禁汇总 `ci-passed`。
4. **六组件自托管与网关终验（`LF-13, 14, 16..21`）**：六组件异步管线、四轮锁版、v4 单表 OTel、就绪探针、AI Gateway、`%3D` / `force_flush()` 与 `Dataset Score` 回读终验。

---

## 三、可直接复用的 Python SDK v5 终极闭环对账脚本（示例代码）

```python
# verify_dataset_score_loop.py —— 四实体绑定 + 幂等写分 + v4 同标识回读（教学示例）
import os
import time
import httpx
from langfuse import Langfuse

HOST = os.getenv("LANGFUSE_HOST", "https://langfuse.example.org")
PK = os.getenv("LANGFUSE_PUBLIC_KEY", "pk-lf-example")
SK = os.getenv("LANGFUSE_SECRET_KEY", "sk-lf-example")
lf = Langfuse(public_key=PK, secret_key=SK, host=HOST, release="s3-lf21-rc1")

def verify_experiment_closure(dataset_name: str, run_id: str) -> dict:
    if PK.endswith("-example") or SK.endswith("-example"):
        raise RuntimeError("BLOCKED: 缺少受保护凭据，run/Score/回读全部停在 BLOCKED")

    dataset = lf.get_dataset(dataset_name)
    expected_sids: set[str] = set()

    for item in dataset.items:
        # 官方路径：SDK item.run() 绑定执行身份（禁用已废弃 POST /dataset-run-items）
        with item.run(run_name=run_id, run_metadata={"rubric": "v1"}) as span:
            span.update(output={"summary": f"redacted-{item.id}"})
            sid = f"{run_id}:{item.id}:json_ok:v1"
            lf.create_score(
                trace_id=span.trace_id,
                score_id=sid,
                name="json_schema_ok",
                value=1,
                data_type="BOOLEAN",
                comment="schema_v1 passed",
            )
            expected_sids.add(sid)

    lf.flush()  # 强制排空 BatchSpanProcessor 内存队列

    with httpx.Client(base_url=HOST, auth=(PK, SK), timeout=15.0) as client:
        for _ in range(10):
            time.sleep(1.5)
            rows = client.get("/api/public/v3/scores", params={"name": "json_schema_ok", "limit": 100}).json().get("data", [])
            found = {r["id"] for r in rows if r.get("id") in expected_sids}
            if len(found) == len(dataset.items):
                return {"status": "e2e-verified", "run_id": run_id, "reconciled": len(found)}

    raise RuntimeError(f"BLOCKED / UNSCORABLE: {run_id} 回读分母残缺！")
```

---

## 四、双面成本与失效边界账本

| 治理机制 | 生产决策收益（正面价值） | 隐性成本与失效边界（反面约束） | 缓解动作与核验策略 |
| --- | --- | --- | --- |
| **SDK `item.run()` 硬绑定** | 消灭脱离题库的孤儿 Trace，逐题回查预期参考与报错节点 | 旧 `POST /dataset-run-items` 已废弃，需走 SDK/OTel | 统一封装执行器，失败样本原样留痕禁丢弃 |
| **确定性 `score_id` 幂等覆盖** | 队列重试或脚本重跑原地覆盖同一主键，杜绝重复计分 | 主键若漏拼 `run_id` 或版本号会误覆盖历史实验分 | 固定采用 `run_id:item_id:metric:ver` 命名 |
| **`v3/scores` 满额分母回读** | 拦截异步丢包与 `180/200` 假满分，确保存储真实可查 | ClickHouse 异步落盘有秒级延迟，立即查可能未齐 | 内置退避轮询，超时未齐一律锁死 `BLOCKED` |
| **最小六件脱敏证据包门禁** | 元数据、脱敏摘要、写响应、评分、回读与哈希完整可审 | 需归档脱敏文件，且单集均分不能证明模型全面更优 | CI 自动校验 `SHA256SUMS.txt` 并写明样本口径边界 |

---

## 五、工程收束

全季最后的验收红线：同一轮新 `run` 必须留齐 **`run-metadata.json`、`payload.redacted.json`、`write-response.json`、`score-records.redacted.json`、`readback.redacted.json` 以及 `claim-review.md + SHA256SUMS.txt`** 六件套；缺任何一件，结论就停在 `BLOCKED`。从首期单条病历到本期全量回读对账，第三季 21 期评测飞轮正式合龙。

 [← 上一篇

Taming Multi-Agent Sprawl: Spec-File Relay and a Zero-Plaintext SOPS + age Secret Vault](/posts/multi-agent-workbench-sops-vault/) [下一篇 →

Google Flow MCP 本机实测踩坑复盘：为什么修完 6 个 CDP 底层 Bug 后我还是停用了它？](/posts/google-flow-mcp-cdp-postmortem/)
