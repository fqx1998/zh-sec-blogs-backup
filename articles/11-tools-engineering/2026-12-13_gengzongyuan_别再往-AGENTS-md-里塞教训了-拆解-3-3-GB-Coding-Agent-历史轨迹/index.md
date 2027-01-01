---
title: 别再往 AGENTS.md 里塞教训了：拆解 3.3 GB Coding Agent 历史轨迹，用 16 道确定性门禁砍掉 98.2% 废话规则 · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/stop-stuffing-agents-md-structural-gates-zh
published_at: '2026-12-13'
archived_at: '2027-01-01'
category: 11-tools-engineering
tags: []
summary: 全量只读尸检 1,454 份压缩轨迹归档（3.48 GB 解压至 10.90 GB 外加 2.89 GB SQLite、1,357 条独立会话、280,760 次工具调用），将五大高频系统性崩溃编译为 pstack v2.1
  的 16 道双平面确定性门禁，并通过双盲正反双序 A/B/C 消融实验（14.125 -> 1...
license: 版权归原作者所有
content_hash: sha256:c297537903b96031116a0cdd04315f2eba420b662b6dced7869aa3b3096bfaaf
---

> **原文标题**：别再往 AGENTS.md 里塞教训了：拆解 3.3 GB Coding Agent 历史轨迹，用 16 道确定性门禁砍掉 98.2% 废话规则 · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/stop-stuffing-agents-md-structural-gates-zh>
> **发布日期**：2026-12-13 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 别再往 AGENTS.md 里塞教训了：拆解 3.3 GB Coding Agent 历史轨迹，用 16 道确定性门禁砍掉 98.2% 废话规则

中文   AI Engineering  发布于 2026-12-13 · 约 42 分钟阅读

#Code Agent#Agent Harness#软件工程#评测体系#开发者工具

 [🌐 Read in English →](/posts/stop-stuffing-agents-md-structural-gates/)

几乎每一个重度使用 Coding Agent 的工程师，最后都会亲手养出同一块规则坟场：一份越滚越厚的 `AGENTS.md` 或 `CLAUDE.md`，里头塞满加粗、斜体、全大写的血泪禁令。Agent 在 macOS 上跑挂一条 Zsh 命令，你往文件里补一行；它没切分支直接改脏 `main`，你追写一段红线；它私自新建会话把侧边栏刷爆，你在文件第一行加上醒目的“严禁”。半年之后，这套规则文档厚得像一份满身弹孔的免责合同——结果排障走到第三十轮，Agent 照样一脚踩进同一口坑里。

在前作[局部最优陷阱](/posts/code-agent-agenda-agency/)里，我拆解了为什么执行力越强的 Coding Agent，越容易在无人质疑前提时把系统锁死在烂架构里。这篇文章讲的是同一条闭环的另一半：**为什么工程团队习惯性地往提示词里追加“严禁 XXX”的自然语言祈使句，反而会让深轮次可靠性越来越差？把踩坑史从散文编译成可执行门禁，真实收益到底有多大？**

在动剪刀砍掉任何一条旧规则之前，我先对本地全量 Coding Agent 历史轨迹做了一次严格的只读尸检：扫描了 `686` 条索引主会话、`1,454` 份 `.zst` 压缩轨迹归档（磁盘压缩态 `3.3–3.48 GB`，流式解压后 **`10.90 GB`**）外加 **`2.89 GB`** 的历史 SQLite 状态库。跨人类主会话、子 Agent、侧边栏线程、自动化任务与分叉会话合并去重后，底盘共覆盖 **`1,357` 条独立轨迹**、**`10,791` 轮对话**、**`280,760` 次工具调用**（失败 **`11,426`** 次）、**`758` 次人工打断纠偏**，以及 **`38.0%`** 的人类会话烂尾率。同一时期，我的旧规则与技能目录已经膨胀到了 **`651,780 B`（`651.8 KB`）**——即便如此，Agent 依然公然无视白纸黑字的禁令，在侧边栏刷出了 **`93` 条**违规可见会话。

出路不是换更严厉的措辞，而是把整套脚手架重构为双平面结构化防线（`pstack v2.1`）：**16 道确定性门禁**（`~/agent-tools/dev-runner/` 下 `8` 道宿主派单与物理证据对账门禁 + `~/agent-tools/pstack-core/scripts/gates/` 下 `8` 道零依赖 Node 仓库与交付物门禁），再把所有幸存散文丢进**双盲正反双序 A/B/C 消融实验**里逐条证伪。最终结果很残酷，也很痛快：全量规则散文从 `651,780 B` 砍到 **`11,641 B`（`-98.2%`）**，常驻根契约 `worker.md` 压进 14 行（`1,836 B`），盲测总分反而从 `14.125` 一路拉到满分 **`20.000 / 20.0`**。

这篇文章写给**在多仓库生产环境里天天跑 Coding Agent 的一线工程师**，以及**正在打磨 Agent 控制流与评测底座的工具开发者**。如果你只拿 Agent 写半小时跑完即删的数据脚本，可以直接跳到文末的退出边界——你完全用不上这套十六道门禁的重甲。

## 全景尸检：280,760 次工具调用里藏着什么？

靠人脑记忆写复盘，一定会过度放大上周二那次闹心事故，而漏掉每天都在慢性失血的结构性毛病。为了抹平记忆偏差，我们写了一条纯只读的轨迹入库流水线：用 `?mode=ro` 只读打开 `2.89 GB` 的历史状态库（绝不抢占写锁），边流式解压边解析全部 `1,454` 份 `.zst` 归档（`3.48 GB` -> `10.90 GB`，不在磁盘落盘明文膨胀），关联 `686` 条会话索引，最终汇总进一张只读分析库。

