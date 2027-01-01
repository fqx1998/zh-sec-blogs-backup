---
title: 'Local-First AI Builder Stack: Zero-Popup Harnesses, Eval Contracts, and Dual-Site Publishing · BigTree'
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/local-first-ai-builder-toolchain
published_at: '2026-12-06'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: Why I split gengzongyuan.github.io and treeeval.github.io, and how gemini-folderbus, agent-eval-engineering-kit,
  and Langfuse v4 sidecars fit into one reproduci...
license: 版权归原作者所有
content_hash: sha256:383e4c49a23a3ab0a60db1421e291c3c6fe257950d840a140742d8eade31fb92
---

> **原文标题**：Local-First AI Builder Stack: Zero-Popup Harnesses, Eval Contracts, and Dual-Site Publishing · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/local-first-ai-builder-toolchain>
> **发布日期**：2026-12-06 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Local-First AI Builder Stack: Zero-Popup Harnesses, Eval Contracts, and Dual-Site Publishing

EN   DevTools  Published 2026-12-06 · 2 min read

#ai-builder#developer-tooling#eval-engineering#langfuse

As LLM-assisted coding and multi-agent workflows move from throwaway demos into daily engineering, two failure modes show up fast: **noisy developer ergonomics** (permission popups, ephemeral chat state, unisolated branches) and **subjective release decisions** (shipping prompt or tool-schema edits on vibes instead of auditable contracts).

This rebuilt personal site (`gengzongyuan.github.io`) serves as my English-first builder portfolio and bilingual (`EN` / `中文`) engineering log, pairing with [`treeeval.github.io`](https://treeeval.github.io/) where I publish deep-dive monographs dedicated strictly to AI agent evaluation and OpenTelemetry observability.

## 1. Three-Layer Daily Builder Loop

Rather than building one monolithic platform, my daily workflow relies on three composable open-source layers with strict boundaries:

| Layer | Repository | Core Responsibility |
| --- | --- | --- |
| **Workspace Harness** | [`gemini-folderbus`](https://github.com/gengzongyuan/gemini-folderbus) | Filesystem-as-IPC macOS harness driving `tmux`, isolated Git worktrees, AST/LSP diagnostics, and a Chrome MCP bridge without modal popups. |
| **CI Release Contracts** | [`agent-eval-engineering-kit`](https://github.com/gengzongyuan/agent-eval-engineering-kit) | Deterministic task contracts, four-state evaluation vouchers (`PASS`, `FAIL`, `UNSCORABLE`, `UNOBSERVED`), reusable GitHub CI gates, and streaming load tests. |
| **Observability & Calibration** | [`treeeval-workbench`](https://github.com/treeeval/treeeval-workbench) | Zero-fork sidecar on unmodified Langfuse OSS v4 for judge bias calibration, trace triage, and four-ledger release readiness. |

## 2. Filesystem-as-IPC Over Fragile Glue

In [`gemini-folderbus`](https://github.com/gengzongyuan/gemini-folderbus), every task executes inside an isolated Git worktree paired with a persistent `tmux` session. Instead of brittle clipboard scraping, structured command envelopes and exit receipts flow through deterministic workspace directories:

```bash
# Isolated worktree + deterministic verification gate before merge
git worktree add ../wt-feat-gate -b feat/eval-gate
pnpm --prefix ../wt-feat-gate run build
```

When an agent edits TypeScript or Python code, static AST/LSP checks and build-time leak guards run automatically before any artifact reaches a public branch.

## 3. Auditable Release Gates Over Raw Average Scores

A recurring trap in agent evaluation is collapsing missing telemetry and judge timeouts into the same denominator as genuine task failures. In [`agent-eval-engineering-kit`](https://github.com/gengzongyuan/agent-eval-engineering-kit) and [`treeeval-workbench`](https://github.com/treeeval/treeeval-workbench), online trace health and offline paired benchmarks keep separate denominators, and judge pass-rate estimates are calibrated against human-labeled golden slices using the Rogan-Gladen correction for sensitivity q1q_1q1​ and specificity q0q_0q0​:

θ^=clip[0,1] ⁣(p^+q0−1q1+q0−1)\hat{\theta} = \text{clip}_{[0, 1]}\!\left(\frac{\hat{p} + q_0 - 1}{q_1 + q_0 - 1}\right)θ^=clip[0,1]​(q1​+q0​−1p^​+q0​−1​)

Whenever q1+q0≤1q_1 + q_0 \le 1q1​+q0​≤1 or the `UNSCORABLE` voucher ratio breaches budget, the CI gate halts promotion instead of emitting a misleading green check.

## 4. Dual-Repository Static Publishing Architecture

This site itself follows the same local-first philosophy:

- **Zero runtime bloat**: Compiled statically with `Astro 5`, `Shiki`, `KaTeX`, and offline `Pagefind` search—no third-party analytics scripts or external font CDNs.
- **Physical draft & privacy isolation**: Authoring happens in a private source repository (`blog-source`), while `scripts/verify-no-draft-leak.mjs` inspects every generated file in `dist/` (HTML, RSS, Sitemap, `llms.txt`, and Pagefind chunks) before `github-actions[bot]` publishes static artifacts to `gengzongyuan.github.io`.

 [← Older

满分的局部求解器：为什么执行力越强的 Code Agent，越容易把你锁死在烂架构里？](/posts/code-agent-agenda-agency/) [Newer →

别再往 AGENTS.md 里塞教训了：拆解 3.3 GB Coding Agent 历史轨迹，用 16 道确定性门禁砍掉 98.2% 废话规则](/posts/stop-stuffing-agents-md-structural-gates-zh/)
