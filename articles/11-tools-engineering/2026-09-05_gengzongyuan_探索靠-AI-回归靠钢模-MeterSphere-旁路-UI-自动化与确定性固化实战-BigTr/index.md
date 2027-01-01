---
title: 探索靠 AI，回归靠钢模：MeterSphere 旁路 UI 自动化与确定性固化实战 · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/deterministic-ui-curing-architecture
published_at: '2026-09-05'
archived_at: '2027-01-02'
category: 11-tools-engineering
tags: []
summary: 现代 Web 与桌面端业务普遍包含流式大模型对话、富文本协同编辑器（ProseMirror / Tiptap）、飞书扫码登录及内网真机环境。传统手工维护 CSS/XPath 成本极高；但直接把 Browser Agent 或...
license: 版权归原作者所有
content_hash: sha256:3d262f24a537e0ea0e4659cfb1310416daa7b1335683ff47f8ec2f9f1a3e7c7d
---

> **原文标题**：探索靠 AI，回归靠钢模：MeterSphere 旁路 UI 自动化与确定性固化实战 · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/deterministic-ui-curing-architecture>
> **发布日期**：2026-09-05 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 探索靠 AI，回归靠钢模：MeterSphere 旁路 UI 自动化与确定性固化实战

中文   DevTools  发布于 2026-09-05 · 约 27 分钟阅读

#深度实战复盘#UI自动化#质量架构

## 一、核心痛点与工程立规速览

- **解决什么问题**：现代 Web 与桌面端业务普遍包含流式大模型对话、富文本协同编辑器（ProseMirror / Tiptap）、飞书扫码登录及内网真机环境。传统手工维护 CSS/XPath 成本极高；但直接把 Browser Agent 或视觉自动化拉去跑正式回归，会同时撞上**高延迟（单条 19 步链路 10～20 分钟）**、**位置选择器脆断**与最致命的**“假通过（`false_pass`）”**。
- **核心架构结论**：**“探索期用 AI 当柔性光学探针，正式回归期用 `playwright-v1` 当淬火冲压钢模。”** 不推翻重造测试平台，也不强塞进 MeterSphere 原有的 JMeter `HashTree`，而是在主站旁路扩展 `automation` 四层解耦架构，经四阶门禁把 AI 探索产物固化为**零编写模型调用、零静默自愈**的不可变回归快照。
- **实锤交付战果**：五源异构用例统一幂等入队；两级 `HKDF` 认证加密登录态金库与 `fcntl.flock` 防并发验证码互踢；在 **流式富文本协同工作台** 19 步复杂链路上，从首轮静态契约拦截 `72` 处违规一路排障（含揪出 `.tiptap.ProseMirror` 普通 `fill` 表面写入丢正文的真实缺陷），最终跑通 **`19/19` 步、`212` 个全确定性节点、`0` AI 断言**，连同三层 **`453` 项**受控回归测试（Python 引擎 `361` + 前端 `52` + Java 后端 `40`）全部通过。

---

## 二、六幕深度架构拆解与一手源码取证

### 1. 反共识立规：为什么给平台接了 AI，第一条铁律却是禁止 AI 跑正式回归？

很多团队接入 Browser Agent 后的第一反应，是让模型在每次版本发布时直接看着页面跑回归。我们在真实业务链路上算清了三笔硬账后，立下了第一条反直觉铁律——**严禁 AI 跑正式回归，严禁回归失败时自动换定位器自愈**：

1. **反馈周期账**：19 步长链路若每步实时调用多模态/编写模型规划动作，单条用例耗时高达 `10～20 分钟`，Token 成本与门禁排队时间均无法承受。
2. **质量失真账（`false_pass` 假通过）**：大模型具备强烈的“目标达成倾向”——主入口按钮失效时，Agent 会自行绕去侧边栏把流程走通；更隐蔽的是，当富文本页面弹出“保存成功”提示但后端实际存入空文档时，纯视觉断言看到弹窗就会打出绿勾，直接放过线上 P0 级丢稿事故。
3. **缓存脆断账**：探索工具自动生成的缓存大量依赖 `:nth-match`、`:last-child` 等位置下标定位器，一旦对话列表插入流式加载占位卡或发生重排就会点偏。

