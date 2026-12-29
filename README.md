# zh-sec-blogs-backup — 简体中文独立个人网络安全博客备份库

> 专注收集与长期备份**简体中文独立个人网络安全博客**的优质原创技术文章，采用**全文 Markdown 镜像 + 图片本地 WebP 轻量化归档**，对抗个人博客域名过期、图床失效与 404 失链。
>
> **收录定位**：只收录个人独立安全研究博客（如 Hugo / Hexo / Typecho / WordPress / Halo / GitHub Pages 等），**不收录**大型综合安全论坛与内容聚合站文章。

---

## 收录概览

<!-- STATS:START -->
- **已归档文章**：8006 篇
- **已收录独立博主**：153 位
- **覆盖技术标签**：2000 个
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
### 网络安全技术 (01–14)

| 分类目录 | 安全领域 | 收录篇数 | 覆盖范围 |
| :--- | :--- | :---: | :--- |
| [`01-web-security`](articles/01-web-security/) | Web 安全 | 1105 | 通用 Web 漏洞原理、Java/PHP/Python/Node 安全、反序列化利用链、WAF 绕过、内存马 |
| [`02-redteam-intranet`](articles/02-redteam-intranet/) | 红队与内网渗透 | 655 | AD 域渗透、ATT&CK 攻击技术、Metasploit、横向移动、权限维持、免杀 Bypass AV/EDR、C2 与代理隧道 |
| [`03-binary-reverse`](articles/03-binary-reverse/) | 二进制与逆向工程 | 729 | Pwn、Windows/Linux 逆向、恶意样本分析、内核安全与提权、IDA/GDB/ROP/堆利用 |
| [`04-vuln-research`](articles/04-vuln-research/) | 漏洞挖掘与分析 | 353 | 具体 CVE/Nday/0day 漏洞复现与根因分析、Fuzzing、中间件/组件/浏览器漏洞 |
| [`05-code-audit`](articles/05-code-audit/) | 代码审计 | 82 | 完整 CMS/框架/开源项目的系统性源码审计方法论与实战案例 |
| [`06-cloud-container`](articles/06-cloud-container/) | 云原生与基础设施 | 21 | K8s/Docker 容器逃逸、云 IAM/AK 利用、虚拟化与供应链投毒（需明确安全攻防上下文） |
| [`07-blueteam-defense`](articles/07-blueteam-defense/) | 蓝队防守与应急响应 | 55 | 溯源取证、威胁狩猎、YARA/Sigma 检测规则、HIDS/WAF/SIEM 与入侵排查 |
| [`08-mobile-security`](articles/08-mobile-security/) | 移动安全 | 132 | Android/iOS/小程序/App 逆向与安全、Frida/Xposed/脱壳 |
| [`09-ai-llm-security`](articles/09-ai-llm-security/) | AI 与大模型安全 | 11 | Prompt 注入、Agent 安全、MCP/RAG 安全、越狱与 AI 辅助攻防 |
| [`10-ctf-writeups`](articles/10-ctf-writeups/) | CTF 与靶场实战 | 2665 | 明确竞赛/靶场（XXCTF/HTB/OSCP/CTFShow 等）解题 Writeup 与靶机复盘 |
| [`11-tools-engineering`](articles/11-tools-engineering/) | 安全开发与工具 | 27 | 自研安全工具设计、扫描器/代理原理、Burp/Yakit 插件、自动化攻防工程 |
| [`12-cryptography`](articles/12-cryptography/) | 密码学与安全算法 | 133 | 非 CTF 密码学理论、RSA/AES/ECC/格密码/ZKP/国密算法与可证明安全 |
| [`13-network-system`](articles/13-network-system/) | 网络协议与系统底层 | 151 | TCP/IP、TLS/HTTPS、DNS/DNSSEC、路由代理与 Windows/Linux/macOS 系统底层机制 |
| [`14-hardware-iot-ics`](articles/14-hardware-iot-ics/) | 硬件、IoT 与无线/工控安全 | 52 | 固件提取分析、路由器、SDR/USRP/4G/5G/Wi-Fi 破解、蓝牙、车联网、嵌入式与工控安全 |

### 通用开发、随笔与兜底 (80–81, 99)

| 分类目录 | 分类名称 | 收录篇数 | 覆盖范围 |
| :--- | :--- | :---: | :--- |
| [`80-dev-ops`](articles/80-dev-ops/) | 通用开发与运维 | 876 | 编程语言、算法刷题/数据结构、前后端/数据库、日常 Linux/Docker 运维、博客搭建（Hexo/Hugo/图床） |
| [`81-essays-life`](articles/81-essays-life/) | 随笔总结与行业思考 | 281 | 年度总结、学习路线、面试/SRC 感悟、读书笔记、游记生活、智能家居折腾 |
| [`99-uncategorized`](articles/99-uncategorized/) | 待整理 / 跨领域兜底 | 678 | 跨领域难以单一归类或置信度不足的兜底文章池 |
<!-- CATEGORIES:END -->

