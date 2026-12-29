# 操作与维护手册 (Contributing & Usage Guide)

本文档说明日常收集个人安全博客文章、维护博主档案库、处理异常页面及整理目录的标准流程。

---

## 一、快速命令速查

### 1. 收录单篇文章

```bash
python scripts/collect.py "https://infernity.top/2026/05/13/RuoYi4-8-2/" -c 05-code-audit -t "Java,若依,代码审计"
```

常用参数说明：

| 参数 | 说明 |
| :--- | :--- |
| `-c`, `--category` | 指定一级安全分类（见 `config/categories.yml`）；不填则自动基于关键词尝试匹配，无法匹配时落入 `99-uncategorized` |
| `-t`, `--tags` | 逗号分隔的技术标签（如 `"Java,反序列化,Jackson"`），会与页面自动提取的标签合并去重 |
| `--author` | 手动指定博主昵称（默认优先从 `config/blogs.yml` 读取，其次从页面元数据提取） |
| `--blog-name` | 手动指定博客名称 |
| `--published-at` | 手动指定发布日期（`YYYY-MM-DD`） |
| `--no-compress` | 禁用 WebP 压缩，保留下载到的原始图片格式 |
| `--force` | 若该 `source_url` 已归档，强制重新抓取并覆盖 |
| `--allow-blocked` | 允许绕过 `config/blocklist.yml` 拦截（谨慎使用，仅限特殊例外） |
| `--skip-index` | 抓取后暂不自动重建 `README.md` 与 `indexes/`（适合连续抓取多篇后再统一生成） |

### 2. 批量导入多个链接

新建一个文本文件 `urls.txt`（支持 `#` 注释与空行，支持 `URL` 或 `URL | 分类 | 标签1,标签2`）：

```text
# 批量收集清单
https://goodlunatic.github.io/posts/1ad9200/ | 10-ctf-writeups | CTF,Misc
https://wanth3f1ag.top/posts/Docker%E9%80%83%E9%80%B8%E5%AD%A6%E4%B9%A0/ | 06-cloud-container | Docker,容器逃逸
https://lamentxu.top/posts/2026-05-29-secpipw-pypi/ | 06-cloud-container | Python,供应链安全
```

运行批量抓取：

```bash
python scripts/collect.py --batch urls.txt
```

### 3. 反爬或动态渲染页面的兜底导入

如果某个个人博客启用了严格的人机验证或纯前端动态渲染，请先在您自己的浏览器中正常打开页面，使用「保存网页（仅 HTML 或完整网页）」保存为本地 `.html` 文件，然后执行：

```bash
python scripts/collect.py --local-html "path/to/saved.html" --source-url "https://blog.example.com/post/" -c 01-web-security
```

### 4. 校验、索引重建与批量重分类

```bash
# 检查所有归档的 Frontmatter 完整性、category_locked、重复 URL、断链图片与孤立图片
python scripts/validate.py

# 重新生成 README.md 索引区与 indexes/*.md
python scripts/build_index.py

# CI 检查模式（检查索引是否已最新，不写入文件）
python scripts/build_index.py --check

# 基于 17 分类规则引擎预览重分类结果（默认 --dry-run，不改动任何文件）
python scripts/reclassify.py --dry-run --report tmp/reclassify_preview.json

# 执行物理目录迁移与 Frontmatter 更新（默认跳过 category_locked: true 的文章）
python scripts/reclassify.py --apply
```

---

## 二、17 分类体系与文章迁移锁定规范

### 1. 一级分类目录说明（`config/categories.yml`）