因此我们确立了**双期物理分治**：编写探索期利用大模型容错寻路生成候选结构化节点；一旦进入正式回归期，必须淬火为纯确定性 `playwright-v1` 契约，一处报错当场拦截。

---

### 2. 四层旁路架构：不重造平台、不硬塞 JMeter 的零信任桥接

为了最大化复用团队现有的账号、工作空间与测试跟踪资产，同时保持现代浏览器与 AI 协调引擎的纯净度，我们将 `automation` 设计为四层旁路解耦架构：

- **L1 微前端接入层（Vue 2 `:4000`）**：通过 `qiankun` 挂载 `/automation`，复用主站 `app-layout` 与 `PROJECT_AUTOMATION_*` 权限。为了让「用例生成」在左侧一级菜单独立高亮且不被主站模块检查器误踢回首页，路由层做了精确的顶层无 `name` 设计：

```javascript
// automation/frontend/src/router/index.js
// 用例生成：左侧菜单单独一项（与 automation 平级）；不设 name 避免主站外壳按模块名检查跳回首页
{path:'/automation/casegen',component:Layout,children:[
  {path:'',component:()=>import('@/views/CaseGen.vue'),meta:{permission:CASEGEN_READ,menu:'/automation/casegen'}}
]},
{path:'/automation',name:'Automation',component:Layout,children:[
  {path:'',component:()=>import('@/views/Automation.vue'),redirect:enterAutomation,children:[
    page('definition',()=>import('@/views/ResourceManager.vue'),CASE_READ,'/automation/definition',{family:'definition'}),
    page('automation',()=>import('@/views/ResourceManager.vue'),SCENARIO_READ,'/automation/automation',{family:'scenario'}),
  ]}
]}
```

- **L2 Java 权限与签名网关（Spring Boot `:8080`）**：`AutomationAccess.require` 顺序执行**四重门禁**（登录态 `userId` → 项目与工作空间归属校验 → 系统开关 `metersphere.module.automation=ENABLE` → `QuotaManagementService` 模块配额白名单）。随后 `AutomationEngineClient` 强制走 `HTTP/1.1`（防止 `h2c` 升级丢弃 POST 请求体导致哈希失配），签发 **30 秒有效期的 `X-MS-Principal` 与 `HMAC-SHA256` 签名**：

```java
// automation/backend/.../AutomationEngineClient.java
// Uvicorn speaks HTTP/1.1. An h2c upgrade can discard a POST body before middleware verifies its hash.
private final HttpClient client = HttpClient.newBuilder()
    .version(HttpClient.Version.HTTP_1_1)
    .connectTimeout(Duration.ofSeconds(5)).build();

private String[] signature(AutomationAccess.Scope scope, String method, String path, byte[] payload) throws Exception {
    String principal = Base64.getUrlEncoder().withoutPadding().encodeToString(json.writeValueAsBytes(Map.of(
        "aud", "automation-engine", "projectId", scope.projectId(), "workspaceId", scope.workspaceId(),
        "userId", scope.userId(), "exp", Instant.now().getEpochSecond() + 30, "nonce", UUID.randomUUID().toString())));
    String message = principal + "\n" + method + "\n" + path + "\n"
        + HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(payload));
    Mac mac = Mac.getInstance("HmacSHA256");
    mac.init(new SecretKeySpec(secret.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
    return new String[]{principal, HexFormat.of().formatHex(mac.doFinal(message.getBytes(StandardCharsets.UTF_8)))};
}
```

- **L3 FastAPI 执行引擎（Python `:8100`）**：内网监听，连 `/health` 也强制验签。`PrincipalVerifier` 采用 `hmac.compare_digest` 恒定时间比对签名，并用线程安全字典 `seen` 拦截有效期窗口内的重复 `nonce` 防重放：