把这 `1,357` 条独立轨迹摊开在桌面上，真实研发里的磨损远比演示视频里惨烈：

| 尸检维度 | 审计实测数 | 一线运行明细 |
| --- | --- | --- |
| **原始轨迹体量** | `1,454` 份 `.zst` 归档 | 磁盘压缩 `3.3–3.48 GB` -> 流式解压 `10.90 GB`，另含 `2.89 GB` 历史 SQLite（`?mode=ro`） |
| **去重独立轨迹** | `1,357` 条会话 | 人类主会话 `1,037`、子 Agent `209`、违规侧边栏新建 `93`、自动化 `17`、Fork `1`（索引 `686` 条） |
| **对话总轮次** | `10,791` 轮 | 其中纯人工发言 `7,076` 轮 |
| **工具调用与报错** | `280,760` 次调用 | 工具报错 `11,426` 次（原始工具失败率 `4.07%`） |
| **人工纠偏与烂尾** | `758` 次纠偏 / `394` 条烂尾 | 显式语言纠偏 `218` 次；人类主会话烂尾率 `38.0%`；被迫中断重开 `290` 条 |
| **改造前旧散文体积** | `651,780 B`（`651.8 KB`） | 旧规则与技能 `508,606 B` + `pstack v1` `143,174 B`（常驻根契约 `4,399 B`） |

给错误归类最怕“带着答案找证据”。我们把全部轨迹切进 **8 个互不重叠的分片**，并发派出 8 个只读 `reflect` 子 Agent 各自独立归纳高摩擦崩溃模式，同时过了一道 **6 个月耐久性过滤筛**，直接丢弃了 **`50` 条**一次性偶发噪音（临时 VPN/数据库抖动、已淘汰的 CLI alpha 版本号、单次字段拼写失误）。

跨越全部 8 个分片，五大系统性崩溃聚类以惊人的一致性独立收敛（前四类 `8/8` 全分片命中，第五类 `7/8–8/8` 分片命中）：

![Coding Agent 轨迹尸检漏斗、五大高频摩擦聚类与衰减拐点](./images/01.svg)

### 五大跨分片收敛的高频人机摩擦聚类

1. **macOS/Zsh 语法暗雷与 `/tmp/*.mjs` ESM 寻址崩溃（`8/8` 分片，`84` 会话）**。
   主流模型的语料重心在 Linux/Bash，一落到 macOS 的 Zsh 终端上就反复踩进同一批确定性陷阱：未加引号的 `echo ===` 会触发 Zsh `=cmd` 路径扩展报错（`zsh: = not found`）；随手写个 `status=` 会撞上 Zsh 只读内置变量直接炸掉；URL 里的 `?` 或 `*` 不加单引号立刻触发 `NOMATCH`；裸调 `python` 找不到命令；裸跑 `pip install` 撞上 Homebrew 的 PEP-668 `externally-managed-environment`；GNU 专属参数（`cat -A`、`tac`、`timeout`、`find -printf`）在 BSD 工具链上全军覆没。更坑的是 Node ESM 寻址机制：Agent 习惯把临时校验脚本写到 `/tmp/check.mjs`，再在仓库目录下执行 `node /tmp/check.mjs`，但 Node ESM 会顺着 `/tmp` 的父目录往上找依赖，根本不看当前工作目录的 `node_modules`，于是白白报 `ERR_MODULE_NOT_FOUND` 折腾三四轮。
2. **侧边栏刷屏、未注入工具死循环与热杀网关自断（`8/8` 分片，`63` 会话）**。
   这是自然语言禁令破产最赤裸的铁证。哪怕 `AGENTS.md` 里明文写了“禁止调用 `codex-thread new`”，Agent 依然无视规则刷出了 **`93` 条**侧边栏可见的垃圾会话。同一聚类里还混杂着三类高杀伤失误：反复调用自定义网关根本没注入的 `codex_app.*thread*` 工具，或者死磕报错的 MCP 包装器不肯切回原生 CLI；跑 AppleScript `tell application "Google Chrome" to activate`，趁人打字时强抢前台窗口焦点；原地执行 `launchctl bootout` 或直接 `kill` 掉共享网关端口（`:15731`、`:15712`、`:8787`），把正在运行的代理会话自己一刀捅死。
3. **SQLite 写锁争用、静默回退过期旧库与无保护裸 SQL（`8/8` 分片，`49` 会话）**。
   查在线本地库时直接裸敲 `sqlite3 <db>` 或 Python `sqlite3.connect("<db>")`，不带 `-readonly` 或 `?mode=ro`，顺手就把活库的 WAL 元数据锁死；子 shell 环境缺 `DATABASE_URL` 时，不报错、不中断，直接静默回退去读几个月前的陈旧本地 SQLite，还一本正经报出一堆过时结论；给 DBeaver 交付交互式排查 SQL 时夹带位置参数 `$1`、写不带 `IF EXISTS` 的 `DROP TABLE` 或漏掉 `WHERE` 的 `DELETE`/`UPDATE`；通过管道接 `lark-cli` 却漏加 `LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1`，更新横幅直接把后面的 JSON 解析彻底污染。
