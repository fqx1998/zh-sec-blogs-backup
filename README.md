# zh-sec-blogs-backup — 简体中文独立个人网络安全博客备份库

> 专注收集与长期备份**简体中文独立个人网络安全博客**的优质原创技术文章，采用**全文 Markdown 镜像 + 图片本地 WebP 轻量化归档**，对抗个人博客域名过期、图床失效与 404 失链。
>
> **收录定位**：只收录个人独立安全研究博客（如 Hugo / Hexo / Typecho / WordPress / Halo / GitHub Pages 等），**不收录**大型综合安全论坛与内容聚合站文章。

---

## 收录概览

<!-- STATS:START -->
- **已归档文章**：12543 篇
- **已收录独立博主**：320 位
- **覆盖技术标签**：3716 个
- **索引更新时间**：2027-01-02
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
| [`01-web-security`](articles/01-web-security/) | Web 安全 | 1561 | 通用 Web 漏洞原理、Java/PHP/Python/Node 安全、反序列化利用链、WAF 绕过、内存马 |
| [`02-redteam-intranet`](articles/02-redteam-intranet/) | 红队与内网渗透 | 803 | AD 域渗透、ATT&CK 攻击技术、Metasploit、横向移动、权限维持、免杀 Bypass AV/EDR、C2 与代理隧道 |
| [`03-binary-reverse`](articles/03-binary-reverse/) | 二进制与逆向工程 | 1184 | Pwn、Windows/Linux 逆向、恶意样本分析、内核安全与提权、IDA/GDB/ROP/堆利用 |
| [`04-vuln-research`](articles/04-vuln-research/) | 漏洞挖掘与分析 | 602 | 具体 CVE/Nday/0day 漏洞复现与根因分析、Fuzzing、中间件/组件/浏览器漏洞 |
| [`05-code-audit`](articles/05-code-audit/) | 代码审计 | 151 | 完整 CMS/框架/开源项目的系统性源码审计方法论与实战案例 |
| [`06-cloud-container`](articles/06-cloud-container/) | 云原生与基础设施 | 39 | K8s/Docker 容器逃逸、云 IAM/AK 利用、虚拟化与供应链投毒（需明确安全攻防上下文） |
| [`07-blueteam-defense`](articles/07-blueteam-defense/) | 蓝队防守与应急响应 | 111 | 溯源取证、威胁狩猎、YARA/Sigma 检测规则、HIDS/WAF/SIEM 与入侵排查 |
| [`08-mobile-security`](articles/08-mobile-security/) | 移动安全 | 275 | Android/iOS/小程序/App 逆向与安全、Frida/Xposed/脱壳 |
| [`09-ai-llm-security`](articles/09-ai-llm-security/) | AI 与大模型安全 | 26 | Prompt 注入、Agent 安全、MCP/RAG 安全、越狱与 AI 辅助攻防 |
| [`10-ctf-writeups`](articles/10-ctf-writeups/) | CTF 与靶场实战 | 4102 | 明确竞赛/靶场（XXCTF/HTB/OSCP/CTFShow 等）解题 Writeup 与靶机复盘 |
| [`11-tools-engineering`](articles/11-tools-engineering/) | 安全开发与工具 | 51 | 自研安全工具设计、扫描器/代理原理、Burp/Yakit 插件、自动化攻防工程 |
| [`12-cryptography`](articles/12-cryptography/) | 密码学与安全算法 | 216 | 非 CTF 密码学理论、RSA/AES/ECC/格密码/ZKP/国密算法与可证明安全 |
| [`13-network-system`](articles/13-network-system/) | 网络协议与系统底层 | 236 | TCP/IP、TLS/HTTPS、DNS/DNSSEC、路由代理与 Windows/Linux/macOS 系统底层机制 |
| [`14-hardware-iot-ics`](articles/14-hardware-iot-ics/) | 硬件、IoT 与无线/工控安全 | 93 | 固件提取分析、路由器、SDR/USRP/4G/5G/Wi-Fi 破解、蓝牙、车联网、嵌入式与工控安全 |

### 通用开发、随笔与兜底 (80–81, 99)

| 分类目录 | 分类名称 | 收录篇数 | 覆盖范围 |
| :--- | :--- | :---: | :--- |
| [`80-dev-ops`](articles/80-dev-ops/) | 通用开发与运维 | 1443 | 编程语言、算法刷题/数据结构、前后端/数据库、日常 Linux/Docker 运维、博客搭建（Hexo/Hugo/图床） |
| [`81-essays-life`](articles/81-essays-life/) | 随笔总结与行业思考 | 444 | 年度总结、学习路线、面试/SRC 感悟、读书笔记、游记生活、智能家居折腾 |
| [`99-uncategorized`](articles/99-uncategorized/) | 待整理 / 跨领域兜底 | 1206 | 跨领域难以单一归类或置信度不足的兜底文章池 |
<!-- CATEGORIES:END -->