- **网络安全技术 (`01`–`14`)**：
  - `01-web-security`：Web 安全（通用 Web 漏洞原理、Java/PHP/Python/Node 安全、反序列化链、WAF 绕过、内存马）
  - `02-redteam-intranet`：红队与内网渗透（AD 域渗透、ATT&CK 攻击技术、Metasploit、横向移动、权限维持、免杀、C2 与代理隧道）
  - `03-binary-reverse`：二进制与逆向工程（Pwn、Windows/Linux 逆向、恶意样本分析、内核安全与提权、IDA/GDB/ROP/堆利用）
  - `04-vuln-research`：漏洞挖掘与分析（具体 CVE/Nday/0day 复现与根因分析、Fuzzing、中间件/组件/浏览器漏洞）
  - `05-code-audit`：代码审计（完整 CMS/框架/开源项目的系统性源码审计方法论与实战案例）
  - `06-cloud-container`：云原生与基础设施（K8s/Docker 容器逃逸、云 IAM/AK 利用、虚拟化与供应链投毒，要求明确安全攻防上下文）
  - `07-blueteam-defense`：蓝队防守与应急响应（溯源取证、威胁狩猎、YARA/Sigma 检测规则、HIDS/WAF/SIEM 与入侵排查）
  - `08-mobile-security`：移动安全（Android/iOS/小程序/App 逆向与安全、Frida/Xposed/脱壳）
  - `09-ai-llm-security`：AI 与大模型安全（Prompt 注入、Agent 安全、MCP/RAG 安全、越狱与 AI 辅助攻防）
  - `10-ctf-writeups`：CTF 与靶场实战（明确竞赛/靶场 Writeup 与靶机复盘）
  - `11-tools-engineering`：安全开发与工具（自研安全工具设计、扫描器/代理原理、Burp/Yakit 插件、自动化攻防工程）
  - `12-cryptography`：密码学与安全算法（非 CTF 密码学理论、RSA/AES/ECC/格密码/ZKP/国密算法与可证明安全）
  - `13-network-system`：网络协议与系统底层（TCP/IP、TLS/HTTPS、DNS/DNSSEC、路由代理与 Windows/Linux/macOS 系统底层机制）
  - `14-hardware-iot-ics`：硬件、IoT 与无线/工控安全（固件提取分析、路由器、SDR/USRP/4G/5G/Wi-Fi 破解、蓝牙、车联网与工控安全）
- **通用开发、随笔与兜底 (`80`–`81`, `99`)**：
  - `80-dev-ops`：通用开发与运维（编程语言、算法刷题/数据结构、前后端/数据库、日常 Linux/Docker 运维、博客搭建/图床）
  - `81-essays-life`：随笔总结与行业思考（年度总结、学习路线、面试/SRC 感悟、读书笔记、游记生活、智能家居折腾）
  - `99-uncategorized`：待整理 / 跨领域兜底

### 2. 手动迁移与 `category_locked` 锁定机制

如需将 `articles/99-uncategorized/2026-01-01_alice_demo/` 调整到 `articles/01-web-security/`：

1. 直接移动整个文章目录包（包含 `index.md` 和 `images/`）：
   ```bash
   git mv articles/99-uncategorized/2026-01-01_alice_demo articles/01-web-security/
   ```
2. 修改该目录下 `index.md` 顶部 Frontmatter 中的 `category: "01-web-security"`。
3. 若希望锁定某篇文章的分类（防止后续运行 `scripts/reclassify.py --apply` 时被自动重分类覆盖），可在其 Frontmatter 中添加布尔字段：
   ```yaml
   category_locked: true
   ```
   `scripts/validate.py` 会校验 `category_locked` 必须为布尔值（`true` 或 `false`）；如需强制覆盖已锁定的文章，可在命令行显式传入 `python scripts/reclassify.py --apply --ignore-lock`。
4. 运行 `python scripts/validate.py` 与 `python scripts/build_index.py`（或直接 push 到 GitHub，由 Actions 自动重建索引）。

---

## 三、维护独立博客档案库 (`config/blogs.yml`)

建议将您经常关注的独立安全博主维护在 `config/blogs.yml` 中：
- 抓取该域名下任意文章时，脚本会自动填入标准化的 `author`、`blog_name`、`blog_url` 与 `license`；
- 便于 `indexes/by-author.md` 统一聚合同一博主的所有历史文章；
- 若某博主明确要求不收录，设置 `allow_archive: false` 即可在脚本层自动拒绝抓取。
