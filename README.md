# zh-sec-blogs-backup — 简体中文独立个人网络安全博客备份库

> 专注收集与长期备份**简体中文独立个人网络安全博客**的优质原创技术文章，采用**全文 Markdown 镜像 + 图片本地 WebP 轻量化归档**，对抗个人博客域名过期、图床失效与 404 失链。
>
> **收录定位**：只收录个人独立安全研究博客（如 Hugo / Hexo / Typecho / WordPress / Halo / GitHub Pages 等），**不收录**大型综合安全论坛与内容聚合站文章。

---

## 收录概览

<!-- STATS:START -->
- **已归档文章**：4 篇
- **已收录独立博主**：4 位
- **覆盖技术标签**：8 个
- **索引更新时间**：2026-12-28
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
| [`01-web-security`](articles/01-web-security/) | Web 安全 | 0 | 漏洞原理、Java/PHP/Python/Node 安全、反序列化、WAF 绕过、内存马 |
| [`02-redteam-intranet`](articles/02-redteam-intranet/) | 红队与内网渗透 | 0 | AD 域渗透、横向移动、权限维持、免杀 Bypass AV/EDR、C2 与代理隧道 |
| [`03-binary-reverse`](articles/03-binary-reverse/) | 二进制与逆向工程 | 0 | Pwn、Windows/Linux 逆向、恶意样本分析、内核安全与提权 |
| [`04-vuln-research`](articles/04-vuln-research/) | 漏洞挖掘与分析 | 0 | CVE 复现、0day/Nday 分析、Fuzzing、中间件/组件/浏览器漏洞 |
| [`05-code-audit`](articles/05-code-audit/) | 代码审计 | 1 | Java/PHP/Go/C++/Rust/JS 代码审计方法论与实战案例 |
| [`06-cloud-container`](articles/06-cloud-container/) | 云原生与基础设施 | 2 | Kubernetes/Docker 逃逸、云 IAM/AK 利用、虚拟化与供应链安全 |
| [`07-blueteam-defense`](articles/07-blueteam-defense/) | 蓝队防守与应急响应 | 0 | 溯源取证、威胁狩猎、检测规则、HIDS/WAF 与应急实战 |
| [`08-mobile-iot`](articles/08-mobile-iot/) | 移动与物联网安全 | 0 | Android/iOS App 逆向与安全、固件提取分析、车联网/工控安全 |
| [`09-ai-llm-security`](articles/09-ai-llm-security/) | AI 与大模型安全 | 1 | Prompt 注入、Agent 安全、MCP/工具链安全、AI 辅助漏洞研究 |
| [`10-ctf-writeups`](articles/10-ctf-writeups/) | CTF 与靶场实战 | 0 | 高质量个人 Writeup、靶机复盘与解题思路沉淀 |
| [`11-tools-engineering`](articles/11-tools-engineering/) | 安全开发与工具 | 0 | 自研安全工具设计、扫描器/代理原理、自动化攻防工程 |
| [`99-uncategorized`](articles/99-uncategorized/) | 待整理 / 综合随笔 | 0 | 尚未归类的文章与安全行业思考随笔 |
<!-- CATEGORIES:END -->

---

## 最近收录

<!-- RECENT:START -->
| 发布日期 | 文章标题 | 博主 | 分类 | 原文 |
| :---: | :--- | :--- | :--- | :---: |
| 2026-11-02 | [LLM for Security](articles/09-ai-llm-security/2026-11-02_Lunatic_LLM-for-Security/index.md) | Lunatic | `09-ai-llm-security` | [原链](https://goodlunatic.github.io/posts/d886df1) |
| 2026-05-29 | [secpipw: 轻量，免费，强大，无摩擦的 PyPI 供应链投毒防护利器](articles/06-cloud-container/2026-05-29_LamentXU_secpipw-%E8%BD%BB%E9%87%8F-%E5%85%8D%E8%B4%B9-%E5%BC%BA%E5%A4%A7-%E6%97%A0%E6%91%A9%E6%93%A6%E7%9A%84-PyPI-%E4%BE%9B%E5%BA%94%E9%93%BE%E6%8A%95%E6%AF%92%E9%98%B2%E6%8A%A4%E5%88%A9%E5%99%A8/index.md) | LamentXU | `06-cloud-container` | [原链](https://lamentxu.top/posts/2026-05-29-secpipw-pypi) |
| 2026-05-28 | [Docker逃逸学习](articles/06-cloud-container/2026-05-28_wanth3f1ag_Docker%E9%80%83%E9%80%B8%E5%AD%A6%E4%B9%A0/index.md) | wanth3f1ag | `06-cloud-container` | [原链](https://wanth3f1ag.top/posts/Docker%E9%80%83%E9%80%B8%E5%AD%A6%E4%B9%A0) |
| 2026-05-13 | [RuoYi<=4.8.2后台代码执行](articles/05-code-audit/2026-05-13_Infernity_RuoYi-4-8-2%E5%90%8E%E5%8F%B0%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/index.md) | Infernity | `05-code-audit` | [原链](https://infernity.top/2026/05/13/RuoYi4-8-2) |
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
