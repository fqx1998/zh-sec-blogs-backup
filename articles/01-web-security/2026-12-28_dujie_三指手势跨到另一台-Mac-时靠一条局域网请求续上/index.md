---
title: 三指手势跨到另一台 Mac 时靠一条局域网请求续上
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/143.html
published_at: '2026-12-28'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 少数派 Matrix 精选文章用 BetterTouchTool 的 Web Server 与 Named Trigger 接住通用控制不转发的三指手势，端口 12345 加 0.02 秒延时就能把动作送给另一台 Mac。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:74245dfdab72509f34de7348a2d3b6ca0ac9f9b871d70f291dbbd27f38421fd7
---

> **原文标题**：三指手势跨到另一台 Mac 时靠一条局域网请求续上
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/143.html>
> **发布日期**：2026-12-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月28日·6 分钟

少数派 Matrix 精选文章用 BetterTouchTool 的 Web Server 与 Named Trigger 接住通用控制不转发的三指手势，端口 12345 加 0.02 秒延时就能把动作送给另一台 Mac。

[![三指手势跨到另一台 Mac 时靠一条局域网请求续上](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-143.webp)

约 1,800 字6 分钟

少数派 Matrix 精选在 12 月 22 日刊出 Johnny Mnemonic 写的「用 BetterTouchTool 让双 Mac 跨屏共享触控板手势」，标注 7 分钟阅读，文首还写明由 Gemini Neon 辅助完成。作者桌面上是一台 MacBook Air 和一台 Mac Mini，开启苹果通用控制后，光标从笔记本屏幕边缘滑过去，打字、滚动、拖文件都很顺，唯独三指手势过不去。三指轻点关标签页、三指左右滑切标签在笔记本上早成了肌肉记忆，光标落到 Mac Mini 上再照常一划，屏幕没有反应。

卡住的原因写在文章开头，苹果没有给通用控制开放第三方接口，跨屏时系统只转发基础指针移动、点击和键盘输入，多指触控板手势不会送到另一台 Mac。作者的解法也没去碰系统私有能力，而是把一次手势拆成两段，主控端识别手势并按光标位置分流，光标已经跨屏就发一条局域网指令，让被控端的 BetterTouchTool 补做动作。分流开关借了 macOS 的一个现成状态，光标通过通用控制进入另一台机器时，主控端前台进程会自动变成 `com.apple.universalcontrol`，这串标识被原样写进了后续所有触发条件。

被控端 Mac Mini 的配置落在 BetterTouchTool Settings 的 Web Server 页。勾选启用 Webserver 后，端口填 `12345`，监听地址填 `0.0.0.0` 允许局域网访问，再设一个自定义 Shared Secret 当口令。接着在 Automations & Named & Other Triggers 里建三个 Named Trigger，名字分别是 `close_tab`、`swipe_left`、`swipe_right`。每个 Trigger 都按同一顺序排三步动作，先 Activate/Bring to Front Window Under Cursor 激活光标下的窗口，再 Delay next action by 0.02 Seconds 等 20 毫秒让焦点生效，最后用 Run Apple Script (async in background) 模拟快捷键。

三个脚本对应三组按键。`close_tab` 发 `⌘ W`，`swipe_left` 发 `⌘ ⇥`，`swipe_right` 发 `⇧ ⌘ ⇥`，都用 System Events 的 keystroke 语法写。单键的写法是 `tell application "System Events" to keystroke "w" using command down`，带上 Shift 的那条要把修饰键放进花括号，写成 `using {command down, shift down}`。文章特意提醒 Trigger 名称要和后面脚本里的 `trigger_name` 逐字一致，别混进中文或括号备注，否则匹配不上。20 毫秒这段等待也不是随手填的，焦点还没切过去就发按键，快捷键会落到旧窗口上。AppleScript 选了 async in background 的异步执行方式，动作交给后台去跑，手势本身不必等脚本返回。

主控端 MacBook Air 在 Trackpad 页面给每个手势配一正一反两条规则。原有的 `3 Finger Click`、`3 Finger Swipe Left`、`3 Finger Swipe Right` 在 Trigger Conditions 里统一补上 `active_app_bundle_identifier != "com.apple.universalcontrol"`，保证光标还在本地时照旧执行。新建的三条跨屏手势用互斥条件 `active_app_bundle_identifier == "com.apple.universalcontrol"`，动作选 Execute Shell Script / Task，Launch Path 填 `/bin/bash`，Parameters 填 `-c`。本地与转发两条路靠同一串前台进程标识分开，不会因为同名手势同时命中而双触发。

转发的命令是一行 curl，打到 Mac Mini 的局域网地址加 `/trigger_named/`，查询串里带 `trigger_name` 和 `shared_secret`。文中示例把 IP 写成占位的 `xxx.000.00`，口令用 `btt123`，三个手势各指向 `close_tab`、`swipe_left`、`swipe_right` 三个触发名。参数组合写得讲究，`--noproxy '*'` 绕开 Clash、Surge 一类系统代理，免得局域网请求被送进代理通道，`--max-time 2` 把等待卡在 2 秒，末尾 `>/dev/null 2>&1 &` 让进程静默跑在后台，手势不卡顿。整套东西没有装新软件，也没有另写守护进程，靠 BetterTouchTool 自带的 Web Server 和 Shell 动作就接上了。

这里有个容易被忽略的代价。Shared Secret 是随查询串走明文 HTTP 的，同一局域网里抓包就能看到口令，所以这个自定义密码只适合当防止误触的本地凭据，别拿去复用别的密码。另外触发名和口令写死在三条 Shell 脚本里，改一次口令要同时改三处，原文没有提供集中配置的地方，维护时得自己记住这个对应关系。这两点是我照着配置推出来的代价，作者没有把它们列进避坑清单。

排查顺序在原文里排得清楚，先区分手势有没有被 BTT 收到，再区分网络有没有把请求送到。HUD Overlay 用来验证本机捕获，Run Script Now 和 Result 输出用来看 curl 的报错，Variables & Scripting 的 Logs 则能确认跨屏瞬间前台进程是不是真的切到了 `com.apple.universalcontrol`。按这个次序走，系统拦截、条件写错、Webserver 未开、IP 漂移这四类问题能一层层分开，不至于对着一个没反应的手势盲改。

作者把实测踩到的四个坑单列出来，这部分比原理更值钱。通用控制容易在系统层拦掉物理按压 `3 Finger Click`，轻点 `3 Finger Tap` 和左右滑动能稳定被 BTT 捕获；某个手势没反应时，先清空它的 Condition 并打开 HUD Overlay，连弹窗都不出就说明被系统截走，直接换轻点。屏幕冒出手势选择框，说明本地版和转发版同时命中，回头检查本地手势有没有漏加那个不等条件。调不通时把静默重定向删掉，点 Run Script Now 看 Result 输出，报 `Connection timed out` 多半是 Webserver 没开或局域网 IP 变了，也可以去 Variables & Scripting 的 Logs 里核对是否出现 `app: com.apple.universalcontrol` 和 `triggering action`。

还有个反直觉的副作用。改完条件后，MacBook Air 本地的 `3 Finger Click` 可能突然失灵，作者的恢复办法是把动作从 `Click PRESS DOWN` 拖到上方的 `Click RELEASE`，再重启一次 BTT 清掉状态缓存。长期用下去还得处理地址漂移，路由器重启后 Mac Mini 的 IP 可能变，建议在路由器后台绑定静态 IP，或者在 Mac Mini 终端跑 `echo "$(scutil --get LocalHostName).local"`，把脚本里的 IP 换成 `.local` 主机名。被控端的 BTT 也要设开机自启，Webserver 保持常开。

这套接法我看重的是成本低、每一步都能核对，端口、触发名、延时和 AppleScript 都摊在明面上，出问题时照着日志逐段排查就行。它脆弱的地方也很清楚，可靠性压在 `com.apple.universalcontrol` 这串前台进程标识和局域网可达性上，一旦 BetterTouchTool 改了 Web Server 的参数格式，或者系统调整了通用控制切换时的进程名，两条互斥条件就得跟着改。原文给的是排查路径，没有给长期兼容承诺，我也还没在自己的两台设备上照着配一遍实测，手上的判断只到纸面核对这一层。

对已经在用 BTT 三指手势的人来说，这篇文章省掉的是重新记一套跨屏操作的负担，值得照着试一次。只用通用控制默认手势的人，大概不需要多开一个 `12345` 端口。

素材来源

- [少数派 Matrix 精选原文，用 BetterTouchTool 让双 Mac 跨屏共享触控板手势](https://sspai.com/post/121230)

✿

感谢阅读，希望这篇记录对你有用。