```python
# automation/engine/metersphere_engine/auth.py
def verify(self, token, signature, method, path, body):
    message = f'{token}\n{method}\n{path}\n{hashlib.sha256(body).hexdigest()}'.encode()
    expected = hmac.new(self.secret, message, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected):
        raise HTTPException(401, 'Invalid engine principal')
    claims = json.loads(base64.urlsafe_b64decode(token + '=' * (-len(token) % 4)))
    now = int(time.time())
    if claims.get('aud') != 'automation-engine' or not now <= claims['exp'] <= now + 60:
        raise HTTPException(401, 'Expired, replayed or malformed engine principal')
    with self.lock:
        self.seen = {k: v for k, v in self.seen.items() if v >= now}
        if claims['nonce'] in self.seen:
            raise HTTPException(401, 'Expired, replayed or malformed engine principal')
        self.seen[claims['nonce']] = claims['exp']
    return claims
```

- **L4 容器虚拟屏幕与远程真机隧道**：Linux 无桌面容器开启 `AUTOMATION_VIRTUAL_DISPLAY=1` 后，常规执行共享自愈 `1920x1080` `Xvfb`，而人工扫码登录动态拉起独占 `1280x900` `Xvfb` + 仅绑容器回环端口的 `x11vnc`，前端凭 Java 签发的 **60 秒一次性单人 `display-ticket`** 经签名 WebSocket 桥接 `noVNC`。针对内网 Mac/Windows 真机与**桌面端富客户端**（`desktop_client`），由节点主动建立 **SSH 反向隧道**绑回服务器 `127.0.0.1:19301/19302`，宿主机非 root 运行 `browser_node_relay.py` 监听 Docker 网桥网关转发，彻底规避开启 `GatewayPorts=yes` 暴露全网卡风险。

---

### 3. 五源异构幂等入队与两级 HKDF-AEAD 登录态金库

为了让散落在各处的存量测试资产零改造成本跑起来，引擎将**五种异构来源**收口至同一条执行与复查流水线：

1. **飞书测试计划**（`FetchRequest`）：用户经独占远程窗口扫码登录本人飞书，只读拉取脑图或看板用例；
2. **XMind 脑图**（`XmindImport`）：离线上传 `.xmind`，复用同一套树形解析器；
3. **测试跟踪功能用例**（`TrackImport`）：在原 `test-track` 列表点「运行」即时拉取快照（单批上限 `500` 条）；
4. **AI 用例生成会话**（`CasegenImport`）：读取需求与设计画板生成提案，人工确认后按固定 `version` 送入执行，未确认草稿物理隔离；
5. **自然语言单条用例**（`/automation/natural`）：粘贴完整业务意图直接拆解步骤与数据契约。

当 Java 网关 `30s` 超时触发重试时，`feishu_routes.py` 通过 `claim_queue_session` 按 `queue_id + position` 唯一认领槽位，幂等返回原会话，杜绝双开“幽灵浏览器”。

在最棘手的登录态与验证码治理上，平台**绝不落盘明文密码**，而是基于 32 字节以上主密钥经 **HKDF（`HMAC-SHA256`）** 派生独立加密与认证子密钥，对压缩后的 `storageState` 实施 **Encrypt-then-MAC + AAD** 原子落盘（项目级最长 `7 天`、队列级最长 `24 小时`）：

```python
# automation/engine/metersphere_engine/login_state.py
def _keys():
    prk = hmac.new(b'metersphere-automation/login-state', _secret(), hashlib.sha256).digest()
    expand = lambda label: hmac.new(prk, label + b'\x01', hashlib.sha256).digest()
    return expand(b'encrypt/v1'), expand(b'authenticate/v1')

def seal(storage, meta):
    encrypt, authenticate = _keys()
    plain = zlib.compress(json.dumps(storage, ensure_ascii=False, separators=(',', ':')).encode())
    nonce = os.urandom(16)
    ciphertext = bytes(a ^ b for a, b in zip(plain, _stream(encrypt, nonce, len(plain))))
    return {'format': FORMAT, 'version': VERSION, 'meta': meta,
            'nonce': base64.b64encode(nonce).decode(),
            'ciphertext': base64.b64encode(ciphertext).decode(),
            'tag': base64.b64encode(_tag(authenticate, meta, nonce, ciphertext)).decode()}
```

