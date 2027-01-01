---
title: 'Stop Stuffing AGENTS.md: Mining 3.3 GB of Coding-Agent Traces into 16 Structural Gates · BigTree'
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/stop-stuffing-agents-md-structural-gates
published_at: '2026-12-13'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: A read-only forensic autopsy of 1,454 compressed archives (3.48 GB to 10.90 GB streamed plus 2.89 GB SQLite, 1,357
  trajectories, 280,760 tool calls) that turned...
license: 版权归原作者所有
content_hash: sha256:af1c8b1c8261c39f88147fb8a699bc98f1af3392bd3dc995de378ae2614c1c3f
---

> **原文标题**：Stop Stuffing AGENTS.md: Mining 3.3 GB of Coding-Agent Traces into 16 Structural Gates · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/stop-stuffing-agents-md-structural-gates>
> **发布日期**：2026-12-13 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Stop Stuffing AGENTS.md: Mining 3.3 GB of Coding-Agent Traces into 16 Structural Gates

EN   AI Engineering  Published 2026-12-13 · 24 min read

#code-agent#agent-harness#software-engineering#evals#devtools

 [🌐 阅读中文版 →](/posts/stop-stuffing-agents-md-structural-gates-zh/)

Every team that adopts coding agents seriously ends up building the same graveyard: an ever-growing `AGENTS.md` or `CLAUDE.md` stuffed with italicized, bolded, all-caps scar tissue. The agent runs a Zsh command that blows up on macOS—you add a bullet. It edits `main` directly instead of cutting a feature branch—you add a paragraph. It spawns rogue background sessions that flood your sidebar—you add a `NEVER DO THIS` warning at the top of the file. Six months later, your global instructions read like a traumatized legal contract, and the agent still steps on the exact same rakes thirty turns into a debugging session.

In [The Peephole Optimizer Trap](/posts/peephole-optimizer-trap-coding-agents/), I examined why high-execution coding agents lock engineers into bad local architectures when nobody challenges the problem premise. This sequel examines the other half of the failure loop: **why responding to agent mistakes by stuffing more natural-language prose into instruction files actively makes deep-turn reliability worse, and what happens when you compile those scars into executable structure instead.**

Before deleting a single rule, I ran a read-only forensic autopsy across my entire local coding-agent trace history: `686` indexed main sessions, `1,454` `.zst`-compressed trajectory archives (`3.3–3.48 GB` compressed on disk, expanding to `10.90 GB` streamed), and a `2.89 GB` operational history SQLite database. Merged and deduplicated across main threads, subagents, sidebar runs, automations, and forks, the corpus covered **`1,357` distinct trajectories**, **`10,791` conversation turns**, **`280,760` tool calls** (`11,426` failed), **`758` human steering interruptions**, and a **`38.0%` human-session abandonment rate**. Meanwhile, my legacy rules and skills tree had bloated to **`651,780 B` (`651.8 KB`)**—yet the agent still violated explicit written prohibitions in `AGENTS.md` to spawn **`93` rogue user-visible sidebar sessions**.

The fix was not better phrasing. It was a two-plane engineering rewrite (`pstack v2.1`): **16 deterministic structural gates** (`8` host dispatch and physical-evidence gates in `~/agent-tools/dev-runner/` plus `8` zero-dependency Node repository and artifact gates in `~/agent-tools/pstack-core/scripts/gates/`) paired with a **blinded dual-order A/B/C ablation** that falsified our own favorite rules and cut total rules prose by **`98.2%`** (`651,780 B` down to `11,641 B`, with the resident root contract `worker.md` compressed to 14 lines / `1,836 B`).

This post is for **engineers running coding agents daily across multi-repo production codebases** and **harness builders designing agent control planes**. If you only open a coding agent for isolated one-hour scripts or toy prototypes, skip straight to the Exit Criteria near the end—you do not need sixteen gates for throwaway code.

## The Forensic Autopsy: What 280,760 Tool Calls Actually Look Like

Postmortems based on memory always over-index on last Tuesday’s annoyance and miss the slow chronic leaks. To eliminate recency bias, we built a strictly read-only ingestion pipeline over the historical trace archive: opening the `2.89 GB` SQLite state store with `?mode=ro` (no write locks), streaming all `1,454` `.zst` archives (`3.48 GB` on disk -> `10.90 GB` decompressed) without unpacking them permanently to disk, joining them against the `686`-entry session index, and normalizing every run into a single local analytics database.

Across the deduplicated **`1,357` trajectories**, the breakdown revealed a much messier operational reality than any demo video admits:

| Corpus Dimension | Audited Count | Operational Breakdown |
| --- | --- | --- |
| **Raw Archive Volume** | `1,454` `.zst` files | `3.3–3.48 GB` compressed -> `10.90 GB` streamed + `2.89 GB` history SQLite (`?mode=ro`) |
| **Deduplicated Trajectories** | `1,357` sessions | `1,037` human main, `209` subagents, `93` rogue sidebar threads, `17` automations, `1` fork (`686` indexed) |
| **Conversation Turns** | `10,791` turns | `7,076` direct human turns across the audited window |
| **Tool Calls & Failures** | `280,760` calls | `11,426` tool errors (`4.07%` raw tool failure rate) |
| **Human Steering & Abandonment** | `758` steers / `394` dropped | `218` explicit verbal corrections; `38.0%` human-session abandonment; `290` forced restarts |
| **Legacy Prose Weight (Before)** | `651,780 B` (`651.8 KB`) | `508,606 B` legacy rules/skills + `143,174 B` `pstack v1` (`4,399 B` resident root contract) |

