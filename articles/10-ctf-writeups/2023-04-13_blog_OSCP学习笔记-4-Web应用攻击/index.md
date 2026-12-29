---
title: OSCP学习笔记（4）——Web应用攻击
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/04/oscp%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%EF%BC%884%EF%BC%89-web%E5%BA%94%E7%94%A8%E6%94%BB%E5%87%BB
published_at: '2023-04-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- OSCP
- 渗透
summary: 基本信息收集 在没有明确目标之前可以通过扫描器等形式获取目标相关信息 信息主要如下： 1. 功能 2. 开发语…
license: 版权归原作者所有
content_hash: sha256:c04398cbf1e9a92bd97ca9d62a01325f5e6ee1c45b607a8d041545b3007f8040
---

> **原文标题**：OSCP学习笔记（4）——Web应用攻击
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/04/oscp%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%EF%BC%884%EF%BC%89-web%E5%BA%94%E7%94%A8%E6%94%BB%E5%87%BB>
> **发布日期**：2023-04-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 基本信息收集

在没有明确目标之前可以通过扫描器等形式获取目标相关信息
信息主要如下：
1. 功能
2. 开发语言
3. 服务端软件

### Web枚举

1. 识别目标系统技术栈
   a. 分析URL
   b. 浏览器信息
   c. 分析路由信息
   d. 相应头
2. 选择对应技术栈的攻击载荷
   a. 编程语言和框架
   b. Web服务器软件
   c. 数据库软件
   d. 服务器操作系统

### 路径枚举

dirb内建字典，默认递归发现隐藏路径

```bash
dirb <{URL}/{FILE}> [-r非递归] [-z {TIME_MS}延时] [-X {.TYPE}枚举指定后缀]
```

dirsearch查找隐藏文件和目录

```bash
python3 dirsearch.py -u <URL> -e <EXTENSIONS> -w <WORDLIST> -t <THREADS> -r -f -x <EXCLUDE_STATUS_CODES> -b
-u, --url: 要扫描的目标 URL。
-e, --extensions: 要扫描的文件扩展名，以逗号分隔。例如，-e php,txt 表示要扫描 php 和 txt 文件。
-w, --wordlist: 要使用的字典文件路径。
-t, --threads: 使用的线程数。
-r, --recursive: 递归扫描子目录。
-f, --full-url: 显示完整的 URL。
-x, --exclude-status-codes: 要排除的 HTTP 状态码，以逗号分隔。例如，-x 404,403 表示要排除 404 和 403 状态码。
-b, --bruteforce: 对目录进行爆破。
```

Xray有爬虫功能的路径扫描

```bash
xray webscan --basic-crawler <HOST> [--html-output {FILE}.html]
```

更多功能可以通过配置config.yaml等方式实现
Xray教程可以在其仓库[docs.xray.cool](https://docs.xray.cool/)查看

### 常见漏洞

#### XSS漏洞

beef-xss
可用与xss漏洞利用，与shell类似在目标中执行一个hook.js的后门以便后续操作

#### 目录遍历（文件包含）

获得对服务端文件的未授权访问权，例如Web应用根目录之外的文件
攻击者可修改文件路径，便利读取文件内容，文件包含漏洞可执行代码
常见文件
“`/etc/passwd“`或“`c:\boot.ini“`

#### SQL注入

不再赘述
[【SQLI】SQLI攻击与防护](/2022/03/%E3%80%90sqli%E3%80%91sqli%E6%94%BB%E5%87%BB%E4%B8%8E%E9%98%B2%E6%8A%A4/)
