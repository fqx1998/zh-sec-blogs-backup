---
title: 健康检查接口返回 200，为什么切流量瞬间还是全挂？ · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/beyond-health-200-traffic-cutover-verification
published_at: '2026-11-18'
archived_at: '2027-01-01'
category: 06-cloud-container
tags: []
summary: 只需轻量探针的场景：本机 docker compose 调样式、不接生产流量的演示沙箱，或仅确认容器端口已监听。此类环境测一次轻量接口即可，不必持续注入合成样本。
license: 版权归原作者所有
content_hash: sha256:7cc457300751e0387142830e9b9a5046bea24072d7d66f5a75a8faae5b82e5a4
---

> **原文标题**：健康检查接口返回 200，为什么切流量瞬间还是全挂？ · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/beyond-health-200-traffic-cutover-verification>
> **发布日期**：2026-11-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 健康检查接口返回 200，为什么切流量瞬间还是全挂？

中文   Architecture  发布于 2026-11-18 · 约 14 分钟阅读

#Langfuse实战#质量架构#基础设施

---

## 一、适用边界：何时只需轻量探针，何时必须上六层就绪与合成回读？

1. **只需轻量探针的场景**：本机 `docker compose` 调样式、不接生产流量的演示沙箱，或仅确认容器端口已监听。此类环境测一次轻量接口即可，不必持续注入合成样本。
2. **必须执行六层就绪与切流合成回读的场景**：生产自托管集群蓝绿切流、升级 v4 镜像、调整 ClickHouse 表结构或 S3/MinIO 桶权限。此时把单点 HTTP `200` 当成全链路就绪，极易引发线上报错与静默丢包。

---

## 二、朴素 `/health 200` 假绿灯反模式 vs 六层就绪回读门禁：八幕解剖

### 01｜表层 200 切流惨案：绿灯合闸引爆报错与静默断流

切流事故常发生在“探针全绿”瞬间：新集群 `/api/public/health` 返回 `200 OK`，负载均衡切入 `100%` 流量，上游瞬间飙出每秒上百条 `500`，看板却半条新 `Trace` 都没有。病根在于：**进程活着，绝不等于六组件写入消费链路已就绪**。

### 02｜假绿灯法医取证：揭穿默认不查库与网关 `503 unconfigured` 反例

核对官方端点定义，可见三处盲区：

- **默认 `/api/public/health` 不查库**：仅证明 Web 进程未死锁；须加 `?failIfDatabaseUnavailable=true` 才查关系库，且仍不覆盖 ClickHouse、MinIO 与异步消费。
- **`/api/public/ready` 仅管停机摘流**：收到 `SIGTERM / SIGINT` 返回 `500` 通知网关摘流，并非业务验收。
- **真实采样反例**：同一部署采样中，Web `health/ready` 与 MinIO `liveness` 均为 `200`，Gateway `/health` 也是 `200`，但 Gateway `/ready` 报 `503 unconfigured`（`RISK`）——证明进程存活绝不等于配置可用。

### 03｜三层探针解耦：为什么重型读写塞进 `livenessProbe` 会重启雪崩？

若把多库查询或合成写入塞进 5 秒一次的 K8s `livenessProbe`，下游 ClickHouse 抖动 2 秒就会触发 kubelet `SIGKILL`，引发全组容器连环重启风暴（`CrashLoopBackOff`）。生产探针必须拆成三层：**轻量 `livenessProbe` 保进程心跳**、**带参 `readinessProbe` 管故障摘流**、**重型六层读写回读放进切流前金丝雀门禁一次性执行**。

### 04｜双轨动态推演：表层假绿灯半路丢包 vs 六层核对同号回读闭环

双轨对照一目了然：上方反模式见 Web `200` 即放流，报文在 S3/MinIO 撞上 `403` 或卡在停滞队列里，ClickHouse `observations` 零落盘；下方正解先核齐六路组件，再投递带固定 32 位十六进制 `trace_id` 的金丝雀 OTLP 请求并刷盘，直至用同一编号原样回读才准合闸。

### 05｜切流前金丝雀门禁：单列核查 Worker 防停滞探针与同号回读脚本

