---
title: 一款可集成调用的子域名爆破工具
author: beysec
blog_name: Bey0nd 's Blog | 专注于信息安全与黑客技术
blog_url: https://www.beysec.com/
source_url: https://www.beysec.com/security/sub-domains-brute-interface.html
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 04-vuln-research
tags:
- security
- python
summary: 最近在写一个插件扫描器，需要对目标域名进行子域名的探测，然后进行批量的POC检测。 不想重复造轮子，于是在GitHub溜了一圈。（逃） 后面感觉还是lijiejie的比较经典好用。但是他的是保存到文件中的，每次读文件的话不太方便，所以还是简单的改改吧。
  主要是去掉了一些代码。。 效果如下 如何在自己的模块中集成该工具...
license: 版权归原作者所有
content_hash: sha256:d0c2203aeef244e4d4814d2ff4fe34f5da630c4a29b9fadb1cd787eac744ba39
---

> **原文标题**：一款可集成调用的子域名爆破工具
> **作者 / 博客**：beysec（[Bey0nd 's Blog | 专注于信息安全与黑客技术](https://www.beysec.com/)）
> **原文链接**：<https://www.beysec.com/security/sub-domains-brute-interface.html>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 前言

最近在写一个插件扫描器，需要对目标域名进行子域名的探测，然后进行批量的POC检测。
不想重复造轮子，于是在GitHub溜了一圈。（逃）

### 改造

后面感觉还是lijiejie的比较经典好用。但是他的是保存到文件中的，每次读文件的话不太方便，所以还是简单的改改吧。

主要是去掉了一些代码。。

> - 去除了文件输出
> - 去除日志输出
> - 保存结果到list列表方便API调用

效果如下

![subdomains](https://hexoblog-1253112764.file.myqcloud.com/img/subdomains.png)

如何在自己的模块中集成该工具

示例

```python
d = SubNameBrute(target=args[0], options=options)
d.run()
print d.subdomains
```

### 开源

<https://github.com/ibey0nd/subDomainsBrute>

再次感谢lijiejie~