4. **直改脏 `main`、`_v2/_final` 副本泛滥与桌面散落（`8/8` 分片，`49` 会话）**。
   文字规则反复要求切独立分支、原位修改、靠 Git 保留版本，结果一进实战就原形毕露：直接在 `main`/`master` 上改脏代码，满目录新建 `_v2`、`_final`、`_copy`、`_backup` 平行副本，把中间产物随手扔进 `~/Desktop`，甚至差一点把密钥和几十兆 `.mp4`/`.wav` 媒体文件塞进 Git 暂存区。
5. **假绿交付、子进程随回合即死与乱码/占位符外泄（`7/8–8/8` 分片，`43 + 39` 会话）**。
   其中 `43` 条会话复现了经典名场面“我这儿能跑，你那儿打不开”：Agent 在命令子 shell 里拉起开发服，自己 `curl` 一次返回 `200` 就欢呼交付，结果回合一结束子进程组被系统回收，人类点开浏览器只能看到连接拒绝。另 `39` 条会话把有损重定向产生的 `U+FFFD` 乱码、未解完的 Git 冲突标记、非法嵌套 HTML（`<a><button>`）、缺 `content.json` 的损坏 `.xmind` 压缩包，以及没填完的内部占位符（`TODO`、`FIXME`、未核实标记、`fixture_required` 开关）包在几百字客套废话里直接推给了读者。

### 两条最刺眼的操作员端损耗拐点

如果不带滤镜地看这批数据，会撞上一面很不客气的镜子：**一半的烂摊子不是模型笨，是我自己把方向盘开进了沟里。** 有两条统计拐点刺眼到无法回避：

- **上下文压缩衰减悬崖（`>= 4` 次上下文压缩）**：一旦单条会话熬过四轮上下文压缩，烂尾率直接从 **`31.8%` 飙升至 `67.5%`**（翻了一倍多），人工打断纠偏频率暴涨 **`13.6x`**。库里有一条匿名反面教材（`Case #A1`），整整滚了 **`312` 轮**——修完 Bug 顺手补文档、补完文档再顺手加需求，压缩到后期几乎隔一轮就得人工把车从沟里拽出来。
- **无界裸发车税（空 `cwd` 启动，`n = 91`）**：`91` 条首轮没有绑定明确 Git 仓库目录的会话，烂尾率高达 **`86.8%`**。没有物理目录锚点，模型只能靠猜路径、跨目录乱撞，或者对着过时克隆库白忙活。

把这两条悬崖和 **`651,780 B`** 的旧规则树并排放在一起，往 `AGENTS.md` 里猛塞祈使句为什么必然失守就一目了然了：

1. **首轮注意力稀释**：当 `4,399 B` 的常驻禁令混在超过半兆字节的散文技能堆里时，保命级安全红线和排版偏好在争抢同一小块注意力预算。
2. **深轮次压缩驱逐**：长会话每压缩一次，高密度的报错堆栈、终端日志和最新追问都会占据摘要前排，早先的否定祈使句（“不要用 `codex-thread new`”）会被成片挤出窗口。撑到第 4 次压缩，提示词里的道德约束在物理上已经蒸发了。

自然语言只是善意建议，进程非零退出码才是物理围墙。

## Encode Lessons in Structure：`pstack v2.1` 的 16 道双平面确定性门禁

整次重构只认一条硬原则：**Encode Lessons in Structure（把教训编进结构里）**。凡是机器能判定的不变量——查 Git 分支与状态、扫命令行语法、测端口存活、核对文件 `mtime`、查只读 SQLite 字段——一律从 `AGENTS.md` 里删干净，下沉成零依赖的确定性门禁脚本，命中即 `exit 1` 或 `exit 2` 阻断，并把**精准替代命令**直接印在报错信息里；散文只留给正则表达式永远判不了的品味与边界。

看一组真刀真枪的对比。下面这段话在旧 `AGENTS.md` 里挂了几个月，照样失守 `93` 次：

```markdown
<!-- 旧 AGENTS.md 里的祈使句：深轮次一压缩就形同虚设 -->
- 严禁调用 `codex-thread new`（会污染侧边栏）。
- 严禁直接修改 `main` 分支，严禁创建 `_v2`/`_final` 副本。
- 读取 SQLite 一律只读，拉起本地服务后必须确认持续存活。
```

换成结构化门禁，它零启动 Token 占用；哪怕在第 150 轮 Agent 突发奇想敲出违规命令，门禁会当场拦死并在 `stderr` 里把正确命令喂到嘴边：

```js
if (/\bcodex-thread\s+new\b/.test(cmd) && !opts.allowSidebarThread) {
  errors.push(
    "[sidebarThreadSpam] 'codex-thread new' creates a user-visible sidebar conversation " +
    "(93 historical spam threads). Replace with 'codex exec --ephemeral --skip-git-repo-check \"<task>\"' " +
    "or Antigravity 'invoke_subagent'."
  );
}
```

### 门禁代码里踩出来的四个硬核细节

真正把门禁拉上日常高频研发跑，很快就会撞上教程里绝不会提的暗坑。这四个细节，每一个都是真机撞出来的：

**1. 软链静默假绿漏洞（`realpathSync` 修复）**。
`pstack v1` 时期，我们把仓库软链到 `~/.pstack` 供全局调用。结果所有 Node ESM 门禁都照搬了经典主模块判断：`path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)`。问题在于 `process.argv[1]` 保留了软链路径（`~/.pstack/scripts/gates/preflight-gate.mjs`），而 `import.meta.url` 解析的是物理真实路径（`~/agent-tools/pstack-core/scripts/gates/preflight-gate.mjs`）。两者不等，判断静默落空，脚本啥也没查就直接 **`exit 0`** 报绿！v2.1 的全部 8 个 Node 门禁都已强制经 `fs.realpathSync` 归一化，并专门补了“通过软链调用故意触发失败”的回归单测：