Web 的 `ready 200` 无法代表消费者状态。切流脚本须单查 `langfuse-worker` 专属端点 `/api/health?failIfQueueConsumptionStuck=true`（双写迁移期可叠 `failIfEventPropagationStuck=true`），随后发送合成 Span 并轮询回读；若缺项目密钥无法真实写入，必须返回退出码 `2` 锁死 `BLOCKED`。

### 06｜六路故障隔离电路：任一底座退化精准摘流而不乱杀容器

自托管 v4 六大单元耦合运行：MinIO `liveness 200` 却无 `PutObject` 写桶权时，合成写入报错直接拦停切流；Redis 断连或 Worker 消费停滞时，总闸仅摘除流量而不误杀存活容器；Gateway 报 `503 unconfigured` 时立即记 `RISK` 禁放上线。

### 07｜四级切流证据矩阵：严分 `sampled-pass` 与 `e2e-verified`

审计台账须按四级定级：① **`sampled-pass`**（单点 `200` 采样可达）；② **`write-observed`**（OTLP 写入拿到回执与 `trace_id`）；③ **`e2e-verified`**（刷盘消费后按同一 `trace_id` 原样回读）；④ **`BLOCKED / RISK`**（缺密钥、Worker 未验或网关未配置）。重启恢复与备份还原演练未跑完前，灾备项一律保留风险签。

### 08｜战情收口：焊死切流同号回读铁律，迎接 `LF-18` AI Gateway 验真

本期唯一动作：**拆开轻量存活与六层就绪核对，切流前必跑合成写入与同一 `trace_id` 回读（缺凭据锁死 `BLOCKED`）**。探针验准后，AI Gateway 容器跑起来了，怎么验真上游路由、四级美元预算硬熔断与 `traceparent` 零代码串联？下一篇专栏文章 拆解。

---

## 三、最小可复用配置与代码：K8s 探针分离 YAML + Python 切流门禁

```yaml
# k8s/langfuse-probes.yaml — 严禁把重型多库写入塞进 livenessProbe
apiVersion: apps/v1
kind: Deployment
metadata:
  name: langfuse-web
spec:
  template:
    spec:
      containers:
        - name: langfuse-web
          image: langfuse/langfuse:4.79.0
          livenessProbe:
            httpGet: { path: /api/public/health, port: 3000 }
            periodSeconds: 10
            timeoutSeconds: 3
          readinessProbe:
            httpGet:
              path: /api/public/health?failIfDatabaseUnavailable=true
              port: 3000
            periodSeconds: 5
            timeoutSeconds: 3
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: langfuse-worker
spec:
  template:
    spec:
      containers:
        - name: langfuse-worker
          image: langfuse/langfuse-worker:4.79.0
          livenessProbe:
            httpGet: { path: /api/health, port: 3030 }
            periodSeconds: 10
          readinessProbe:
            httpGet:
              path: /api/health?failIfQueueConsumptionStuck=true
              port: 3030
            periodSeconds: 10
```

