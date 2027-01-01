---
title: 让 AI agent 拉 GitHub 仓库总是超时怎么办，先定位卡在哪一层
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/83.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 13-network-system
tags:
- ' TypeScript'
- ' 独立开发'
- ' 调试'
summary: agent 拉仓库卡住，直接加 --depth 1 常常只是碰运气。这篇用一条只读命令把卡点分层定位出来，再对号入座地修，覆盖非交互等输入、代理没传、IPv6 黑洞、仓库过大和外层超时打断五种高频原因。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:547469449f163c8d746b9e5f53765c9b490157a293b9b19a5520ac758572ce4e
---

> **原文标题**：让 AI agent 拉 GitHub 仓库总是超时怎么办，先定位卡在哪一层
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/83.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·6 分钟

agent 拉仓库卡住，直接加 --depth 1 常常只是碰运气。这篇用一条只读命令把卡点分层定位出来，再对号入座地修，覆盖非交互等输入、代理没传、IPv6 黑洞、仓库过大和外层超时打断五种高频原因。

[![让 AI agent 拉 GitHub 仓库总是超时怎么办，先定位卡在哪一层](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-083.webp)

约 1,800 字6 分钟

让 agent 去拉一个 GitHub 仓库，任务卡在那里不动，最后超时失败。很多人第一反应是加 `--depth 1` 浅克隆。有时候管用，有时候照样卡，于是再试别的参数，一圈试下来也不知道到底哪一项起了作用。

问题出在顺序上。拉仓库卡住不是一种病，是很多种病表现出同一个症状。网络、鉴权、代理、仓库大小、agent 自己的超时设置，任何一层卡了都表现为"超时"。不加区分地调参数，等于蒙着眼换药。正确做法是先花几秒看清楚它停在哪一层。

## 先用一条只读命令分层定位

**现象** agent 卡在 clone 阶段，看不出是连不上、在等输入还是在下载对象。

**定位** 在 agent 那个环境里跑这条命令。它只读、不落盘、不下载对象，却能同时验证 DNS、TLS、代理、鉴权和引用协商。

Shell

```
GIT_TRACE=1 GIT_CURL_VERBOSE=1 GIT_TRACE_PACKET=1 GIT_TERMINAL_PROMPT=0 \
  timeout 30 git ls-remote https://github.com/OWNER/REPO.git 2>&1 | tail -50
```

再补两条分层计时，看清每一段花了多久。

Shell

```
curl -sS -o /dev/null -w 'dns=%{time_namelookup} tcp=%{time_connect} tls=%{time_appconnect} ttfb=%{time_starttransfer} total=%{time_total} ip=%{remote_ip}\n' https://github.com/
curl -6 -sS -m 5 -o /dev/null -w 'v6=%{http_code}\n' https://github.com/
curl -4 -sS -m 5 -o /dev/null -w 'v4=%{http_code}\n' https://github.com/
```

**验证** 看 trace 停在哪一行。停在 `Are you sure you want to continue connecting` 或 `Username for`，是等输入；停在 `Trying ...:22`，是 SSH 或代理；`connect` 阶段一直卡到超时，多半是 IPv6；`Receiving objects` 长时间不动，是仓库太大。

下面按这几种卡点分别说修法。

## 卡在等输入怎么办

**现象** trace 里出现 SSH host key 确认提示，或者 `Username for 'https://github.com'`，进程停在那里等人打字。

**原因** agent 是非交互环境，没有终端可以输入。git 一旦要确认 host key 或账号密码，就会一直挂起。

**修复** 把所有交互关掉，改用凭据。HTTPS 用 PAT，并把终端口令提示设为零。

Shell

```
export GIT_TERMINAL_PROMPT=0
git clone https://<TOKEN>@github.com/OWNER/REPO.git
```

SSH 方式用 batch 模式，自动接受新 host key。

Shell

```
ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new git@github.com -T
```

**验证** 同样的命令再跑一次，不再出现任何提示，几秒内返回。

## 代理变量没传给子进程怎么办

**现象** trace 卡在连接阶段，但你在宿主机上手动能通。

**原因** 代理变量大小写不一致，或者只设了一套，agent 拉起的子进程没继承到。还有一种是协议走 SSH，而 HTTP 代理对 SSH 根本不生效。

**修复** 大小写两套变量都设上。

Shell

```
export https_proxy=http://HOST:PORT
export HTTPS_PROXY=http://HOST:PORT
export http_proxy=http://HOST:PORT
export HTTP_PROXY=http://HOST:PORT
export NO_PROXY=localhost,127.0.0.1
```

SSH 协议要么改走 `ssh.github.com:443` 借 HTTPS 端口，要么在 git 配置里指定代理。

Shell

```
git config --global http.proxy http://HOST:PORT
```

**验证** `git ls-remote` 能列出远端引用，说明代理链路通了。

## IPv6 黑洞怎么办

**现象** DNS 解析到了 AAAA 记录，connect 阶段一直卡到超时，curl 计时里 tcp 那一段长得离谱。

**原因** 环境没有真正的 IPv6 出口，但 DNS 返回了 IPv6 地址，连接一直等不到回应。

**修复** 强制走 IPv4，或者让 git 用 HTTP/1.1。

Shell

```
git -c http.version=HTTP/1.1 clone https://github.com/OWNER/REPO.git
```

彻底一点就在系统层面关掉 AAAA 解析，或者给这个域名在 hosts 里只留 IPv4。

**验证** `curl -4` 秒回而 `curl -6` 超时，就能确认是这个原因。

## 仓库太大或历史太深怎么办

**现象** trace 停在 `Receiving objects`，进度极慢，agent 等不到完成。

**原因** 默认 clone 会拉全部分支的全部历史对象。大仓库加上深历史，agent 的超时窗口根本不够。

**修复** 只要最新代码，就用浅克隆，顺带去掉标签和多余分支。

Shell

```
git clone --depth 1 --single-branch --no-tags https://github.com/OWNER/REPO.git
```

只需要仓库里某个子目录，用稀疏检出连大文件一起跳过。

Shell

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/OWNER/REPO.git
cd REPO && git sparse-checkout set path/to/need
```

**验证** clone 在几十秒内结束，工作区里有你需要的文件。

## LFS 和子模块二次拉取怎么办

**现象** 主仓明明拉完了，任务又卡住很久。

**原因** LFS 大文件在主仓完成后才开始下载，子模块也要再拉一遍。agent 的超时往往就耗在这第二段上。

**修复** 跳过 LFS 文件的自动下载，子模块延后再取或只拉浅层。

Shell

```
export GIT_LFS_SKIP_SMUDGE=1
git clone --shallow-submodules --depth 1 https://github.com/OWNER/REPO.git
```

**验证** 主仓快速完成，LFS 指针文件留在本地不阻塞任务。

## git 不会因为慢而自己停下来

**现象** 网速掉到每秒几 KB，git 一直挂着不报错，直到 agent 外层超时把它杀掉。

**原因** git 默认没有低速中断机制。慢和卡在它看来是一回事，都会一直等。

**修复** 给 git 显式设低速阈值，低于这个速度就自己失败，好让 agent 尽早拿到错误去重试，而不是干等。

Shell

```
git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=30 \
  clone --depth 1 https://github.com/OWNER/REPO.git
```

**验证** 网速过慢时命令在三十秒内自行退出并报错，不再拖到外层超时。

## 被限流或证书拦截怎么办

**现象** 偶发 429 或连接被重置，或者报 `SSL certificate problem`。

**原因** 共享出口 IP 被 GitHub 限流，或者环境里有 TLS 中间拦截、CA 证书缺失。

**修复** 用 token 提高配额并加重试退避；证书问题则修正 CA 路径。

Shell

```
export GIT_SSL_CAINFO=/path/to/ca-bundle.crt
```

**验证** 换 token 后限流消失，指定 CA 后 TLS 报错消失。

## 速查

| 卡在哪一层 | trace 里的信号 | 修法 |
| --- | --- | --- |
| 等输入 | host key 或 Username 提示 | `GIT_TERMINAL_PROMPT=0`，改用 PAT 或 batch SSH |
| 代理没传 | 连接阶段挂起，宿主机手动能通 | 大小写两套代理变量都设，SSH 走 443 端口 |
| IPv6 黑洞 | connect 卡到超时，curl -6 不通 | 强制 IPv4 或 HTTP/1.1 |
| 仓库太大 | Receiving objects 极慢 | `--depth 1 --single-branch --no-tags`，必要时稀疏检出 |
| LFS/子模块 | 主仓完成后又卡住 | `GIT_LFS_SKIP_SMUDGE=1`，`--shallow-submodules` |
| 慢速挂起 | 低速一直不中断 | `lowSpeedLimit` 加 `lowSpeedTime` |
| 限流/证书 | 429、重置、SSL 报错 | 用 token，修正 CA 路径 |

遇到 agent 拉仓库超时，先跑最上面那条 `ls-remote`。它几秒钟就能告诉你卡在哪一层，然后对号入座改一处参数。比把五个参数全加一遍再祈祷管用得多。

✿

感谢阅读，希望这篇记录对你有用。

[# TypeScript](/tag/TypeScript)[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)[# 调试](/tag/%25E8%25B0%2583%25E8%25AF%2595)
