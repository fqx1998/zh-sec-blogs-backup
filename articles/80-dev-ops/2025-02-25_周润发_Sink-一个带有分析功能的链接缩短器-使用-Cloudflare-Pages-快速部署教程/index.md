---
title: Sink 一个带有分析功能的链接缩短器 使用 Cloudflare Pages 快速部署教程
author: 周润发
blog_name: 周润发博客
blog_url: https://blog.zrf.me/
source_url: https://blog.zrf.me/p/notes-sink
published_at: '2025-02-25'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- AI
- Cloudflare
- GitHub
- 分析
- 在线工具
- 开源
- 软件
- 部署教程
- 链接缩短器
summary: SinkSink 是一个带有分析功能的简单、快速、安全的链接缩短器。它可以快速部署到 Cloudflare Pages，不花一分钱。本文将详细介绍如何使用 Sink 部署一个功能强大的链接缩短器，它不仅支持 URL 缩短，还提供了丰富的分析功能和自定义选项，确保你的链接管理更加高效和安全。
  界面预览 应用特点 URL...
license: 版权归原作者所有
content_hash: sha256:a36cdd470fe230fde67d06f7da7f0c578373a128573263ca2fd79592702c78e6
---

> **原文标题**：Sink 一个带有分析功能的链接缩短器 使用 Cloudflare Pages 快速部署教程
> **作者 / 博客**：周润发（[周润发博客](https://blog.zrf.me/)）
> **原文链接**：<https://blog.zrf.me/p/notes-sink>
> **发布日期**：2025-02-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Sink

Sink 是一个带有分析功能的简单、快速、安全的链接缩短器。它可以快速部署到 Cloudflare Pages，不花一分钱。本文将详细介绍如何使用 Sink 部署一个功能强大的链接缩短器，它不仅支持 URL 缩短，还提供了丰富的分析功能和自定义选项，确保你的链接管理更加高效和安全。

## 界面预览

![Sink 界面预览](./images/01.webp)

![Sink 界面预览](./images/02.webp)

## 应用特点

- **URL 缩短**：将您的 URL 压缩到最短长度。
- **分析学**：监控链路分析并收集有洞察力的统计数据。
- **无服务器**：无需传统服务器即可部署。
- **可自定义的 Slug**：支持个性化 slug 和 区分大小写。
- **AI Slug**：利用 AI 生成 slug。
- **链接过期**：设置链接的到期日期。

## 设置自动更新 Fork

> 自动同步 Fork 的项目：<https://blog.zrf.me/p/64>

## Fork 项目

1. 首先打开 <https://github.com/miantiao-me/Sink> 在 GitHub 上 Fork 项目，并点个 **Star** 给与项目作者支持与鼓励！

   ![20250226040235045.webp](./images/03.webp)

   ![20250226043755282.webp](./images/04.webp)

## Cloudflare部署

1. 选择 **Pages** → **![连接到GIT](./images/05.webp)**

   ![20250226043953641.webp](./images/06.webp)
2. **框架预设** 选择 **Nuxt.js** 部署的页面不要关掉，获取下方的环境变量并填写。

   ![20250226044049453.webp](./images/07.webp)

### 获取环境变量

> 环境变量,建议复制不出错。[环境变量可选需要添加，文档说明](https://github.com/ccbikai/Sink/blob/master/docs/configuration.md)

```
NUXT_PUBLIC_PREVIEW_MODE=true
NUXT_PUBLIC_SLUG_DEFAULT_LENGTH=5
NUXT_SITE_TOKEN=SinkCool
NUXT_REDIRECT_STATUS_CODE=308
NUXT_LINK_CACHE_TTL=60
NUXT_REDIRECT_WITH_QUERY=false
NUXT_HOME_URL="https://sink.cool"
NUXT_CF_ACCOUNT_ID=123456
NUXT_CF_API_TOKEN=CloudflareAPIToken
NUXT_DATASET=sink
NUXT_AI_MODEL="@cf/meta/llama-3-8b-instruct"
NUXT_AI_PROMPT="You are a URL shortening assistant......"
```

1. `NUXT_SITE_TOKEN` 我这里设置`aizrfcom`必须超过 8 个字符。这是登录仪表板的密码。
2. `NUXT_CF_ACCOUNT_ID` 打开新的页面 <https://dash.cloudflare.com/login> 随便选择一个你的域名点进去，右侧下拉就可以看到 **帐户 ID** 复制去添加。

   ![20250226045958149.webp](./images/08.webp)

   ![20250226050827334.webp](./images/09.webp)
3. `NUXT_CF_API_TOKEN` 最右上角 **配置文件**

   ![20250226051501807.webp](./images/10.webp)
4. 创建API令牌

   ![20250226051554647.webp](./images/11.webp)
5. 选择**阅读分析数据和日志**

   ![20250226051727410.webp](./images/12.webp)
6. 创建令牌的名称为 **sink** 当然你也可以默认，如果你项目多了，可能不知道这个 **token** 是干嘛的，建议备注名称，删除模板中其他两个，只保留 **账户分析** 。随后最下方点击 **继续以显示摘要** → **创建API令牌**

   ![20250226052543057.webp](./images/13.webp)
7. 找地方保存下来，这 **token** 只显示一次。

   ![20250226053126423.webp](./images/14.webp)
8. 这是我填写完的效果，除了环境变量的值，你的与我不同，其他必须和图片一模一样，填写完成选择 **保存并部署** 。

   ![20250226054031627.webp](./images/15.webp)
9. 然后选择 **继续处理项目** 会出现一个提示点 **继续** 。

   ![20250226054749516.webp](./images/16.webp)

### 创建与绑定 KV命名空间 和 Workers AI

1. 来到 **储存和数据库** → **KV** 名称随便取， 我这里设置 **sink** 并 **添加** 。

   ![20250226055741865.webp](./images/17.webp)
2. 看图操作，注意 **KV命名空间** 的 **变量名称** 一定是大写 `KV` 不要写错，然后保存。

   ![20250226060733838.webp](./images/18.webp)
3. **Workers AI** 的 **变量名称** 一定是大写 `AI` 不要写错，然后保存。

   ![20250226061309680.webp](./images/19.webp)
4. **帐户详细信息**下方，启用 **分析引擎** → **数据分享功能**。

   ![20250226062232065.webp](./images/20.webp)

   ![20250226064449395.webp](./images/21.webp)
5. 回到项目 **设置** 看图操作，注意 **Analytics Engine** 的 **变量名称** 一定是大写 `ANALYTICS` 不要写错，值为 **sink**

   ![20250226062944894.webp](./images/22.webp)
6. 好了，所有设置完成，在项目 **部署页面** 进行 **重新部署** 使刚设置的配置生效。部署时间大概为两分钟左右。

   ![20250226063348596.webp](./images/23.webp)
7. 这个时间我去设置一个自定义域名，设置为 [sink.001315.xyz](https://sink.001315.xyz/) 用于体验项目给大家体验查看。

   ![20250226064034921.webp](./images/24.webp)

   ![20250226064159507.webp](./images/25.webp)

## 后续更新部署错误

1. 2025年5月25日，更新这个项目，发现部署错误了，提示如下：

   ```
   00:03:45.065	▲ [WARNING] The package "node:async_hooks" wasn't found on the file system but is built into node.
   00:03:45.065
   00:03:45.065	  Your Worker may throw errors at runtime unless you enable the "nodejs_compat" compatibility flag. Refer to https://developers.cloudflare.com/workers/runtime-apis/nodejs/ for more details. Imported from:
   00:03:45.065	   - _worker.js/index.js
   00:03:45.065
   00:03:45.065
   00:03:45.065	✨ Compiled Worker successfully
   00:03:46.216	Found _routes.json in output directory. Uploading.
   00:03:46.226	Validating asset output directory
   00:03:49.038	Deploying your site to Cloudflare's global network...
   00:03:51.326	Parsed 1 valid redirect rule.
   00:03:51.327	Parsed 3 valid header rules.
   00:03:52.763	Uploading... (27/68)
   00:03:53.665	Uploading... (41/68)
   00:03:53.934	Uploading... (54/68)
   00:03:54.250	Uploading... (68/68)
   00:03:54.250	✨ Success! Uploaded 41 files (27 already uploaded) (2.00 sec)
   00:03:54.250
   00:03:54.705	✨ Upload complete!
   00:03:58.157	Success: Assets published!
   00:03:59.389	Error: Failed to publish your Function. Got error: Uncaught Error: No such module "node:buffer".
     imported from "bundledWorker-0.28418464400185184.mjs"
   ```

   ![更新部署错误](./images/26.webp)
2. 我们来到项目 **设置** ➡ **运行时** ➡ **兼容性标志** ➡ **生产兼容性标志** 中添加 **nodejs_compat** 并保存。如图设置。

   ![添加兼容性标志](./images/27.webp)
3. 来到项目的 **部署** 重新部署一下项目，使其设置生效等待部署完成就可以了。

   ![重新部署项目](./images/28.webp)

## 相关链接

> GitHub Sink：<https://github.com/miantiao-me/Sink>

> 自动同步 Fork 的项目：<https://blog.zrf.me/p/64>
