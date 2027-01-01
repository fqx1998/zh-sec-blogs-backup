# zh-sec-blogs-backup — 简体中文独立个人网络安全博客备份库

> 专注收集与长期备份**简体中文独立个人网络安全博客**的优质原创技术文章，采用**全文 Markdown 镜像 + 图片本地 WebP 轻量化归档**，对抗个人博客域名过期、图床失效与 404 失链。
>
> **收录定位**：只收录个人独立安全研究博客（如 Hugo / Hexo / Typecho / WordPress / Halo / GitHub Pages 等），**不收录**大型综合安全论坛与内容聚合站文章。

---

## 收录概览

<!-- STATS:START -->
- **已归档文章**：8984 篇
- **已收录独立博主**：200 位
- **覆盖技术标签**：2478 个
- **索引更新时间**：2027-01-01
<!-- STATS:END -->

### 多维快捷索引

所有索引均由 GitHub Actions 自动生成与维护，无需手动编辑：

- [按安全领域浏览 (`indexes/by-category.md`)](indexes/by-category.md)
- [按独立博主浏览 (`indexes/by-author.md`)](indexes/by-author.md)
- [按技术标签浏览 (`indexes/by-tag.md`)](indexes/by-tag.md)
- [按发表年份浏览 (`indexes/by-year.md`)](indexes/by-year.md)

---

## 安全领域目录树

<!-- CATEGORIES:START -->
### 网络安全技术 (01–14)

| 分类目录 | 安全领域 | 收录篇数 | 覆盖范围 |
| :--- | :--- | :---: | :--- |
| [`01-web-security`](articles/01-web-security/) | Web 安全 | 1179 | 通用 Web 漏洞原理、Java/PHP/Python/Node 安全、反序列化利用链、WAF 绕过、内存马 |
| [`02-redteam-intranet`](articles/02-redteam-intranet/) | 红队与内网渗透 | 691 | AD 域渗透、ATT&CK 攻击技术、Metasploit、横向移动、权限维持、免杀 Bypass AV/EDR、C2 与代理隧道 |
| [`03-binary-reverse`](articles/03-binary-reverse/) | 二进制与逆向工程 | 797 | Pwn、Windows/Linux 逆向、恶意样本分析、内核安全与提权、IDA/GDB/ROP/堆利用 |
| [`04-vuln-research`](articles/04-vuln-research/) | 漏洞挖掘与分析 | 395 | 具体 CVE/Nday/0day 漏洞复现与根因分析、Fuzzing、中间件/组件/浏览器漏洞 |
| [`05-code-audit`](articles/05-code-audit/) | 代码审计 | 96 | 完整 CMS/框架/开源项目的系统性源码审计方法论与实战案例 |
| [`06-cloud-container`](articles/06-cloud-container/) | 云原生与基础设施 | 27 | K8s/Docker 容器逃逸、云 IAM/AK 利用、虚拟化与供应链投毒（需明确安全攻防上下文） |
| [`07-blueteam-defense`](articles/07-blueteam-defense/) | 蓝队防守与应急响应 | 76 | 溯源取证、威胁狩猎、YARA/Sigma 检测规则、HIDS/WAF/SIEM 与入侵排查 |
| [`08-mobile-security`](articles/08-mobile-security/) | 移动安全 | 165 | Android/iOS/小程序/App 逆向与安全、Frida/Xposed/脱壳 |
| [`09-ai-llm-security`](articles/09-ai-llm-security/) | AI 与大模型安全 | 17 | Prompt 注入、Agent 安全、MCP/RAG 安全、越狱与 AI 辅助攻防 |
| [`10-ctf-writeups`](articles/10-ctf-writeups/) | CTF 与靶场实战 | 2929 | 明确竞赛/靶场（XXCTF/HTB/OSCP/CTFShow 等）解题 Writeup 与靶机复盘 |
| [`11-tools-engineering`](articles/11-tools-engineering/) | 安全开发与工具 | 30 | 自研安全工具设计、扫描器/代理原理、Burp/Yakit 插件、自动化攻防工程 |
| [`12-cryptography`](articles/12-cryptography/) | 密码学与安全算法 | 157 | 非 CTF 密码学理论、RSA/AES/ECC/格密码/ZKP/国密算法与可证明安全 |
| [`13-network-system`](articles/13-network-system/) | 网络协议与系统底层 | 173 | TCP/IP、TLS/HTTPS、DNS/DNSSEC、路由代理与 Windows/Linux/macOS 系统底层机制 |
| [`14-hardware-iot-ics`](articles/14-hardware-iot-ics/) | 硬件、IoT 与无线/工控安全 | 61 | 固件提取分析、路由器、SDR/USRP/4G/5G/Wi-Fi 破解、蓝牙、车联网、嵌入式与工控安全 |