---

## 最近收录

<!-- RECENT:START -->
| 发布日期 | 文章标题 | 博主 | 分类 | 原文 |
| :---: | :--- | :--- | :--- | :---: |
| 2027-01-02 | [雜談](articles/81-essays-life/2027-01-02_blog_%E9%9B%9C%E8%AB%87/index.md) | blog | `81-essays-life` | [原链](https://blog.hanahime.online/post/list/sort/Common/1) |
| 2027-01-02 | [隧道代理工具 - Ligolo-ng](articles/02-redteam-intranet/2027-01-02_the0n3_%E9%9A%A7%E9%81%93%E4%BB%A3%E7%90%86%E5%B7%A5%E5%85%B7-Ligolo-ng/index.md) | the0n3 | `02-redteam-intranet` | [原链](https://the0n3.top/posts/proxy-Ligolo-ng) |
| 2027-01-02 | [關於我](articles/80-dev-ops/2027-01-02_Cascade_%E9%97%9C%E6%96%BC%E6%88%91/index.md) | Cascade | `80-dev-ops` | [原链](https://cascade.moe/zh-hant/about) |
| 2027-01-02 | [配环境踩过的雷](articles/03-binary-reverse/2027-01-02_mxym_%E9%85%8D%E7%8E%AF%E5%A2%83%E8%B8%A9%E8%BF%87%E7%9A%84%E9%9B%B7/index.md) | mxym | `03-binary-reverse` | [原链](https://mxym.github.io/posts/%E7%8E%AF%E5%A2%83%E8%B8%A9%E9%9B%B7) |
| 2027-01-02 | [連結](articles/99-uncategorized/2027-01-02_Cascade_%E9%80%A3%E7%B5%90/index.md) | Cascade | `99-uncategorized` | [原链](https://cascade.moe/zh-hant/links) |
| 2027-01-02 | [通天星CMSV6 远程代码执行漏洞分析](articles/01-web-security/2027-01-02_le1a_%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.md) | le1a | `01-web-security` | [原链](https://le1a.github.io/article/GskyCMSV6) |
| 2027-01-02 | [转眼间，新生入学了，变老登了啊。](articles/08-mobile-security/2027-01-02_blog_%E8%BD%AC%E7%9C%BC%E9%97%B4-%E6%96%B0%E7%94%9F%E5%85%A5%E5%AD%A6%E4%BA%86-%E5%8F%98%E8%80%81%E7%99%BB%E4%BA%86%E5%95%8A/index.md) | blog | `08-mobile-security` | [原链](https://blog.y11han.top/notes/137) |
| 2027-01-02 | [赛博斗蛐蛐 - BypassUAC静默提权至管理员权限](articles/02-redteam-intranet/2027-01-02_the0n3_%E8%B5%9B%E5%8D%9A%E6%96%97%E8%9B%90%E8%9B%90-BypassUAC%E9%9D%99%E9%BB%98%E6%8F%90%E6%9D%83%E8%87%B3%E7%AE%A1%E7%90%86%E5%91%98%E6%9D%83%E9%99%90/index.md) | the0n3 | `02-redteam-intranet` | [原链](https://the0n3.top/posts/comBypassUAC) |
| 2027-01-02 | [记录一次树莓派5安装Ubuntu24.04(LTS)的过程 n0o0b](articles/99-uncategorized/2027-01-02_n0o0b_%E8%AE%B0%E5%BD%95%E4%B8%80%E6%AC%A1%E6%A0%91%E8%8E%93%E6%B4%BE5%E5%AE%89%E8%A3%85Ubuntu24-04-LTS-%E7%9A%84%E8%BF%87%E7%A8%8B-n0o0b/index.md) | n0o0b | `99-uncategorized` | [原链](https://www.n0o0b.com/archives/f4176323-c452-4c09-aeed-fcb3222c0f51) |
| 2027-01-02 | [记录一次ubuntu安装howdy n0o0b](articles/99-uncategorized/2027-01-02_n0o0b_%E8%AE%B0%E5%BD%95%E4%B8%80%E6%AC%A1ubuntu%E5%AE%89%E8%A3%85howdy-n0o0b/index.md) | n0o0b | `99-uncategorized` | [原链](https://www.n0o0b.com/archives/3f07e660-4153-49a8-a357-68e40986dd62) |
| 2027-01-02 | [西瓜杯wp及复现 n0o0b](articles/10-ctf-writeups/2027-01-02_n0o0b_%E8%A5%BF%E7%93%9C%E6%9D%AFwp%E5%8F%8A%E5%A4%8D%E7%8E%B0-n0o0b/index.md) | n0o0b | `10-ctf-writeups` | [原链](https://www.n0o0b.com/archives/dd79eb68-3dbb-4463-8f69-cd1876fda081) |
| 2027-01-02 | [西湖论剑 2025 Writeup](articles/10-ctf-writeups/2027-01-02_LittFlower_%E8%A5%BF%E6%B9%96%E8%AE%BA%E5%89%91-2025-Writeup/index.md) | LittFlower | `10-ctf-writeups` | [原链](https://blog.littflower.top/writeups/xihulunjian2025-Writeup) |
| 2027-01-02 | [虚拟机清理痕迹与压缩镜像](articles/99-uncategorized/2027-01-02_the0n3_%E8%99%9A%E6%8B%9F%E6%9C%BA%E6%B8%85%E7%90%86%E7%97%95%E8%BF%B9%E4%B8%8E%E5%8E%8B%E7%BC%A9%E9%95%9C%E5%83%8F/index.md) | the0n3 | `99-uncategorized` | [原链](https://the0n3.top/posts/vm-trace-cleanup-and-image-compression) |
| 2027-01-02 | [薪火相传 - MazeSec 星计划](articles/10-ctf-writeups/2027-01-02_the0n3_%E8%96%AA%E7%81%AB%E7%9B%B8%E4%BC%A0-MazeSec-%E6%98%9F%E8%AE%A1%E5%88%92/index.md) | the0n3 | `10-ctf-writeups` | [原链](https://the0n3.top/posts/maze-star) |
| 2027-01-02 | [蓝凌EKP 远程代码执行漏洞分析](articles/01-web-security/2027-01-02_le1a_%E8%93%9D%E5%87%8CEKP-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.md) | le1a | `01-web-security` | [原链](https://le1a.github.io/article/ekp) |
| 2027-01-02 | [背景：总之我之前拼车在用的claude max账号（23年注册+订阅大半年+美国大银行信用卡）拉了一个mac用户后被封了，而且封禁原因是不支持的国家，非常少见…](articles/08-mobile-security/2027-01-02_blog_%E8%83%8C%E6%99%AF-%E6%80%BB%E4%B9%8B%E6%88%91%E4%B9%8B%E5%89%8D%E6%8B%BC%E8%BD%A6%E5%9C%A8%E7%94%A8%E7%9A%84claude-max%E8%B4%A6%E5%8F%B7-23%E5%B9%B4%E6%B3%A8%E5%86%8C-%E8%AE%A2%E9%98%85%E5%A4%A7%E5%8D%8A%E5%B9%B4-%E7%BE%8E%E5%9B%BD%E5%A4%A7%E9%93%B6%E8%A1%8C%E4%BF%A1%E7%94%A8%E5%8D%A1-%E6%8B%89/index.md) | blog | `08-mobile-security` | [原链](https://blog.y11han.top/notes/140) |
| 2027-01-02 | [网络配置](articles/80-dev-ops/2027-01-02_blog_%E7%BD%91%E7%BB%9C%E9%85%8D%E7%BD%AE/index.md) | blog | `80-dev-ops` | [原链](https://blog.hanahime.online/post/list/sort/NetworkConfiguration/1) |
| 2027-01-02 | [系统运维](articles/80-dev-ops/2027-01-02_blog_%E7%B3%BB%E7%BB%9F%E8%BF%90%E7%BB%B4/index.md) | blog | `80-dev-ops` | [原链](https://blog.hanahime.online/post/list/sort/SystemAdministration/1) |
| 2027-01-02 | [知心大姐姐对我说：](articles/81-essays-life/2027-01-02_blog_%E7%9F%A5%E5%BF%83%E5%A4%A7%E5%A7%90%E5%A7%90%E5%AF%B9%E6%88%91%E8%AF%B4/index.md) | blog | `81-essays-life` | [原链](https://blog.y11han.top/notes/98) |
| 2027-01-02 | [矛计划 MazeSec 11s - Windows靶机设计流程](articles/10-ctf-writeups/2027-01-02_the0n3_%E7%9F%9B%E8%AE%A1%E5%88%92-MazeSec-11s-Windows%E9%9D%B6%E6%9C%BA%E8%AE%BE%E8%AE%A1%E6%B5%81%E7%A8%8B/index.md) | the0n3 | `10-ctf-writeups` | [原链](https://the0n3.top/posts/maze-11s) |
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