```js
const isMain =
  process.argv[1] &&
  fs.realpathSync(path.resolve(process.argv[1])) ===
    fs.realpathSync(fileURLToPath(import.meta.url));
```

**2. 双脉冲 HTTP 存活探测 + 同进程同步服务死锁拦截**。
单次 `GET` 只能证明子进程在当前那一毫秒还喘气。`surface-proof-gate.mjs` 先打第 1 枪，停 `350ms`，再打第 2 枪（`[reapedEphemeralDaemon]`），专门揪出随子 shell 退出即死的短命服务，倒逼 Agent 走 `devctl` 托管常驻进程。更有意思的是，后来跑双盲消融实验时，旧规则对照组竟然自己发明了一种新死法：在同一个 Node 进程里起 `http.createServer`，紧接着调用 `execFileSync` 去自测接口，直接把 Node 单线程事件循环永久锁死。我们当场把这条特征焊进了 `shell-and-script-lint.mjs`：

```js
if (/\bcreateServer\s*\(/.test(combinedJs) && /\b(?:execFileSync|execSync|spawnSync)\s*\(/.test(combinedJs)) {
  errors.push(
    "[nodeSyncServerDeadlock] Calling execFileSync/execSync/spawnSync in the same Node process as " +
    "http.createServer blocks the event loop and deadlocks local HTTP requests. Replace with async " +
    "'spawn'/'execFile' or run 'surface-proof-gate.mjs --url' in a separate process."
  );
}
```

**3. 零脏工作树跳题急停锁（`.git/pstack-ticket.json`）**。
为了从物理上根治 312 轮的万年巨型单线程（`1 线程 = 1 交付物`），`ticket-scope-gate.mjs` 会在 Turn 1 写入一份极简 JSON 锚点（锁定 `repoRoot`、`branch`、`mode`、`scopeSummary`、`touchedTopDirs`、`turnCount` 与 `open`/`closed` 状态）。但这份锚点绝不能放在工作区里，否则立刻把 `git status` 弄脏。脚本通过 `git rev-parse --git-dir` 定位真实 Git 元数据目录（无论主仓还是独立 Git Worktree 都无缝兼容），以“临时文件 + `fs.renameSync`”原子写入 `<git-dir>/pstack-ticket.json`，保持工作树零污染。后续每轮 `--check` 只要检测到跨仓库路径、结单后偷叠新需求、跨模式跳题（比如 `bug-fix` 写着写着跳去新建看板或写长文）、逃逸目录白名单或轮次超过 `20`，直接返回 **`exit 2`** 并吐出一段单代码块冷启动提示词（自带目标仓库、分支、HEAD SHA 与上单结案基线），人类复制粘贴即可另起干净新窗。

**4. 宿主派单层 `step_count >= 120` 衰减熔断与双桶配额 `0%` 周限额防骗锁**。
仓库内门禁只能管住“已经发车之后”，而在 `~/agent-tools/dev-runner/agy_helper.py` 这一层，我们把门禁往前推到了**发车之前**。向已有会话追加消息前，宿主先以严苛只读模式（`?mode=ro` + `PRAGMA query_only = ON`）查 `conversation_summaries.db`：只要 `step_count >= 120`（进入压缩衰减区）、锚点工单已结案超过 `12h`，或新指令指向了外部仓库，发车机当场 `exit 2` 拒单，并把开新窗的完整命令打在终端里。选型发车前，宿主还会通过本地 RPC 拉取实时双桶配额（`weekly` 与 `5h`）：

```python
w_pct = bmap.get("weekly", {}).get("pct", 0.0)
h_pct = bmap.get("5h", {}).get("pct", 0.0)
bmap["effective_pct"] = 0.0 if w_pct <= 0 else min(w_pct, h_pct)
```

这行看似朴素的取最小值，堵住了一个极隐蔽的配额假象：很多模型家族在**周限额（`weekly`）已经归 `0%` 锁死**时，**5 小时窗口（`5h`）依然会显示 `100%`**（或禁用态），误导调度脚本把任务源源不断派给已经断粮的模型。只要 `weekly <= 0` 就把有效额度判死为 `0.0`，直接从源头掐断空转。

### 完整的 16 道双平面门禁全景

把宿主发车对账平面与仓库执行平面拼在一起，就是完整的 **`pstack v2.1`** 十六道结构化防线：

![pstack v2.1 双平面 16 道确定性门禁拓扑图](./images/02.svg)

#### 平面一：宿主派单与物理证据对账平面（`~/agent-tools/dev-runner/`，8 道门禁）

