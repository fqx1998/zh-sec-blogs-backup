---
title: 离线实验跑完就手工合并？怎么用四道 CI 门禁锁死发版底线？ · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/four-ci-release-gates-for-llm-evals
published_at: '2026-11-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 不必每次提交都跑重型门禁的场景：个人分支早期的提示词草稿探索，或未触碰模型路由、系统提示词、检索切块与工具定义的纯静态文案微调。此类提交跑毫秒级确定性单测即可，避免频繁消耗裁判模型 Token。
license: 版权归原作者所有
content_hash: sha256:fad11846fad347c74370b9b21c1847d476fb8b2fdad5363ac6ea114d62bbd551
---

> **原文标题**：离线实验跑完就手工合并？怎么用四道 CI 门禁锁死发版底线？ · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/four-ci-release-gates-for-llm-evals>
> **发布日期**：2026-11-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 离线实验跑完就手工合并？怎么用四道 CI 门禁锁死发版底线？

中文   DevTools  发布于 2026-11-12 · 约 14 分钟阅读

#Langfuse实战#CI门禁#评测契约

---

## 一、适用边界：何时不必重装拦路，何时手工点 Merge 必踩大雷？

1. **不必每次提交都跑重型门禁的场景**：个人分支早期的提示词草稿探索，或未触碰模型路由、系统提示词、检索切块与工具定义的纯静态文案微调。此类提交跑毫秒级确定性单测即可，避免频繁消耗裁判模型 Token。
2. **严禁靠人眼盯截图手工合入的场景**：向受保护主干（`main`）发起合并请求，或准备把新提示词切向 `production` 标签的发版节点。死线压力下，只要允许“在 PR 评论区贴张实验绿图、扫一眼均值就点 Merge”，超时漏评与核心退化就会顺着假满分滑入线上。

---

## 二、朴素反模式 vs 四道脚本化 CI 门禁：八幕对决解剖

### 01｜手工合入惨案：评论区贴绿图，放走 20 道超时漏评题

高压排期下最隐蔽的发版事故常披着“满分外衣”：某次提示词改动导致输出变长，冻结集 `200` 题中有 `20` 道复杂难例评估超时（`score=null`），另有 `2` 道 `P0` 退款与禁忌护栏题倒退。提交者只截取剔除空值后的 `180/180 = 100%` 面板贴进 PR，审阅者顺手点合入，把未评盲区与红线故障推上生产。

### 02｜单点总闸：四道门禁扇入唯一 `ci-passed`，消灭矩阵改名幽灵绕过

若在 GitHub Branch Protection 直接勾选 `eval (gpt-4o-mini)` 等矩阵子任务名，一旦 YAML 改名为 `eval (qwen-plus-v2)`，旧检查便永久悬空，迫使管理员开 Bypass 或漏勾新任务，造成**幽灵绕过**。正解是在末端设立名字恒定的唯一汇总任务 **`ci-passed`**（声明 `if: always()`），让四道门禁单点扇入；分支保护只锁 `ci-passed`，上游任一任务出现 `failure`、`cancelled` 或 `skipped`，总闸立即返回 `exit 1`。

### 03｜脚本化硬断言：锁死冻结快照，按同 `run_id` 回读执行四维核验

Python SDK v5 已移除旧版 dataset helper，CI 须指定固定 `dataset_version` 跑实验，退出前调用 `force_flush()`，再按同 `run_id` 回读全部样本与 `Score` 执行四道断言：① **Gate 1（全集准确底线）**：去重实评数等于全集 `N` 且整体准确率达标；② **Gate 2（红线零回归）**：相对人工批准基线，`P0` 题与已通过题 `0` 新增回退；③ **Gate 3（延迟成本上限）**：`P95` 耗时与单次成本不超标；④ **Gate 4（合规脱敏）**：回读输出 `0` 明文 PII 外泄。

### 04｜四闸状态机推演：`182/200` 跳闸锁死对比 `200/200` 验真放行

将发版门禁建成确定性状态机：首轮 `Run A` 因限流仅评回 `182/200` 题，进入第一闸即触发分母残缺保护，跳入 `UNSCORABLE / BLOCKED`（`exit 2`）物理锁死合入键；修复超时重跑 `Run B`，跑满 `200/200` 且四道继电器全达标后，`ci-passed` 才点亮验收绿灯。

