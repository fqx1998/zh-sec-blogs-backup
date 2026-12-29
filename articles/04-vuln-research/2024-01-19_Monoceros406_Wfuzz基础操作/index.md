---
title: Wfuzz基础操作
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/19/Wfuzz%E5%9F%BA%E7%A1%80%E6%93%8D%E4%BD%9C
published_at: '2024-01-19'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- 渗透测试
summary: Wfuzz基础操作爆后台文件： 1wfuzz -w wordlist URL/FUZZ.php 其中wordlist填字典目录，URL即为具体连接，关键字FUZZ为爆破点。 爆后台目录： 1wfuzz -w wordlist
  URL/FUZZ 爆URL参数： 1wfuzz -z range,000-99 url/xxx...
license: 版权归原作者所有
content_hash: sha256:e1fa47c17e1d366efdab6254e24702ac15d2c74b0dbec903c48fb0bd9c1f5d5e
---

> **原文标题**：Wfuzz基础操作
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/19/Wfuzz%E5%9F%BA%E7%A1%80%E6%93%8D%E4%BD%9C>
> **发布日期**：2024-01-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

爆后台文件：

```bash
wfuzz -w wordlist URL/FUZZ.php
```

其中wordlist填字典目录，URL即为具体连接，关键字FUZZ为爆破点。

爆后台目录：

```bash
wfuzz -w wordlist URL/FUZZ
```

爆URL参数：

```bash
wfuzz -z range,000-99 url/xxx.php?id=FUZZ
```

其中range为id的取值范围。

指定cookie或session：

```bash
wfuzz -z range,000-999 -b session=session -b cookie=cookie url/xxx.php?id=FUZZ
```

递归测试，在已找出的目录再递归一次：

```bash
wfuzz -z list,"admin-login.php-test.php" -R 1 URL/FUZZ
```

POST双传参：

```bash
wfuzz -w /usr/share/wfuzz/wordlist/general/mima.txt -w /usr/share/wfuzz/wordlist/general/mima.txt -d "username=FUZZ&password=FUZZ" http://192.168.46.129/vulnerabilities/brute
```

自定义headers爆破：

```bash
wfuzz -w word.txt -H "user-agent:aaa" URL/FUZZ
```

设置代理，可多个-p选项：

```bash
wfuzz -w word.txt -p localhost:8000 url
wfuzz -w word.txt -p localhost:8000: SOCKS4 url
```

并发控制，不指定默认10：

```bash
wfuzz -w wordlist -t 5 URL/FUZZ
```

指定将结果输出为文件的格式，支持csv html json magictree raw：

```bash
wfuzz -f outfile.html -w wordlist URL/FUZZ
```
