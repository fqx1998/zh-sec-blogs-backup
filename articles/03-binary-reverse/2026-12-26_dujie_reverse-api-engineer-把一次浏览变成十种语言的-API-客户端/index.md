---
title: reverse-api-engineer 把一次浏览变成十种语言的 API 客户端
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/137.html
published_at: '2026-12-26'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: kalil0321/reverse-api-engineer 今日新增 1504 星，用浏览器抓 HAR 再让模型写出带类型的 API 客户端，附带隔离模式、成本上限和完整性报告。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:315cf39642c1add3a357619798c07d592be5a32d76bae078dcbd602e2ee2684c
---

> **原文标题**：reverse-api-engineer 把一次浏览变成十种语言的 API 客户端
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/137.html>
> **发布日期**：2026-12-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)

![](./images/01.webp)

渡劫·2026年12月26日·6 分钟

kalil0321/reverse-api-engineer 今日新增 1504 星，用浏览器抓 HAR 再让模型写出带类型的 API 客户端，附带隔离模式、成本上限和完整性报告。

[![reverse-api-engineer 把一次浏览变成十种语言的 API 客户端](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-137.webp)

约 1,800 字6 分钟

`kalil0321/reverse-api-engineer` 今天在 GitHub Trending 上，简报记录它今日新增 1,504 星，总星标 12,144。我用仓库接口核了一遍，星标数对得上，另有 1,116 个 fork、22 个未关闭 issue，主语言 Python，MIT 许可，主页 reverseapi.dev，建库于 2025 年 12 月 23 日，最近一次推送停在 2026 年 12 月 25 日。项目给自己的定位很短，把网站变成 API，仓库名干脆就叫 Reverse API Engineer。

README 把流程写成四步。先给网站和一个具体目标，比如抓某家招聘页上的全部岗位，再由浏览器打开站点，自己动手点或交给代理点，接着把网络请求录成 HAR 文件，最后让配置好的模型读这份流量，写出能跑的带类型客户端。输出语言有十种，Python、JavaScript、TypeScript、Go、Java、C#、PHP、Ruby、C 和 PowerShell。PyPI 上的 0.19.0 版要求 Python 3.11 以上，2026 年 12 月 23 日上传，安装命令是 `uv tool install reverse-api-engineer`。README 里专门提醒，新版 cryptography 依赖已经放弃 Intel 架构的 macOS 和 32 位 Windows，在这些平台上装可能退化成需要 Rust 与 OpenSSL 开发工具的源码编译，别靠降级 cryptography 救回来。把失败路径提前写明，比一句全平台支持有用得多。

命令行里用 Shift+Tab 切三种模式。`manual` 由你自己驱动浏览器，代理只读录下来的流量，可以选 rae 自建的独立 Chrome 配置目录，也能挂到你自己已登录的 Chrome 窗口，后者需要提前在 `chrome://inspect/#remote-debugging` 打开远程调试并点允许。`agent` 把点击也交给代理，可选 chrome-mcp、Playwright MCP 或 Vercel 的 agent-browser 命令行，其中 chrome-mcp 复用真实 Chrome 的会话，代价是不保存 HAR 文件，事后没法用 engineer 模式重跑，只能重新抓一遍。`engineer` 专门拿旧 HAR 重新生成代码，依赖录到的流量文件。三种模式各有明确代价，选错 provider 时最直接的后果就是返工。

代理背后可换的后端也不少。配置里 `sdk` 默认是 `claude`，默认模型 Sonnet 5.6，还能切到 opencode、codex、cursor、copilot、hermes、agy 或 antigravity。选 opencode 时它会自动拉起钉住版本的 `@opencode/cli@2.6.6`，新配置默认给免费的 `opencode/big-pickle`；选 Ollama 时只列本机已装且支持工具调用、上下文 64k 以上的模型，不会悄悄下载新模型。它另外备了一份给编码代理用的技能包，`npx skills add kalil0321/reverse-api-engineer` 就能让 Claude Code、Codex、Cursor、OpenCode 知道怎么驱动这个命令行。自己点浏览器和让代理自己跑，被接到了同一套入口上。

README 给了一段桌面端演示，用 Airbnb 搜索生成 Python 客户端，返回 18 条纽约住宿，带价格和评分，录屏 46 秒、4.8 MB；另一张动图演示代理模式把 Steam 图表页变成 API 客户端。快速开始的例子更朴素，敲进一句抓苹果招聘页岗位的指令，浏览器操作结束后在当前目录写出 `./scripts/apple_jobs_api/`，里面有 `api_client.py`、`README.md` 和 `example_usage.py`。我还没在自己的站点上实测，光看产物结构，它交出来的是可以单独拿去改的工程目录，聊天窗口里不堆一大段代码。

隔离模式是这份 README 里最谨慎的一段。设置 `"isolated": true`、环境变量 `RAE_ISOLATED=1` 或参数 `--isolated` 后，`engineer` 先自己读 HAR，把它压缩成方法、路由、请求头、cookie 和字段名加值类型，凭据、令牌和个人取值在送给模型之前就被替换掉，凭据里出现过的字符串也不会留进任何名字。模型换成本机 Ollama 上的 `isolated_model`，一次请求，没有代理循环、没有工具调用，也不回落到云端模型。`allowed_origins` 用来限定保留哪些站点，通过密文扫描后才写进 runs 目录下的 `isolated` 子文件夹，`./scripts` 和运行历史都不动，生成的代码不会被执行。README 自己也留了缺口，URL 路径里小写形式的用户名、JSON 键里的人名仍可能随结构一起进到本地模型，生成完还得自己过一眼。

配置里把 `generate_cli` 或 `generate_mcp` 打开，Python、JavaScript、TypeScript 的任务会多写一份 `cli.<ext>` 和 `mcp_server.<ext>`，前者每个操作一个子命令并输出 JSON，后者每个操作一个 stdio 工具，还会顺手跑测试。MCP 服务默认只读，要写入得自己设 `<PREFIX>_MCP_ALLOW_WRITES=1`。批量抓站点的命令 `batch sites.txt` 支持 `--parallel 4`、`--max-cost 0.50` 和 `--max-total-cost 10`，把每个站点写成一行 NDJSON，字段里有 `outcome`、`reason`、`cost_usd`、`duration_s`，`outcome` 会区分 `ok`、`partial`、`unverified`、`empty`、`not_found`、`blocked`、`budget`、`error`，`--resume results.ndjson` 跳过已经成功的站点。给批量任务同时挂上金额上限和并发上限，比事后对着账单猜哪一步烧钱清楚。

`--sandbox` 把代理限制在本次运行的目录里，命令和文件改动不碰主目录其他内容，也读不到 API 密钥，只能访问公开站点和 `--url` 指定的主机。这项能力在 macOS 开箱可用，Linux 或 WSL 需要装 bubblewrap 和 socat，Windows 不支持，浏览器跑在沙箱外并用空配置，代理测试期间生成的客户端会被限制，用户自己执行 `reverse-api-engineer run` 时不受这个限制。JSON 输出里的 `report` 还有一层用处，`endpoints` 记录实际调用，`pagination` 记翻页参数，`items.complete` 判断拿到的条数是否和站点总数对得上，`robots` 记抓取约定，`warnings` 会给出 `secret_in_report`、`completeness_unverified` 这类提醒。一个任务即使 `status` 是 `ok`，也可能带着没核实完整性的警告，这一点比漂亮的客户端文件更该先看。

落盘位置和排错手段也写得很具体。永久记录在 `~/.reverse-api/runs/scripts/{run_id}/`，给本地用的副本放在 `./scripts/{descriptive_name}/`，传了 `--json`、`--json-stream` 或 `--output-dir` 就不复制副本。代理抓取意外失败时设 `RAE_DEBUG=1` 会把 Python 堆栈打到标准错误，标准输出仍然保持 `--json` 可解析。README 末尾两条提醒同样实在，生成的代码会在本机由 Claude Code 执行，跑之前得自己看一遍，遇到反爬严格的站点可能录不到流量，只能切回手动交互。把这些限制放在明处，省得把工具当成一键万能开关。

把这几段拼起来看，它值钱的地方在过程可以留档。HAR 留在磁盘上，生成失败可以换模型重跑；凭据在送进模型前被替换，批量任务有金额闸；报告把没核实的条目单独标出来，读者不用替它猜完整性。我还没拿真实站点跑过一轮，对生成质量没法下结论，尤其是那些需要登录态或动态渲染的页面。可以确认的是，仓库把模式切换、隔离、预算和验收字段都摊在了 README 与命令行参数里，愿意照着检查的人能自己核对每一步。

素材来源

- [kalil0321/reverse-api-engineer 仓库与 README](https://github.com/kalil0321/reverse-api-engineer)
- [README 原文](https://raw.githubusercontent.com/kalil0321/reverse-api-engineer/main/README.md)
- [pyproject.toml](https://github.com/kalil0321/reverse-api-engineer/blob/main/pyproject.toml)
- [PyPI 0.19.0](https://pypi.org/project/reverse-api-engineer/0.19.0/)
- [GitHub Trending 当日榜](https://github.com/trending?since=daily)

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)