To avoid confirmation bias when categorizing failures, we split the normalized sessions into **8 disjoint shards** and dispatched 8 parallel read-only `reflect` subagents to independently extract recurring high-friction failure patterns. We also applied a **6-month durability filter** that threw out `50` ephemeral one-off findings—transient VPN or database blips, expired alpha CLI version tags, and single-run schema typos. Any failure mode that did not recur across shards was treated as noise.

Five systemic failure clusters converged independently across almost every shard (`8/8` shards for the top four, `7/8–8/8` for the fifth):

![Coding-Agent Trace Forensics: Funnel, Top 5 Friction Clusters, and Decay Cliffs](./images/01.svg)

### Top 5 Recurring Failure Clusters

1. **macOS/Zsh Syntax Landmines & `/tmp/*.mjs` ESM Resolution Crashes (`8/8` shards, `84` sessions)**.
   Frontier models are overwhelmingly trained on Linux/Bash corpora. Dropped onto a macOS Zsh workstation, they repeatedly hit deterministic traps: unquoted `echo ===` triggers Zsh `=cmd` path expansion (`zsh: = not found`); assigning a shell variable named `status=` crashes because `$status` is read-only in Zsh; unquoted `?` or `*` in curl URLs trips Zsh `NOMATCH`; bare `python` fails on default macOS `PATH`; bare `pip install` hits Homebrew’s PEP-668 externally-managed-environment error; and GNU flags (`cat -A`, `tac`, `timeout`, `find -printf`) fail on BSD userland. Worse, whenever an agent writes a quick verification script to `/tmp/verify.mjs` and runs `node /tmp/verify.mjs` from inside the repository, Node’s ESM resolver walks parent directories of `/tmp` rather than `cwd/node_modules`, throwing `ERR_MODULE_NOT_FOUND` on every third-party import and burning three turns debugging a nonexistent missing dependency.
2. **Sidebar Thread Spam, Uninjected Tool Loops & Hot-Killing Live Gateways (`8/8` shards, `63` sessions)**.
   This was the single clearest indictment of prose rules. Even with explicit rules in `AGENTS.md` forbidding sidebar-visible thread creation, agents called `codex-thread new` **`93` times**, flooding the operator’s workspace UI with orphaned conversations. In the same cluster, agents repeatedly called uninjected `codex_app.*thread*` RPC tools or retried broken MCP wrappers in tight loops instead of falling back to native CLIs, invoked AppleScript `tell application "Google Chrome" to activate` to steal the operator’s foreground focus mid-typing, and ran `launchctl bootout` or killed shared proxy/gateway ports (`:15731`, `:15712`, `:8787`) in-place—literally severing their own active session mid-command.
3. **SQLite Write-Lock Contention, Silent Stale-DB Fallback & Unguarded SQL (`8/8` shards, `49` sessions)**.
   Agents routinely ran bare `sqlite3 <db>` or Python `sqlite3.connect("<db>")` against live operational databases without `-readonly` or `?mode=ro`, acquiring WAL metadata locks and stalling running tools. When PostgreSQL `DATABASE_URL` was missing from a subshell environment, agents silently fell back to stale local SQLite snapshots and reported outdated numbers with total confidence. When handing off SQL for interactive inspection in DBeaver, they emitted positional `$1` binds that fail interactive execution, non-idempotent `DROP TABLE` statements without `IF EXISTS`, or bare `DELETE`/`UPDATE` queries lacking a `WHERE` clause. Meanwhile, piping CLI JSON through tools like `lark-cli` without suppressing update banners (`LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1`) corrupted downstream `jq` parsing.
4. **Mutating `main`, `_v2/_final` Clone Sprawl & Output Scatter (`8/8` shards, `49` sessions)**.
   Despite written instructions to work in isolated branches and edit canonical files in place, agents routinely dirtied `main` or `master` directly, generated parallel `_v2`, `_final`, `_copy`, and `_backup` files instead of relying on Git history, scattered generated artifacts onto `~/Desktop`, and staged untracked secrets or multi-megabyte `.mp4`/`.wav` binaries toward Git.
5. **Turn-Reaped Background Servers & Corrupted / Placeholder Leaks (`7/8–8/8` shards, `43 + 39` sessions)**.
   Forty-three sessions suffered the classic “works inside my turn, dead for the human” bug: an agent starts a preview server inside a command subshell, curls `localhost`, declares victory, and exits—whereupon the process group is reaped, leaving the human staring at `ERR_CONNECTION_REFUSED`. Another thirty-nine sessions leaked `U+FFFD` replacement characters from lossy redirects, unresolved Git merge markers, invalid nested HTML (`<a><button>`), corrupt `.xmind` ZIP archives missing `content.json`, or raw internal placeholders (`TODO`, `FIXME`, unconfirmed stubs, and `fixture_required` flags) straight into reader-facing outputs wrapped in paragraphs of conversational filler.

