---
title: 【代码审计】thinkphp3.2.3 SQL注入
author: 535yx
blog_name: YX'BLOG - 分享信安知识
blog_url: https://535yx.cn/
source_url: https://535yx.cn/index.php/archives/1218
published_at: '2023-08-18'
archived_at: '2027-01-01'
category: 05-code-audit
tags:
- sql注入
- 代码审计
- thinkphp
- rce
- thinkphp3.2.3
- tp3.2.3
- xdebug
- phpstorm
summary: 今天学习手tp3.2.3的sql注入漏洞0x00预先准备先从github下载下thinkphp3.2.3的代码https://github.com/top-think/thinkphp/arch...
license: 版权归原作者所有
content_hash: sha256:cd2cad7c1e7f82d865625d5eee1ac5e827083d2d40947ab1aeb425ccdf8ba410
---

> **原文标题**：【代码审计】thinkphp3.2.3 SQL注入
> **作者 / 博客**：535yx（[YX'BLOG - 分享信安知识](https://535yx.cn/)）
> **原文链接**：<https://535yx.cn/index.php/archives/1218>
> **发布日期**：2023-08-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

今天学习手tp3.2.3的sql注入漏洞

# 0x00预先准备

先从github下载下thinkphp3.2.3的代码
<https://github.com/top-think/thinkphp/archive/refs/tags/3.2.3.zip>

接下来去ThinkPHP\conf\convention.php配置数据库，这里我直接拿sqli-labs的表了

![90387-fgemiv2910a.png](./images/01.webp)

![57270-s61erstl8k9.png](./images/02.webp)

接下来在home文件夹底下新建个文件

![43112-4zpzv0wdhvl.png](./images/03.webp)

接着访问一下

![69094-3ftjv4i5q9i.png](./images/04.webp)

# 0x01正文

接下来就开始正式的来走了，建议各位审计的时候搭配上XDEBUG便于分析流程。
先跟进I()其指向ThinkPHP\Common\functions.php
在经过这里时，存在处过滤

![19938-3ivv7d05zbj.png](./images/05.webp)

$filters = isset($filter) ? $filter : C('DEFAULT_FILTER');这里将会获得常量
'DEFAULT_FILTER' => 'htmlspecialchars'
//htmlspecialchars() 函数会把预定义的字符转换为 HTML 实体

![13283-j5yznw56iib.png](./images/06.webp)

![91743-ut1i1vdodt.png](./images/07.webp)

接着会往下进行参数过滤

![13857-swqksrgxtb.png](./images/08.webp)

将会把下图中函数置换为空

```
/^(EXP|NEQ|GT|EGT|LT|ELT|OR|XOR|LIKE|NOTLIKE|NOT BETWEEN|NOTBETWEEN|BETWEEN|NOTIN|NOT IN|IN)$/i
```

![87732-3hhya85kba9.png](./images/09.webp)

I()的过滤就到这了。接下来往下跟find()
其指向\ThinkPHP\Library\Think\Model.class.php
下面这个比较关键

```
 $options = $this->_parseOptions($options);
```

![30618-zhv4gtbq2e.png](./images/10.webp)

若是正常用?id=0%20union%20select%201,database(),3的话，会进入这个if

![53563-7yx33780w7n.png](./images/11.webp)

然后会进入到$this->_parseType($options['where'], $key);
这个地方就对参数进行了强转。由于id是int类型的所以说会被intval()强制转换成数字

![48754-zrf1ke0p25q.png](./images/12.webp)

![92571-163hdbqx1cy.png](./images/13.webp)

![21400-kr8bwipe7u.png](./images/14.webp)

若我们采用id[where]的形式，则不会进入到if()之中也就绕过了此处过滤。

![80058-nvwwni0rq4s.png](./images/15.webp)

接着就返回到find()被select()调用，其在\ThinkPHP\Library\Think\Db\Driver.class.php

![34783-gfogq0ifaw.png](./images/16.webp)

![98074-e0g591nobwb.png](./images/17.webp)

然后进入buildSelectSql()再到parseSql()

![74732-c8bejzlfiqg.png](./images/18.webp)

然后进parseWhere()

![78294-3d4oq8p04sl.png](./images/19.webp)

![68831-7ilbgjkii0y.png](./images/20.webp)

最后走query()执行。就over了
