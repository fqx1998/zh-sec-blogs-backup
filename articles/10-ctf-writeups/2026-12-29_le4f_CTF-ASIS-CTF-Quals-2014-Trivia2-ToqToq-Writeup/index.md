---
title: '[CTF]ASIS-CTF-Quals-2014-Trivia2/ToqToq-Writeup'
author: le4f
blog_name: Sword Soul
blog_url: https://le4f.net/
source_url: https://le4f.net/post/writeup/-ctf-asis-ctf-quals-2014-trivia2_toqtoq-writeup
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 安全攻防
summary: 关注安全攻防与文字工作者
license: 版权归原作者所有
content_hash: sha256:9072dbe5e1ffa68ae4ddae26cf0135b5eca49a08bbf8f06a54b17e823bb1b2f4
---

> **原文标题**：[CTF]ASIS-CTF-Quals-2014-Trivia2/ToqToq-Writeup
> **作者 / 博客**：le4f（[Sword Soul](https://le4f.net/)）
> **原文链接**：<https://le4f.net/post/writeup/-ctf-asis-ctf-quals-2014-trivia2_toqtoq-writeup>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## [CTF]ASIS-CTF-Quals-2014-Trivia2/ToqToq-Writeup

By

[Le4F](/) - 2014-05-11

---

### Trivia2 [Trivia10]

说明：

> Trivia 2 Points 10
> Description
> Downtime caused to a website by massive referrals from another popular site.
> Do not calculate md5 or add ASIS_

联想最近的FaceBook的DDos文章

借助搜索引擎搜索试来试去得到Wiki里这个关键词:
Slashdot effect
即为Flag

---

### Toq-Toq[Forensic100]

说明:
题目给出一个File是流量包
下载解压后,Wireshark分析.
File->Export Objects->HTTP

![asis\_ctf\_01.png](./images/01.webp)

发现请求87.107.123.4的多个端口

> 87.107.123.4:24931
> 87.107.123.4:19760
> 87.107.123.4:3695
> 87.107.123.4:31054
> 87.107.123.4:8799

亦可通过Statistics->HTTP->Requests查看

![asis\_ctf\_02.png](https://le4f.net/img/asis_ctf_02.png)

访问后知内容为Flag文件的5部分,拼合即可.

L 资格赛成绩

![asis](https://le4f.net/img/asis_ctf_qual.png)

@[Le4F](/) ::TEAM L::

From [Le4F'Blog](/)