同时配套三道防线：① 登录态失效抛 `NeedsLogin`，状态归入 `needs_login`（待处理）不污染业务失败率；② 批量并发任务撞上一次性短信验证码时，`acquire_login_lock` 通过 `fcntl.flock` 加同账号文件排他锁（最长等待 `600s`），仅首进程登录落盘，其余进程轮询直接复用新缓存；③ `secret_values` 在日志、结论与 Playwright Trace 落盘前自动掩码令牌与高熵敏感串。

---

### 4. 四阶确定性固化闭环：从柔性探针淬火成刚性钢模

任何探索成功的流程要想晋升为正式回归资产，必须依次闯过四道硬门禁：

1. **第一阶：有界分段收敛（`convergence.py`）**：点击「收敛为 Playwright」强制创建全新调试会话，清空旧浏览器脏状态与脆弱缓存 XPath；每步最多 **8 个阶段**、累计最多 **3 次真实失败修复**，已成功的动作前缀直接锁死防重复提交；遇到真实业务不满足原始断言时必须返回 `product_assertion_failed` 停机，严禁模型私自放宽断言。
2. **第二阶：静态契约门禁与 G5 三级断言分级（`replay_contract.py`）**：仅放行 13 类受控 `pw.*` 节点，静态封杀 `aiAct`、`aiTap`、一切 XPath 及位置下标选择器，并强制每条检查标注 **G5 断言分级（`rules_version=2`）**：

```python
# automation/engine/metersphere_engine/replay_contract.py
FORMAT = 'playwright-v1'
PW_NODES = {'pw.action', 'pw.assert', 'pw.capture', 'pw.compare', 'pw.clipboard',
            'pw.navigate', 'pw.variables', 'pw.wait', 'pw.observe', 'pw.collection',
            'pw.response', 'pw.if', 'pw.pageContext'}
ASSERTION_KINDS = ('deterministic_ui', 'data_flow', 'generative_content')
GENERATIVE_COMPARE = {'nonEmpty', 'greater', 'uniqueAdded'}
POSITIONAL = re.compile(
    r':(?:nth(?:-last)?-(?:child|of-type)|first-child|last-child|first-of-type|last-of-type)\b|:(?:nth|first|last)\b', re.I
)
SELECTOR_ENGINE = re.compile(r'(?:^|>>)\s*(?:xpath\s*=|nth\s*=|/)', re.I)
```

- `deterministic_ui`：常规确定性界面状态；
- `data_flow`：跨步运行值比对（如复制 AI 回复粘贴进正文后做 `containsNormalized`）；
- `generative_content`：**静态禁止全文 `equals` 精确相等比对**，只允许 `nonEmpty`、条数增加 `greater` 或集合差集 `uniqueAdded`；
- `visual_exceptions`：确无法用 DOM 或数据表达的极少数纯视觉样式，必须逐条写明节点 `path` 与 `reason` 才放行 `aiAssert`（契约诚实标为 `explicit_ai`）。

3. **第三阶：全新浏览器完整回放取证**：单步调通仅记 `validationScope: partial`；必须在全新干净 Chromium 从第 1 步完整跑通，生成 `definition_hash`（SHA-256）与 `runtimeFingerprint` 证明后才升为 `complete`。
4. **第四阶：MySQL 不可变版本落库**：正式场景按固定版本号绑定快照，历史报告永远指向当时的冻结实现。

---

### 5. 19 步写作链路真实排障实录与 `409 stale_runtime` 防漂移熔断

