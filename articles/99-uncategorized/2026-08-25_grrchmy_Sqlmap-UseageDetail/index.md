---
title: Sqlmap-UseageDetail
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/08/25/sqlmap-useagedetail
published_at: '2026-08-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Sqlmap-UseageDetail 参考： SQLMap常用命令指南（参数及…
license: 版权归原作者所有
content_hash: sha256:c8eb7b84f0491d5b12b0d2fb6d8baf315f4fda4ec1908c92c974b2a269471e5e
---

> **原文标题**：Sqlmap-UseageDetail
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/08/25/sqlmap-useagedetail>
> **发布日期**：2026-08-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026年8月25日2026年8月25日[工具与笔记](https://grrchmy.cn/category/%e5%b7%a5%e5%85%b7%e4%b8%8e%e7%ac%94%e8%ae%b0/)

# Sqlmap-UseageDetail

参考：[SQLMap常用命令指南（参数及其用法） – 技术栈](https://jishuzhan.net/article/1977735173346230273) 在此基础上粘贴记录

### 一、什么是SQLMap

SQLMap 是一款开源的自动化 SQL 注入工具，广泛应用于检测和利用 Web 应用程序的 SQL 注入漏洞。它支持多种数据库类型（如 MySQL、PostgreSQL、MSSQL、Oracle 等），并提供了丰富的参数以应对各种注入场景。

---

### 二、常用命令速查

#### 2.1 目标指定

| 命令 | 说明 | 例子 |
| --- | --- | --- |
| `-u <URL>` | 指定目标 URL | sqlmap -u “https://xxxxx.” -batch |
| `-d <DB连接>` | 直接连接数据库 |  |
| `-l <文件>` | 从 Burp 日志中读取目标 |  |
| `-r <文件>` | 从 HTTP 请求文件中读取目标 | sqlmap -u “https://xxxxx.” -r 1.txt -batch (1.txt是抓包的文件) |
| `-g <Google语法>` | 使用 Google 搜索结果作为目标 |  |
| `-c <配置文件>` | 读取配置文件执行 |  |

---

#### 2.2 数据库枚举

| 命令 | 说明 | 例子 |
| --- | --- | --- |
| `--dbs` | 列出所有数据库 | sqlmap -u “https://xxxxx.” -batch –dbs |
| `--current-db` | 列出当前数据库 | sqlmap -u “https://xxxxx.” -batch –currrent-db |
| `--tables` | 列出当前数据库的所有表 | sqlmap -u “https://xxxxx.” -batch -D ”xxxx“ –tables (注意xxx是库名) |
| `--columns` | 列出指定表的所有列 | sqlmap -u “https://xxxxx.” -batch -T ”xxxx“ –columns (注意xxx是指定的表名) |
| `--dump` | 导出表中数据 | sqlmap -u “https://xxxxx.” -batch -T ”xxxx“ –dump |
| `-D <库名>` | 指定数据库 | sqlmap -u “https://xxxxx.” -batch -D ”xxxx“ (可选–dump) (xxx是库名) |
| `-T <表名>` | 指定表 | sqlmap -u “https://xxxxx.” -batch -T ”xxxx“ （可选–dump） (xxx是表名) |
| `-C <列名>` | 指定列 | sqlmap -u “https://xxxxx.” -batch -C ”xxxx“ （可选–dump ) (xxx是列名) |

---

#### 2.3 请求与注入

| 命令 | 说明 |
| --- | --- |
| `--data=<数据>` | 指定 POST 数据 |
| `--method=<方法>` | 指定 HTTP 方法 |
| `--cookie=<Cookie>` | 指定 Cookie |
| `--user-agent=<UA>` | 指定 User-Agent |
| `--referer=<Referer>` | 指定 Referer |
| `--headers=<头信息>` | 添加额外请求头 |
| `--proxy=<代理>` | 使用代理 |
| `--delay=<秒>` | 设置请求延迟 |
| `--timeout=<秒>` | 设置超时时间 |
| `--tamper=<脚本>` | 使用篡改脚本绕过 WAF |

---

#### 2.4 检测与优化

| 命令 | 说明 |
| --- | --- |
| `--level=<1-5>` | 设置检测等级（默认1） |
| `--risk=<0-3>` | 设置风险等级（默认1） |
| `--smart` | 启发式检测，节省时间 |
| `--batch` | 自动确认，无需交互 |
| `--threads=<数>` | 设置线程数（最大10） |
| `--random-agent` | 使用随机 User-Agent |

---

#### 高级功能

| 命令 | 说明 |
| --- | --- |
| `--os-shell` | 尝试获取系统 Shell |
| `--file-read=<文件>` | 读取数据库服务器文件 |
| `--file-write=<文件>` | 写入文件到服务器 |
| `--os-cmd=<命令>` | 执行操作系统命令 |
| `--sql-query=<SQL>` | 执行自定义 SQL 语句 |
| `--sql-shell` | 交互式 SQL Shell |

---

### 三、常用操作示例

#### 3.1 基本注入流程

复制代码

```
<span class="md-editor-code-block" style="color: rgb(169, 183, 198); display: inline-block; overflow: auto; vertical-align: bottom; width: 750.031px;">sqlmap -u <span class="hljs-string" style="color: rgb(152, 195, 121);">"http://example.com/page?id=1"</span> <span class="hljs-comment" style="color: rgb(92, 99, 112); font-style: italic;">--batch --dbs</span>
sqlmap -u <span class="hljs-string" style="color: rgb(152, 195, 121);">"http://example.com/page?id=1"</span> -D dbname <span class="hljs-comment" style="color: rgb(92, 99, 112); font-style: italic;">--tables</span>
sqlmap -u <span class="hljs-string" style="color: rgb(152, 195, 121);">"http://example.com/page?id=1"</span> -D dbname -T users <span class="hljs-comment" style="color: rgb(92, 99, 112); font-style: italic;">--columns</span>
sqlmap -u <span class="hljs-string" style="color: rgb(152, 195, 121);">"http://example.com/page?id=1"</span> -D dbname -T users -C username,password <span class="hljs-comment" style="color: rgb(92, 99, 112); font-style: italic;">--dump</span></span>
```

#### 3.2 POST 注入

复制代码

```
<span class="md-editor-code-block" style="color: rgb(169, 183, 198); display: inline-block; overflow: auto; vertical-align: bottom; width: 750.031px;">sqlmap -u <span class="hljs-string" style="color: rgb(152, 195, 121);">"http://example.com/login"</span> --<span class="hljs-keyword" style="color: rgb(198, 120, 221);">data</span>=<span class="hljs-string" style="color: rgb(152, 195, 121);">"username=admin&password=pass"</span> --forms</span>
```

#### 3.3 使用 Cookie 注入

复制代码

```
<span class="md-editor-code-block" style="color: rgb(169, 183, 198); display: inline-block; overflow: auto; vertical-align: bottom; width: 750.031px;">sqlmap -u <span class="hljs-string" style="color: rgb(152, 195, 121);">"http://example.com/dashboard"</span> --cookie=<span class="hljs-string" style="color: rgb(152, 195, 121);">"session=abc123"</span> --level=2</span>
```

---

### 四、检测等级与风险等级说明

#### `--level` 参数

- **1**：默认等级，测试 GET 和 POST 参数
- **2**：增加 Cookie 检测
- **3**：增加 User-Agent 和 Referer 检测
- **4**：增加 Host 头检测
- **5**：全量检测

#### `--risk` 参数

- **1**：默认，大多数测试语句
- **2**：增加基于时间的盲注测试
- **3**：增加 OR 型注入测试

---

### 五、使用提示

- 使用 `--batch` 可避免交互式确认，适合自动化；
- 使用 `--tamper` 可绕过简单的 WAF/IDS；
- 使用 `--delay` 和 `--threads` 可控制请求频率，避免被封；
- 结合 Burp Suite 抓包后使用 `-r` 参数进行注入测试非常方便。

---

### 六、总结

SQLMap 是安全测试中不可或缺的工具之一，掌握能省区手动注入的过程，提高效率，节省时间。

### 1. sqlmap 常用命令

| 操作 | 命令 |
| --- | --- |
| 检测注入 | `python sqlmap.py -u "url"` |
| 枚举所有数据库 | `python sqlmap.py -u "url" --dbs` |
| 获取当前数据库 | `python sqlmap.py -u "url" --current-db` |
| 获取当前用户 | `python sqlmap.py -u "url" --current-user` |
| 枚举表名 | `python sqlmap.py -u "url" -D 库名 --tables` |
| 枚举列名 | `python sqlmap.py -u "url" -D 库名 -T 表名 --columns` |
| 导出数据 | `python sqlmap.py -u "url" -D 库名 -T 表名 -C 列名 --dump` |
| 查询表条数 | `python sqlmap.py -u "url" --count -D 库名` |

### 2. sqlmap 高级命令

| 参数 | 功能 |
| --- | --- |
| `--sql-shell` | 交互式 SQL Shell |
| `--is-dba` | 检测当前用户是否为 DBA |
| `--os-shell` | 获取操作系统 Shell（提权） |
| `--batch` | 自动模式，跳过交互 |
| `--users` | 枚举所有数据库用户 |
| `--privileges` | 枚举用户权限 |

[Sqlmap-UseageDetail](https://grrchmy.cn/2026/08/25/sqlmap-useagedetail/)
<https://grrchmy.cn/2026/08/25/sqlmap-useagedetail/>

作者
:   清屿

发布于
:   2026年8月25日

更新于
:   2026年8月25日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#sqlmap](https://grrchmy.cn/tag/sqlmap/)
