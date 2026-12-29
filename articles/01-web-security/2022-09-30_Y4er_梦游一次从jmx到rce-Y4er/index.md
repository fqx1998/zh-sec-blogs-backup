---
title: 梦游一次从jmx到rce | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/from-jmx-to-rce
published_at: '2022-09-30'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- jmx
- RCE
- pentest
summary: service:jmx:rmi:///jndi/rmi://1.1.1.157:9003/jmxrmi jconsole连上去之后发现一些敏感的账号密码。
license: 版权归原作者所有
content_hash: sha256:b6bf518ca060ed4ad1b546e7bc1f34aad1aaa61d34b722ef6a6e93cf6ac38c1e
---

> **原文标题**：梦游一次从jmx到rce | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/from-jmx-to-rce>
> **发布日期**：2022-09-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# 梦游一次从jmx到rce

service:jmx:rmi:///jndi/rmi://1.1.1.157:9003/jmxrmi jconsole连上去之后发现一些敏感的账号密码。

Y4er2022年9月30日2 分钟阅读

[#jmx](/tags/jmx/)[#RCE](/tags/RCE/)[#pentest](/tags/pentest/)

文章目录

[渗透过程](#渗透过程)[参考](#参考)

纯属梦游，勿当真。

## 渗透过程

发现了一个集成的环境，开了jmx服务

![image.png](./images/01.webp)

`service:jmx:rmi:///jndi/rmi://1.1.1.157:9003/jmxrmi` jconsole连上去之后发现一些敏感的账号密码

![image.png](./images/02.webp)

在<http://localhost:8983/solr> 发现了solr，但是历史洞都打不了，log4j是高版本的jdk，并且不出网，所以整个思路就围绕在jmx的利用上。

jmx已知的利用方式有`javax.management.loading.MLet`加载远程类rce，但是目标不出网必须用其他方式了。

考虑到tomcat，想起来陈师傅写过的[《几个Jolokia RCE 的“新”利用方式》](https://articles.zsxq.com/id_h4mjj2ktw352.html)

通过tomcat的createStandardHost配合AccessLogValue进行rce。

利用如下

先创建Host为test.com `Catalina:type=Host,host=test.com`

![image.png](./images/03.webp)

然后tomcat的valve中就有了test.com的部署之后的结果

![image.png](./images/04.webp)

修改host为test.com之后就可以访问根目录下的任意文件

![image.png](./images/05.webp)

那么只需要写入一个jsp文件就可以getshell了。写入文件需要用AccessLogValue

![image.png](./images/06.webp)

修改AccessLogValue的属性

```
suffix .jsp
prefix aa
fileDateFormat .yyyy-MM-dd
pattern %h %l %u %t "%r" %s %b "%{Referer}i" "%{User-Agent}i"
directory /tmp/
```

最终文件路径为`/tmp/aa.2022-09-20.jsp`

pattern会进行格式化，`%{User-Agent}i`表示引用请求头中User-Agent字段

然后发包写入日志文件

![image.png](./images/07.webp)

然后访问shell即可

![image.png](./images/08.webp)

如果访问shell不存在可以执行一下`AccessLogValve#rotate()`重新格式化日志文件名，确保日志文件名修改为我们想要的值。

![image.png](./images/09.webp)

打完记得把配置属性改回去，不然日志文件会越来越大，访问shell比较卡。

## 参考

看起来简单，但是实际上涉及的知识点很多。比如陈师傅的文章中是在Jolokia中利用，jmx和Jolokia大同小异。另外陈师傅提到的jfr和vmLog写文件在实际环境中不存在，所以用到了spring4shell中的一环即AccessLogValue。

具体不详细写了，直接看参考链接吧。

1. <https://articles.zsxq.com/id_h4mjj2ktw352.html>
2. <https://sec.lz520520.com/2022/04/714/>
3. <https://xz.aliyun.com/t/11450>
4. <https://www.cnblogs.com/0x28/p/15685164.html>

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**CVE-2022-42889 Apache Commons Text RCE (Text4Shell)**](/posts/cve-2022-42889-apache-commons-text-rce/)

[下一篇 →**Cloudflare Tunnel 内网穿透**](/posts/cloudflare-tunnel/)

Continue reading

## 相关文章

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2022年6月2日4 分钟阅读

## [Follina Microsoft Office RCE with MS-MSDT Protocol](/posts/follina-microsoft-office-rce-with-ms-msdt-protocol/)

前言 看推特发了一个好玩的office rce。最早应该是起源于naosec的推特。

[#office](/tags/office/)[#msdt](/tags/msdt/)[#RCE](/tags/RCE/)[#Follina](/tags/Follina/)

[→](/posts/follina-microsoft-office-rce-with-ms-msdt-protocol/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2019年3月14日4 分钟阅读

## [再记由目录遍历到getshell](/posts/pentest-03-14/)

在上一篇文章之后，大家的反应出乎我的意料，可能是因为出于某些问题，此类文章较少较小众。我希望我可以通过文章记录的形式，来将经验和思路分享给大家，也欢迎大家找我交流经验。文笔不好，如有错误，欢迎斧正。

[#pentest](/tags/pentest/)

[→](/posts/pentest-03-14/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2019年3月12日2 分钟阅读

## [记一次渗透之从后台到提权](/posts/pentest-03-12/)

四处上传，首先尝试编辑器处上传图片，经验告诉我越low的编辑器越好拿shell。

[#pentest](/tags/pentest/)

[→](/posts/pentest-03-12/)
