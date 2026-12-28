# zh-sec-blogs-backup — 简体中文独立个人网络安全博客备份库

> 专注收集与长期备份**简体中文独立个人网络安全博客**的优质原创技术文章，采用**全文 Markdown 镜像 + 图片本地 WebP 轻量化归档**，对抗个人博客域名过期、图床失效与 404 失链。
>
> **收录定位**：只收录个人独立安全研究博客（如 Hugo / Hexo / Typecho / WordPress / Halo / GitHub Pages 等），**不收录**大型综合安全论坛与内容聚合站文章。

---

## 收录概览

<!-- STATS:START -->
- **已归档文章**：926 篇
- **已收录独立博主**：34 位
- **覆盖技术标签**：281 个
- **索引更新时间**：2026-12-29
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
| 分类目录 | 安全领域 | 收录篇数 | 覆盖范围 |
| :--- | :--- | :---: | :--- |
| [`01-web-security`](articles/01-web-security/) | Web 安全 | 194 | 漏洞原理、Java/PHP/Python/Node 安全、反序列化、WAF 绕过、内存马 |
| [`02-redteam-intranet`](articles/02-redteam-intranet/) | 红队与内网渗透 | 13 | AD 域渗透、横向移动、权限维持、免杀 Bypass AV/EDR、C2 与代理隧道 |
| [`03-binary-reverse`](articles/03-binary-reverse/) | 二进制与逆向工程 | 107 | Pwn、Windows/Linux 逆向、恶意样本分析、内核安全与提权 |
| [`04-vuln-research`](articles/04-vuln-research/) | 漏洞挖掘与分析 | 40 | CVE 复现、0day/Nday 分析、Fuzzing、中间件/组件/浏览器漏洞 |
| [`05-code-audit`](articles/05-code-audit/) | 代码审计 | 12 | Java/PHP/Go/C++/Rust/JS 代码审计方法论与实战案例 |
| [`06-cloud-container`](articles/06-cloud-container/) | 云原生与基础设施 | 13 | Kubernetes/Docker 逃逸、云 IAM/AK 利用、虚拟化与供应链安全 |
| [`07-blueteam-defense`](articles/07-blueteam-defense/) | 蓝队防守与应急响应 | 7 | 溯源取证、威胁狩猎、检测规则、HIDS/WAF 与应急实战 |
| [`08-mobile-iot`](articles/08-mobile-iot/) | 移动与物联网安全 | 13 | Android/iOS App 逆向与安全、固件提取分析、车联网/工控安全 |
| [`09-ai-llm-security`](articles/09-ai-llm-security/) | AI 与大模型安全 | 8 | Prompt 注入、Agent 安全、MCP/工具链安全、AI 辅助漏洞研究 |
| [`10-ctf-writeups`](articles/10-ctf-writeups/) | CTF 与靶场实战 | 351 | 高质量个人 Writeup、靶机复盘与解题思路沉淀 |
| [`11-tools-engineering`](articles/11-tools-engineering/) | 安全开发与工具 | 4 | 自研安全工具设计、扫描器/代理原理、自动化攻防工程 |
| [`99-uncategorized`](articles/99-uncategorized/) | 待整理 / 综合随笔 | 164 | 尚未归类的文章与安全行业思考随笔 |
<!-- CATEGORIES:END -->

---

## 最近收录