### 05｜分母幻觉解剖：为什么超时漏评绝不能算通过（`missing != pass`）？

超时漏评从非均匀随机分布——越是多步调用、长检索拼接的难例，越容易把裁判拖入空值。若脚本写成 `scores.dropna().mean()`，最难的 `20` 题一超时消失，剩余 `180` 道简单题立刻算出 `100%` 假满分。对齐官方 CI 政策，缺失样本、评估器空值、任务报错及重复 `item_id` 必须一律判 `UNSCORABLE` 阻断。

### 06｜诚实三态封条：严分 `PASS / FAIL / BLOCKED`，隔离媒体门与实验门

门禁须严分三种诚实状态：① **`PASS`（`exit 0`）**：凭据齐全、全集同号回读无误且四闸达标；② **`FAIL`（`exit 1`）**：证据齐全但指标破线或红线倒退；③ **`BLOCKED / UNSCORABLE`（`exit 2`）**：缺密钥、仅看 `/health 200`、仅贴截图或分母不足 `N`。同时严禁把交付媒体门通过当成 Langfuse 实验门通过。

### 07｜审计证据包：随单封存五维指纹，严防失败记录污染基线

每次 PR 验真后须将 `experiment-metadata.json`、`readback.redacted.json` 与 `SHA256SUMS.txt` 归档，锁死 `run_id`、冻结 `dataset_snapshot`、不可变 `prompt_version`、`git_sha` 及**人工批准的 `approved_baseline_run_id`**（严禁自动拉取上次失败运行作基线）。四闸归档齐备后，再将 Prompt 的 `production` 部署指针切向新版本。

### 08｜战情收口：焊死 `ci-passed` 发版底线，迎接 `LF-16` v4 迁移

本期唯一动作：**把四道脚本化评测门禁汇总进唯一必填总闸 `ci-passed`，分母不全或缺回读证据一律锁死 `BLOCKED`**。发版底线焊死后，面对 Langfuse 全面转向 v4 不可变单表 `observations` 与原生 OpenTelemetry，老代码怎么四步平滑迁移？下一篇专栏文章 拆解。

---

## 三、最小可复用代码：GitHub Actions `ci-passed` + Python 四闸断言

```yaml
# .github/workflows/langfuse-release-gate.yml
name: langfuse-eval-release-gate
on:
  pull_request:
    branches: [main]

jobs:
  eval-four-gates:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: pip install "langfuse>=5.0.0,<6.0.0"
      - name: Verify 4 Release Gates on Frozen Snapshot
        env:
          LANGFUSE_HOST: "https://langfuse.example.org"
          LANGFUSE_PUBLIC_KEY: ${{ secrets.LANGFUSE_PUBLIC_KEY }}
          LANGFUSE_SECRET_KEY: ${{ secrets.LANGFUSE_SECRET_KEY }}
          GIT_SHA: ${{ github.sha }}
        run: |
          python3 scripts/assert_release_gates.py \
            --dataset-version "2026-11-10T00:00:00Z" \
            --approved-baseline-run "run_base_approved_04" \
            --expected-total 200
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: gate-evidence-${{ github.sha }}
          path: gate_evidence/

  # Branch Protection 唯一绑定此名称，免疫矩阵改名幽灵绕过
  ci-passed:
    if: always()
    needs: [eval-four-gates]
    runs-on: ubuntu-24.04
    steps:
      - run: |
          test "${{ needs.eval-four-gates.result }}" = "success" || exit 1
```