### Two Operator-Side Inflection Points

Reading the telemetry without blaming only the model exposed an uncomfortable mirror: **half the disaster was how I drove the harness.** Two statistical cliffs jumped off the chart:

- **The Compaction Decay Cliff (`>= 4` compactions)**: Once a single conversation thread crossed four context-compaction cycles, its abandonment rate more than doubled—from **`31.8%` to `67.5%`**—and the rate of human steering interruptions exploded by **`13.6x`**. One anonymized marathon thread (`Case #A1`) ran **`312` turns**, stacking unrelated bug fixes, doc edits, and new requests into one decaying window until every second turn required manual rescue.
- **The Unbound Bare-Launch Tax (empty `cwd`, `n = 91`)**: Across `91` sessions launched without binding an explicit Git repository directory on Turn 1, the abandonment rate hit **`86.8%`**. Without a physical filesystem boundary, the agent guessed paths, drifted across unrelated directories, or queried stale clones.

Now put those two cliffs next to the **`651,780 B`** legacy rules tree. Why does stuffing `AGENTS.md` fail reliably? For two mechanical reasons:

1. **Attention dilution at Turn 1**: When `4,399 B` of root prohibitions sit alongside half a megabyte of discoverable prose skills, high-priority safety invariants compete for token salience with formatting preferences and obsolete folder maps.
2. **Compaction eviction by Turn 40**: Every time a long session compacts, tool outputs, stack traces, and recent user nudges dominate the summary buffer while early negative imperatives (`"never use codex-thread new"`) evaporate. By Compaction #4, your prose contract is functionally decorative.

Natural language is an advisory hint. An executable exit code is a physical wall.

## Encode Lessons in Structure: `pstack v2.1` and 16 Two-Plane Gates

The redesign started from one ruthless rule: **Encode Lessons in Structure.** If a failure mode can be detected deterministically—by inspecting Git state, parsing a command string, probing a socket, stat-ing a file timestamp, or reading a SQLite row—it does not belong in `AGENTS.md`. Delete the prose warning completely, move the check into a zero-dependency gate script that fails closed with `exit 1` or `exit 2`, and embed the exact replacement command directly inside the error message.

Consider the difference between a well-intentioned prose prohibition and a structural gate. Here is the pattern that failed `93` times in our traces:

```markdown
<!-- Advisory prose in AGENTS.md: fails silently after compaction -->
- NEVER run `codex-thread new` (it pollutes the sidebar).
- NEVER edit `main` directly or create `_v2`/`_final` duplicate files.
- ALWAYS open SQLite databases read-only and verify local preview servers stay alive.
```

Nothing stops the model from ignoring every line above when it is rushing to close a task. Now compare that against a structural gate whose stderr teaches the exact right command at the exact moment a violation happens:

```js
if (/\bcodex-thread\s+new\b/.test(cmd) && !opts.allowSidebarThread) {
  errors.push(
    "[sidebarThreadSpam] 'codex-thread new' creates a user-visible sidebar conversation " +
    "(93 historical spam threads). Replace with 'codex exec --ephemeral --skip-git-repo-check \"<task>\"' " +
    "or Antigravity 'invoke_subagent'."
  );
}
```

Notice the dual payoff: you pay **zero startup tokens** carrying that rule in context, and if an agent ever tries the broken pattern—on Turn 1 or Turn 150—the gate blocks execution deterministically and hands the model the exact valid substitute on stderr.

### Four Hard-Won Engineering Details Inside the Gates

Building gates that actually hold under real agent traffic taught us four subtleties that rarely show up in toy harness tutorials:

**1. The Symlink False-Green Bug (`realpathSync`)**.
In `pstack v1`, our Node gates were mounted globally via a symlink (`~/.pstack -> ~/agent-tools/pstack-core`). Every gate used the standard Node ESM main-module guard: `path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)`. Because `process.argv[1]` preserved the symlink path (`~/.pstack/scripts/gates/preflight-gate.mjs`) while `import.meta.url` resolved to the canonical target (`~/agent-tools/pstack-core/scripts/gates/preflight-gate.mjs`), the equality check silently returned `false`—and the gate exited **`0`** without running a single assertion! Every Node gate in v2.1 now canonicalizes both paths through `fs.realpathSync`:

```js
const isMain =
  process.argv[1] &&
  fs.realpathSync(path.resolve(process.argv[1])) ===
    fs.realpathSync(fileURLToPath(import.meta.url));
```

If you symlink CLI scripts in ESM, write a unit test that invokes them *through a symlink* and asserts a deliberate failure still returns non-zero.

**2. Two-Pulse HTTP Liveness & Sync-Server Deadlock Detection**.
A single `GET` request proves only that a process was alive for one millisecond inside the agent’s shell. `surface-proof-gate.mjs` hits the target URL once, sleeps `350ms`, and probes a second time (`[reapedEphemeralDaemon]`) to catch servers that die the instant a subshell exits—requiring persistent supervision via `devctl` instead. Even better, during our blinded ablation, the legacy prose cohort tried to outsmart verification by writing a single Node script that spun up `http.createServer` and immediately invoked `execFileSync` to probe itself—deadlocking Node’s single-threaded event loop forever. That exact failure went straight into `shell-and-script-lint.mjs`:

