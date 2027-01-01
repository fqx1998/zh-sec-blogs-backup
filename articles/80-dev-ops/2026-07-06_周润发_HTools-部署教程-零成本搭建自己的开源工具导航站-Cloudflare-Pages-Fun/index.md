---
title: HTools 部署教程：零成本搭建自己的开源工具导航站，Cloudflare Pages Functions + D1 保姆级教程
author: 周润发
blog_name: 周润发博客
blog_url: https://blog.zrf.me/
source_url: https://blog.zrf.me/p/HTools
published_at: '2026-07-06'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Cloudflare
- GitHub
- 在线工具
- 工具导航
- 开源
- 软件
- 部署教程
summary: HTools 部署教程：零成本搭建自己的开源工具导航站之前我一直想做一个真正适合自己用的工具导航站。原因也很简单，在写博客的过程中，我遇到个痛点：网上好玩的工具实在太多了，但并不是每个项目都适合正儿八经地写一篇长博文。有些小工具明明极其优秀，却因为体量小，找不到合适的渠道去展示和分享，最后只能默默躺在我的收藏夹里吃灰。...
license: 版权归原作者所有
content_hash: sha256:16e41f083770db9e478d5ab2484be5b4589e5f979ede16e93fd4d8253c514db4
---

> **原文标题**：HTools 部署教程：零成本搭建自己的开源工具导航站，Cloudflare Pages Functions + D1 保姆级教程
> **作者 / 博客**：周润发（[周润发博客](https://blog.zrf.me/)）
> **原文链接**：<https://blog.zrf.me/p/HTools>
> **发布日期**：2026-07-06 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# HTools 部署教程：零成本搭建自己的开源工具导航站

之前我一直想做一个真正适合自己用的工具导航站。原因也很简单，在写博客的过程中，我遇到个痛点：网上好玩的工具实在太多了，但并不是每个项目都适合正儿八经地写一篇长博文。有些小工具明明极其优秀，却因为体量小，找不到合适的渠道去展示和分享，最后只能默默躺在我的收藏夹里吃灰。还有些开源项目，我明明在群里分享过，过几天自己需要用到的时候都要翻半天聊天记录。

于是就有了 **HTools**。

它不是那种单纯放几个链接的静态导航页，而是一个可以部署在 **Cloudflare Pages Functions + D1** 上的开源工具库。前台可以展示工具、文章和内容页面，后台可以管理工具、文章、内容流、分类与站点设置，还能导入或导出工具源、检测失效链接、使用 Workers AI、通过 ImgBed 上传图片、将内容推送到 Telegram、备份完整数据，并通过公开 GitHub Issue 接收工具推荐。很多地方我都做成了可自定义设置，简单部署后，你也可以拥有一套属于自己的工具导航站。

最关键的是：**不用服务器，基本零成本。**

## HTools 简单介绍

HTools 是我用来收录各种开源、好用互联网项目的工具导航站。它适合拿来做：

- **开源项目导航**：把 GitHub 上那些好项目集中收录起来。
- **在线工具库**：常用工具、代理工具、图片工具、效率工具都能分类整理。
- **文章页**：可以直接在后台写文章，支持 Markdown。
- **内容流聚合**：支持 RSS 内容源，同步后可以浏览，也可以转为站内文章。
- **GitHub 提交入口**：用户可以在 `/submit` 填写工具信息，再前往 GitHub 确认并创建公开 Issue，HTools 不保存用户的 GitHub 登录数据。
- **公开工具源**：可以开启 `/api/htools.json`，让别人导入你的工具库。
- **RSSHub 订阅**：支持 `rsshub://` 地址，可以把 Folo 等应用里的订阅直接带到 HTools。
- **Telegram 消息推送**：工具、文章、内容流和自定义消息都可以手动推送到账户、群组或频道。
- **Cloudflare Workers AI**：可选生成名称、标题、简介、摘要和标签，也支持把常见文档转换为 Markdown。
- **CloudFlare ImgBed 图床**：可以在后台直接上传工具预览图、文章封面和 Telegram 推送图片。
- **文章订阅与 SEO**：已发布文章会自动生成 RSS、JSON Feed，并提供 Sitemap、robots.txt 和公开文章页面信息。
- **多语言与主题**：前台提供简体中文 / 英文界面，以及深浅色主题。
- **链接检测**：可以批量检查工具项目地址和演示站点是否还能正常访问。
- **备份恢复**：迁移站点或者大改之前，直接导出完整备份，心里踏实很多。

演示地址：

HTools：<https://htools.zrf.me/>

界面预览：

![HTools 前台工具库](./images/01.webp)

![HTools 后台工具库](./images/02.webp)

## HTools 部署前准备

开搞之前，先准备好下面这些东西：

1. **Cloudflare 账号**

   - 用来部署 Pages 项目和创建 D1 数据库。
   - 建议准备一个已经托管到 Cloudflare 的域名，毕竟默认的 `pages.dev` 在部分网络环境下体验可能一般。
2. **GitHub 账号**

   - 用来 Fork 或导入 HTools 项目。
   - 如果后面要开启工具提交功能，还需要准备一个用于接收公开 Issue 的 GitHub 仓库。

## 第一步：Fork HTools 项目

首先打开项目地址：

<https://github.com/shaoyouvip/htools>

来到项目页面后，可以先给项目点个 **Star**，然后点击右上角 **Fork**，把项目复制到你自己的 GitHub 账号下面。

![Fork HTools 项目](./images/03.webp)

## 第二步：创建 Cloudflare Pages 项目

1. 登录 [Cloudflare Dashboard](https://dash.cloudflare.com/)。
2. 进入 **Workers & Pages**。
3. 点击 **创建应用程序**，选择 **Pages**。

![创建 Cloudflare Pages 项目 1](./images/04.webp)

4. 选择 **导入现有 Git 存储库**，授权 GitHub 后选择你刚刚 Fork 的 `htools` 仓库。

![创建 Cloudflare Pages 项目 2](./images/05.webp)

5. 在构建设置里填写：

```txt
构建命令：npm run build
构建输出目录：dist
```

![创建 Cloudflare Pages 项目 3](./images/06.webp)

确认后点击 **保存并部署**。

这里第一次部署大概率可以正常构建，但是因为还没有绑定 D1 和后台密码，后面访问 API 或后台时会报错。不要慌，这是正常的，先把项目跑起来，后面再补配置。

![创建 Cloudflare Pages 项目 4](./images/07.webp)

## 第三步：创建并绑定 D1 数据库

HTools 的数据都存在 Cloudflare D1 里，包括工具、文章、分类、内容源、内容流、Telegram 推送记录、站点设置等。

### 3.1 创建 D1 数据库

在 Cloudflare 后台进入：

```txt
存储和数据库 -> D1 SQL 数据库 -> 创建数据库
```

数据库名称随便写，例如：

```txt
htools
```

![创建 D1 数据库](./images/08.webp)

创建完成后，先回到你的 Pages 项目。

### 3.2 给 Pages Functions 绑定 D1

进入你的 HTools Pages 项目：

```txt
设置 -> 绑定 -> D1 数据库 -> 添加绑定
```

填写(特别注意：变量名称必须是 `DB`。)：

```txt
变量名称：DB
D1 数据库：选择刚刚创建的 htools
```

![给 Pages Functions 绑定 D1](./images/09.webp)

### 3.3 表结构会自动初始化

HTools 项目里有 `db/schema.sql`，但正常部署时并不需要你手动去 D1 控制台复制 SQL。

项目会在首次访问 API 时自动创建表结构，包括：

- `tools`
- `articles`
- `content_sources`
- `content_items`
- `telegram_messages`
- `app_settings`
- `admin_login_attempts`

也就是说，你只要 D1 绑定正确，第一次访问后台或 API 时，它会自己把基础表建好。

如果后续你要排查问题，才需要用项目内置命令手动初始化，这个放到后面的“本地调试”部分说。

### 3.4 可选：绑定 Workers AI

如果你打算用 Workers AI 生成工具或文章内容，还需要在 Pages 项目中添加一个 Workers AI 绑定：

1. 进入 Pages 项目。
2. 打开 **设置 -> 绑定**。
3. 选择 **Workers AI -> 添加绑定**。
4. 变量名称填写 `AI`，绑定 Workers AI。
5. 保存后重新部署项目。

`AI` 和 D1 的 `DB` 一样，属于 Pages 的资源绑定，不是环境变量，所以不需要在环境变量里填写值。只做基础部署时可以先不加；如果你后面准备使用 AI，绑定完成并重新部署后，再到后台 **服务设置** 里手动开启。

## 第四步：配置环境变量

项目实际读取的环境变量如下：

| 变量 | 必需 | 建议类型 | 用途 |
| --- | --- | --- | --- |
| `ADMIN_PASSWORD` | 是 | Secret | 初始后台登录密码，建议使用至少 12 位的独立强密码；登录会话使用独立生成的签名密钥。 |
| `GITHUB_TOKEN` | 否 | Secret | 后台添加或编辑工具时读取公开 GitHub 仓库信息，并提高 GitHub API 请求限额。 |
| `TGTOKEN` | 否 | Secret | Telegram Bot Token；配置后可在后台设置接收目标、测试连接并开启推送。 |
| `IMGBED_TOKEN` | 否 | Secret | CloudFlare ImgBed 的 API Token，建议只授予 `upload` 权限。 |
| `TURNSTILE_SITE_KEY` | 否，需与私密密钥同时配置 | 普通变量 | Cloudflare Turnstile 站点密钥，供管理员登录页加载验证组件。 |
| `TURNSTILE_SECRET_KEY` | 否，需与站点密钥同时配置 | Secret | Cloudflare Turnstile 私密密钥，供服务端验证人机验证结果。 |

另外，下面两项是 Pages 的资源绑定，不算普通环境变量：

| 绑定名称 | 必需 | 类型 | 用途 |
| --- | --- | --- | --- |
| `DB` | 是 | D1 数据库 | 存储工具、文章、订阅、推送记录和站点设置。 |
| `AI` | 否 | Workers AI | 提供 AI 生成与文档转 Markdown 能力。 |

在环境变量中，只有 `ADMIN_PASSWORD` 是部署时必须配置的；GitHub、Telegram、ImgBed 和 Turnstile 都可以先留空。资源绑定中的 `DB` 必须配置，`AI` 则按需添加。

### 4.1 设置环境变量-后台密码

我以后台密码这个进行演示，进入 Pages 项目：

```txt
设置 -> 环境变量 -> 添加变量
```

添加（类型：选密钥类型）：

```txt
ADMIN_PASSWORD=你的后台密码
```

![设置后台密码环境变量](./images/10.webp)

HTools 的后台密码逻辑是这样的：

1. 第一次没有设置 D1 密码时，会使用环境变量 `ADMIN_PASSWORD` 登录。
2. 登录后台后，你可以在 **管理设置 -> 管理员安全设置** 里修改密码。
3. 修改后的密码会加密写入 D1，后续登录优先使用 D1 里的密码。
4. 登录会话使用独立生成的签名密钥。系统首次签发登录令牌时，会自动生成随机密钥，并保存到 D1 的 `app_settings.session_secret`。

`ADMIN_PASSWORD` 只用于提供初始后台密码。它必须配置，但不要公开，也不要和其他网站共用。

## 第五步：重新部署 Pages

D1 绑定和环境变量加完之后，一定要重新部署一次。

进入：

```txt
Pages 项目 -> 部署 -> 重新部署
```

![重新部署 Pages](./images/11.webp)

等部署完成后，可以设置一个自定义域名，然后打开你的项目域名：

```txt
https://你的域名/
```

后台入口是：

```txt
https://你的域名/admin
```

输入刚刚设置的 `ADMIN_PASSWORD`，能进入后台就说明核心部署已经成功了。

## 第六步：首次进入后台后要做的事

项目部署完成后，D1 默认是空的，所以你第一次打开前台时，可能会觉得“怎么没工具？”

这是正常的。HTools 不会在部署时自动把默认工具数据写进你的 D1，需要你在后台手动导入。

### 6.1 设置站点信息

进入后台：

```txt
/admin/settings/site
```

可以先改这些内容：

- 站点名称
- 站点副标题
- 站点图标
- 首页文案
- 关于页面 Markdown
- 隐私政策和服务条款
- 页脚介绍和链接
- 赞助按钮

网站名称、副标题和图标为全站统一设置，保存后会同时作用于前台、后台和管理员登录页。关于页面、隐私政策和服务条款都支持 Markdown，你可以按自己的站点定位修改。

![设置站点信息](./images/12.webp)

### 6.2 导入默认工具源

进入后台的 **导入导出** 页面：

```txt
/admin/import-export
```

默认工具源地址是：

```txt
https://raw.githubusercontent.com/shaoyouvip/htools/refs/heads/main/public/htools.json
```

操作流程：

1. 点击 **检测订阅**。
2. 确认工具数量和格式没有问题。
3. 选择导入方式：
   - **跳过重复**：适合第一次导入，或者只想补新增内容。
   - **覆盖同 URL**：适合同步更新已有工具信息。
4. 点击 **导入订阅**。

![导入默认工具源](./images/13.webp)

**重点说明：默认工具源只是在线 JSON，不会自动写入 D1。**

你不点导入，它就只是一个外部数据源。这样设计的好处是你可以完全掌控自己的工具库，不会因为项目更新就自动把你的站点数据改掉。

### 6.3 开启自己的公开订阅源（可选）

如果你希望别人也能导入你的工具库，可以进入：

```txt
/admin/settings/services
```

然后在 **我的订阅源** 中开启公开订阅。

开启后，别人可以访问：

```txt
https://你的域名/api/htools.json
```

这个地址会输出你当前站点里的工具列表。别人也可以把这个地址填到 HTools 的导入页面里，直接导入你的工具库。

不开也没关系，默认是关闭的。

![开启自己的公开订阅源（可选）](./images/14.webp)

### 6.4 检测工具链接

后台还提供了单独的链接检测页面：

```txt
/admin/check
```

它会批量检查工具的项目地址和演示站点，把正常、异常和网络异常分别列出来。检测结果只用于查看，不会自动修改或删除你的工具链接。

![检测工具链接](./images/15.webp)

## 第七步：配置服务功能（可选）

HTools 的服务功能都集中在：

```txt
/admin/settings/services
```

这些服务默认关闭，RSSHub 转换除外。即使环境变量或字段已经填写完整，绝大多数服务也需要你进入后台手动开启，不会因为配置完成就自己运行。

### 7.1 配置 GitHub 提交设置

如果你想接收其他用户推荐的工具，可以在 **GitHub 提交设置** 中填写：

```txt
仓库 Owner：你的 GitHub 用户名或组织名
仓库名称：用于接收 Issue 的仓库名
Issue 标签：例如 tool-submission
```

保存并开启后，前台 `/submit` 页面就可以使用。

这套提交流程不需要 GitHub OAuth：用户填写项目地址后，浏览器会读取公开仓库信息；点击提交时，HTools 会把名称、地址、分类、标签和简介带到 GitHub Issue 创建页面，最后由用户在 GitHub 自己确认并提交。

这样做有两个好处：一是整个提交和审核过程保持公开透明，二是 HTools 不需要保存访客的 GitHub Access Token，也不会代替用户操作 GitHub 账号。

### 7.2 配置 GitHub Token（可选）

后台添加或编辑工具时，可以自动读取 GitHub 仓库的名称、简介、语言、协议、Stars 等公开信息。

不配置 `GITHUB_TOKEN` 也能用，这时会由管理员浏览器直接请求 GitHub 公开 API；如果你的工具比较多，或者经常批量整理项目，可以在 Cloudflare Pages 环境变量里增加一个只读 Token：

```txt
GITHUB_TOKEN=你的只读 GitHub Token
```

这个 Token 只供后台读取公开仓库信息。建议不要给它仓库写入、删除或管理权限。前台提交页始终由访客浏览器读取公开信息，不会使用你配置的站点 Token。

### 7.3 开启 Cloudflare Turnstile（可选）

如果你担心有人持续尝试管理员密码，可以使用 Cloudflare Turnstile 保护后台登录。

先在 Cloudflare Turnstile 创建站点，把部署域名加入允许范围，然后在 Pages 环境变量中配置：

```txt
TURNSTILE_SITE_KEY=Cloudflare 站点密钥
TURNSTILE_SECRET_KEY=Cloudflare 私密密钥
```

重新部署后，进入后台 **Cloudflare Turnstile** 卡片手动开启。两个变量缺少任何一个，后台都不会允许开启。Turnstile 只保护管理员登录，不会出现在公开工具提交页。

### 7.4 开启 Umami 访问统计（可选）

如果你已经部署了 Umami，或者在使用 Umami Cloud，可以在后台填写：

- 统计脚本地址
- Website ID

保存完整配置后再开启，HTools 才会向前台加载原生 Umami 统计脚本；关闭时不会加载统计脚本。

### 7.5 配置代理访问（可选）

部分工具预览图、文章图片或者外部链接在某些网络环境下可能无法直接访问，这时可以填写自己部署的代理服务。

代理可以选择“全站代理”或“仅代理图片”，也支持直接拼接、Edgeone-Proxy 标准和高级路径。HTools 本身不内置代理服务，而且部分站点、防盗链图片或登录跳转并不兼容代理，所以这里不要为了开启而开启；页面正常时保持关闭就行。

### 7.6 配置 RSSHub 订阅（默认开启）

这个功能主要是给 Folo 用户准备的。你在 Folo 等应用里复制的订阅地址通常长这样：

```txt
rsshub://github/trending/daily/any
```

HTools 会把它转换成 RSSHub 服务上的可同步地址。默认使用公共实例 `https://rsshub.rssforever.com/`，并在 **RSSHub** 卡片中默认开启。如果你有自己的 RSSHub 服务，直接把服务地址改掉就行；如果暂时用不上，也可以在这里关闭。普通 RSS / Atom 源不会受这个开关影响。

### 7.7 开启 Cloudflare Workers AI（可选）

Workers AI 更像是后台里的辅助工具：它可以帮你生成工具名称、文章标题、简介、摘要和标签，也能把 PDF、图片、HTML、Office 文档等常见文件转换成文章 Markdown。文档转换单文件限制为 10MB，识别结果会先写进编辑器，只有你确认保存后才会进入数据库，不用担心 AI 一生成就直接覆盖正文。

使用前先在 Pages 中添加 `AI` 绑定，重新部署后回到 **服务设置 -> Cloudflare Workers AI**，选好模型再开启。目前可以选 Qwen3 30B 和 Llama 3.3 70B；没有绑定 `AI` 时，这个功能不会显示为可用。Workers AI 也会消耗 Cloudflare 的 AI 用量，免费额度和计费以 Cloudflare 当前说明为准。如果你只是想先跑通站点，保持关闭就好。

### 7.8 配置 CloudFlare ImgBed 图床（可选）

先在 Pages 环境变量中添加 Secret：

```txt
IMGBED_TOKEN=仅含 upload 权限的 ImgBed API Token
```

重新部署后，在 **CloudFlare ImgBed** 卡片填写图床服务地址和上传渠道。上传渠道支持 Telegram、Cloudflare R2、S3、Discord、HuggingFace 和 WebDAV；如果图床配置了多个渠道，还可以继续填写渠道名称、文件命名方式和上传目录。

开启后，后台可以直接为工具预览图、文章封面和 Telegram 推送图片上传 PNG、JPEG、WebP、GIF 或 AVIF，单张不超过 10MB，上传成功会自动回填公开地址。如果你平时就在用 CloudFlare ImgBed，这个功能会省掉不少复制粘贴的步骤；如果还没有自己的图床，也没必要为了它单独折腾，先关闭即可。

### 7.9 开启 Telegram 消息推送（可选）

先在 Pages 环境变量中添加 Secret：

```txt
TGTOKEN=你的 Telegram Bot Token
```

重新部署后，在 **Telegram 推送** 卡片填写接收通知的账户、群组或频道 ID，例如 `-1001234567890` 或 `@channelname`。保存后建议先点 **测试连接**，确认机器人确实有发送消息的权限。你也可以配置一段 Markdown 固定消息尾巴，用来放频道、群组或其他推广链接。

所有推送都由管理员手动触发，不会自动刷屏。工具、文章、内容流条目和自定义消息都能推送，后台会集中保留推送记录，方便之后再查看、更新或删除。如果前面已经配置了 ImgBed，推送时还可以直接带上上传好的图片。

## 第八步：内容流、文章与订阅地址

HTools 不只是工具导航，也能做一个轻量内容聚合后台。

### 8.1 RSS、RSSHub 与内容流

内容源除普通 RSS / Atom 地址外，也可以直接填写 `rsshub://` 地址，例如：

```txt
https://blog.zrf.me/atom.xml
rsshub://github/trending/daily/any
```

![内容流和文章功能](./images/16.webp)

订阅管理采用三栏工作区：左侧管理订阅源和分类，中间浏览同步内容，右侧阅读正文。桌面端可以直接在页面内阅读，窄屏下则使用弹窗展示，不用再为每条内容来回跳转。

同步后，你可以：

- 按分类批量同步该分类下的全部订阅
- 添加订阅时自动做地址去重，避免重复抓取
- 只作为临时阅读列表
- 给内容打分类和标签
- 一键转为站内文章，并继续修改关联文章的分类和发布状态
- 直接把内容流条目推送到 Telegram
- 按下方的分类组织前端内容页面，方便访客浏览

![一键转为站内文章](./images/17.webp)

如果你像我一样经常看各种博客、项目更新、资源站，这个功能会很顺手。

### 8.2 文章 RSS、JSON Feed 与 Sitemap

HTools 内置了面向公开内容的订阅和 SEO 地址，发布文章后不需要额外配置：

- `/sitemap.xml`：公开页面和已发布文章的 Sitemap
- `/rss.xml`：已发布文章的 RSS
- `/rss.json`：已发布文章的 JSON Feed
- `/robots.txt`：搜索引擎抓取规则

公开文章页面同时包含 canonical、Open Graph 和结构化数据。把上面几个地址拿去提交搜索引擎，或者发给 RSS 阅读器，就可以让文章获得基本的订阅和收录能力。

## 第九步：备份、恢复和恢复默认

HTools 后台内置了完整备份功能。

进入后台的 **管理设置**：

```txt
/admin/settings/management
```

备份包含：

- 工具库
- 文章
- 内容源
- 内容流
- Telegram 推送记录
- 分类设置
- 站点设置

不会导出：

- 管理员密码和登录会话密钥
- Pages 环境变量和 Secret，例如 `GITHUB_TOKEN`、`TGTOKEN`、`IMGBED_TOKEN` 和 Turnstile 密钥
- 管理员登录会话

我个人建议：

1. 大版本更新前，先导出备份。
2. 批量导入工具前，先导出备份。
3. 准备恢复默认设置前，先导出备份。

恢复备份会覆盖当前站点内容，所以别手滑。后台虽然有确认弹窗，但该谨慎还是要谨慎。

## 完结撒花

到这里，一个属于你自己的 HTools 工具导航站就部署完成了。

总结一下核心流程：

1. Fork 项目。
2. Cloudflare Pages 连接 GitHub 仓库。
3. 构建命令填 `npm run build`，输出目录填 `dist`。
4. 创建 D1 数据库，绑定变量名 `DB`；需要 AI 时再绑定 `AI`。
5. 添加 Secret `ADMIN_PASSWORD`，其他环境变量按需添加 `GITHUB_TOKEN`、`TGTOKEN`、`IMGBED_TOKEN` 和 Turnstile 密钥。
6. 重新部署。
7. 打开 `/admin` 登录后台，导入默认工具源并配置站点。
8. 根据需要开启 RSSHub、Workers AI、ImgBed、Telegram 推送、GitHub 提交、Turnstile、Umami、代理访问和公开订阅源。
9. 使用内容流同步文章，并通过 RSS、JSON Feed 和 Sitemap 对外订阅。

这套方案我觉得最舒服的地方，就是它把“工具收藏”这件事从浏览器收藏夹里解放出来了。以后看到一个好项目，不用再纠结要不要专门写文章，直接丢进 HTools，分类、标签、预览图、GitHub 信息都整理好。

慢慢收集，慢慢打磨。等哪天真要找某个工具时，不用翻聊天记录，不用翻收藏夹，打开自己的站点就能找到。

如果你也部署了，欢迎顺手给项目点个 Star：

<https://github.com/shaoyouvip/htools>
