# zh-sec-blogs-backup — 简体中文独立个人网络安全博客备份库

> 专注收集与长期备份**简体中文独立个人网络安全博客**的优质原创技术文章，采用**全文 Markdown 镜像 + 图片本地 WebP 轻量化归档**，对抗个人博客域名过期、图床失效与 404 失链。
>
> **收录定位**：只收录个人独立安全研究博客（如 Hugo / Hexo / Typecho / WordPress / Halo / GitHub Pages 等），**不收录**大型综合安全论坛与内容聚合站文章。

---

## 收录概览

<!-- STATS:START -->
- **已归档文章**：5749 篇
- **已收录独立博主**：113 位
- **覆盖技术标签**：1397 个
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
| [`01-web-security`](articles/01-web-security/) | Web 安全 | 1019 | 漏洞原理、Java/PHP/Python/Node 安全、反序列化、WAF 绕过、内存马 |
| [`02-redteam-intranet`](articles/02-redteam-intranet/) | 红队与内网渗透 | 362 | AD 域渗透、横向移动、权限维持、免杀 Bypass AV/EDR、C2 与代理隧道 |
| [`03-binary-reverse`](articles/03-binary-reverse/) | 二进制与逆向工程 | 435 | Pwn、Windows/Linux 逆向、恶意样本分析、内核安全与提权 |
| [`04-vuln-research`](articles/04-vuln-research/) | 漏洞挖掘与分析 | 238 | CVE 复现、0day/Nday 分析、Fuzzing、中间件/组件/浏览器漏洞 |
| [`05-code-audit`](articles/05-code-audit/) | 代码审计 | 88 | Java/PHP/Go/C++/Rust/JS 代码审计方法论与实战案例 |
| [`06-cloud-container`](articles/06-cloud-container/) | 云原生与基础设施 | 126 | Kubernetes/Docker 逃逸、云 IAM/AK 利用、虚拟化与供应链安全 |
| [`07-blueteam-defense`](articles/07-blueteam-defense/) | 蓝队防守与应急响应 | 45 | 溯源取证、威胁狩猎、检测规则、HIDS/WAF 与应急实战 |
| [`08-mobile-iot`](articles/08-mobile-iot/) | 移动与物联网安全 | 75 | Android/iOS App 逆向与安全、固件提取分析、车联网/工控安全 |
| [`09-ai-llm-security`](articles/09-ai-llm-security/) | AI 与大模型安全 | 61 | Prompt 注入、Agent 安全、MCP/工具链安全、AI 辅助漏洞研究 |
| [`10-ctf-writeups`](articles/10-ctf-writeups/) | CTF 与靶场实战 | 1391 | 高质量个人 Writeup、靶机复盘与解题思路沉淀 |
| [`11-tools-engineering`](articles/11-tools-engineering/) | 安全开发与工具 | 32 | 自研安全工具设计、扫描器/代理原理、自动化攻防工程 |
| [`99-uncategorized`](articles/99-uncategorized/) | 待整理 / 综合随笔 | 1877 | 尚未归类的文章与安全行业思考随笔 |
<!-- CATEGORIES:END -->

---

## 最近收录