### 通用开发、随笔与兜底 (80–81, 99)

| 分类目录 | 分类名称 | 收录篇数 | 覆盖范围 |
| :--- | :--- | :---: | :--- |
| [`80-dev-ops`](articles/80-dev-ops/) | 通用开发与运维 | 1025 | 编程语言、算法刷题/数据结构、前后端/数据库、日常 Linux/Docker 运维、博客搭建（Hexo/Hugo/图床） |
| [`81-essays-life`](articles/81-essays-life/) | 随笔总结与行业思考 | 335 | 年度总结、学习路线、面试/SRC 感悟、读书笔记、游记生活、智能家居折腾 |
| [`99-uncategorized`](articles/99-uncategorized/) | 待整理 / 跨领域兜底 | 831 | 跨领域难以单一归类或置信度不足的兜底文章池 |
<!-- CATEGORIES:END -->

---

## 最近收录

<!-- RECENT:START -->
| 发布日期 | 文章标题 | 博主 | 分类 | 原文 |
| :---: | :--- | :--- | :--- | :---: |
| 2027-01-01 | [🔍 别让大模型”想太多”：SKILL开发中的语义陷阱与抗幻觉设计](articles/99-uncategorized/2027-01-01_sumsec_%E5%88%AB%E8%AE%A9%E5%A4%A7%E6%A8%A1%E5%9E%8B-%E6%83%B3%E5%A4%AA%E5%A4%9A-SKILL%E5%BC%80%E5%8F%91%E4%B8%AD%E7%9A%84%E8%AF%AD%E4%B9%89%E9%99%B7%E9%98%B1%E4%B8%8E%E6%8A%97%E5%B9%BB%E8%A7%89%E8%AE%BE%E8%AE%A1/index.md) | sumsec | `99-uncategorized` | [原链](https://sumsec.me/2026/skill-semantic-traps-anti-hallucination.html) |
| 2027-01-01 | [送别](articles/81-essays-life/2027-01-01_mas0n_%E9%80%81%E5%88%AB/index.md) | mas0n | `81-essays-life` | [原链](https://mas0n.org/%E9%80%81%E5%88%AB-19a15b02565a4afda69d057e7874855c) |
| 2027-01-01 | [谁能想到，电视遥控器竟成了 Vibe Coding 神器](articles/99-uncategorized/2027-01-01_sumsec_%E8%B0%81%E8%83%BD%E6%83%B3%E5%88%B0-%E7%94%B5%E8%A7%86%E9%81%A5%E6%8E%A7%E5%99%A8%E7%AB%9F%E6%88%90%E4%BA%86-Vibe-Coding-%E7%A5%9E%E5%99%A8/index.md) | sumsec | `99-uncategorized` | [原链](https://sumsec.me/2026/tv-remote-vibe-coding.html) |
| 2027-01-01 | [论如何优雅注入 Java 内存马](articles/01-web-security/2027-01-01_sumsec_%E8%AE%BA%E5%A6%82%E4%BD%95%E4%BC%98%E9%9B%85%E6%B3%A8%E5%85%A5-Java-%E5%86%85%E5%AD%98%E9%A9%AC/index.md) | sumsec | `01-web-security` | [原链](https://sumsec.me/2022/java-memory-shell-injection.html) |
| 2027-01-01 | [记一次查到汇编与 CPU 里的 LuaJIT 偶现故障](articles/03-binary-reverse/2027-01-01_intmian_%E8%AE%B0%E4%B8%80%E6%AC%A1%E6%9F%A5%E5%88%B0%E6%B1%87%E7%BC%96%E4%B8%8E-CPU-%E9%87%8C%E7%9A%84-LuaJIT-%E5%81%B6%E7%8E%B0%E6%95%85%E9%9A%9C/index.md) | intmian | `03-binary-reverse` | [原链](https://www.intmian.com/archives/BuYCe15A) |
| 2027-01-01 | [翻车鱼2021年终总结](articles/81-essays-life/2027-01-01_mas0n_%E7%BF%BB%E8%BD%A6%E9%B1%BC2021%E5%B9%B4%E7%BB%88%E6%80%BB%E7%BB%93/index.md) | mas0n | `81-essays-life` | [原链](https://mas0n.org/2021YIR-102efd71433180589a28f8ba29eddfb8) |
| 2027-01-01 | [翻车鱼 2022 年度总结](articles/81-essays-life/2027-01-01_mas0n_%E7%BF%BB%E8%BD%A6%E9%B1%BC-2022-%E5%B9%B4%E5%BA%A6%E6%80%BB%E7%BB%93/index.md) | mas0n | `81-essays-life` | [原链](https://mas0n.org/2022YIR-116efd714331808a9e7dde8664f509ec) |
| 2027-01-01 | [翻车鱼 - 观化游无垠](articles/04-vuln-research/2027-01-01_mas0n_%E7%BF%BB%E8%BD%A6%E9%B1%BC-%E8%A7%82%E5%8C%96%E6%B8%B8%E6%97%A0%E5%9E%A0/index.md) | mas0n | `04-vuln-research` | [原链](https://mas0n.org/%E7%BF%BB%E8%BD%A6%E9%B1%BC--%E8%A7%82%E5%8C%96%E6%B8%B8%E6%97%A0%E5%9E%A0-e5f91facc6ed44d99810451958362259) |
| 2027-01-01 | [用Apple Watch 睡眠数据建一套可解释的健康分析模型](articles/99-uncategorized/2027-01-01_intmian_%E7%94%A8Apple-Watch-%E7%9D%A1%E7%9C%A0%E6%95%B0%E6%8D%AE%E5%BB%BA%E4%B8%80%E5%A5%97%E5%8F%AF%E8%A7%A3%E9%87%8A%E7%9A%84%E5%81%A5%E5%BA%B7%E5%88%86%E6%9E%90%E6%A8%A1%E5%9E%8B/index.md) | intmian | `99-uncategorized` | [原链](https://www.intmian.com/archives/mhCQUiwJ) |
| 2027-01-01 | [用 GPT-Live、IM 与卡片单片机，打造专属于你的 AI Agnet助手](articles/03-binary-reverse/2027-01-01_intmian_%E7%94%A8-GPT-Live-IM-%E4%B8%8E%E5%8D%A1%E7%89%87%E5%8D%95%E7%89%87%E6%9C%BA-%E6%89%93%E9%80%A0%E4%B8%93%E5%B1%9E%E4%BA%8E%E4%BD%A0%E7%9A%84-AI-Agnet%E5%8A%A9%E6%89%8B/index.md) | intmian | `03-binary-reverse` | [原链](https://www.intmian.com/archives/cWc1aGVQ) |
| 2027-01-01 | [火星救援：拯救我的微软商店](articles/13-network-system/2027-01-01_intmian_%E7%81%AB%E6%98%9F%E6%95%91%E6%8F%B4-%E6%8B%AF%E6%95%91%E6%88%91%E7%9A%84%E5%BE%AE%E8%BD%AF%E5%95%86%E5%BA%97/index.md) | intmian | `13-network-system` | [原链](https://www.intmian.com/archives/iAiG24tV) |
| 2027-01-01 | [油猴脚本：快速聚焦bilibili搜索框](articles/99-uncategorized/2027-01-01_the0n3_%E6%B2%B9%E7%8C%B4%E8%84%9A%E6%9C%AC-%E5%BF%AB%E9%80%9F%E8%81%9A%E7%84%A6bilibili%E6%90%9C%E7%B4%A2%E6%A1%86/index.md) | the0n3 | `99-uncategorized` | [原链](https://the0n3.top/posts/bilibili-tampermonkey-focus-search) |
| 2027-01-01 | [模型人人都能用，什么才是你能带走的？我的答案是一个可进化的SKILL库](articles/99-uncategorized/2027-01-01_sumsec_%E6%A8%A1%E5%9E%8B%E4%BA%BA%E4%BA%BA%E9%83%BD%E8%83%BD%E7%94%A8-%E4%BB%80%E4%B9%88%E6%89%8D%E6%98%AF%E4%BD%A0%E8%83%BD%E5%B8%A6%E8%B5%B0%E7%9A%84-%E6%88%91%E7%9A%84%E7%AD%94%E6%A1%88%E6%98%AF%E4%B8%80%E4%B8%AA%E5%8F%AF%E8%BF%9B%E5%8C%96%E7%9A%84SKILL%E5%BA%93/index.md) | sumsec | `99-uncategorized` | [原链](https://sumsec.me/2026/why-personal-agent-skills-repo.html) |
| 2027-01-01 | [梁文锋投资人会议文字稿修正稿](articles/99-uncategorized/2027-01-01_sumsec_%E6%A2%81%E6%96%87%E9%94%8B%E6%8A%95%E8%B5%84%E4%BA%BA%E4%BC%9A%E8%AE%AE%E6%96%87%E5%AD%97%E7%A8%BF%E4%BF%AE%E6%AD%A3%E7%A8%BF/index.md) | sumsec | `99-uncategorized` | [原链](https://sumsec.me/2026/liang-wenfeng-investor-meeting-transcript.html) |
| 2027-01-01 | [树莓派旁路由实战：Mihomo 透明代理与双 Wi-Fi 故障备用](articles/13-network-system/2027-01-01_sumsec_%E6%A0%91%E8%8E%93%E6%B4%BE%E6%97%81%E8%B7%AF%E7%94%B1%E5%AE%9E%E6%88%98-Mihomo-%E9%80%8F%E6%98%8E%E4%BB%A3%E7%90%86%E4%B8%8E%E5%8F%8C-Wi-Fi-%E6%95%85%E9%9A%9C%E5%A4%87%E7%94%A8/index.md) | sumsec | `13-network-system` | [原链](https://sumsec.me/2026/sumpi-mihomo-side-router.html) |
| 2027-01-01 | [朋友圈](articles/10-ctf-writeups/2027-01-01_Yolo-Blog_%E6%9C%8B%E5%8F%8B%E5%9C%88/index.md) | Yolo の Blog | `10-ctf-writeups` | [原链](https://www.yo1o.top/circle) |
| 2027-01-01 | [我的书架](articles/10-ctf-writeups/2027-01-01_Yolo-Blog_%E6%88%91%E7%9A%84%E4%B9%A6%E6%9E%B6/index.md) | Yolo の Blog | `10-ctf-writeups` | [原链](https://www.yo1o.top/books) |
| 2027-01-01 | [影视与游戏](articles/10-ctf-writeups/2027-01-01_Yolo-Blog_%E5%BD%B1%E8%A7%86%E4%B8%8E%E6%B8%B8%E6%88%8F/index.md) | Yolo の Blog | `10-ctf-writeups` | [原链](https://www.yo1o.top/movies-games) |
| 2027-01-01 | [在 AGI 降临前，先给 AI 开一条”脑内弹幕”通道](articles/03-binary-reverse/2027-01-01_sumsec_%E5%9C%A8-AGI-%E9%99%8D%E4%B8%B4%E5%89%8D-%E5%85%88%E7%BB%99-AI-%E5%BC%80%E4%B8%80%E6%9D%A1-%E8%84%91%E5%86%85%E5%BC%B9%E5%B9%95-%E9%80%9A%E9%81%93/index.md) | sumsec | `03-binary-reverse` | [原链](https://sumsec.me/2026/agi-inner-commentary-channel.html) |
| 2027-01-01 | [去过的地方](articles/10-ctf-writeups/2027-01-01_Yolo-Blog_%E5%8E%BB%E8%BF%87%E7%9A%84%E5%9C%B0%E6%96%B9/index.md) | Yolo の Blog | `10-ctf-writeups` | [原链](https://www.yo1o.top/life/places) |
<!-- RECENT:END -->

---

## 仓库目录结构

采用 **Page Bundle（一文一目录）** 规范：每篇文章正文 `index.md` 与该文章的本地图片目录 `images/` 打包存放在同一子目录中，相对路径引用 `./images/01.webp`。无论在 GitHub 网页端还是 Obsidian / Typora 中均可直接浏览，调整文章分类目录时图片路径永不断链。

```text
zh-sec-blogs-backup/
├── README.md                              # 本主页（统计与导航区自动更新）
├── DISCLAIMER.md                          # 版权声明、尊重原作者原则与下架指引
├── CONTRIBUTING.md                        # 详细使用与操作指南
├── config/
│   ├── categories.yml                     # 安全领域分类定义与关键词
│   ├── blogs.yml                          # 独立个人安全博客档案库
│   └── blocklist.yml                      # 大型论坛/聚合平台拦截清单
├── articles/                              # 全文归档目录（按安全领域分类）
│   └── <category>/
│       └── YYYY-MM-DD_<author>_<slug>/
│           ├── index.md                   # 含 YAML Frontmatter 与出处声明的正文
│           └── images/                    # 本地 WebP 轻量化图片
├── indexes/                               # 自动生成的多维索引视图
│   ├── by-category.md                     # 按分类
│   ├── by-author.md                       # 按独立博主
│   ├── by-tag.md                          # 按技术标签
│   └── by-year.md                         # 按年份时间线
├── scripts/                               # 抓取、图片压缩、索引生成与校验工具链
└── .github/
    ├── ISSUE_TEMPLATE/collect-article.yml # GitHub Issue 一键收录表单
    └── workflows/
        ├── collect-from-issue.yml         # Issue 触发自动抓取并直推 main
        └── update-index.yml               # Push 触发自动校验并重建索引
```

---

## 收集方式与快速上手

### 方式一：GitHub Issue 一键收录（手机 / 浏览器随时随地）

1. 打开本仓库的 **Issues** → 点击 **New Issue** → 选择 **「收录个人安全博客文章」** 模板。
2. 粘贴个人博客文章链接、选择安全领域分类并填写可选标签，点击提交。
3. GitHub Actions（仅限仓库所有者触发）将自动抓取正文、还原代码块、下载图片并无感转为 WebP、执行校验与索引重建，**直接提交到 `main` 分支**，并在 Issue 下回复归档路径后自动关闭该 Issue。

> 首次使用请确认仓库 `Settings -> Actions -> General -> Workflow permissions` 已勾选 **Read and write permissions**。

### 方式二：本地命令行抓取（单篇 / 批量 / 本地 HTML 导入）

需要 Python 3.11+ 环境：

```bash
# 1. 创建虚拟环境并安装依赖
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
# Linux / macOS:
# source .venv/bin/activate && pip install -r requirements.txt

# 2. 抓取单篇个人博客文章（自动下载图片、WebP 压缩并更新索引）
python scripts/collect.py "https://example.com/posts/demo/" -c 01-web-security -t "Java,反序列化"

# 3. 批量抓取（每行一个 URL，支持 `URL | 分类 | 标签1,标签2` 格式）
python scripts/collect.py --batch urls.txt

# 4. 遇到强动态渲染/反爬页面时，先在浏览器保存网页 HTML，再本地导入
python scripts/collect.py --local-html saved.html --source-url "https://example.com/posts/demo/" -c 02-redteam-intranet

# 5. 手动校验所有文章完整性并重建多维索引
python scripts/validate.py
python scripts/build_index.py
```

更多参数（如保留原图 `--no-compress`、覆盖更新 `--force`、跳过更新索引 `--skip-index`）请查看 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

## 版权与尊重原作者声明

本仓库所有归档文章的版权均归**原作者及原独立博客**所有，归档行为仅用于网络安全技术学习、知识沉淀与防止个人博客失链备份。每篇归档正文顶部均强制保留原作者、博客名与原文直链。

如您是原作者且不希望您的文章被本仓库归档，请阅读 [DISCLAIMER.md](DISCLAIMER.md) 并提交 Issue，我们将在收到通知后第一时间彻底移除相关内容并将您的域名加入不收录名单。
