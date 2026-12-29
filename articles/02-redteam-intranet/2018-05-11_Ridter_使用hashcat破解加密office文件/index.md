---
title: 使用hashcat破解加密office文件
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/hashcat_crack_office.html
published_at: '2018-05-11'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Red Team
- Hack
- 半吊子程序猿
- web
summary: 首先要下载 office2john.py，支持破解的加密为office自带的加密功能，即：使用office2john将office转换为hash：1python office2john.py 123.docx > hash.txt
  使用以下命令进行切割，转换成hashcat支持的形式：1awk -F ":" '{pri...
license: 版权归原作者所有
content_hash: sha256:e73c51f1255eb55f532187343b9e5c399e06e479cd1ea3ef345121d597b35dce
---

> **原文标题**：使用hashcat破解加密office文件
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/hashcat_crack_office.html>
> **发布日期**：2018-05-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

首先要下载 [office2john.py](https://raw.githubusercontent.com/truongkma/ctf-tools/master/John/run/office2john.py)，支持破解的加密为office自带的加密功能，即：

![83000-eyr1re7d788.png](./images/01.webp)

使用office2john将office转换为hash：

```bash
python office2john.py 123.docx > hash.txt
```

![48261-cl8sxps7xum.png](./images/02.webp)

使用以下命令进行切割，转换成hashcat支持的形式：

```bash
awk -F ":" '{print $2}' hash.txt > hashhc.txt
```

![06114-1kst5rl8a9g.png](./images/03.webp)

使用hashcat进行破解：

```bash
hashcat -m 9500 hashhc.txt ~/wordlist/passwd.txt -o out.txt
```

> 这里我使用了office2010，所以选择9500，要根据对应版本来选择

选择版本可以使用 hashcat –help 来查看

![17293-xqb7bq65lso.png](./images/04.webp)

破解成功如下：

![56296-fi7e6sribvo.png](./images/05.webp)
