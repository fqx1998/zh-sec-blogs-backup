---
title: Ret2Shell 平台与 k3s 数据迁移事故
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/operation/ret2shell.html
published_at: '2026-12-24'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Ret2Shell
- PostgreSQL
- Helm
- Kubernetes
summary: 实验室的 CTF 平台 Ret2Shell 跑在服务器上的 k3s 里，由 ret2boot 这个安装器负责引导和升级。2026 年 6 月 28 日凌晨的一次升级让平台看起来
license: 版权归原作者所有
content_hash: sha256:6e170e7bcc99f7da498cb88a934fc800920fe89c6c0fa77c8a84aa9a6501a60d
---

> **原文标题**：Ret2Shell 平台与 k3s 数据迁移事故
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/operation/ret2shell.html>
> **发布日期**：2026-12-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/12/24大约 3 分钟运维指南KubernetesHelmPostgreSQLRet2Shell

---

实验室的 CTF 平台 Ret2Shell 跑在服务器上的 k3s 里，由 `ret2boot` 这个安装器负责引导和升级。2026 年 6 月 28 日凌晨的一次升级让平台看起来"数据全没了"，实际是 PostgreSQL 的数据目录在新旧 chart 之间换了位置。这次事故值得单独记下来。

##

- `ret2boot` 把 Ret2Shell 安装到 **k3s** 上，再用 **Helm** 管理 `ret2shell` release。
- 平台工作负载位于 `ret2shell-platform` 命名空间，至少包含：
  - `ret2shell-platform-0`：平台主服务；
  - `ret2shell-postgresql-0`：PostgreSQL，StatefulSet；
  - `ret2shell-valkey-0`：缓存；
  - `ret2shell-victoria-logs-0`：日志；
  - `ret2shell-registry`：平台镜像仓库。
- 所有持久卷都是本地 PV，宿主机目录在 `/srv/ret2shell/backend/storage/` 下，例如数据库卷 `database-pv1`、缓存卷 `cache-pv1`、日志卷 `logs-pv1`、镜像仓库卷 `registry-pv1`。
- 平台入口是 `http://172.16.173.140/`。平时用 `ret2boot update` 升级，二进制和 Helm chart 缓存分别在 `~/.cache/ret2shell/ret2boot` 与 `/var/cache/ret2shell/ret2boot/charts`。

##

升级前平台是 `ret2shell-3.10.11`，执行 `ret2boot update` 升到 `ret2shell-3.11.2` 后，用户看到的是空的数据库，误以为数据被清掉了。

排查时先确认了几件事：

1. k8s 里的 PVC/PV 仍然绑定在 51 天前创建的本地卷上，**卷没有丢，也没有被重新分配**；
2. 数据库卷 `database-pv1` 下同时出现了两个目录：旧的 `18/docker` 和升级后新建的 `data`；
3. 3.11.2 的 StatefulSet 把 PVC 挂到 `/var/lib/postgresql`，并用 `PGDATA=/var/lib/postgresql/data` 启动；
4. 旧版本的数据实际在 `18/docker`（约 66 MB），新版本在同一个 PV 里用 `data` 初始化了一个全新的空 PostgreSQL 集群。

也就是说，数据还在磁盘上，只是新 chart 换了一个 `PGDATA` 路径，让 PostgreSQL 在同一个卷里"另起炉灶"。

##

恢复过程做了三层备份，再回退：

```bash
# 1. 备份当前正在跑的数据库逻辑内容
pg_dumpall > current-running-pg-dumpall.sql

# 2. 打包整个 database-pv1 本地 PV
tar -czf database-pv1.tar.gz /srv/ret2shell/backend/storage/database-pv1

# 3. 导出 Helm 历史与当前 manifest，确认 revision
helm history ret2shell -n ret2shell-platform
helm get manifest ret2shell -n ret2shell-platform > helm-manifest-current.yaml
```

然后把旧集群目录 `18/docker` 的内容复制到新路径 `database-pv1/data`，让当前 Pod 能看到旧数据，再回到旧版本 `ret2shell-3.10.11`，数据恢复可见。备份文件留在 `/home/slsec/ret2shell-recovery-*` 目录中。

最后再跑 `ret2boot update` 时又遇到另一个问题：升级流程要求调用 `gh auth token` 拉取 GitHub release 元数据，非交互环境下没有可用的 GitHub token，于是卡在拉取 release 信息，不是数据问题。升级需要管理员在服务器上先完成 `gh auth login`，或确保环境里能拿到 token，再交互执行。

##

- **PV 在 ≠ 数据在旧路径**：本地 PV 的 `hostPath` 目录没变，不代表新版本仍从同一个子目录读数据。升级前先对比新旧 chart 的挂载点和 `PGDATA`。
- **PostgreSQL 遇到空目录会初始化新库**：不会报错提示"这里原来有库"，所以看起来像数据被清空，实际上只是换了目录。
- **升级前固定做备份**：至少保留整个 PV 的 tar 包和一份逻辑 `pg_dumpall`，Helm manifest/history 也一并导出，方便定位路径差异。
- **升级脚本可能依赖交互凭据**：`ret2boot update` 依赖 `gh auth token`，非交互运行前先确认认证状态。

最近更新: 2026/12/24 00:46

贡献者: kanaDE