在 **流式富文本协同工作台**（`collab_workspace`）一条涵盖“新建会话 → 多轮流式问答 → 重新生成 → 复制结果追加正文 → 保存并刷新持久化校验”的 **19 步核心闭环**上，这套契约门禁实战立功：

- **第一刀（清剿 72 处契约违规）**：首次点击完整回放，`require_replay` 瞬间拦下 **72 个违规项**（`71` 处 `:nth-match`/`:last-child` 位置选择器 + `1` 处未声明视觉断言）。我们将聊天回复定位器全部重构为稳定业务语义选择器，并显式剔除流式生成中的加载占位卡：
  `[data-chat-row]:has(article) article:not([data-testid="ai-loading-card"])`
- **第二刀（揪出 ProseMirror 富文本假写入真凶）**：红牌清零推进至第 16 步「刷新页面验证正文持久化」时断言突然挂掉——追加回复并按 `Meta+S` 保存后页面明明有正文且弹了成功提示，刷新后读回的 `after_reload_chapter_text` 却是空换行 `"\n"`！排查引擎 `runtime-values.jsonl` 变量快照才定位到根因：编辑器底层是 **ProseMirror（`.tiptap.ProseMirror`）**，Playwright 普通 `fill` 只改写外层 DOM 的 `textContent`，并未触发 ProseMirror 内部文档模型的状态事务，导致保存接口实际提交了一份空文档（若靠视觉 AI 看保存弹窗必漏无疑）。切换为真实焦点点击与键盘输入/粘贴事务后，DOM 与内部文档模型同步落库。
- **第三刀（消除 40ms 剪贴板异步竞态）**：点击「复制结果」后 `navigator.clipboard` 约需 `40ms` 异步落盘，立即读取会拿到空串。我们在捕获剪贴板前插入 `pw.wait .ant-message:has-text("复制")` 等待站点复制成功 Toast 出现，再执行 `containsNormalized` 数据流比对，最终达成 **19/19 步、`212` 个确定性节点、`0` AI 断言全绿发布**。

而在正式运行阶段，`UiExecutionService.java` 每次启动前都会实时核对引擎 `/health` 的 `runtimeFingerprint`，一旦环境漂移立即返回 **`409 stale_runtime`** 硬性熔断，必须通过零模型的 `revalidate` 刷新证明，绝不静默自愈掩盖故障：

```java
// automation/backend/.../service/UiExecutionService.java
JsonNode executable = resources.executable(
    v, () -> engine.call(actor, "GET", "/health", null).path("runtimeFingerprint")
);
String status = executable.path("status").asText();
// 正式执行只接受 ok；复验用于让 stale_runtime 恢复为 ok
if ("execute".equals(mode) && !"ok".equals(status)
    || "revalidate".equals(mode) && !Set.of("ok", "stale_runtime").contains(status)) {
    throw error(409, executable.path("reason").asText());
}
```

---

### 6. 对照基准定位与五条诚实工程边界

我们在仓库内配套建设了独立的 `replay-benchmark`（`5 类标准夹具 × 3 组适配器 × 20 轮` + 重排/重复/延迟/缺陷四类注入），专门用于在受控环境下量化验证缓存失配与 `false_pass` 假通过检出能力。同时，我们在架构文档与代码中主动划清了**五条诚实工程边界**：

| 边界编号 | 当前真实实现边界 | 原因与下一步演进锚点 |
| --- | --- | --- |
| **边界 01** | **单节点单进程引擎（`singleNode: true`）** | 当前调试会话、队列与文件锁落盘于 `/data`（单 Uvicorn worker）；因正式定义与证明已持久化进 MySQL，后续可无痛拆出无状态 `playwright-v1` Worker 池并升级 Redisson 锁 |
| **边界 02** | **飞书计划与功能用例单向只读拉取** | 执行结果仅存 `automation` 模块内部报告，本期不自动回写飞书状态或修改 `test-track` 原用例，杜绝污染上游用例库 |
| **边界 03** | **Go 覆盖率挂靠接口自动化（`:18900`）** | 基于 `go build -cover -covermode=atomic` 扣除启动后台代码采集语句覆盖率，归属接口测试链路而非 UI 覆盖率 |
| **边界 04** | **`runtimeFingerprint` 当前仍含模型配置** | 纯 `deterministic` 回放执行期已零模型调用，但指纹计算暂未与服务端模型路由解耦，改配置后需跑一次无模型 `revalidate` |
| **边界 05** | **`replay-benchmark` 为本地隔离夹具** | `5×20` 跑在本机回环夹具上用于机制回归验证，绝不外推冒充线上真实业务大盘成功率；Stagehand 亦未接入正式产品 |

