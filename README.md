# zh-sec-blogs-backup — 简体中文独立个人网络安全博客备份库

> 专注收集与长期备份**简体中文独立个人网络安全博客**的优质原创技术文章，采用**全文 Markdown 镜像 + 图片本地 WebP 轻量化归档**，对抗个人博客域名过期、图床失效与 404 失链。
>
> **收录定位**：只收录个人独立安全研究博客（如 Hugo / Hexo / Typecho / WordPress / Halo / GitHub Pages 等），**不收录**大型综合安全论坛与内容聚合站文章。

---

## 收录概览

<!-- STATS:START -->
- **已归档文章**：8091 篇
- **已收录独立博主**：154 位
- **覆盖技术标签**：2004 个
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
| [`01-web-security`](articles/01-web-security/) | Web 安全 | 1108 | 通用 Web 漏洞原理、Java/PHP/Python/Node 安全、反序列化利用链、WAF 绕过、内存马 |
| [`02-redteam-intranet`](articles/02-redteam-intranet/) | 红队与内网渗透 | 655 | AD 域渗透、ATT&CK 攻击技术、Metasploit、横向移动、权限维持、免杀 Bypass AV/EDR、C2 与代理隧道 |
| [`03-binary-reverse`](articles/03-binary-reverse/) | 二进制与逆向工程 | 729 | Pwn、Windows/Linux 逆向、恶意样本分析、内核安全与提权、IDA/GDB/ROP/堆利用 |
| [`04-vuln-research`](articles/04-vuln-research/) | 漏洞挖掘与分析 | 354 | 具体 CVE/Nday/0day 漏洞复现与根因分析、Fuzzing、中间件/组件/浏览器漏洞 |
| [`05-code-audit`](articles/05-code-audit/) | 代码审计 | 82 | 完整 CMS/框架/开源项目的系统性源码审计方法论与实战案例 |
| [`06-cloud-container`](articles/06-cloud-container/) | 云原生与基础设施 | 21 | K8s/Docker 容器逃逸、云 IAM/AK 利用、虚拟化与供应链投毒（需明确安全攻防上下文） |
| [`07-blueteam-defense`](articles/07-blueteam-defense/) | 蓝队防守与应急响应 | 55 | 溯源取证、威胁狩猎、YARA/Sigma 检测规则、HIDS/WAF/SIEM 与入侵排查 |
| [`08-mobile-security`](articles/08-mobile-security/) | 移动安全 | 133 | Android/iOS/小程序/App 逆向与安全、Frida/Xposed/脱壳 |
| [`09-ai-llm-security`](articles/09-ai-llm-security/) | AI 与大模型安全 | 11 | Prompt 注入、Agent 安全、MCP/RAG 安全、越狱与 AI 辅助攻防 |
| [`10-ctf-writeups`](articles/10-ctf-writeups/) | CTF 与靶场实战 | 2669 | 明确竞赛/靶场（XXCTF/HTB/OSCP/CTFShow 等）解题 Writeup 与靶机复盘 |
| [`11-tools-engineering`](articles/11-tools-engineering/) | 安全开发与工具 | 27 | 自研安全工具设计、扫描器/代理原理、Burp/Yakit 插件、自动化攻防工程 |
| [`12-cryptography`](articles/12-cryptography/) | 密码学与安全算法 | 133 | 非 CTF 密码学理论、RSA/AES/ECC/格密码/ZKP/国密算法与可证明安全 |
| [`13-network-system`](articles/13-network-system/) | 网络协议与系统底层 | 154 | TCP/IP、TLS/HTTPS、DNS/DNSSEC、路由代理与 Windows/Linux/macOS 系统底层机制 |
| [`14-hardware-iot-ics`](articles/14-hardware-iot-ics/) | 硬件、IoT 与无线/工控安全 | 52 | 固件提取分析、路由器、SDR/USRP/4G/5G/Wi-Fi 破解、蓝牙、车联网、嵌入式与工控安全 |

### 通用开发、随笔与兜底 (80–81, 99)

| 分类目录 | 分类名称 | 收录篇数 | 覆盖范围 |
| :--- | :--- | :---: | :--- |
| [`80-dev-ops`](articles/80-dev-ops/) | 通用开发与运维 | 921 | 编程语言、算法刷题/数据结构、前后端/数据库、日常 Linux/Docker 运维、博客搭建（Hexo/Hugo/图床） |
| [`81-essays-life`](articles/81-essays-life/) | 随笔总结与行业思考 | 289 | 年度总结、学习路线、面试/SRC 感悟、读书笔记、游记生活、智能家居折腾 |
| [`99-uncategorized`](articles/99-uncategorized/) | 待整理 / 跨领域兜底 | 698 | 跨领域难以单一归类或置信度不足的兜底文章池 |
<!-- CATEGORIES:END -->