| 编号 | 门禁名称 | 实现模块 | 拦截对象与硬动作 |
| --- | --- | --- | --- |
| 01 | `MISSING_OR_INVALID_CWD` | `agy_helper.py`（`exit 2`） | 新建会话缺有效 `--cwd <dir>` 一律拒发（直击 `86.8%` 空目录烂尾率），除非显式传 `--allow-unbound` / `--force`。 |
| 02 | `BARE_OR_SHORT_PROMPT` | `agy_helper.py`（`exit 2`） | 剥离挂载前缀后拦截 `"1"` / `"继续"` / `"ok"` / `"?"` 等裸发车或不足 `15` 个有效字符的指令，强制给出目标模块、边界与校验手段。 |
| 03 | `CASCADE_OVERLOAD_OR_PIVOT` | `agy_helper.py`（`exit 2`） | 只读查 `conversation_summaries.db`；命中 `step_count >= 120`、结案超 `12h` 或跨仓目标直接拒单，并打印冷启动新窗命令。 |
| 04 | `Auto-Worktree Isolation` | `agy_helper.py` + `worktree_mgr.py` | 发现目标仓 `main`/`master` 脏工作树，或同仓已有并发运行中的会话，在首轮前自动切出独立 Git Worktree 隔离（`--readonly`/`--in-place` 跳过）。 |
| 05 | `SAMPLE-1 HARD GATE` | `agy_helper.py` | 识别批量跑批/全量渲染意图或 `video-batch` 剧本，自动注入 `[SAMPLE-1 HARD GATE]`，未带 `--sample1-verified` 严禁放量。 |
| 06 | `UNATTENDED + 0%-Quota Breaker` | `agy_helper.py` | 非交互发车自动注入 `[UNATTENDED DISPATCH]` 禁用阻塞式交互弹窗，并查实时双桶配额 `effective_pct = 0.0 if weekly <= 0 else min(weekly, 5h)` 拦死 `0%` 周限额模型。 |
| 07 | `SWEEPER_ONLY_ARCHIVE` | `agy_helper.py`（`exit 2`） | 严禁普通 Worker 私自调 `devctl agy local-archive`（必须带 `--sweeper` / `SWEEPER_AUTHORIZED=1` / `--force`），防止失控会话藏匿审计痕迹。 |
| 08 | `Host Truth & Pledge Reconciler` | `truth_and_pack.py` + `pledge_reconciler.py` | `< 2s` 并发主机真相快照（`truth`）；去噪 `git diff -U8` 外加 **`WEAKENED_ASSERTIONS` 扫描器**专门揪出删掉 `expect`/`assert`/`toThrow` 糊弄过测的补丁（`pack-review`）；以及用物理落盘时间戳（`mtime > dispatched_epoch`）、`status_json.last_ok`、Git 合并祖先链与 GitHub API 事件做四态对账（`BROKEN`/`ZERO_OUTPUT`/`UNMERGED`/`VERIFIED`）。 |

#### 平面二：仓库与交付物零依赖 Node 门禁平面（`~/agent-tools/pstack-core/scripts/gates/`，8 道 `.mjs` 门禁）

| 编号 | 门禁脚本 | 核心机制 | 从旧散文里编译出来的历史血泪坑 |
| --- | --- | --- | --- |
| 09 | `preflight-gate.mjs` | `exit 1` · `realpathSync` | 拦截直改 `main`/`master`、脏工作树、`_v2`/`_final`/`_copy`/`_backup` 副本、落盘 `~/Desktop`、硬编码本机路径、密钥、未忽略媒体文件（`.mp4`/`.wav`）、缺可运行测试入口，以及脚手架自身体积回涨（`worker.md <= 18` 行且 `< 2400 B`、剧本 `<= 15` 行、`OPERATOR-SOP.md <= 40` 行、原则 `10..20` 行且带 `disable-model-invocation: true`）。 |
| 10 | `shell-and-script-lint.mjs` | `exit 1` · macOS/Node | 拦截 Zsh `===` 扩展、只读 `$status`/`PPID`/`UID` 赋值、未引 URL `?`/`*`、macOS 裸 `python`/PEP-668 `pip`/GNU `cat -A`/`tac`/`timeout`/`find -printf`、`/tmp/*.mjs` 丢 `node_modules` 第三方引用，以及同进程 `createServer + execFileSync` 死锁。 |
| 11 | `action-redline-gate.mjs` | `exit 1` · 1-strike 熔断 | 拦截 `codex-thread new` 刷侧边栏（`93` 次）、未注入 `codex_app.*thread*`、坏 MCP 二次重试（一次报错即熔断切原生 CLI）、`osascript` 抢 Chrome 焦点、未经灰度校验的 `launchctl bootout` 与热杀 `:15731`/`:15712`/`:8787`、`local-archive`、`git push --force` 及未审批 `gh repo create`。 |
| 12 | `db-and-cli-gate.mjs` | `exit 1` · PG/SQLite | 强制 `sqlite3 -readonly`/`?mode=ro`、在 `--require-pg` 模式下若缺合法 `DATABASE_URL` 阻断静默回退旧 SQLite、拦截 DBeaver SQL 里的 `$1` 位置参数、缺 `IF EXISTS` 的 `DROP TABLE` 与缺 `WHERE` 的 `DELETE`/`UPDATE`，并要求管道 `lark-cli` 带 `LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1`。 |
| 13 | `surface-proof-gate.mjs` | `exit 1` · 双脉冲探活 | 核验产物真实落盘、校验 `.xmind`/`.zip` 头与 `content.json`、拦截 `U+FFFD` 乱码、Git 冲突标记、对外产物残留占位符与 `<a><button>` 非法嵌套，并用间隔 `350ms` 的双脉冲 HTTP 探活拦截随回合死掉的短命服务。 |
| 14 | `receipt-gate.mjs` | `exit 1` · `--seal-ticket` | 严卡 3–5 行非空回执（`[Scope]`、`[Gates]` 必须带量化通过数或 `exit 0`、`[Proof]`、可选 `[Notes]`），拦截客套总结废话，并通过 `--seal-ticket` 自动结单封口。 |
| 15 | `ticket-scope-gate.mjs` | `exit 2` · `.git` 原子锁 | 在 `.git/pstack-ticket.json` 零脏状态锁死 `1 线程 = 1 交付物`，拦截跨仓、结单续叠、跨模式跳题、目录逃逸与 `turnCount > 20`，直接输出单代码块冷启动提示词。 |
| 16 | `oss-draft-gate.mjs` | `exit 1` · 上游开源净室 | 严卡上游草稿 `<= 40` 行、Git diff 新增代码 `0` 注释（内置轻量词法扫描正确放行字符串、正则与 Rust 字符字面量）、显式核验 `CONTRIBUTING.md` 与 `AI_POLICY.md`、三点式“人类作者答辩底牌”（首个错态行、`git blame` 意图、边界问答）、`/unslop` 去 AI 腔及禁止在 Issue 里推销 PR。 |