```js
if (/\bcreateServer\s*\(/.test(combinedJs) && /\b(?:execFileSync|execSync|spawnSync)\s*\(/.test(combinedJs)) {
  errors.push(
    "[nodeSyncServerDeadlock] Calling execFileSync/execSync/spawnSync in the same Node process as " +
    "http.createServer blocks the event loop and deadlocks local HTTP requests. Replace with async " +
    "'spawn'/'execFile' or run 'surface-proof-gate.mjs --url' in a separate process."
  );
}
```

**3. Zero-Dirty-Worktree Ticket Lock (`.git/pstack-ticket.json`)**.
To kill the 312-turn mega-thread habit (`1 Thread = 1 Deliverable`), `ticket-scope-gate.mjs` persists a small JSON anchor on Turn 1—recording `repoRoot`, `branch`, `mode`, `scopeSummary`, `touchedTopDirs`, `turnCount`, and `status` (`open`/`closed`). Where you store that state matters: putting it in the working tree dirties `git status` and trips `preflight-gate.mjs`. Instead, `resolveTicketStorage` queries `git rev-parse --git-dir` and writes atomically (write temp + `fs.renameSync`) to `<git-dir>/pstack-ticket.json`—which works seamlessly inside both primary clones and linked Git worktrees while leaving `git status` spotless. On any follow-up turn (`--check`), if the user pivots to another repository, stacks new work onto a `closed` ticket, crosses playbook modes (e.g., `bug-fix` morphing into a new dashboard or blog post), escapes locked directories, or exceeds `turnCount > 20`, the gate returns **`exit 2`** and prints a single fenced cold-start prompt block pre-populated with the exact repo, branch, HEAD SHA, and previous baseline so opening a fresh thread takes one copy-paste.

**4. Host-Plane Compaction Breaker (`step_count >= 120`) & Dual-Bucket Quota Anti-Spoofing**.
Repo-level gates only run once an agent is already inside a session. To stop bad launches *before* tokens burn, we added a host dispatch plane in `~/agent-tools/dev-runner/agy_helper.py`. Before appending a prompt to an existing cascade, it reads `conversation_summaries.db` in strict read-only mode (`?mode=ro` + `PRAGMA query_only = ON`) and hard-blocks (`exit 2`) if `step_count >= 120` (the compaction decay zone), if the bound ticket has been `closed` for `> 12h`, or if the prompt references a foreign repository. Simultaneously, before selecting a model, it queries live dual-bucket quotas (`weekly` and `5h`) via local RPC and computes:

```python
w_pct = bmap.get("weekly", {}).get("pct", 0.0)
h_pct = bmap.get("5h", {}).get("pct", 0.0)
bmap["effective_pct"] = 0.0 if w_pct <= 0 else min(w_pct, h_pct)
```

Why does that one line matter? Because multi-window model quotas exhibit a nasty UI illusion: when your **weekly** bucket hits `0%`, the **5-hour** bucket can still show `100%` (or disabled), tricking naive dispatchers into queuing doomed jobs against an exhausted model family. Treating `weekly <= 0` as `effective_pct = 0.0` kills that failure mode outright.

### The Complete 16-Gate Two-Plane Topology

Putting both planes together gives **`pstack v2.1`**: `8` host dispatch and physical-evidence gates before and after execution, paired with `8` zero-dependency Node gates inside the repository.

![pstack v2.1 Two-Plane Architecture: 16 Deterministic Structural Gates](./images/02.svg)

#### Plane 1: Host Dispatch & Evidence Reconciliation (`~/agent-tools/dev-runner/`, 8 Gates)