---

## 最近收录

<!-- RECENT:START -->
| 发布日期 | 文章标题 | 博主 | 分类 | 原文 |
| :---: | :--- | :--- | :--- | :---: |
| 2027-01-01 | [MinerU 4.5 把复杂文档拆成 Agent 能直接读的 Markdown](articles/80-dev-ops/2027-01-01_dujie-dujie-cc_MinerU-4-5-%E6%8A%8A%E5%A4%8D%E6%9D%82%E6%96%87%E6%A1%A3%E6%8B%86%E6%88%90-Agent-%E8%83%BD%E7%9B%B4%E6%8E%A5%E8%AF%BB%E7%9A%84-Markdown/index.md) | dujie (dujie.cc) | `80-dev-ops` | [原链](https://blog.dujie.cc/post/153.html) |
| 2027-01-01 | [Csome - Blog](articles/10-ctf-writeups/2027-01-01_Csome_Csome-Blog/index.md) | Csome | `10-ctf-writeups` | [原链](https://blog.csome.cc/2) |
| 2027-01-01 | [Csome - Blog](articles/10-ctf-writeups/2027-01-01_Csome_Csome-Blog-0817a4/index.md) | Csome | `10-ctf-writeups` | [原链](https://blog.csome.cc/3) |
| 2027-01-01 | [2026 年度总结](articles/81-essays-life/2027-01-01_D05TL3_2026-%E5%B9%B4%E5%BA%A6%E6%80%BB%E7%BB%93/index.md) | D05TL3 | `81-essays-life` | [原链](https://ml-hacker.github.io/posts/2026%E5%B9%B4%E5%BA%A6%E6%80%BB%E7%BB%93) |
| 2027-01-01 | [192GB 内存塞进 2.5 升机箱，天钡 NEX S 预售 39999 元](articles/99-uncategorized/2027-01-01_dujie-dujie-cc_192GB-%E5%86%85%E5%AD%98%E5%A1%9E%E8%BF%9B-2-5-%E5%8D%87%E6%9C%BA%E7%AE%B1-%E5%A4%A9%E9%92%A1-NEX-S-%E9%A2%84%E5%94%AE-39999-%E5%85%83/index.md) | dujie (dujie.cc) | `99-uncategorized` | [原链](https://blog.dujie.cc/post/154.html) |
| 2026-12-31 | [记录2026](articles/81-essays-life/2026-12-31_s1mh0_%E8%AE%B0%E5%BD%952026/index.md) | s1mh0 | `81-essays-life` | [原链](https://www.s1mh0.cn/blog/index.php/2026/12/31/record_2026) |
| 2026-12-31 | [浮生半刻写过屎山代码鉴定器，如今仓库评分已经反了过来](articles/80-dev-ops/2026-12-31_dujie-dujie-cc_%E6%B5%AE%E7%94%9F%E5%8D%8A%E5%88%BB%E5%86%99%E8%BF%87%E5%B1%8E%E5%B1%B1%E4%BB%A3%E7%A0%81%E9%89%B4%E5%AE%9A%E5%99%A8-%E5%A6%82%E4%BB%8A%E4%BB%93%E5%BA%93%E8%AF%84%E5%88%86%E5%B7%B2%E7%BB%8F%E5%8F%8D%E4%BA%86%E8%BF%87%E6%9D%A5/index.md) | dujie (dujie.cc) | `80-dev-ops` | [原链](https://blog.dujie.cc/post/152.html) |
| 2026-12-31 | [小白的 AI 入门笔记-走进开源大语言模型](articles/99-uncategorized/2026-12-31_fushuling_%E5%B0%8F%E7%99%BD%E7%9A%84-AI-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E8%B5%B0%E8%BF%9B%E5%BC%80%E6%BA%90%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B/index.md) | fushuling | `99-uncategorized` | [原链](https://fushuling.com/index.php/2026/12/31/%E5%B0%8F%E7%99%BD%E7%9A%84-ai-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E8%B5%B0%E8%BF%9B%E5%BC%80%E6%BA%90%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B) |
| 2026-12-31 | [小白的 AI 入门笔记-语言模型基础](articles/99-uncategorized/2026-12-31_fushuling_%E5%B0%8F%E7%99%BD%E7%9A%84-AI-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B%E5%9F%BA%E7%A1%80/index.md) | fushuling | `99-uncategorized` | [原链](https://fushuling.com/index.php/2026/12/31/%E5%B0%8F%E7%99%BD%E7%9A%84-ai-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B%E5%9F%BA%E7%A1%80) |
| 2026-12-31 | [小白的 AI 入门笔记-监督微调](articles/80-dev-ops/2026-12-31_fushuling_%E5%B0%8F%E7%99%BD%E7%9A%84-AI-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E7%9B%91%E7%9D%A3%E5%BE%AE%E8%B0%83/index.md) | fushuling | `80-dev-ops` | [原链](https://fushuling.com/index.php/2026/12/31/%E5%B0%8F%E7%99%BD%E7%9A%84-ai-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E7%9B%91%E7%9D%A3%E5%BE%AE%E8%B0%83) |
| 2026-12-31 | [小白的 AI 入门笔记-深度学习基础](articles/80-dev-ops/2026-12-31_fushuling_%E5%B0%8F%E7%99%BD%E7%9A%84-AI-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0%E5%9F%BA%E7%A1%80/index.md) | fushuling | `80-dev-ops` | [原链](https://fushuling.com/index.php/2026/12/31/%E5%B0%8F%E7%99%BD%E7%9A%84-ai-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0%E5%9F%BA%E7%A1%80) |
| 2026-12-31 | [小白的 AI 入门笔记-大语言模型的预训练与后训练](articles/80-dev-ops/2026-12-31_fushuling_%E5%B0%8F%E7%99%BD%E7%9A%84-AI-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B%E7%9A%84%E9%A2%84%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%90%8E%E8%AE%AD%E7%BB%83/index.md) | fushuling | `80-dev-ops` | [原链](https://fushuling.com/index.php/2026/12/31/%E5%B0%8F%E7%99%BD%E7%9A%84-ai-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B%E7%9A%84%E9%A2%84%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%90%8E%E8%AE%AD%E7%BB%83) |
| 2026-12-31 | [小白的 AI 入门笔记-Transformer 架构](articles/80-dev-ops/2026-12-31_fushuling_%E5%B0%8F%E7%99%BD%E7%9A%84-AI-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-Transformer-%E6%9E%B6%E6%9E%84/index.md) | fushuling | `80-dev-ops` | [原链](https://fushuling.com/index.php/2026/12/31/%E5%B0%8F%E7%99%BD%E7%9A%84-ai-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-transformer-%E6%9E%B6%E6%9E%84) |
| 2026-12-31 | [从自我分析到极致对齐](articles/99-uncategorized/2026-12-31_Rvn0xsy_%E4%BB%8E%E8%87%AA%E6%88%91%E5%88%86%E6%9E%90%E5%88%B0%E6%9E%81%E8%87%B4%E5%AF%B9%E9%BD%90/index.md) | Rvn0xsy | `99-uncategorized` | [原链](https://payloads.online/archivers/2026-12-31/coding-agent-efficiency) |
| 2026-12-31 | [cursor/plugins 把六百零七个插件排进一张清单](articles/99-uncategorized/2026-12-31_dujie-dujie-cc_cursor-plugins-%E6%8A%8A%E5%85%AD%E7%99%BE%E9%9B%B6%E4%B8%83%E4%B8%AA%E6%8F%92%E4%BB%B6%E6%8E%92%E8%BF%9B%E4%B8%80%E5%BC%A0%E6%B8%85%E5%8D%95/index.md) | dujie (dujie.cc) | `99-uncategorized` | [原链](https://blog.dujie.cc/post/150.html) |
| 2026-12-31 | [Year-end Summary of 2026](articles/81-essays-life/2026-12-31_Z3n1th_Year-end-Summary-of-2026/index.md) | Z3n1th | `81-essays-life` | [原链](https://z3n1th1.com/posts/year-end-summary-of-2026) |
| 2026-12-31 | [I,Dream,and IDOLM@STER](articles/99-uncategorized/2026-12-31_AyaN0_I-Dream-and-IDOLM-STER/index.md) | AyaN0 | `99-uncategorized` | [原链](https://ayan0.top/blog/idreamand-idolmster) |
| 2026-12-31 | [2026年终总结 ——『 人 』](articles/81-essays-life/2026-12-31_2hi5hu_2026%E5%B9%B4%E7%BB%88%E6%80%BB%E7%BB%93-%E4%BA%BA/index.md) | 2hi5hu | `81-essays-life` | [原链](https://2hi5hu.cn/posts/2026-year-review) |
| 2026-12-31 | [2026年终总结](articles/81-essays-life/2026-12-31_wanth3f1ag_2026%E5%B9%B4%E7%BB%88%E6%80%BB%E7%BB%93/index.md) | wanth3f1ag | `81-essays-life` | [原链](https://wanth3f1ag.top/posts/2026%E5%B9%B4%E7%BB%88%E6%80%BB%E7%BB%93) |
| 2026-12-31 | [2026 年度总结](articles/81-essays-life/2026-12-31_lrhtony_2026-%E5%B9%B4%E5%BA%A6%E6%80%BB%E7%BB%93/index.md) | lrhtony | `81-essays-life` | [原链](https://lrhtony.cn/2026/12/31/2026-Annual-Summary) |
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