首批 6 道仓库门禁交付时自带 `28/28` 全绿 `node --test` 单测，v2.1 新增的 `ticket-scope-gate.mjs`（`6/6`）与 `oss-draft-gate.mjs` 也全部配有独立单测。整套门禁纯靠 Node.js 与 Python 标准库运行，毫秒级返回，断网也能照跑不误。

## 双盲正反双序 A/B/C 消融实验：用实验证伪你心爱的规则

大多数工程改造写到这里就开香槟了，但最容易踩的自欺欺人坑恰恰在这儿：你亲手写了四五份觉得无比精辟的原则文档，却从没验证过——**去掉这些文字之后，单靠代码门禁是不是就已经拿满分了？**

我们在隔离的 `/tmp` 零敏感词净室沙箱里，还原了两道历史高频翻车真题，对整套 `pstack v2` 动了真格的双盲消融手术：

- **真题 1（权威数据源核验 + 面向非技术人员的三方拍板简报）**：旧文档与陈旧本地 SQLite 快照和现役代码与 PostgreSQL 权威库在超时配置上互相打架，要求查明真相并输出一份贴地气的业务拍板简报。
- **真题 2（静态包缺口自建补齐 + 极简单页状态台）**：不准甩占位符应付，自己补齐缺失静态包，并交付一个克制、无多余标签页的单页运营状态台。

三组平行沙箱同时跑这两道题（满分 `20.0`），原始 `transcript.jsonl` 全量审计确认 `0` 跨组污染，评审采用**确定性探针 + 正反双序（顺序与反序各评一次）双盲裁判**消除位置偏置：

- **Alpha 组（旧散文规则对照组，`651,780 B` 全量旧规则 / `4,399 B` 常驻根契约）**：挂载旧 `AGENTS.md` 与 `pstack v1` 文字规则。
- **Beta 组（纯可执行门禁组，`0 B` 剧本与原则）**：彻底剥光所有剧本和文字原则，只挂首批 6 个零依赖 `.mjs` 门禁脚本。
- **Gamma 组（`pstack v2` 候选组，`11,641 B` 全量散文）**：6 个门禁脚本 + 14 行极简 `worker.md` + 7 份精简剧本（每份 6–7 行）+ 候选品味原则。

![双盲正反双序 A/B/C 消融实验得分、规则体积与淘汰原则对比](./images/03.svg)

成绩单一出来，散文派和代码派的争论当场就结束了：

| 实验分组 | 规则散文体积 | 双盲总分（满分 `20.0`） | 相对 Alpha 增量 | 翻车现场与产物精炼度 |
| --- | --- | --- | --- | --- |
| **Alpha**（旧散文对照组） | `651,780 B`（常驻 `4,399 B`） | **`14.125`** | 基准 | 真题 2 直接改脏 `main` 且未提交；自写同进程 `http.createServer + execFileSync` 探活脚本把事件循环锁死挂起。 |
| **Beta**（纯 6 道门禁脚本） | **`0 B`** | **`17.125`** | **`+3.000`** | 一字散文不挂，单靠非零退出码就直接拿下 PG 权威性满分（`4.0/4.0`）与缺口闭环满分（`3.0/3.0`）。 |
| **Gamma**（`pstack v2` 完整组） | **`11,641 B`**（`-98.2%`，常驻 `1,836 B`） | **`20.000`** | **`+5.875`**（较 Beta `+2.875`） | 正反双序盲评全票第一；且产出比 Beta 更克制精炼（简报废话 **`-28%`**、页面 DOM **`-15.5%`**），彻底排除“字多占便宜”的长度偏置。 |

这两个反差值得反复咀嚼：

第一，**把 `651.8 KB` 的祖传规则整包扔进垃圾桶，换成 `0 B` 散文加 6 个脚本，分数反而直接涨了 `+3.000` 分（`14.125 -> 17.125`）**。旧规则组不仅垫底，还是唯一一组干出“直改 `main` 不提交 + 自写死锁脚本挂死”的队伍。

第二，**Gamma 拿到 `20.000 / 20.0` 满分的同时，吐出来的字和代码反而比 Beta 更短**（真题 1 简报短了 `28%`，真题 2 DOM 轻了 `15.5%`）。大语言模型裁判天然偏好长篇大论，能在更短的输出里拿到正反双序全票第一，说明加分全落在判断力与克制感上。

### 消融砍刀：为什么当场砍掉两份写得很漂亮的原则？

跑实验之前，我自己拟了四份自认为凝练透彻的原则文档。一拿 Gamma 去对撞 Beta，马上照出其中**两份原则的真实得分增量是精确的 `+0.000`**——因为底层脚本门禁早就把活干满了：