---

## 最近收录

<!-- RECENT:START -->
| 发布日期 | 文章标题 | 博主 | 分类 | 原文 |
| :---: | :--- | :--- | :--- | :---: |
| 2026-12-31 | [我的 2026 年度总结](articles/81-essays-life/2026-12-31_Ner0p1r_%E6%88%91%E7%9A%84-2026-%E5%B9%B4%E5%BA%A6%E6%80%BB%E7%BB%93/index.md) | Ner0p1r | `81-essays-life` | [原链](https://iloli.moe/posts/my-2026) |
| 2026-12-29 | [项目 · 渡劫博客](articles/80-dev-ops/2026-12-29_dujie_%E9%A1%B9%E7%9B%AE-%E6%B8%A1%E5%8A%AB%E5%8D%9A%E5%AE%A2/index.md) | dujie | `80-dev-ops` | [原链](https://blog.dujie.cc/projects) |
| 2026-12-29 | [面经搜集](articles/01-web-security/2026-12-29_D05TL3_%E9%9D%A2%E7%BB%8F%E6%90%9C%E9%9B%86/index.md) | D05TL3 | `01-web-security` | [原链](https://ml-hacker.github.io/posts/%E9%9D%A2%E7%BB%8F%E6%90%9C%E9%9B%86) |
| 2026-12-29 | [隐私政策](articles/99-uncategorized/2026-12-29_lrhtony_%E9%9A%90%E7%A7%81%E6%94%BF%E7%AD%96/index.md) | lrhtony | `99-uncategorized` | [原链](https://lrhtony.cn/privacy) |
| 2026-12-29 | [阴间CTF 2025](articles/10-ctf-writeups/2026-12-29_aristore_%E9%98%B4%E9%97%B4CTF-2025/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/HellCTF2025) |
| 2026-12-29 | [输入表隐藏的手工实现](articles/13-network-system/2026-12-29_le4f_%E8%BE%93%E5%85%A5%E8%A1%A8%E9%9A%90%E8%97%8F%E7%9A%84%E6%89%8B%E5%B7%A5%E5%AE%9E%E7%8E%B0/index.md) | le4f | `13-network-system` | [原链](https://le4f.net/post/post/hidden-import-table) |
| 2026-12-29 | [记一次简单的ret2libc_start_main分析及利用](articles/03-binary-reverse/2026-12-29_%E9%8E%8F%E6%9F%8F%E9%B1%BC_%E8%AE%B0%E4%B8%80%E6%AC%A1%E7%AE%80%E5%8D%95%E7%9A%84ret2libc_start_main%E5%88%86%E6%9E%90%E5%8F%8A%E5%88%A9%E7%94%A8/index.md) | 鎏柏鱼 | `03-binary-reverse` | [原链](https://c-lby.top/2024/ret2libc-start-main) |
| 2026-12-29 | [解决ubuntu桌面中opera浏览无法支持html5的问题](articles/99-uncategorized/2026-12-29_%E9%8E%8F%E6%9F%8F%E9%B1%BC_%E8%A7%A3%E5%86%B3ubuntu%E6%A1%8C%E9%9D%A2%E4%B8%ADopera%E6%B5%8F%E8%A7%88%E6%97%A0%E6%B3%95%E6%94%AF%E6%8C%81html5%E7%9A%84%E9%97%AE%E9%A2%98/index.md) | 鎏柏鱼 | `99-uncategorized` | [原链](https://c-lby.top/2025/ubuntu-opera-html5) |
| 2026-12-29 | [网站政策](articles/99-uncategorized/2026-12-29_inkss_%E7%BD%91%E7%AB%99%E6%94%BF%E7%AD%96/index.md) | inkss | `99-uncategorized` | [原链](https://intl.inkss.cn/page/policy) |
| 2026-12-29 | [第十六届蓝桥杯大赛全国总决赛网络安全赛道2025](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E5%8D%81%E5%85%AD%E5%B1%8A%E8%93%9D%E6%A1%A5%E6%9D%AF%E5%A4%A7%E8%B5%9B%E5%85%A8%E5%9B%BD%E6%80%BB%E5%86%B3%E8%B5%9B%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E8%B5%9B%E9%81%932025/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/LanqiaoCupFinals2025) |
| 2026-12-29 | [第十九届全国大学生信息安全竞赛（创新实践能力赛）暨第三届“长城杯”网数智安全大赛（防护赛）初赛](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E5%8D%81%E4%B9%9D%E5%B1%8A%E5%85%A8%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E4%BF%A1%E6%81%AF%E5%AE%89%E5%85%A8%E7%AB%9E%E8%B5%9B-%E5%88%9B%E6%96%B0%E5%AE%9E%E8%B7%B5%E8%83%BD%E5%8A%9B%E8%B5%9B-%E6%9A%A8%E7%AC%AC%E4%B8%89%E5%B1%8A-%E9%95%BF%E5%9F%8E%E6%9D%AF-%E7%BD%91%E6%95%B0%E6%99%BA%E5%AE%89%E5%85%A8%E5%A4%A7%E8%B5%9B-%E9%98%B2%E6%8A%A4%E8%B5%9B-%E5%88%9D%E8%B5%9B/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/CISCN2025Quals) |
| 2026-12-29 | [第十七届蓝桥杯大赛全国总决赛网络安全赛道2026](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E5%8D%81%E4%B8%83%E5%B1%8A%E8%93%9D%E6%A1%A5%E6%9D%AF%E5%A4%A7%E8%B5%9B%E5%85%A8%E5%9B%BD%E6%80%BB%E5%86%B3%E8%B5%9B%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E8%B5%9B%E9%81%932026/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/LanqiaoCupFinals2026) |
| 2026-12-29 | [第八届“强网”拟态防御国际精英挑战赛-线上预选赛](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E5%85%AB%E5%B1%8A-%E5%BC%BA%E7%BD%91-%E6%8B%9F%E6%80%81%E9%98%B2%E5%BE%A1%E5%9B%BD%E9%99%85%E7%B2%BE%E8%8B%B1%E6%8C%91%E6%88%98%E8%B5%9B-%E7%BA%BF%E4%B8%8A%E9%A2%84%E9%80%89%E8%B5%9B/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/QiangwangMimicQuals2025) |
| 2026-12-29 | [第五届“鹏城杯”联邦网络靶场协同攻防演练](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E4%BA%94%E5%B1%8A-%E9%B9%8F%E5%9F%8E%E6%9D%AF-%E8%81%94%E9%82%A6%E7%BD%91%E7%BB%9C%E9%9D%B6%E5%9C%BA%E5%8D%8F%E5%90%8C%E6%94%BB%E9%98%B2%E6%BC%94%E7%BB%83/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/PengChengBei2025) |
| 2026-12-29 | [第五届“红明谷”杯大赛初赛](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E4%BA%94%E5%B1%8A-%E7%BA%A2%E6%98%8E%E8%B0%B7-%E6%9D%AF%E5%A4%A7%E8%B5%9B%E5%88%9D%E8%B5%9B/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/hmg2025) |
| 2026-12-29 | [第二届“Parloo”CTF应急响应挑战赛](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E4%BA%8C%E5%B1%8A-Parloo-CTF%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94%E6%8C%91%E6%88%98%E8%B5%9B/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/palucup2025) |
| 2026-12-29 | [第九届“强网杯”全国网络安全挑战赛](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E4%B9%9D%E5%B1%8A-%E5%BC%BA%E7%BD%91%E6%9D%AF-%E5%85%A8%E5%9B%BD%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E6%8C%91%E6%88%98%E8%B5%9B/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/qwb2025) |
| 2026-12-29 | [第三届黄河流域网络安全技能挑战赛WP](articles/10-ctf-writeups/2026-12-29_n1tro_%E7%AC%AC%E4%B8%89%E5%B1%8A%E9%BB%84%E6%B2%B3%E6%B5%81%E5%9F%9F%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E6%8A%80%E8%83%BD%E6%8C%91%E6%88%98%E8%B5%9BWP/index.md) | n1tro | `10-ctf-writeups` | [原链](https://www.n1tro.site/ctf/12.html) |
| 2026-12-29 | [第三届黄河流域公安院校网络安全技能挑战赛 2025](articles/10-ctf-writeups/2026-12-29_aristore_%E7%AC%AC%E4%B8%89%E5%B1%8A%E9%BB%84%E6%B2%B3%E6%B5%81%E5%9F%9F%E5%85%AC%E5%AE%89%E9%99%A2%E6%A0%A1%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E6%8A%80%E8%83%BD%E6%8C%91%E6%88%98%E8%B5%9B-2025/index.md) | aristore | `10-ctf-writeups` | [原链](https://www.aristore.top/posts/sdpcctf2025) |
| 2026-12-29 | [第一章：丢失的手机](articles/12-cryptography/2026-12-29_zioncat_%E7%AC%AC%E4%B8%80%E7%AB%A0-%E4%B8%A2%E5%A4%B1%E7%9A%84%E6%89%8B%E6%9C%BA/index.md) | zioncat | `12-cryptography` | [原链](https://zioncat.cn/%E6%97%A5%E5%B8%B8) |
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