<!-- RECENT:START -->
| 发布日期 | 文章标题 | 博主 | 分类 | 原文 |
| :---: | :--- | :--- | :--- | :---: |
| 2026-12-29 | [记录一下 – Snk0xHeart](articles/03-binary-reverse/2026-12-29_snk0xheart_%E8%AE%B0%E5%BD%95%E4%B8%80%E4%B8%8B-Snk0xHeart/index.md) | snk0xheart | `03-binary-reverse` | [原链](https://snk0xheart.top/shuoshuo/%E8%AE%B0%E5%BD%95%E4%B8%80%E4%B8%8B) |
| 2026-12-29 | [知识星球2023年10月PHP函数小挑战](articles/04-vuln-research/2026-12-29_leavesongs_%E7%9F%A5%E8%AF%86%E6%98%9F%E7%90%832023%E5%B9%B410%E6%9C%88PHP%E5%87%BD%E6%95%B0%E5%B0%8F%E6%8C%91%E6%88%98/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/PENETRATION/php-challenge-2023-oct.html) |
| 2026-12-29 | [用ChatGPT帮我检查广告评论](articles/04-vuln-research/2026-12-29_leavesongs_%E7%94%A8ChatGPT%E5%B8%AE%E6%88%91%E6%A3%80%E6%9F%A5%E5%B9%BF%E5%91%8A%E8%AF%84%E8%AE%BA/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/using-chatgpt-for-antispam.html) |
| 2026-12-29 | [本地多语言AI字幕组：whisper实战教程](articles/04-vuln-research/2026-12-29_leavesongs_%E6%9C%AC%E5%9C%B0%E5%A4%9A%E8%AF%AD%E8%A8%80AI%E5%AD%97%E5%B9%95%E7%BB%84-whisper%E5%AE%9E%E6%88%98%E6%95%99%E7%A8%8B/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/using-whisper-ai-to-generate-video-subtitles.html) |
| 2026-12-29 | [新建了一个资源库，可按需自行查看 – Snk0xHeart](articles/03-binary-reverse/2026-12-29_snk0xheart_%E6%96%B0%E5%BB%BA%E4%BA%86%E4%B8%80%E4%B8%AA%E8%B5%84%E6%BA%90%E5%BA%93-%E5%8F%AF%E6%8C%89%E9%9C%80%E8%87%AA%E8%A1%8C%E6%9F%A5%E7%9C%8B-Snk0xHeart/index.md) | snk0xheart | `03-binary-reverse` | [原链](https://snk0xheart.top/shuoshuo/%E6%96%B0%E5%BB%BA%E4%BA%86%E4%B8%80%E4%B8%AA%E8%B5%84%E6%BA%90%E5%BA%93%EF%BC%8C%E5%8F%AF%E6%8C%89%E9%9C%80%E8%87%AA%E8%A1%8C%E6%9F%A5%E7%9C%8B) |
| 2026-12-29 | [新加坡企业是怎么做实名认证的？](articles/04-vuln-research/2026-12-29_leavesongs_%E6%96%B0%E5%8A%A0%E5%9D%A1%E4%BC%81%E4%B8%9A%E6%98%AF%E6%80%8E%E4%B9%88%E5%81%9A%E5%AE%9E%E5%90%8D%E8%AE%A4%E8%AF%81%E7%9A%84/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/how-to-verify-individual-in-singapore.html) |
| 2026-12-29 | [扒一扒h2database远程代码执行](articles/04-vuln-research/2026-12-29_leavesongs_%E6%89%92%E4%B8%80%E6%89%92h2database%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/PENETRATION/talk-about-h2database-rce.html) |
| 2026-12-29 | [当Nashorn失去括号：非典型Java命令执行绕过](articles/04-vuln-research/2026-12-29_leavesongs_%E5%BD%93Nashorn%E5%A4%B1%E5%8E%BB%E6%8B%AC%E5%8F%B7-%E9%9D%9E%E5%85%B8%E5%9E%8BJava%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E7%BB%95%E8%BF%87/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/PENETRATION/nashorn-rce-without-parentheses.html) |
| 2026-12-29 | [开源项目捐赠预算](articles/04-vuln-research/2026-12-29_leavesongs_%E5%BC%80%E6%BA%90%E9%A1%B9%E7%9B%AE%E6%8D%90%E8%B5%A0%E9%A2%84%E7%AE%97/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/open-source-sponsor-budget-for-me.html) |
| 2026-12-29 | [建站心得-Fup1p1 's Blog](articles/99-uncategorized/2026-12-29_Fup1p1_%E5%BB%BA%E7%AB%99%E5%BF%83%E5%BE%97-Fup1p1-s-Blog/index.md) | Fup1p1 | `99-uncategorized` | [原链](https://www.fup1p1.cn/archives/%E5%BB%BA%E7%AB%99%E5%BF%83%E5%BE%97) |
| 2026-12-29 | [如何巧妙构建“LDAPS”服务器利用JNDI注入](articles/01-web-security/2026-12-29_leavesongs_%E5%A6%82%E4%BD%95%E5%B7%A7%E5%A6%99%E6%9E%84%E5%BB%BA-LDAPS-%E6%9C%8D%E5%8A%A1%E5%99%A8%E5%88%A9%E7%94%A8JNDI%E6%B3%A8%E5%85%A5/index.md) | leavesongs | `01-web-security` | [原链](https://www.leavesongs.com/PENETRATION/use-tls-proxy-to-exploit-ldaps.html) |
| 2026-12-29 | [在线工具合集-Fup1p1 's Blog](articles/99-uncategorized/2026-12-29_Fup1p1_%E5%9C%A8%E7%BA%BF%E5%B7%A5%E5%85%B7%E5%90%88%E9%9B%86-Fup1p1-s-Blog/index.md) | Fup1p1 | `99-uncategorized` | [原链](https://www.fup1p1.cn/archives/%E5%9C%A8%E7%BA%BF%E5%B7%A5%E5%85%B7%E5%90%88%E9%9B%86) |
| 2026-12-29 | [分享下我 GitHub 被封的经历](articles/04-vuln-research/2026-12-29_leavesongs_%E5%88%86%E4%BA%AB%E4%B8%8B%E6%88%91-GitHub-%E8%A2%AB%E5%B0%81%E7%9A%84%E7%BB%8F%E5%8E%86/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/my-github-account-used-to-be-suspended.html) |
| 2026-12-29 | [出中国记（下）](articles/04-vuln-research/2026-12-29_leavesongs_%E5%87%BA%E4%B8%AD%E5%9B%BD%E8%AE%B0-%E4%B8%8B/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/from-China-to-Singapore-2.html) |
| 2026-12-29 | [使用eUICC卡片将手机变成eSIM手机](articles/04-vuln-research/2026-12-29_leavesongs_%E4%BD%BF%E7%94%A8eUICC%E5%8D%A1%E7%89%87%E5%B0%86%E6%89%8B%E6%9C%BA%E5%8F%98%E6%88%90eSIM%E6%89%8B%E6%9C%BA/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/using-euicc-card-to-support-esim.html) |
| 2026-12-29 | [使用Minisforum UM560小主机办公一周体验](articles/04-vuln-research/2026-12-29_leavesongs_%E4%BD%BF%E7%94%A8Minisforum-UM560%E5%B0%8F%E4%B8%BB%E6%9C%BA%E5%8A%9E%E5%85%AC%E4%B8%80%E5%91%A8%E4%BD%93%E9%AA%8C/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/um560-two-weeks-using-experience.html) |
| 2026-12-29 | [从HertzBeat聊聊SnakeYAML反序列化](articles/01-web-security/2026-12-29_leavesongs_%E4%BB%8EHertzBeat%E8%81%8A%E8%81%8ASnakeYAML%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/index.md) | leavesongs | `01-web-security` | [原链](https://www.leavesongs.com/PENETRATION/jdbc-injection-with-hertzbeat-cve-2024-42323.html) |
| 2026-12-29 | [【Web】Bugku source（git泄露）-Fup1p1 's Blog](articles/01-web-security/2026-12-29_Fup1p1_Web-Bugku-source-git%E6%B3%84%E9%9C%B2-Fup1p1-s-Blog/index.md) | Fup1p1 | `01-web-security` | [原链](https://www.fup1p1.cn/archives/web) |
| 2026-12-29 | [【Training】暑假集训Day1-流量&取证-Fup1p1 's Blog](articles/07-blueteam-defense/2026-12-29_Fup1p1_Training-%E6%9A%91%E5%81%87%E9%9B%86%E8%AE%ADDay1-%E6%B5%81%E9%87%8F-%E5%8F%96%E8%AF%81-Fup1p1-s-Blog/index.md) | Fup1p1 | `07-blueteam-defense` | [原链](https://www.fup1p1.cn/archives/%E6%9A%91%E5%81%87%E9%9B%86%E8%AE%ADday1%E6%B5%81%E9%87%8F%E5%8F%96%E8%AF%81) |
| 2026-12-29 | [【Reverse】逆向中常见加密(编码)整理(缓慢更新ing)-Fup1p1 's Blog](articles/03-binary-reverse/2026-12-29_Fup1p1_Reverse-%E9%80%86%E5%90%91%E4%B8%AD%E5%B8%B8%E8%A7%81%E5%8A%A0%E5%AF%86-%E7%BC%96%E7%A0%81-%E6%95%B4%E7%90%86-%E7%BC%93%E6%85%A2%E6%9B%B4%E6%96%B0ing-Fup1p1-s-Blog/index.md) | Fup1p1 | `03-binary-reverse` | [原链](https://www.fup1p1.cn/archives/reverse%E9%80%86%E5%90%91%E4%B8%AD%E5%B8%B8%E8%A7%81%E5%8A%A0%E5%AF%86%E7%BC%96%E7%A0%81%E6%95%B4%E7%90%86) |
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