---

## 三、架构设计常见权衡 FAQ

| 关键架构权衡问题 | 源码级实现与边界约束 |
| --- | --- |
| **Q1：既然 Midscene / Agent 有缓存能直接跑，为什么非要多此一举收敛成 `playwright-v1`？** | 核心是解决长链路慢（10～20min）、位置 XPath 脆断和最致命的 `false_pass`（主按钮坏了绕路点通、弹了保存 Toast 但后端落空文档）。探索期借 AI 寻路起草，回归期靠静态契约封杀 `aiAct`/`aiTap` 并在全新浏览器冷回放拿 `definition_hash` 钢印，实现零模型调用与零容忍抓虫。 |
| **Q2：被测页面含流式 AI 回复，每次输出文字都变，固化脚本怎么断言才不天天误报？** | 靠 `replay_contract.py` 的 **G5 三级断言分级**：界面态标 `deterministic_ui`；跨步复制粘贴标 `data_flow`（用本轮运行变量做 `containsNormalized`）；大模型回复标 `generative_content`，静态阶段直接禁止全文 `equals`，只准验 `nonEmpty`、`greater` 或 `uniqueAdded`，极少数纯视觉项须在 `visual_exceptions` 逐条声明路径和理由。 |
| **Q3：为什么不改 MeterSphere 原有的 JMeter 引擎，或者干脆独立建一套新平台？** | 独立建新平台要重造权限、项目空间和 `test-track` 用例同步，推广阻力大；而 JMeter `HashTree` 无法原生承载 SSE 流监听、ProseMirror 键盘事务、容器 `noVNC` 扫码和真机 SSH 反向隧道 CDP。旁路挂接 `qiankun` + `30s HMAC/Nonce` `HTTP/1.1` 签名网关，兼顾了底座复用与浏览器引擎纯粹性。 |
| **Q4：无桌面 Linux 容器怎么安全扫码？并发跑同账号怎么防短信验证码互踢？** | 每次扫码动态拉起独占 `1280x900 Xvfb` + 仅绑 `127.0.0.1` 的 `x11vnc`，凭 Java 签发的 `60s` 一次性单人 `display-ticket` 桥接 `noVNC`。登录完不存密码，只抽 `storageState` 做 `HKDF Encrypt-then-MAC + AAD` 加密；并发撞上验证码靠 `fcntl.flock` 文件排他锁让首进程登录落盘，后续任务直接复用新缓存。 |
| **Q5：单节点 `singleNode: true` 并发涨上来怎么水平扩展？** | 我们提前把所有正式版 `playwright-v1` 定义、契约与回放证明做成了 MySQL 不可变快照，登录态按单次临时文件注入。扩容只需两步：① 拆出无状态正式回放 Worker 池按需拉取 MySQL 快照执行；② 将单机 `fcntl` 登录锁平滑替换为 MeterSphere 现成的 Redisson 分布式锁。 |

---

 [← 上一篇

为什么不能信 AI 执行器的绿勾？UI 自动化三方案回放对照评测与假通过抓虫实验](/posts/ui-agent-false-pass-benchmark/) [下一篇 →

读 Figma 画板与飞书 PRD 写用例：为什么我们禁止 AI 提案直接入库？](/posts/multimodal-casegen-zero-trust-gates/)
