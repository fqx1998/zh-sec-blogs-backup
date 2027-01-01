---
title: sqlmap工具深入浅出
author: R1ck Liu
blog_name: R1ck's Portal
blog_url: https://rickliu.com/
source_url: https://rickliu.com/posts/7ad0c78ef3a6
published_at: '2024-04-10'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- SQL注入
- Web安全
- sqlmap
- 安全笔记
- 工具链
summary: sqlmap 工具学习笔记，整理基础参数、常见使用场景和授权测试中的结果分析方法。
license: 版权归原作者所有
content_hash: sha256:7ee73f03c712f68b4882226551d061058134bfbbdde33da8662df812647658d2
---

> **原文标题**：sqlmap工具深入浅出
> **作者 / 博客**：R1ck Liu（[R1ck's Portal](https://rickliu.com/)）
> **原文链接**：<https://rickliu.com/posts/7ad0c78ef3a6>
> **发布日期**：2024-04-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## sqlmap

sqlmap是一款基于python编写的渗透测试工具，在sql检测和利用方面功能强大，支持多种数据库。

详细教程可以参考下面这篇文章：

[sqlmap详细使用教程*sqlmap *号*星落.的博客-CSDN博客](https://blog.csdn.net/smli_ng/article/details/106026901)

### 使用场景

在学习SQL注入的过程中尽量少用sqlmap，自动化程度过高不利于对原理和基础知识的学习

但是在ctf比赛中，使用sqlmap可以**更快地发现漏洞类型**，节省时间

### 基础指令

`sqlmap -u "http://example.com/vuln.php?id=1"`

连接-u后url的目标网站并进行扫描。

### 常用选项

#### 获取数据库数据

`--dbs`：列出数据库的名称。
`--tables`：列出数据库中的所有表。
`--columns`：列出指定表中的所有字段。
`--dump`：导出指定表中的数据。

渗透测试中尽量不要使用—dump，这种获取数据的行为俗称**脱库**，即**利用网站的漏洞，获取数据库中的全部用户信息**。如果没有经过防御方同意，则脱库是一种违法行为。

`-D 数据库名`：指定进行枚举的数据库。

`-T 表名`：指定进行枚举的数据库表。

`-C 字段名`：指定进行枚举的数据库字段。

`--tech`：指定注入手段，例如使用`--tech B`是指定使用布尔盲注

#### 绕过目标站点检测

`--random-agent`：使用随机的user-agent头

`--delay=n`：每次探测延时n秒（放置访问过快被ban）

`--proxy="http://127.0.0.1:8080/"`：使用代理

`--count`：查看数据量

由于渗透测试中不方便使用`--dump`来获取数据，我们可以使用`--count`来查看数据量，进而确认是否为**高价值数据库**

#### 获取目标服务器的操作控制权限

`--keep-alive`：建立长久的HTTP(S)连接 (与—proxy不兼容)

`--is-dba`：查询目标数据库管理系统当前用户是否为DBA，如果为true则可以直接尝试getshell

`--users`：枚举目标数据库管理系统所有的用户

`--os-shell`：获取与目标系统交互的shell

`--priv-esc`：数据库进程用户权限提升

#### 测试等级和风险

`--level=LEVEL`：设置测试的等级（1-5，默认为1）lv2：cookie; lv3：user-agent，refere; lv5：host

在sqlmap/xml/payloads文件内可以看见各个level发送的payload

`--risk=RISK` ：风险（1-4，默认1）升高风险等级会增加数据被篡改的风险。risk 2：基于事件的测试;risk 3：or语句的测试;risk 4：update的测试