```python
# scripts/assert_release_gates.py (0=PASS, 1=FAIL, 2=BLOCKED/UNSCORABLE)
import hashlib, json, os, re, sys
from pathlib import Path

PII_RE = re.compile(r"(1[3-9]\d{9}|Bearer\s+sk-[A-Za-z0-9._\-]+)")

def block(msg: str) -> None:
    print(f"[BLOCKED / UNSCORABLE] {msg}", file=sys.stderr)
    sys.exit(2)

def assert_four_gates(
    cand_rows: list[dict],
    approved_base_pass: set[str],
    p0_ids: set[str],
    expected_total: int = 200,
) -> dict:
    seen, scores, lats, costs, regressed, leaks = set(), [], [], [], [], []
    for r in cand_rows:
        cid = str(r.get("item_id") or "")
        if not cid or cid in seen:
            block(f"Duplicate or empty item_id: {cid!r}")
        seen.add(cid)
        if r.get("accuracy_score") is None or r.get("error"):
            block(f"Unscored item {cid} (missing != pass)")
        sc = float(r["accuracy_score"])
        scores.append(sc)
        lats.append(float(r.get("latency_ms", 0.0)))
        costs.append(float(r.get("cost_usd", 0.0)))
        if (cid in p0_ids or cid in approved_base_pass) and sc < 1.0:
            regressed.append(cid)
        if PII_RE.search(str(r.get("redacted_output", ""))):
            leaks.append(cid)

    if len(seen) != expected_total:
        block(f"Denominator mismatch: {len(seen)} != {expected_total}")

    lats.sort()
    p95 = lats[max(0, int(0.95 * len(lats)) - 1)]
    acc = sum(scores) / expected_total
    avg_cost = sum(costs) / expected_total
    errs = []
    if acc < 0.92:
        errs.append(f"Gate1 acc={acc:.3f}<0.92")
    if regressed:
        errs.append(f"Gate2 p0_regress={regressed[:5]}")
    if p95 > 2000.0 or avg_cost > 0.015:
        errs.append(f"Gate3 p95={p95:.0f}ms cost=${avg_cost:.4f}")
    if leaks:
        errs.append(f"Gate4 pii_leaks={leaks[:5]}")
    if errs:
        print("[FAIL / REGRESSION]", "; ".join(errs), file=sys.stderr)
        sys.exit(1)
    return {"scored": len(seen), "acc": round(acc, 4), "p95_ms": p95}

if __name__ == "__main__":
    if not (os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY")):
        block("Missing protected credentials; refusing to fake PASS.")
    out = Path("gate_evidence")
    out.mkdir(exist_ok=True)
    blob = json.dumps({"git_sha": os.getenv("GIT_SHA", "dev"), "schema": "v1"}, indent=2).encode()
    (out / "experiment-metadata.json").write_bytes(blob)
    (out / "SHA256SUMS.txt").write_text(f"{hashlib.sha256(blob).hexdigest()}  experiment-metadata.json\n")
    block("No live run_id readback supplied in template mode; holding BLOCKED.")
```

---

## 四、双面成本与失效边界账本

| 门禁工程维度 | 生产防线收益 | 隐性工程代价与失效边界（必须设防） |
| --- | --- | --- |
| **Gate 1 · 全集分母与准确度** | 拦截超时空值与重号造假，消灭 `180/180` 幸存者偏差 | **裁判限流抖动**：并发过高易致超时判 `UNSCORABLE`，须配退避重试且绝不抹分母。 |
| **Gate 2 · `P0` 红线零回退** | 防止均值上涨掩盖必过题倒退，守住业务红线不退步 | **基线污染风险**：禁取“最新失败运行”作基线，须绑定人工审批 `approved_baseline_run_id`。 |
| **Gate 3 & 4 · 延迟成本与合规** | 发版前阻断慢输出账单暴涨与敏感明文外泄 | **离线分布盲区**：冻结集无法穷尽线上新问法，放行后仍须叠加线上抽样评分。 |
| **唯一总闸 `ci-passed` 与证据包** | 免疫矩阵改名绕过，随单封存快照与 SHA 支持秒级回滚 | **假绿灯诱惑**：探针 `200`、截图或媒体门通过均不代表实验放行，缺同号回读必锁 `BLOCKED`。 |

---

## 五、工程收束

守住发版底线靠的不是 PR 评论区的截图自觉，而是**冻结测试集分母、四道脚本硬断言、唯一必填总闸 `ci-passed` 与缺证即锁 `BLOCKED` 的诚实铁律**。下一篇专栏文章：Langfuse 全面转向 v4 不可变单表 `observations` 与 OpenTelemetry，老代码怎么四步平滑迁移？

评测不是排名，是决策证据。

 [← 上一篇

随手升级了一个包，为什么线上追踪静默断链还不报错？Langfuse v4 四层版本锁死实战](/posts/otel-sdk-four-layer-version-pinning/) [下一篇 →

Langfuse 全面转向 v4 与 OpenTelemetry，老代码怎么平滑迁移？](/posts/langfuse-v4-opentelemetry-migration-guide/)
