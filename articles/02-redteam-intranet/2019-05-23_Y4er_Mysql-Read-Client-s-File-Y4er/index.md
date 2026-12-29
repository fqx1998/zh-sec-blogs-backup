---
title: Mysql Read Client's File | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/mysql-read-client-file
published_at: '2019-05-23'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- MySQL
summary: 我们可以伪造一个 MySQL 的服务端，甚至不需要实现 MySQL 的任何功能（除了向客户端回复 greeting package），当有客户端连接上这个假服务端的时候，我们就可以任意读取客户端的一个文件，当然前提是运行客户端的用户具有读取该文件的权限。
license: 版权归原作者所有
content_hash: sha256:2221c6ce0d478b52a3bdc5cc574eca2f45b806f384f311978437b5b0826c18f3
---

> **原文标题**：Mysql Read Client's File | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/mysql-read-client-file>
> **发布日期**：2019-05-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# Mysql Read Client's File

我们可以伪造一个 MySQL 的服务端，甚至不需要实现 MySQL 的任何功能（除了向客户端回复 greeting package），当有客户端连接上这个假服务端的时候，我们就可以任意读取客户端的一个文件，当然前提是运行客户端的用户具有读取该文件的权限。

Y4er2019年5月23日3 分钟阅读

[#MySQL](/tags/MySQL/)

连我MySQL拿你文件系列

我们可以伪造一个 MySQL 的服务端，甚至不需要实现 MySQL 的任何功能（除了向客户端回复 greeting package），当有客户端连接上这个假服务端的时候，我们就可以任意读取客户端的一个文件，当然前提是运行客户端的用户具有读取该文件的权限。

这个问题主要是出在`LOAD DATA INFILE`这个语法上，这个语法主要是用于读取一个文件的内容并且放到一个表中。通常有两种用法，分别是：

```sql
load data infile "/data/data.csv" into table TestTable;
load data local infile "/home/data.csv" into table TestTable;
```

一个是读服务器本地上的文件，另一个是读client客户端的文件。

我们这次要利用的也就是`LOAD DATA LOCAL INFILE`这种形式。

> 正如官方文档中提出的安全风险，“In theory, a patched server could be built that would tell the client program to transfer a file of the server’s choosing rather than the file named by the client in the LOAD DATA statement.”

可以看到，客户端读取哪个文件其实并不是自己说了算的，是服务端说了算的，形象一点的说就是下面这个样子：

- 客户端：hi~ 我将把我的 data.csv 文件给你插入到 test 表中！
- 服务端：OK，读取你本地 data.csv 文件并发给我！
- 客户端：这是文件内容：balabal！

正常情况下，这个流程不会有什么问题，但是如果我们制作了恶意的客户端，并且回复服务端任意一个我们想要获取的文件，那么情况就不一样了。

- 客户端：hi~ 我将把我的 data.csv 文件给你插入到 test 表中！
- 服务端：OK，读取你本地的 / etc/passwd 文件并发给我！
- 客户端：这是文件内容：balabal（/etc/passwd 文件的内容）！

以上摘取[lightless师傅](https://lightless.me/archives/read-mysql-client-file.html)，读取客户端任意文件的原理在师傅的文章中讲的很明白。

那么具体的利用你可以用<https://github.com/allyshka/Rogue-MySql-Server>工具，下面是演示视频。

对于这种攻击的防御，说起来比较简单，首先一点就是客户端要避免使用 LOCAL 来读取本地文件。但是这样并不能避免连接到恶意的服务器上，如果想规避这种情况，可以使用`--ssl-mode=VERIFY_IDENTITY`来建立可信的连接。

当然最靠谱的方式还是要从配置文件上根治，关于配置上的防御问题，可以参考[这篇文档](https://dev.mysql.com/doc/refman/8.0/en/load-data-local.html)进行设置。

参考文档

- <https://lightless.me/archives/read-mysql-client-file.html>
- <https://xz.aliyun.com/t/3973>

[← 上一篇**Awd Note**](/posts/awd-note/)

[下一篇 →**一句话下载姿势总结**](/posts/download-shell/)

Continue reading

## 相关文章

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2019年10月12日3 分钟阅读

## [Bypass MySQL Yunsuo](/posts/bypass-mysql-yunsuo/)

我手工测得时候发现云锁对盲注友好的很，对于and之后的比较运算符以及字符串截取函数几乎上不拦截，甚至是不用绕。

[#MySQL](/tags/MySQL/)[#SQL 注入](/tags/SQL%20%E6%B3%A8%E5%85%A5/)[#WAF 绕过](/tags/WAF%20%E7%BB%95%E8%BF%87/)[#云锁](/tags/%E4%BA%91%E9%94%81/)

[→](/posts/bypass-mysql-yunsuo/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2019年10月10日4 分钟阅读

## [Bypass MySQL Safedog](/posts/bypass-mysql-safedog/)

其实配合MySQL5.7的特性可以使用sys这个库来绕过，具体看chabug发的文章吧 注入bypass之捶狗开锁破盾。

[#MySQL](/tags/MySQL/)[#SQL 注入](/tags/SQL%20%E6%B3%A8%E5%85%A5/)[#WAF 绕过](/tags/WAF%20%E7%BB%95%E8%BF%87/)[#安全狗](/tags/%E5%AE%89%E5%85%A8%E7%8B%97/)

[→](/posts/bypass-mysql-safedog/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2019年4月30日7 分钟阅读

## [MySQL 注入学习](/posts/mysql-injection-learn/)

informationschema informationschema这这个数据库中保存了MySQL服务器所有数据库的信息。 如数据库名，数据库的表，表栏的数据类型与访问权限等。

[#MySQL](/tags/MySQL/)[#injection](/tags/injection/)

[→](/posts/mysql-injection-learn/)
