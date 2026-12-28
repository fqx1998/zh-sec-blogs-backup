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

### 4. 校验与索引重建

```bash
# 检查所有归档的 Frontmatter 完整性、重复 URL、断链图片与孤立图片
python scripts/validate.py

# 重新生成 README.md 索引区与 indexes/*.md
python scripts/build_index.py

# CI 检查模式（检查索引是否已最新，不写入文件）
python scripts/build_index.py --check
```

---

## 二、文章迁移分类规范

如需将 `articles/99-uncategorized/2026-01-01_alice_demo/` 调整到 `articles/01-web-security/`：

1. 直接移动整个文章目录包（包含 `index.md` 和 `images/`）：
   ```bash
   git mv articles/99-uncategorized/2026-01-01_alice_demo articles/01-web-security/
   ```
2. 修改该目录下 `index.md` 顶部 Frontmatter 中的 `category: "01-web-security"`。
3. 运行 `python scripts/validate.py` 与 `python scripts/build_index.py`（或直接 push 到 GitHub，由 Actions 自动重建索引）。

---

## 三、维护独立博客档案库 (`config/blogs.yml`)

建议将您经常关注的独立安全博主维护在 `config/blogs.yml` 中：
- 抓取该域名下任意文章时，脚本会自动填入标准化的 `author`、`blog_name`、`blog_url` 与 `license`；
- 便于 `indexes/by-author.md` 统一聚合同一博主的所有历史文章；
- 若某博主明确要求不收录，设置 `allow_archive: false` 即可在脚本层自动拒绝抓取。
