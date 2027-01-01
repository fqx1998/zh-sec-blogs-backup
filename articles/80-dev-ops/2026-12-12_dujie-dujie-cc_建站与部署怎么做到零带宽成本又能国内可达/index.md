---
title: 建站与部署怎么做到零带宽成本又能国内可达
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/88.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 一个账单 0 元的独立开发者的完整工具箱：建站部署、前后端数据、支付变现、邮件通知、分析统计、监控运维——每项附真实链接与选型理由，务实向不整活。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:048cc63e086513cb1c5de3c88d2432a5c78ea9b7ea9e3a7d2a8127f2ad9a5ab9
---

> **原文标题**：建站与部署怎么做到零带宽成本又能国内可达
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/88.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月12日·9 分钟

一个账单 0 元的独立开发者的完整工具箱：建站部署、前后端数据、支付变现、邮件通知、分析统计、监控运维——每项附真实链接与选型理由，务实向不整活。

[![建站与部署怎么做到零带宽成本又能国内可达](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-088.webp)

约 2,700 字9 分钟

独立开发最容易被劝退的不是写代码，是搭栈。静态托管要带宽，后端要服务器，邮件要额度，监控要订阅，项目还没上线先欠云厂商一笔。我一年下来云账单 0 元（咋做到的见 [额度榨干指南](cloudflare-free-tier.html)），工具链全免费或者接近免费。这篇把栈里每一项的首选、备选、免费额度的边界摊开，读者可以照着搭一套，也能知道额度撑不住时往哪儿退。不整活，只放我真在用的，链接全公开可查。

## 建站与部署怎么做到零带宽成本又能国内可达

**现象** 站点要全球分发，带宽一开就烧钱。国内读者访问 GitHub Pages 经常转圈，换个域名解析又容易踩坑。

**原因** 静态资源分发和动态计算是两种额度，混在一个产品上就会撞墙。域名是全年最大的固定支出，注册商选错每年多掏钱。

**修复** 按场景拆开选，别指望一件产品通吃。

| 场景 | 我首选 | 备选 |
| --- | --- | --- |
| 静态站全球分发 | Cloudflare Pages（不限带宽） | GitHub Pages / Netlify |
| 国内可达镜像 | Gitee Pages | CF Pages + 入口提示 |
| API / 全栈后端 | Cloudflare Workers + Hono | Vercel / Netlify Functions |
| 域名解析 | DNSPod（国内）/ Cloudflare（国际） | Namesilo |
| 域名注册 | Cloudflare Registrar（成本价）/ 腾讯云 | Namesilo |

入口都是公开域名，`pages.cloudflare.com`、`pages.github.com`、`gitee.com`、`vercel.com`、`netlify.com`、`dnspod.cloud.tencent.com`、`dash.cloudflare.com`。域名是全年最大的固定支出（.xyz 首年常驻个位数到十几块人民币），服务器能压到 0 元，秘密全在免费额度的分层，哪类流量走哪个产品，上一篇刚拆过。

**验证** 用 ITDog 和 17CE 从国内节点各打一遍，确认 Gitee 镜像和 CF Pages 都能通，再决定入口提示挂在哪个域名上。

## 后端和存储怎么选，免费额度才不会被写穿

**现象** 同一个项目，有人用 D1 一个月就超限，有人拿 KV 存大文件，账单直接起飞。

**原因** 读写模型没想清楚就挑存储。读多写少、热配置、大对象是三类数据，对应三种产品，反着用免费额度也救不了你。

**修复** 前端用 Vite + React + TypeScript，样式 Tailwind CSS（tailwindcss.com）跟 MUI（mui.com）按项目混着用，编辑器用 Monaco（microsoft.github.io/monaco-editor），渡劫code 那块编辑区就是它。边缘数据是 Cloudflare D1 / KV / R2 / Durable Objects，咋选的见 [Workers 全栈实践](cf-workers-fullstack.html)。传统后端备选三家，Supabase（supabase.com，免费档含 Postgres + Auth）、Neon（neon.tech，免费 Serverless Postgres）、Upstash（upstash.com，免费 Redis），要关系型或者缓存的时候从这三家里挑。ORM 用 Drizzle（orm.drizzle.team），SQLite 优先项目的类型安全首选，跟 D1 是绝配。

选型的规矩就一条，先把读写模型想清楚，再挑存储。读多写少上 D1，热配置上 KV，大对象上 R2。反过来用，免费额度也救不了你。

**验证** 项目跑一周，去 Cloudflare 面板看 D1 的读写行数和 R2 的出流量，曲线都在免费档下面才算配对了。

## 事务邮件和告警通知怎么在零固定成本下发出去

**现象** 评论系统要发回复通知，监控要发告警，短信通道又贵又要资质。

**原因** 事务邮件的量小、触发明确，用 API 优先的服务按量付费最划算。告警用 IM 机器人就能顶掉短信。

**修复** Resend（resend.com）免费档每月 3,000 封，API 优先，Workers 里 `fetch` 直接发，评论回复通知就靠它。MailChannels（mailchannels.com）在 Workers 生态里原生，免费档给开发用，适合事务邮件。企业微信和钉钉机器人用来推监控告警，个人开发者拿它当短信平替，UptimeRobot 的 webhook 直接对接。

自己写的评论系统，邮件回复通知（见 [评论系统实战](blog-comment-system.html)）走的就是这条路，读者留邮箱，Worker 调 Resend，回复上线了就发信。整套零固定成本，发多少付多少。

**验证** 在评论里留一个自己的邮箱，触发一次回复，去 Resend 后台看投递记录，再对一遍 Worker 日志里的调用。

## 没有海外主体，支付渠道怎么落地

**现象** 教程里全是 Stripe 收款故事，真去注册才发现要海外或者香港主体。

**原因** 收单机构的合规要求，个人开发者拿不到，这不是填表技巧能绕过去的。

**修复** 国内个人开发者真实的路子，跟教程里那些 Stripe 故事差得远。我务实排个序。

| 方式 | 门槛 | 适合 |
| --- | --- | --- |
| 爱发电 afdian.com | 个人实名 | 赞助 / 会员 / 早期用户 |
| 面包多 mbd.pub | 个人实名 | 卖软件 Key / 模板 / 资料 |
| Gumroad gumroad.com | 邮箱即可 | 数字商品出海 |
| Lemon Squeezy / Paddle | MoR 模式，免海外主体 | SaaS 订阅（有抽成） |
| Stripe | 需海外/香港主体 | 有主体之后的终点 |
| 微信支付 | 个体户 / 企业执照 | 有执照再考虑 |

我自己是爱发电挂赞助和高级功能，面包多卖一次性买断。还没主体的时候，MoR 平台和国内实名平台就是仅有的现实选项。别在支付渠道上烧启动资金，那是最贵的学费。

**验证** 每个渠道用小额真实付款完整走一遍，确认到账时间和提现路径，别只看注册成功就完事。

## 分析工具怎么选才不把读者吓跑

**现象** 装完 Google Analytics，欧洲访客先看到 consent 弹窗，跳出率跟着上去了。

**原因** 带 cookie 的分析要合规同意，个人站为这点合规投入的成本，远高于它多出来的那几个维度。

**修复** Cloudflare Web Analytics（dash.cloudflare.com）免费、无 cookie、不需要同意弹窗，个人站合规成本最低的分析，没有之一。Umami（umami.is）自己托管，Workers 能跑，数据完全在自己手里。GoatCounter（goatcounter.com）非商业用途免费，极简，一屏看完所有指标。百度统计补国内流量这个维度，广告网络略重，按需上。Google Analytics 功能最强，但 consent 弹窗那套合规成本对个人站不值，我的栈里没它。

挑分析工具我从来不看功能多不多，看的是别把读者吓跑。一个弹窗联盟能赶走的访客，比它多分析出来的那点维度值钱多了。

**验证** 拿分析后台的 PV 对一遍 Worker 日志里的请求数，差得不多就说明没被拦截插件干掉太多。

## 监控和额度盯防怎么配

**现象** 站点挂了半天才知道，SSL 过期前一天才收到提醒，Workers 免费额度跑超了直接报错。

**原因** 没有独立的监控通道，全靠自己想起来去看，等发现时用户已经先看到了。

**修复** UptimeRobot（uptimerobot.com）50 个监控免费，邮件告警，我三端各挂一个，SSL 过期也能盯着。Better Stack（betterstack.com）免费档带公开状态页，停机了给用户一个解释的入口，比甩个 404 体面。Cloudflare Notifications 盯额度用量和 Workers 错误率，免费档的策略够用。国内测速我日常用 ITDog（itdog.cn）和 17CE（17ce.com），验证 Gitee 镜像国内可达性，[Gitee Pages 的坑](git-multi-repo-sync.html)靠它们提前发现。

**验证** 把其中一个监控目标的 URL 临时改错，看告警邮件多久到。Cloudflare 那边把额度告警阈值调低一次，确认通知发得出来再调回去。

## 内容、AI 和杂项怎么凑齐

**现象** 图床、图标、CI、密钥这些零碎东西，每样都花钱的话加起来也不少。

**原因** 单项金额小，容易被忽略，累计起来是隐形支出。

**修复** LLM API 用 DeepSeek、智谱 GLM、Kimi 这些，按量计费，个人开发一个月几十块的量级，渡劫code 的多 provider 适配就是给它们准备的。图床和媒体走 Cloudflare R2 + Images，出流量免费，备选 SM.MS。图标用 Lucide（lucide.dev）和 Iconify（iconify.design）。CI 用 GitHub Actions，公开仓库全免费，私有仓库每月 2000 分钟，博客的部署流程白嫖到底。凭据管理上，wrangler secret 管 Workers，Gitee/GitHub 令牌只进 Actions Secrets，本地密钥文件一律进 .gitignore。

**验证** 在 Actions 日志里搜一遍密钥字符串，确认没有明文打印出来，再检查 .gitignore 有没有把本地密钥文件盖住。

## 免费档的边界在哪里，选型时怎么不裸奔

**现象** 架构图画完才发现某个产品的免费额度根本撑不住这种用法，改回去已经写了一堆代码。

**原因** 顺序反了，先画图再读额度表。免费档的边界就是架构的边界，先读额度表再画架构图，顺序反了等于裸奔。

**修复** 我选型的三条土规矩。免费档的边界就是架构的边界，先读额度表再画架构图。数据自主权我放在功能前面，评论、分析、用户数据能自己拿着就不外包，迁移成本永远比你想的高。国内可达性我当一等公民看，三端同步不是炫技，是读者在杭州连不上 GitHub Pages 时的那份尊严。

**验证** 每接一个新服务，先把免费额度的数字抄到架构图旁边，跑一周再看用量曲线，超了就在换产品之前先换用法。

## 这套栈一个月到底花多少钱

这套栈的总拥有成本，一个域名，加几十块 LLM 费用，加 0 元基础设施。算笔总账。

| 项目 | 一个月多少钱 | 说明 |
| --- | --- | --- |
| 域名 | 约 1 到 2 元（年付摊） | .xyz 首年折扣常见 |
| Pages / Workers / D1 / KV / R2 | 0 元 | 全在免费档内（见榨干指南） |
| GitHub Actions / Gitee | 0 元 | 公开仓库 + 自动镜像 |
| LLM API | 几十元 | 按量，开发期大头 |
| 邮件 / 监控 | 0 元 | 免费档管够 |
| 合计 | 几十元/月 | 这就是独立开发的入场券 |

速查一遍，遇到下面这些情况直接对表。

| 问题 | 解法 |
| --- | --- |
| 静态站带宽烧钱 | Cloudflare Pages，不限带宽，国内补 Gitee Pages 镜像 |
| 国内访问不通 | ITDog 和 17CE 从国内节点测，入口提示挂备用域名 |
| 后端和存储乱配超限 | 先定读写模型，读多写少 D1、热配置 KV、大对象 R2 |
| 事务邮件要付费通道 | Resend 每月 3,000 封免费，Workers 里 `fetch` 直发 |
| 没有海外主体收不了钱 | 爱发电、面包多、Gumroad，SaaS 用 MoR 平台 |
| 分析弹窗赶走读者 | Cloudflare Web Analytics，无 cookie 免同意 |
| 站点挂了不知道 | UptimeRobot 50 个监控加 Better Stack 公开状态页 |
| 额度跑超才发现 | Cloudflare Notifications 盯用量和 Workers 错误率 |
| 密钥泄露风险 | wrangler secret、Actions Secrets、.gitignore 三层挡住 |

下一篇复盘这 30 天[我是怎么用 AI 把它们全搭出来的](ai-30-days-three-sites.html)，还有哪些活真不该交给 AI。

✿

感谢阅读，希望这篇记录对你有用。