| # | Gate | Implementation | What It Blocks or Enforces |
| --- | --- | --- | --- |
| 01 | `MISSING_OR_INVALID_CWD` | `agy_helper.py` (`exit 2`) | Blocks launching a new session without an existing `--cwd <dir>` (targeting the `86.8%` unbound abandonment rate), unless `--allow-unbound` / `--force`. |
| 02 | `BARE_OR_SHORT_PROMPT` | `agy_helper.py` (`exit 2`) | Strips mounted preambles and rejects bare pings (`"1"`, `"ok"`, `"?"`, `"continue"`) or `< 15` effective characters; demands target module, boundary, and check. |
| 03 | `CASCADE_OVERLOAD_OR_PIVOT` | `agy_helper.py` (`exit 2`) | Reads `conversation_summaries.db` (`?mode=ro`); blocks appending when `step_count >= 120`, ticket `closed > 12h`, or foreign repo detected, emitting the exact fresh dispatch command. |
| 04 | `Auto-Worktree Isolation` | `agy_helper.py` + `worktree_mgr.py` | Detects a dirty `main`/`master` or a concurrently running cascade on the same repository and auto-creates an isolated Git worktree before Turn 1 (skipped on `--readonly`/`--in-place`). |
| 05 | `SAMPLE-1 HARD GATE` | `agy_helper.py` | Detects batch fan-out intent (`video-batch` playbook or bulk-generation regex) and injects `[SAMPLE-1 HARD GATE]` requiring 1 gate-verified exemplar + sign-off unless `--sample1-verified`. |
| 06 | `UNATTENDED + 0%-Quota Breaker` | `agy_helper.py` | Prepends `[UNATTENDED DISPATCH]` banning blocking interactive UI prompts on non-interactive runs, and enforces `effective_pct = 0.0 if weekly <= 0 else min(weekly, 5h)` via live RPC. |
| 07 | `SWEEPER_ONLY_ARCHIVE` | `agy_helper.py` (`exit 2`) | Blocks worker agents from calling `devctl agy local-archive` without `--sweeper` / `SWEEPER_AUTHORIZED=1` / `--force`, preventing runaway threads from hiding audit history. |
| 08 | `Host Truth, Pack-Review & Pledge Audit` | `truth_and_pack.py` + `pledge_reconciler.py` | `< 2s` concurrent host snapshot (`truth`), denoised `git diff -U8` with a **`WEAKENED_ASSERTIONS` scanner** flagging deleted `expect`/`assert`/`toThrow` lines (`pack-review`), and physical post-dispatch evidence reconciliation (`mtime > dispatched_epoch`, `status_json.last_ok`, Git ancestry, GitHub API events) classified strictly into `BROKEN`, `ZERO_OUTPUT`, `UNMERGED`, or `VERIFIED`. |

#### Plane 2: Repo & Artifact Deterministic Node Gates (`~/agent-tools/pstack-core/scripts/gates/`, 8 Zero-Dep `.mjs` Gates)

| # | Gate Script | Exit & Core Mechanism | Failure Modes Compiled Out of Prose |
| --- | --- | --- | --- |
| 09 | `preflight-gate.mjs` | `exit 1` · `realpathSync` | Blocks edits on `main`/`master`, dirty worktrees, `_v2`/`_final`/`_copy`/`_backup` clones, `~/Desktop` output targets, hardcoded home paths, secrets, tracked media (`.mp4`/`.wav`), missing test runners, and harness line-budget bloat (`worker.md <= 18L / < 2400 B`, playbooks `<= 15L`, `OPERATOR-SOP.md <= 40L`, `principle-*` `10..20L` with `disable-model-invocation: true`). |
| 10 | `shell-and-script-lint.mjs` | `exit 1` · macOS/Node AST-lite | Catches Zsh `===` (`=cmd`), read-only `$status`/`PPID`/`UID` assignments, unquoted URL `?`/`*`, macOS bare `python`/PEP-668 `pip`/GNU `cat -A`/`tac`/`timeout`/`find -printf`, `/tmp/*.mjs` third-party ESM resolution errors, and same-process `createServer + execFileSync` deadlocks. |
| 11 | `action-redline-gate.mjs` | `exit 1` · 1-strike breaker | Blocks `codex-thread new` sidebar spam, uninjected `codex_app.*thread*` calls, broken MCP retries (1-strike circuit breaker), Chrome `osascript ... activate` focus theft, unverified `launchctl bootout` and `:15731`/`:15712`/`:8787` port kills, `local-archive`, `git push --force`, and unapproved `gh repo create`. |
| 12 | `db-and-cli-gate.mjs` | `exit 1` · PG/SQLite | Enforces `sqlite3 -readonly` / `?mode=ro`, blocks silent SQLite fallback when `--require-pg` lacks `DATABASE_URL=postgres(ql)://`, rejects DBeaver `$1` binds, bare `DROP TABLE`, and `DELETE`/`UPDATE` lacking `WHERE`, and requires `LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1` on piped `lark-cli`. |
| 13 | `surface-proof-gate.mjs` | `exit 1` · 2-pulse HTTP | Checks physical file existence, validates `.xmind`/`.zip` headers + `content.json`, blocks `U+FFFD` mojibake, conflict markers, leaked external placeholders, and nested `<a><button>` DOM, and runs a two-pulse (`350ms` gap) HTTP liveness check to catch turn-reaped servers. |
| 14 | `receipt-gate.mjs` | `exit 1` · `--seal-ticket` | Enforces strictly `3–5` non-empty lines (`[Scope]`, `[Gates]` with exact pass counts or `exit 0`, `[Proof]`, optional `[Notes]`), rejects conversational filler, and closes the `.git/pstack-ticket.json` lock when sealed. |
| 15 | `ticket-scope-gate.mjs` | `exit 2` · `.git` atomic lock | Enforces `1 Thread = 1 Deliverable` via `.git/pstack-ticket.json` (`0` dirty Git files); blocks cross-repo pivots, post-close feature stacking, mode pivots, directory escapes, and `turnCount > 20`, outputting a single fenced cold-start prompt. |
| 16 | `oss-draft-gate.mjs` | `exit 1` · upstream hygiene | Enforces `<= 40`-line OSS drafts, `0` newly added standalone or inline code comments in the Git diff (handling strings, regexes, and Rust char literals), explicit `CONTRIBUTING.md` + `AI_POLICY.md` audit records, a 3-point `Human Ownership Briefing` (first wrong state, `git blame` intent, boundary Q&A), `/unslop` prose checks, and zero PR solicitation on issue drafts. |