```python
# scripts/canary_readiness_gate.py (0=e2e-verified, 1=FAIL, 2=BLOCKED)
import base64, json, os, secrets, sys, time, urllib.error, urllib.request

WEB = os.getenv("LANGFUSE_HOST", "https://langfuse.example.org").rstrip("/")
WORKER = os.getenv("LANGFUSE_WORKER_HOST", "http://langfuse-worker.example.internal:3030").rstrip("/")
GW = os.getenv("AI_GATEWAY_HOST", "").rstrip("/")
PK = os.getenv("LANGFUSE_PUBLIC_KEY", "")  # e.g. pk-lf-example
SK = os.getenv("LANGFUSE_SECRET_KEY", "")  # e.g. sk-lf-example

def halt(code: int, tag: str, msg: str) -> None:
    print(f"[{tag}] {msg}", file=sys.stderr)
    sys.exit(code)

def chk_get(url: str, name: str) -> None:
    try:
        with urllib.request.urlopen(url, timeout=4.0) as r:
            if r.status != 200:
                halt(1, "FAIL", f"{name} status={r.status}")
    except urllib.error.HTTPError as e:
        halt(1, "RISK" if e.code == 503 else "FAIL", f"{name} HTTP {e.code}")
    except Exception as e:
        halt(1, "FAIL", f"{name} error: {e}")

def main() -> None:
    chk_get(f"{WEB}/api/public/health?failIfDatabaseUnavailable=true", "web-db")
    chk_get(f"{WEB}/api/public/ready", "web-ready")
    chk_get(f"{WORKER}/api/health?failIfQueueConsumptionStuck=true", "worker-queue")
    if GW:
        chk_get(f"{GW}/ready", "gateway-ready")

    if not (PK and SK) or PK == "pk-lf-example":
        halt.")

    tid, sid, ns = secrets.token_hex(16), secrets.token_hex(8), str(time.time_ns())
    auth = base64.b64encode(f"{PK}:{SK}".encode()).decode()
    body = json.dumps({
        "resourceSpans": [{"scopeSpans": [{"spans": [{
            "traceId": tid, "spanId": sid, "name": "lf17-cutover-canary",
            "kind": 1, "startTimeUnixNano": ns, "endTimeUnixNano": ns,
        }]}]}]
    }).encode()
    w_req = urllib.request.Request(
        f"{WEB}/api/public/otel/v1/traces",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Basic {auth}",
            "x-langfuse-ingestion-version": "4",
        },
        method="POST",
    )
    with urllib.request.urlopen(w_req, timeout=6.0) as wr:
        if wr.status >= 300:
            halt(1, "FAIL", f"OTLP write HTTP {wr.status}")

    deadline = time.monotonic() + 20.0
    while time.monotonic() < deadline:
        r_req = urllib.request.Request(
            f"{WEB}/api/public/traces/{tid}",
            headers={"Authorization": f"Basic {auth}"},
        )
        try:
            with urllib.request.urlopen(r_req, timeout=4.0) as rr:
                if json.loads(rr.read().decode()).get("id") == tid:
                    print(f"[PASS / e2e-verified] trace_id={tid} read back OK.")
                    sys.exit(0)
        except urllib.error.HTTPError as e:
            if e.code != 404:
                halt(1, "FAIL", f"Readback HTTP {e.code}")
        time.sleep(1.5)
    halt(1, "FAIL", f"trace_id={tid} readback timed out (check MinIO/Redis/Worker/CH).")

if __name__ == "__main__":
    main()
```

---

## 四、双面成本与失效边界账本

| 探针与门禁层级 | 生产防线收益 | 隐性工程代价与失效边界（必须设防） |
| --- | --- | --- |
| **`livenessProbe`（轻量 `/api/public/health`）** | 仅监控进程死锁，免疫下游存储瞬时抖动导致的连环杀容器风暴 | **零业务代表性**：默认不查数据库，绝不可用作切流放行依据。 |
| **`readinessProbe` + Worker `/api/health`** | 支持优雅摘流，靠 `failIfQueueConsumptionStuck=true` 揪出消费停滞 | **跨组件盲区**：无法单独证明 S3 写桶权限或 ClickHouse 单表可写。 |
| **Gateway `/ready` 配置核查** | 暴露 `503 unconfigured` 风险节点，拦截未配密钥路由的半成品 | **上游配额盲区**：`200` 不代表上游模型配额充足或预算熔断生效。 |
| **切流前金丝雀同 `trace_id` 回读** | 端到端贯通六组件拿到 `e2e-verified` 硬证据后再切生产流量 | **污染与灾备边界**：合成流量须打标隔离评测分母；不替代备份恢复演练。 |

---

## 五、工程收束

守住切流底线靠的不是盯住一个 `200 OK` 绿标，而是**将轻量存活、六层独立就绪与切流前同 `trace_id` 合成回读严密解耦，缺凭据时诚实锁死 `BLOCKED`**。下一篇专栏文章：AI Gateway 容器跑起来了，怎么验真上游路由、四级美元预算硬熔断与 `traceparent` 零代码串联？

评测不是排名，是决策证据。

 [← 上一篇

Langfuse 全面转向 v4 与 OpenTelemetry，老代码怎么平滑迁移？](/posts/langfuse-v4-opentelemetry-migration-guide/) [下一篇 →

AI Gateway 容器跑起来了，怎么验真上游路由与预算熔断？](/posts/ai-gateway-routing-budget-circuit-breaker/)