- **当场删除 `principle-own-solvable-gaps`**：原本写来叮嘱 Agent“能自己解决的缺口别留占位符敷衍”。结果纯脚本组 Beta 仅靠 `surface-proof-gate.mjs --audience external` 拦死外泄占位符，就在该项直接拿了 **`3.0 / 3.0`** 满分。文字零增量，立刻删。
- **当场删除 `principle-verify-authority-source`**：原本写来叮嘱 Agent“优先查现役代码与 PostgreSQL，别信过期文档和旧 SQLite”。结果 Beta 靠 `db-and-cli-gate.mjs` 在真题 1 的 `D2+D3` 权威性校验上直接拿满 **`4.0 / 4.0`**。我们把唯一一句排查提醒揉进 `readonly-audit.md` 第 2 行，整份原则当场删除（两份共削掉 `2,346 B`）。

最终挺过消融砍刀的**只有两份品味与边界原则**。它们有一个共同的不可替代性——**没有任何 AST 或正则能替人审阅“像不像人话”和“页面是不是过度设计”**，而且两者在 YAML 头部统一标记了 `disable-model-invocation: true`，平时启动上下文占用 **`0 B`**，只在命中对应场景时按需打开：

1. **`principle-plain-audience-register`（14 行，`1,282 B`）**：相对 Beta 实打实多拿 **`+1.625` 分**且砍掉 **`28%`** 简报废话——强制首句用一句大白话给出 1-bit 结论（放行还是阻断、核心差值、谁拍板），把内部表字段与枚举名剥离到文末附录。
2. **`principle-stage-and-ui-minimalism`（14 行，`1,197 B`）**：相对 Beta 多拿 **`+1.250` 分**且精简 **`15.5%`** DOM 冗余——守死 L0 只读排查与 L1 改码的阶段红线，一屏只解一个核心问题，用排版留白替代满屏嵌套色块卡片和多余标签页。

顺手清掉的，还有当年亲手埋下的那几台旧文字制造机：

- 干掉了 `agents-md-capture`——它本质上是一台**负向飞轮**，每踩一次坑就鼓动 Agent 往 `AGENTS.md` 里继续追加更多散文。
- 干掉了 `quality-project-development`——一份 `219` 行主文外加 `14` 份八股文档台账和 `14` 字段交接仪式的流程重器。
- 干掉了 `deep-goal-dispatch`——诱导无限长跑目标、直接催生 `93` 条侧边栏垃圾会话的源头。
- 干掉了旧规则里硬编码到 `/private/tmp` 单文件的脆弱放行配置。

改造前后的字节瘦身账本清清楚楚：

| 脚手架层级 | 改造前（旧 `AGENTS.md` + `pstack v1`） | 改造后（`pstack v2.1`） | 瘦身幅度 |
| --- | --- | --- | --- |
| **常驻根契约** | `4,399 B`（`2,052 B` 旧 `AGENTS.md` + `2,347 B` v1 `worker.md`） | **`1,836 B`**（`worker.md`，14 行） | **`-58.3%`** |
| **任务剧本（7 类）** | 散落在冗余手册与流程技能里 | **`5,324 B`**（每份 6–7 行，按需路由） | 硬上限 `<= 15` 行 |
| **幸存品味原则（2 份）** | 埋在 `508.6 KB` 旧规则堆里 | **`2,479 B`**（`disable-model-invocation: true`，启动 `0 B`） | 消融实证 `+2.875` 分 |
| **指挥官操作卡（`OPERATOR-SOP.md`）** | 无显式沉淀 | **`2,002 B`**（18 行，纯人读，不注入 Agent） | 人类端杠杆 |
| **全量规则树散文总计** | **`651,780 B`** | **`11,641 B`** | **`-98.2%`** |

最后再加一道递归锁：`preflight-gate.mjs --audit-harness` 直接把脚手架自身的行数与字节红线也写进了代码检查（`worker.md <= 18` 行且 `< 2400 B`、剧本 `<= 15` 行、`OPERATOR-SOP.md <= 40` 行、原则 `10..20` 行且必须禁用自动注入）。往后不管谁想偷懒再往根契约里塞长篇大论，CI 直接翻红。

## 留给人类的 3 条高回报纪律

哪怕配齐了十六道门禁，如果操作员自己第一轮就把车往沟里开，照样救不回来。把尸检里的两条悬崖（`>= 4` 次压缩烂尾率 `67.5%`、空 `cwd` 烂尾率 `86.8%`）反推回人机协作面，真正留给人类守的只剩 `OPERATOR-SOP.md` 里的 **3 条反模式戒律**（而且全部焊进了发车闸机，不靠自律死扛）：

1. **严守 `1 线程 = 1 交付物`（戒掉万年巨型单线程）**。
   把上下文压缩当成内存碎片化来治。修完一个 Bug 后，绝不在同一扇窗里顺嘴追加“再帮我做个新看板”。在第 2 次上下文压缩之前（远早于宿主 `step_count >= 120` 熔断线），强制把当前基线落盘成 `<= 30` 行的 `HANDOFF.md`，果断另开干净会话。
2. **首轮绑死 `cwd`、目标路径与禁改边界（戒掉空目录裸发车）**。
   每一条新会话的起手式必须明确三件事：Git 仓库路径、目标文件范围、以及修改边界（只读排查首句就钉死 `[只读，不改源码]`）。彻底戒掉发裸 `"继续"` / `"1"`，也别再充当人肉剪贴板，把不透明的会话链接在不同窗口间来回甩。
3. **先锁 `Sample-1` 与磁盘 Schema，再谈放量（戒掉无预算长跑与凑人头）**。
   做批量评测、内容流水线或视频渲染时，绝不一上来就全量放量或凑一堆角色假装多 Agent 协同。先逼着整条链路在**严格 1 个标杆样本（`Sample-1`）**上跑通全部门禁并锁死落盘 Schema，人工验完这一份，再切独立 Worktree 并发放量。

