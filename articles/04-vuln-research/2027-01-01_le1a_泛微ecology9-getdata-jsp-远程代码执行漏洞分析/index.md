---
title: 泛微ecology9 getdata.jsp 远程代码执行漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/2157c031-1dd6-8045-9dbc-ef59b391bfe6
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- Notion
- 博客
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:8f1bf8d8125238ae03eee7dc05d6691423d96fd274c8dc41566cf25b4c68071f
---

> **原文标题**：泛微ecology9 getdata.jsp 远程代码执行漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/2157c031-1dd6-8045-9dbc-ef59b391bfe6>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2025-6-17

type

status

date

slug

summary

tags

category

icon

password

AI summary

### 漏洞分析

漏洞点位于：/js/hrm/getdata.jsp

![notion image](./images/02.webp)

![notion image](./images/03.webp)

该代码接收 cmd 参数，依据其不同取值执行相应处理逻辑。当 cmd 取值不匹配上述特定情况时，会调用 `result.append(weaver.hrm.common.AjaxManager.getData(request, application));`

将cmd的值进行URL解码后，传入`proc(var0, var3, var1, var2);`

当cmd参数为savect时，从request中获取arg0参数的值，然后传入`HrmChartSet.get();`

继续跟进至实现方法`HrmChartSetDao#get()`

继续跟进至`HrmChartSetDao#find()`

这里把最开始的`arg0`拼接到了SQL语句当中，造成SQL注入漏洞。

### 绕过参数安全限制

该路径有安全校验规则，具体代码在`weaver.security.rules.ruleImp.SecurityRuleGetData#validate()`中，限制了`arg0`参数

![notion image](./images/04.webp)

不允许出现单引号和百分号。这里可以使用 CONCAT 和 CHAR 构建

### 绕过Rasp限制

新版本泛微自带Rasp，针对SQL注入的监测点在`weaver.security.agentRules.rule.sqlCheck.SqlInjectionRule#doClean()`

![notion image](./images/05.webp)

`isStrictCheck`为true，代表高防，默认情况下是开启高防状态的

继续跟进`parseSqlNewLevelHight`

首先进入语义检测`parseSqlNew`

![notion image](./images/06.webp)

跟进`parseDuridSql`

如果SQL语句不是以set或者declare开头，就无法通过检测。

但这里用到的是druid进行语义解析。Druid 的语义解析流程可概括为：

> SQL文本 → 词法分析 → Token序列 → 语法分析 → AST → 语义验证 → 安全检测

但是Druid存在token解析不全的问题。

通过这个demo可以清晰地看到，出现`RECONFIGURE`关键字的时候，会抛出`ParserException`异常。

`由于Throwable`是所有异常和错误的超类，所以这里就绕过了语义分析，进入catch，继续调用`parseCcjsSqlNew`

![notion image](./images/07.webp)

这里也没有对`RECONFIGURE`做处理，返回`RuntimeException`异常。回到`parseSqlNewLevelHight`调用`filterSqlWhite`

![notion image](./images/08.webp)

总共5种情况可可以返回true：

- 纯标识符（无 SQL 关键字）

- 以 `select`开头（小写且有空格），同时包含 `translate(` **或** `left hash join`。

- SQL 语句以 onlySqlWhitePrefix 列表中的任意字符串（如 SET 、DECLARE ）开头。

- 以 `sqlWhitePrefix` 列表中的任意字符串（如 `SELECT`、`UPDATE`）开头（小写），同时包含 `collate`和 `chinese_prc_cs_a`（区分大小写排序规则），不包含分号。

- 以 `set identity_insert` 开头（小写），以 `on` 或 `off` 结尾，按空格分割后恰好为 4 个部分（如 set identity_insert table_name on）

最简单的就是第二种了，所以构造arg0的值为：

Loading...

← 返回上页↑ 回到顶部

[漏洞分析](#2157c0311dd680cb925ff8edd19b2fa6)[绕过参数安全限制](#2157c0311dd68001a15eecfdea04d0d0)[绕过Rasp限制](#2157c0311dd6804a9264e9cf37fb9ecb)