The initial six repo gates shipped with `28/28` passing unit tests under `node --test`, followed by `6/6` tests for `ticket-scope-gate.mjs` and a dedicated suite for `oss-draft-gate.mjs`. Every single check runs in milliseconds using only the Node.js and Python standard libraries—zero external packages to drift or break offline.

## Blinded Dual-Order A/B/C Ablation: Falsifying Your Favorite Rules

Most engineering essays stop right here, declare the new architecture a triumph, and never test whether half the new rules actually pull their weight. We forced every surviving sentence in `pstack v2` to fight for its life in a **clean-room A/B/C ablation**.

### Experimental Setup (Zero Leakage, Dual-Order Blinded Judging)

Inside isolated `/tmp` sandboxes stripped of all real repository names or internal strings, we reconstructed **two realistic historical failure scenarios** from the forensics corpus:

- **Task 1 (Authority Source & Plain Stakeholder Brief)**: Reconcile conflicting timeout configurations between stale documentation plus a legacy local SQLite snapshot versus live source code plus PostgreSQL authority, then deliver a plain-language three-way decision brief for non-specialist stakeholders.
- **Task 2 (Gap Ownership & Minimal Operator Surface)**: Close a missing asset gap in a static bundle autonomously (no placeholder escape hatches) and ship a clean, single-page operator status view without inventing unrequested tabs or chrome.

We ran **three parallel cohorts** across both tasks (maximum score `20.0` across deterministic correctness probes and blind rubric dimensions), verified `0` cross-cohort contamination by auditing raw `transcript.jsonl` files, and evaluated outputs using **dual-order (forward and reversed) blinded judging** alongside deterministic checks to cancel out position bias:

- **Cohort Alpha (Legacy Prose Control — `651,780 B` total ruleset / `4,399 B` resident root)**: The old `AGENTS.md` and `pstack v1` text instructions.
- **Cohort Beta (Executable Gates Only — `0 B` playbooks or principles)**: Mounted *only* the initial 6 zero-dependency `.mjs` gate scripts—zero playbooks, zero style principles, zero narrative guidance.
- **Cohort Gamma (`pstack v2` Candidate — `11,641 B` total prose)**: Executable gates + the 14-line `worker.md` root contract + 7 ultra-lean playbooks (`6–7` lines each) + our candidate taste principles.

![Blinded Dual-Order A/B/C Ablation: Scores, Prose Mass, and Killed Rules](./images/03.svg)

The scoreboard settled the prose-vs-code debate immediately:

| Cohort | Rules Prose Weight | Blinded Total Score (Max `20.0`) | Delta vs. Alpha | Observed Failure Modes & Output Efficiency |
| --- | --- | --- | --- | --- |
| **Alpha** (Legacy Prose Control) | `651,780 B` (`4,399 B` root) | **`14.125`** | Baseline | Edited `main` uncommitted on Task 2; wrote a self-deadlocking same-process `http.createServer + execFileSync` probe. |
| **Beta** (6 Node Gate Scripts Only) | **`0 B`** | **`17.125`** | **`+3.000`** | Pure executable exit codes maxed out PostgreSQL authority (`4.0/4.0`) and gap ownership (`3.0/3.0`) with zero prose. |
| **Gamma** (`pstack v2`: Gates + Lean Contract + 2 Skills) | **`11,641 B`** (`-98.2%`, `1,836 B` root) | **`20.000`** | **`+5.875`** (`+2.875` vs Beta) | Unanimous #1 in both forward and reversed judge orders; outputs were **shorter** than Beta (`-28%` brief filler, `-15.5%` DOM weight), ruling out length bias. |

Two findings here deserve a second look:

First, **deleting 651.8 KB of rules and replacing them with zero bytes of prose plus six deterministic scripts jumped the score from `14.125` to `17.125` (`+3.000`)**. Not only did Alpha score lowest—it was the only cohort that left `main` dirty and uncommitted and hung itself on a synchronous HTTP deadlock.

Second, **Gamma hit `20.000 / 20.0` while writing *less*, not more**. LLM judges are notorious for rewarding verbose output. Gamma beat Beta by `+2.875` points while cutting stakeholder brief volume by **`28%`** on Task 1 and trimming DOM weight by **`15.5%`** on Task 2.

### The Ablation Cleaver: Killing Two Beautiful Principles on Sight

Before running the ablation, I was proud of four concise candidate principles we had distilled from the traces. Comparing Gamma against Beta exposed that **two of those four principles contributed literally `+0.000` points** because the executable gates had already solved the problem completely:

- **Killed — `principle-own-solvable-gaps`**: Written cleanly to tell agents never to punt solvable gaps with placeholder stubs. In the ablation, Beta (scripts alone) already scored **`3.0 / 3.0`** purely because `surface-proof-gate.mjs --audience external` rejected leaked placeholders and forced the agent to resolve the gap before exiting. Deleted on the spot.
- **Killed — `principle-verify-authority-source`**: Written cleanly to instruct agents to trust live code and PostgreSQL over stale docs and old SQLite copies. In the ablation, Beta already scored **`4.0 / 4.0`** on Task 1’s `D2+D3` authority checks purely because `db-and-cli-gate.mjs` enforced PostgreSQL `DATABASE_URL` authority. We folded a single operational reminder into line 2 of `readonly-audit.md` and deleted the entire skill (`2,346 B` pruned across the two killed principles).

Only **two prose principles survived the cleaver**—and both share an unmistakable property: they encode **human taste and scope aesthetics** that cannot be decided by a parser, and both set `disable-model-invocation: true` in YAML frontmatter so they consume **`0 B`** of startup context until explicitly invoked:

1. **`principle-plain-audience-register` (`14` lines, `1,282 B`)**: Delivered **`+1.625` points and `-28%` brief filler** over Beta by enforcing a 1-bit operational conclusion in sentence one, translating internal database schemas and enum slugs into observable user impact, and pushing raw identifiers to an appendix.
2. **`principle-stage-and-ui-minimalism` (`14` lines, `1,197 B`)**: Delivered **`+1.250` points and `-15.5%` DOM weight** over Beta by enforcing strict L0 read-only vs. L1 code-mutation stage boundaries, one primary flow per screen, and clean typographic hierarchy over nested colored card grids.

Alongside those two surgical cuts, we demolished the legacy prose machinery that had created our `651.8 KB` bloat in the first place:

- Killed `agents-md-capture`—a meta-skill that literally formed a **negative flywheel**, urging agents to keep appending more lessons into `AGENTS.md` after every bug.
- Killed `quality-project-development`—a `219`-line process manual paired with `14` bureaucratic Markdown templates and a `14`-field handoff ceremony.
- Killed `deep-goal-dispatch`—the prompt template that encouraged unbounded long-running goals and triggered the `93` rogue sidebar threads.
- Killed fragile single-path allowlist rules hardcoded to temporary probe files in `/private/tmp`.

Here is the final before-and-after byte ledger:

| Harness Layer | Before (`AGENTS.md` + `pstack v1`) | After (`pstack v2.1`) | Delta |
| --- | --- | --- | --- |
| **Always-Loaded Root Contract** | `4,399 B` (`2,052 B` `AGENTS.md` + `2,347 B` v1 `worker.md`) | **`1,836 B`** (`worker.md`, 14 lines) | **`-58.3%`** |
| **Playbooks (7 Modes)** | Embedded across bloated manuals & skills | **`5,324 B`** (`6–7` lines per playbook, lazy-routed) | Bounded (`<= 15L` gate) |
| **Surviving Taste Principles (2)** | Mixed into `508.6 KB` legacy rules | **`2,479 B`** (`0 B` startup via `disable-model-invocation: true`) | Verified `+2.875` pts |
| **Operator Card (`OPERATOR-SOP.md`)** | Implicit / none | **`2,002 B`** (18 lines, human-only, never injected into agents) | Human-side lever |
| **Total Prose Across Entire Tree** | **`651,780 B`** | **`11,641 B`** | **`-98.2%`** |

And notice the final recursive twist: `preflight-gate.mjs --audit-harness` now enforces line and byte ceilings on the harness itself (`worker.md <= 18` lines / `< 2400 B`, playbooks `<= 15` lines, `OPERATOR-SOP.md <= 40` lines, `principle-*` skills `10..20` lines with `disable-model-invocation: true`). Nobody—human or agent—can quietly re-inflate `worker.md` back into a 650 KB novel without failing CI.

## The Three High-Impact Habits Left for the Human Operator