<!-- RECENT:START -->
| 发布日期 | 文章标题 | 博主 | 分类 | 原文 |
| :---: | :--- | :--- | :--- | :---: |
| 2026-12-31 | [我的 2026 年度总结](articles/99-uncategorized/2026-12-31_Ner0p1r_%E6%88%91%E7%9A%84-2026-%E5%B9%B4%E5%BA%A6%E6%80%BB%E7%BB%93/index.md) | Ner0p1r | `99-uncategorized` | [原链](https://iloli.moe/posts/my-2026) |
| 2026-12-29 | [项目 · 渡劫博客](articles/99-uncategorized/2026-12-29_dujie_%E9%A1%B9%E7%9B%AE-%E6%B8%A1%E5%8A%AB%E5%8D%9A%E5%AE%A2/index.md) | dujie | `99-uncategorized` | [原链](https://blog.dujie.cc/projects) |
| 2026-12-29 | [面经搜集](articles/99-uncategorized/2026-12-29_D05TL3_%E9%9D%A2%E7%BB%8F%E6%90%9C%E9%9B%86/index.md) | D05TL3 | `99-uncategorized` | [原链](https://ml-hacker.github.io/posts/%E9%9D%A2%E7%BB%8F%E6%90%9C%E9%9B%86) |
| 2026-12-29 | [输入表隐藏的手工实现](articles/02-redteam-intranet/2026-12-29_le4f_%E8%BE%93%E5%85%A5%E8%A1%A8%E9%9A%90%E8%97%8F%E7%9A%84%E6%89%8B%E5%B7%A5%E5%AE%9E%E7%8E%B0/index.md) | le4f | `02-redteam-intranet` | [原链](https://le4f.net/post/post/hidden-import-table) |
| 2026-12-29 | [署名—非商业性使用—相同方式共享<br>4.0 协议国际版](articles/99-uncategorized/2026-12-29_inkss_%E7%BD%B2%E5%90%8D-%E9%9D%9E%E5%95%86%E4%B8%9A%E6%80%A7%E4%BD%BF%E7%94%A8-%E7%9B%B8%E5%90%8C%E6%96%B9%E5%BC%8F%E5%85%B1%E4%BA%AB-br-4-0-%E5%8D%8F%E8%AE%AE%E5%9B%BD%E9%99%85%E7%89%88/index.md) | inkss | `99-uncategorized` | [原链](https://intl.inkss.cn/page/cc) |
| 2026-12-29 | [署名—非商业性使用—相同方式共享<br>4.0 协议国际版](articles/99-uncategorized/2026-12-29_inkss_%E7%BD%B2%E5%90%8D-%E9%9D%9E%E5%95%86%E4%B8%9A%E6%80%A7%E4%BD%BF%E7%94%A8-%E7%9B%B8%E5%90%8C%E6%96%B9%E5%BC%8F%E5%85%B1%E4%BA%AB-br-4-0-%E5%8D%8F%E8%AE%AE%E5%9B%BD%E9%99%85%E7%89%88-af51de/index.md) | inkss | `99-uncategorized` | [原链](https://inkss.cn/page/cc/license.html) |
| 2026-12-29 | [网站政策](articles/99-uncategorized/2026-12-29_inkss_%E7%BD%91%E7%AB%99%E6%94%BF%E7%AD%96/index.md) | inkss | `99-uncategorized` | [原链](https://intl.inkss.cn/page/policy) |
| 2026-12-29 | [第三届黄河流域网络安全技能挑战赛WP](articles/10-ctf-writeups/2026-12-29_n1tro_%E7%AC%AC%E4%B8%89%E5%B1%8A%E9%BB%84%E6%B2%B3%E6%B5%81%E5%9F%9F%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E6%8A%80%E8%83%BD%E6%8C%91%E6%88%98%E8%B5%9BWP/index.md) | n1tro | `10-ctf-writeups` | [原链](https://www.n1tro.site/ctf/12.html) |
| 2026-12-29 | [第一章：丢失的手机](articles/99-uncategorized/2026-12-29_zioncat_%E7%AC%AC%E4%B8%80%E7%AB%A0-%E4%B8%A2%E5%A4%B1%E7%9A%84%E6%89%8B%E6%9C%BA/index.md) | zioncat | `99-uncategorized` | [原链](https://zioncat.cn/%E6%97%A5%E5%B8%B8) |
| 2026-12-29 | [第一届minecraft ctf内存取证WP](articles/10-ctf-writeups/2026-12-29_n1tro_%E7%AC%AC%E4%B8%80%E5%B1%8Aminecraft-ctf%E5%86%85%E5%AD%98%E5%8F%96%E8%AF%81WP/index.md) | n1tro | `10-ctf-writeups` | [原链](https://www.n1tro.site/Forensic%E3%81%AE%E4%B8%9C%E4%B8%9C/21.html) |
| 2026-12-29 | [笔记 \| Y4er](articles/99-uncategorized/2026-12-29_Y4er_%E7%AC%94%E8%AE%B0-Y4er/index.md) | Y4er | `99-uncategorized` | [原链](https://y4er.com/note) |
| 2026-12-29 | [社工数据搜索引擎搭建](articles/99-uncategorized/2026-12-29_le4f_%E7%A4%BE%E5%B7%A5%E6%95%B0%E6%8D%AE%E6%90%9C%E7%B4%A2%E5%BC%95%E6%93%8E%E6%90%AD%E5%BB%BA/index.md) | le4f | `99-uncategorized` | [原链](https://le4f.net/post/post/build-social-engineer-evildata-search-engine) |
| 2026-12-29 | [知识星球2023年10月PHP函数小挑战](articles/04-vuln-research/2026-12-29_leavesongs_%E7%9F%A5%E8%AF%86%E6%98%9F%E7%90%832023%E5%B9%B410%E6%9C%88PHP%E5%87%BD%E6%95%B0%E5%B0%8F%E6%8C%91%E6%88%98/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/PENETRATION/php-challenge-2023-oct.html) |
| 2026-12-29 | [由浅入深软件破解小记](articles/99-uncategorized/2026-12-29_le4f_%E7%94%B1%E6%B5%85%E5%85%A5%E6%B7%B1%E8%BD%AF%E4%BB%B6%E7%A0%B4%E8%A7%A3%E5%B0%8F%E8%AE%B0/index.md) | le4f | `99-uncategorized` | [原链](https://le4f.net/post/post/cracking-by-myself) |
| 2026-12-29 | [用ChatGPT帮我检查广告评论](articles/04-vuln-research/2026-12-29_leavesongs_%E7%94%A8ChatGPT%E5%B8%AE%E6%88%91%E6%A3%80%E6%9F%A5%E5%B9%BF%E5%91%8A%E8%AF%84%E8%AE%BA/index.md) | leavesongs | `04-vuln-research` | [原链](https://www.leavesongs.com/THINK/using-chatgpt-for-antispam.html) |
| 2026-12-29 | [渗透测试:密码破解小结](articles/99-uncategorized/2026-12-29_le4f_%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95-%E5%AF%86%E7%A0%81%E7%A0%B4%E8%A7%A3%E5%B0%8F%E7%BB%93/index.md) | le4f | `99-uncategorized` | [原链](https://le4f.net/post/post/cracking-password-during-the-penetration-test) |
| 2026-12-29 | [渗透测试:反弹与转发小结 - Reverse Shell During the Penetration Test](articles/03-binary-reverse/2026-12-29_le4f_%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95-%E5%8F%8D%E5%BC%B9%E4%B8%8E%E8%BD%AC%E5%8F%91%E5%B0%8F%E7%BB%93-Reverse-Shell-During-the-Penetratio/index.md) | le4f | `03-binary-reverse` | [原链](https://le4f.net/post/post/reverse-shell-during-the-penetration-test) |
| 2026-12-29 | [深入浅出-Hash长度拓展攻击](articles/99-uncategorized/2026-12-29_D05TL3_%E6%B7%B1%E5%85%A5%E6%B5%85%E5%87%BA-Hash%E9%95%BF%E5%BA%A6%E6%8B%93%E5%B1%95%E6%94%BB%E5%87%BB/index.md) | D05TL3 | `99-uncategorized` | [原链](https://ml-hacker.github.io/posts/%E6%B7%B1%E5%85%A5%E6%B5%85%E5%87%BA-hash%E9%95%BF%E5%BA%A6%E6%8B%93%E5%B1%95%E6%94%BB%E5%87%BB) |
| 2026-12-29 | [浅谈数据安全-联邦安全威胁（下）](articles/99-uncategorized/2026-12-29_n1tro_%E6%B5%85%E8%B0%88%E6%95%B0%E6%8D%AE%E5%AE%89%E5%85%A8-%E8%81%94%E9%82%A6%E5%AE%89%E5%85%A8%E5%A8%81%E8%83%81-%E4%B8%8B/index.md) | n1tro | `99-uncategorized` | [原链](https://www.n1tro.site/data-security/52.html) |
| 2026-12-29 | [浅谈数据安全-联邦安全威胁（上）](articles/09-ai-llm-security/2026-12-29_n1tro_%E6%B5%85%E8%B0%88%E6%95%B0%E6%8D%AE%E5%AE%89%E5%85%A8-%E8%81%94%E9%82%A6%E5%AE%89%E5%85%A8%E5%A8%81%E8%83%81-%E4%B8%8A/index.md) | n1tro | `09-ai-llm-security` | [原链](https://www.n1tro.site/data-security/51.html) |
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