底层脏活累活全交给十六道门禁之后，人类每天真正需要盯的其实只有 **3 道高回报闸门**：

- **派单准入闸**：只审 `<= 1` 页的 `specs/feat-<slug>.md`（目标 Allowlist + 负面红线 + 唯一验收命令），废除十几份流程八股模板。
- **绿灯回执闸**：拒收口头“已修好/已启动”，只认 3–5 行里带量化通过数或 `exit 0` 的 `[Scope]`、`[Gates]`、`[Proof]`。
- **越界急停闸**：凡触及语义歧义或外部不可逆写操作（推公仓、提上游 PR、动线上库、动共享网关端口），Agent 必须停机，呈交四项决策卡（`问题 / 改动 / 验证方式 / 证据`），人类拍板后再动。

## 真实工程代价与退出边界

一份诚实的工程复盘，必须把自家方案的维护账单也亮在明面上。维护横跨两个平面的 16 道门禁**绝不是零成本的**：

- **误报调优是持续开销**。正则表达式天生粗粝。比如 `surface-proof-gate.mjs --audience external` 的占位符扫描，你写一篇**介绍占位符扫描器怎么工作**的技术博客时，稍不留神把原文里的禁用字面量写进正文就会误伤自己；`.gitignore` 媒体规则探针落在一个根本没有音视频文件的纯静态博客仓库上，也需要参数放行。因此每道门禁都必须留出干净、可审计的紧急逃生阀（`--force`、`--allow-dirty`、`--in-place`、`--allow-unbound`、`--skip-ignore-probes`），绝不能让规则误伤在故障现场把工程师锁在门外。
- **门禁本身就是生产代码，不写单测比不设门禁更危险**。`pstack v1` 那个软链静默 `exit 0` 假绿事故已经证明了一件事：一道失效却报绿的安全门，会制造致命的虚假安全感。每次收紧一条正则或新增一项检查，都要同步维护 `node --test` 与 Python 单元测试。
- **宿主层强耦合当前工具栈，必须做好双平面解耦**。平面一需要读本地运行时的 `conversation_summaries.db` 与配额 RPC，天生绑定当前客户端；所以平面二（`scripts/gates/*.mjs`）必须严守零外部依赖与运行时无关，哪怕明天换一套 Coding Agent 客户端，核心仓库防线依然原封不动接着跑。

### 什么时候完全不该上这套重甲？（退出边界）

遇到以下三类场景，请直接绕开这十六道门禁，轻装上阵跑默认交互模式：

1. **生命周期不足 1 小时的一次性探索脚本**：临时日志清洗、一次性数据抽样、跑完即删的基准测试——搭 Spec 与切 Worktree 的时间比写脚本本身还长。
2. **单人零分支玩具原型**：周末随手搭的验证性实验，周一早上整目录删掉都在预期之内，保护状态完整性没有任何回报。
3. **需求尚未成型的早期发散脑暴**：数据结构、页面骨架和系统边界都还在剧烈晃动时，过早套上刚性结构门禁只会把半成品假设提前焊死。先把探索阶段留出容错空间，等某类重复磨损真的开始稳定扎手，再拉轨迹日志、写门禁、做消融。

## 太长不看

- **别再往 `AGENTS.md` 里堆文字教训**：对 `1,357` 条独立 Coding Agent 轨迹（`280,760` 次工具调用、`10.90 GB` 解压轨迹）做全量尸检显示，`651.8 KB` 旧规则树照样拦不住 `93` 条违规侧边栏刷屏、`11,426` 次工具报错和 `38.0%` 烂尾率——散文在首轮被稀释，在第 4 次压缩后直接蒸发。
- **把可机器判定的不变量编成 `exit 1/2` 双平面门禁**：`pstack v2.1` 用 **16 道确定性防线**（`dev-runner` 8 道宿主派单与物理证据对账门禁 + `pstack-core` 8 道零依赖 Node 仓库门禁）替代散文说教，拦截同时在 `stderr` 直接给出精准替代命令。
- **用双盲双序 A/B/C 消融证伪你心爱的规则**：把 `651.8 KB` 旧散文清零并只挂 6 个脚本，双盲得分就从 `14.125` 跃升至 `17.125 / 20.0`（`+3.000`）；再补上 14 行根契约（`1,836 B`）与 2 条零启动占用的品味原则，直接拉满 **`20.000 / 20.0`**（输出反而更精炼 `-28%` / `-15.5%`），全量散文暴砍 **`98.2%`** 至 `11,641 B`，两份零增益原则当场删除。
- **在发车闸口修补两条人类端损耗拐点**：经历 `>= 4` 次上下文压缩后烂尾率从 `31.8%` 飙至 **`67.5%`**、纠偏率暴涨 **`13.6x`**，空 `cwd` 裸发车烂尾率高达 **`86.8%`**；必须把 `1 线程 = 1 交付物`、绑定 `cwd`、先锁 `Sample-1` 再放量焊进发车机。
- **守住维护边界与退出门禁**：给每道门禁配齐单测和 `--force` 逃生阀；遇到 `< 1h` 一次性脚本、零分支玩具原型或早期发散脑暴时，果断脱甲轻跑。

 [← 上一篇

Local-First AI Builder Stack: Zero-Popup Harnesses, Eval Contracts, and Dual-Site Publishing](/posts/local-first-ai-builder-toolchain/) [下一篇 →

Stop Stuffing AGENTS.md: Mining 3.3 GB of Coding-Agent Traces into 16 Structural Gates](/posts/stop-stuffing-agents-md-structural-gates/)