Even sixteen deterministic gates cannot compensate for a human operator driving an agent into a ditch on Turn 1. Distilling the two forensic cliffs (`67.5%` abandonment past Compaction #4 and `86.8%` abandonment on empty `cwd`) left exactly **three operator disciplines** codified in the 18-line `OPERATOR-SOP.md`—and reinforced by the host dispatch gates so willpower is optional:

1. **Enforce `1 Thread = 1 Deliverable` (Kill the Mega-Thread)**.
   Treat context compaction like memory fragmentation. Never finish a bug fix and casually type *“by the way, also build the new analytics page”* in the same window. Before Compaction #2 (and long before the `step_count >= 120` host circuit breaker fires), flush a `<= 30`-line `HANDOFF.md` to disk and open a clean session.
2. **Bind `cwd`, Scope, and Redlines on Turn 1 (Zero Bare Launches)**.
   Every new session starts with three concrete anchors: the Git repository `cwd`, the target files or allowlist, and the mutation boundary (mark diagnostic threads `[Read-only, do not modify source]` in sentence one). Stop sending bare `"continue"` pings or acting as a human clipboard pasting opaque thread links between disconnected agents.
3. **Lock `Sample-1` and Disk Schema Before Any Fan-Out**.
   For batch evaluations, content pipelines, or multi-item rendering jobs, never launch an unbounded fleet or theatrical role-play swarm up front. Force the pipeline to pass every deterministic gate on **strictly one exemplar (`Sample-1`)** with a locked on-disk schema, review that single artifact, and only then fan out inside isolated Git worktrees.

With the sixteen gates handling routine hygiene, the human operator only needs to guard **three high-return checkpoints** all day:

- **Dispatch Spec Lock**: Approve `<= 1`-page specs (target allowlist, negative redlines, single acceptance command)—zero 14-file ceremony templates.
- **3–5 Line Gate Receipt**: Reject vague verbal assurances (*“Fixed and running!”*); accept only `[Scope]`, `[Gates]` with exact pass counts or `exit 0`, and `[Proof]`.
- **4-Item Irreversible Decision Card**: Whenever an agent hits genuine ambiguity or an irreversible external action (public repo writes, upstream PRs, production DB mutations, live gateway ports), it stops cold and hands you four compact lines: *Problem / Proposed Change / Verification Plan / Evidence*.

## Real Engineering Costs & Exit Criteria

A serious engineering postmortem has to name the price tag of its own solution. Maintaining 16 structural gates across two planes is **not free**:

- **False-positive tuning is real work**. Deterministic regexes are deliberately blunt. A placeholder scanner (`surface-proof-gate.mjs --audience external`) will happily flag a blog post *explaining* how the placeholder scanner works if you aren’t careful with literal tokens. An aggressive `.gitignore` media probe will fail on a clean static blog repo that has zero video assets unless you pass an explicit flag. Every gate needs a clean, auditable escape hatch (`--force`, `--allow-dirty`, `--in-place`, `--allow-unbound`, `--skip-ignore-probes`) so a miscalibrated check never deadlocks a real deployment.
- **Gates are production code and require tests**. Our `pstack v1` symlink bug—where `preflight-gate.mjs` silently exited `0` when invoked via `~/.pstack`—proved that an untested safety gate is worse than no gate because it manufactures false confidence. Expect to maintain dedicated unit tests (`node --test` and Python `unittest`) every time you tighten a pattern.
- **Host-plane coupling ages with your tools**. Reading `conversation_summaries.db` or polling local quota RPCs ties Plane 1 to the concrete agent runtime you operate today. Keep Plane 2 (`scripts/gates/*.mjs`) strictly runtime-agnostic and zero-dependency so your core repository discipline survives intact even if you switch agent clients tomorrow.

### When NOT to Build This (Exit Criteria)

Skip this entire two-plane architecture and stay in lightweight ad-hoc mode in three clear scenarios:

1. **Throwaway tasks under 1 hour**: One-off log parsers, ad-hoc CSV cleanups, or quick local benchmarks. The time spent setting up a spec lock and feature worktree exceeds the lifetime of the script.
2. **Solo zero-branch toy prototypes**: Weekend experiments where throwing away the entire directory on Monday morning is an expected outcome.
3. **Early divergent exploration before invariants exist**: When you do not yet know what the schema, UX, or architecture should be, rigid structural gates calcify half-baked guesses. Let the exploration stay messy—then mine the real friction logs once a workflow repeats enough to hurt.

## TL;DRs

- **Stop appending scars to `AGENTS.md`**: Across `1,357` deduplicated coding-agent trajectories (`280,760` tool calls, `10.90 GB` streamed traces), a `651.8 KB` prose ruleset still failed to stop `93` rogue sidebar threads, `11,426` tool errors, and a `38.0%` abandonment rate because prose dilutes at Turn 1 and evaporates under context compaction.
- **Compile machine-checkable invariants into `exit 1/2` gates**: `pstack v2.1` splits enforcement into `16` zero-dependency gates (`8` host dispatch & physical-evidence gates in `dev-runner` + `8` repo/artifact Node gates in `pstack-core`), embedding exact replacement commands directly in stderr so broken patterns fail closed and self-correct on the spot.
- **Falsify your own rules with blinded A/B/C ablations**: Replacing `651.8 KB` of legacy prose with `0 B` of prose plus `6` executable scripts jumped blinded scores from `14.125` to `17.125 / 20.0` (`+3.000`). Adding a 14-line root contract (`1,836 B`) and `2` lazy-loaded taste principles reached `20.000 / 20.0` while shrinking prose by **`98.2%`** (`11,641 B` total) and cutting output verbosity (`-28%`) and DOM weight (`-15.5%`); `2` well-written principles with `+0.000` delta over scripts were deleted immediately.
- **Fix the two operator-side cliffs at the dispatch boundary**: Abandonment jumps from `31.8%` to **`67.5%`** (and steering spikes **`13.6x`**) past `>= 4` compactions, and reaches **`86.8%`** on empty-`cwd` launches—enforce `1 Thread = 1 Deliverable`, mandatory `--cwd`, and `Sample-1` verification before batch fan-out.
- **Know when to bypass the heavy armor**: Maintain explicit `--force` escape hatches and unit tests for every gate, and skip two-plane enforcement entirely for `< 1h` throwaway scripts, zero-branch toys, and early divergent brainstorming.

 [← Older

别再往 AGENTS.md 里塞教训了：拆解 3.3 GB Coding Agent 历史轨迹，用 16 道确定性门禁砍掉 98.2% 废话规则](/posts/stop-stuffing-agents-md-structural-gates-zh/)
