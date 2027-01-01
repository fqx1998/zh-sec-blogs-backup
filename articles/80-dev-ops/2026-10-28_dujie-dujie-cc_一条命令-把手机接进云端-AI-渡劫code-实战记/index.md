---
title: 一条命令，把手机接进云端 AI：渡劫code 实战记
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/41.html
published_at: '2026-10-28'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' Workers'
- ' 渡劫code'
- ' AI'
summary: 用一条命令让云端 AI 直接在手机上执行操作，整条链路的设计、踩坑和实测，全是真数字。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:29a4a23c921ef84343fffe668eaa81729ec8613545dbf738b8fdc57e7cbea2d9
---

> **原文标题**：一条命令，把手机接进云端 AI：渡劫code 实战记
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/41.html>
> **发布日期**：2026-10-28 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年10月28日·7 分钟

用一条命令让云端 AI 直接在手机上执行操作，整条链路的设计、踩坑和实测，全是真数字。

[![一条命令，把手机接进云端 AI：渡劫code 实战记](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-041.webp)

约 2,100 字7 分钟

今天下午我干了件之前一直觉得特麻烦的事：让跑在云端的 AI，直接在我手机上执行命令。

不是远程桌面，也不是 SSH 穿透啊。我就在 WorkBuddy 里打字，几百毫秒后命令在手机上跑完了，结果又回到对话里。我让它查机型、读时间、发短信、装 Ubuntu，全程我一根手指都没动。

撑着这件事的玩意儿叫渡劫code。这篇我就把整条链路拆开唠唠：为啥这么设计、踩了哪些坑、现在能拿它干啥。

## 为啥没直接开 SSH

最常见的方案是内网穿透加 SSH。可你真上手就会发现，有三个硬问题躲不掉：

- 手机在外网、在 NAT 后头，要么打洞要么靠中转，稳不稳全看运气；
- 为了能用，得开一个对公网暴露的端口，安全边界一下就没了；
- 手机随时切网、休眠、换 IP，长连接一断就再也连不回来。

所以我没选「让云端连进来」这条路，反过来干的：让手机主动连出去，保持一条长连接。这么一来手机压根不需要啥公网可达性，NAT、4G、WiFi 全无所谓，安全边界也还留在云端。

## 整条链路就三块

整条链路就三块，每块管的活儿都很窄：

1. 手机端 agent：一个单文件 Python，零第三方依赖，就靠标准库的 socket + ssl 实现 WebSocket；启动之后用一条长连接挂到云端，收到命令就在本地执行，把 stdout/stderr 和退出码传回去。
2. 云端中转：Cloudflare Worker 管鉴权、限流、审计；每台设备对应一个 Durable Object，天生就把「命令得送到哪条连接上」这事给解决了。
3. 接入层：账户级 API Key，前缀 dja_，D1 里只存 SHA-256 哈希，明文就创建的时候返回那么一次。

选 Durable Object 是这里面最关键的一步。早期我是把连接信息写进 D1，每回下发命令都去查表，结果状态有延迟：设备明明在线，表里还写 offline，命令直接给人拒了。改成一台设备一个 DO 之后，连接状态就活在 DO 的内存里，问它一次就知道真实情况。

TypeScript

```
// 每台设备一个 DO 房间，状态不做持久化查询
const room = env.TERMINAL_ROOM.get(env.TERMINAL_ROOM.idFromName(backendId));
const res = await room.fetch(new Request("https://do/exec", {
  method: "POST",
  body: JSON.stringify({ command, timeoutSec }),
}));
```

## 装 agent 压成一条命令

装 agent 这事，我一开始写成两步：先下载脚本，再手动带参数跑。真用起来别扭得很——用户得记住 backend-id 和 token 俩值，抄错一个就白忙活。

现在压缩成一条：

Shell

```
curl -fsSL https://cone.dujie.cc/install.sh | bash -s -- \
  --backend-id bk_你的设备ID \
  --token djt_你的令牌
```

脚本自己会判断发行版，Ubuntu、Debian、CentOS、Fedora、Alpine、Arch、macOS、Termux、WSL 都能跑；缺 Python 就按对应的包管理器装上；Termux 下还会顺手开个 wake lock。Windows 走 install.ps1，PowerShell 一行搞定。

装完得到的是个 dujiecode 命令，加 --service 就变常驻服务，加 --uninstall 干净卸载。不用 Docker，也不用 root。

## 一把 Key 打通全站

账户级 API 这做法比我想的还简单：在鉴权中间件里多加一个分支，认 X-API-Key 或者 Authorization: Bearer 里的 dja_ 前缀，校验过了就把用户身份塞进上下文。

这么干的好处是滚雪球式的——之前写好的 workspaces、conversations、shell、backends 那些接口，一行没改就全成了账户级 API。新加的 /api/v1 无非是给外部客户端提供更顺手的入口：

Shell

```
# 列设备
curl -H "X-API-Key: dja_xxx" https://cone.dujie.cc/api/v1/devices

# 在手机上执行
curl -X POST https://cone.dujie.cc/api/v1/devices/bk_xxx/exec \
  -H "X-API-Key: dja_xxx" -H "Content-Type: application/json" \
  -d '{"command":"uname -a","timeoutSec":30}'
```

安全上我做了三件事：Key 只存哈希、吊销即时生效、危险命令（rm -rf /、mkfs、dd 写块设备）直接 403 还写审计日志。每次 exec 都会在 audit_logs 里留一条记录。

## 踩过的坑，按我踩的顺序说

这部分可都是真金白银换来的，按我踩的顺序写。

### 1. 装完 36 秒就掉线

第一次连上那回，我清清楚楚看到「已连接」，然后切到别的 App 回了条消息，回来一看，我操，设备 offline 了。查时间戳：14:31:53 连上，14:32:29 断开，整整 36 秒。

原因是 Android 把后台的 Termux 给挂起了。解法分两层：脚本里自动执行 termux-wake-lock 拿到唤醒锁；再引导用户去系统设置里把 Termux 的电池策略改成「不限制」。光做前头那个不够，国产 ROM 的省电策略连唤醒锁都能给你一起清掉。

### 2. dpkg 被 Ctrl+C 打断

装 termux-api 那会儿网络卡住了，用户不耐烦按了 Ctrl+C，dpkg 锁就卡在半道上了，之后所有 pkg install 全失败。

修复是从云端直接下发 dpkg --configure -a，把中断的配置补完，再重装。这个坑让我反应过来一件事：远程排障本身就是刚需，那会儿要是只能靠用户口头描述报错，这事得来回扯好几轮。

### 3. 短信发不出去

termux-api 装好了，termux-sms-send 也在 PATH 里，一执行却报 SEND_SMS 权限被拒。

Android 的运行时权限不允许一个应用替另一个应用授权，pm grant 得要 root 或者 ADB。能做的就是用 am start 把 Termux:API 的权限页直接弹到用户面前，剩下那一下必须用户自己点。这一步没法自动化，也不该自动化。

### 4. 没有 WiFi，无线调试直接走不通

本来我想让手机自己连自己的 adbd，用 adb exec-out screencap 截屏、input tap 点击，能力最全。可无线调试得要 Wi-Fi 接口，用户当时只有移动数据，这条路当场就断了。

退回来改走无障碍服务。Android 11 之后 AccessibilityService 支持 takeScreenshot，能截屏、能读控件树、能模拟点击，而且重启之后自动恢复，不像无线调试每回开机都得重新配对。代价是要装一个申请无障碍的 App。

### 5. 普通应用拿不到屏幕

我还顺手验证了下，Termux 直接调系统命令到底行不行，两条都失败：

- /system/bin/screencap 返回 Failed to take screenshot —— 读屏幕得要系统级权限；
- /system/bin/uiautomator dump 报 app_process not found —— 得要 shell UID。

这也说明了为啥必须走无障碍或者 ADB，没有第三条捷径。

## 实测数字

全是真实数字，不是我拍脑袋编的：

- 云端下发 uname -a 到拿到结果：868ms（跨 Cloudflare 边缘 + 手机 4G）；
- 一条命令装完 agent：约 30 秒（不含 Python 首次安装）；
- 手机环境：Android / aarch64 / Python 3.14；
- 设备在线时长：开了唤醒锁之后就稳了，切 App 不再掉线。

## 现在能拿它干啥

对我来说最实用的几件：

- 在对话里直接让 AI 操作手机，不用切 App、不用描述报错，它自己看；
- 手机上装 proot-distro 跑 Ubuntu，云端一条命令就把 Linux 环境调起来干活；
- 批量处理文件、跑脚本、发短信、查相册，都在同一条通道里；
- 把手机当一台随时在线的开发机，WorkBuddy 里说一句就开始执行。

对别人来说用处可能更实在：给家里旧手机续命当服务器、远程帮爸妈处理手机问题、做自动化测试的真机节点。

## 想试的话，三步走

想试的话，三步走：

Shell

```
# 1. 注册后在工作台创建设备，拿到 device-id 与 token
# 2. 在手机或任意 Linux 上跑这一条
curl -fsSL https://cone.dujie.cc/install.sh | bash -s -- \
  --backend-id bk_xxx --token djt_xxx

# 3. 云端验证
curl -H "X-API-Key: dja_xxx" \
  https://cone.dujie.cc/api/v1/devices
```

官网在 https://cone.dujie.cc，一条命令安装、账户级 API、设备管理这些，首页都写清楚了。

远程执行命令这事 SSH 二十年前就能干，不新鲜。真正好用是把它接进对话里，AI 自己看结果、自己改错、自己往下走。通道一通，手机就不只是个终端了。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# Workers](/tag/Workers)[# 渡劫code](/tag/%25E6%25B8%25A1%25E5%258A%25ABcode)[# AI](/tag/AI)
