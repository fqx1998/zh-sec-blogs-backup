---
title: CSAW CTF Qualification Round 2013 Web 100 Guess Harder
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/19/CSAW-CTF-Qualification-Round-2013--Web-100-Guess-Harder
published_at: '2016-08-19'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- ctf
- web
- writeup
- cookie
- guess harder
summary: '#0X00-题目0X00 题目 http://128.238.66.215 [http://128.238.66.215] #0X01-解题0X01 解题'
license: 版权归原作者所有
content_hash: sha256:2e6592aa2f884702977bdae7669c9f4e187ba12061317d3b09846b52c946d3ee
---

> **原文标题**：CSAW CTF Qualification Round 2013 Web 100 Guess Harder
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/19/CSAW-CTF-Qualification-Round-2013--Web-100-Guess-Harder>
> **发布日期**：2016-08-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

> <http://128.238.66.215>

## 0x01 解题

访问链接后，出现提示:

![CSAW CTF Qualification Round 2013 Web 100 notice.png](https://www.hackfun.org/usr/uploads/2016/08/3960110511.png)

虽然提示说:你永远猜不到我的密码，但还是随手输入一些弱口令，多次测试不对于是习惯性F12，看到Cookie中admin值为’false’，于是修改为’true’，刷新之后出现flag:

```
key{told_ya_you_wouldnt_guess_it}
```
