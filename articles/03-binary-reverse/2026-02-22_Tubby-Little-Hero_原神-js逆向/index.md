---
title: “原神”js逆向
author: Tubby Little Hero
blog_name: Tubby Little Hero
blog_url: https://tubby-little-hero.github.io/
source_url: https://tubby-little-hero.github.io/2026/02/22/%E2%80%9C%E5%8E%9F%E7%A5%9E%E2%80%9Djs%E9%80%86%E5%90%91
published_at: '2026-02-22'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- js逆向
- 实战
summary: js逆向
license: 版权归原作者所有
content_hash: sha256:c513adf0d5aa8fa2dd14debcda12a0be1745c222a0abc8c3dfba825aaed6c128
---

> **原文标题**：“原神”js逆向
> **作者 / 博客**：Tubby Little Hero（[Tubby Little Hero](https://tubby-little-hero.github.io/)）
> **原文链接**：<https://tubby-little-hero.github.io/2026/02/22/%E2%80%9C%E5%8E%9F%E7%A5%9E%E2%80%9Djs%E9%80%86%E5%90%91>
> **发布日期**：2026-02-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

原神启动！

# 这是官网

<https://ys.mihoyo.com/main/>

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=ZDk0ZDc1YzU0ZDQyMmZiYmM0YmUwOWQ1MTA0ZWE2ZDFfQmxCcTg0aWh4Z1hneVFBc0hhYXY5S3dsY1FEQ2lqNGVfVG9rZW46TzN0cWJUVG9Ib3FpcjR4elhRU2N6UE5LbnhoXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)

# 搜一下

f12 全局搜索一下`encrypt`这个关键词

发现

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=MTE0MDVkZjBkNTdmM2I5OTIwMmZjYjI0NWM0YjMxMDdfZm1VSHhmOTgwaTl0VmdORnR3N29zR0lCS1U4YzZRdHVfVG9rZW46VHY2cGJTekV6b2JXdTh4eUo4MGN6MWExbkliXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)

这个文件很可疑

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=M2Y2MDljZGMzZGM4YTdjZTZjMTA3NWUxZTJmY2Q0YjFfa1hvbVozMlM3UG52eVdac3NMRXJlbVR4SWZQYlpzaW9fVG9rZW46U2k2dmJJNVJKb2RDR2l4cUxJNWNtZ2RwbnFoXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)

# 找一下

在这个文件里面找到了两个和登录传参的参数一样的两个地方

应该就是这里， 双击!

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=ZTVjZjE3OWI3ZGM0Y2Y3NjNjMTUyNzAyYzAwZWNlYTBfWnJUelFXQ1BkcHVBMGN1S0xEMHVRRkhSdmNxUklKcjdfVG9rZW46Wm95YmIwZlYyb3RYWEN4SVNpcmNtTzNsbnVnXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)

# 断一下

在这里截断 尝试登录发现停下来了

说明就是这里

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=NWIxNWI1MDUwZjFmZTAxMDExYThmZDhhZDJlMzVkOWFfdFhTSEh4MGNvdFZLUURFb3Z6SmhNbDFrdzNJVmtZRTVfVG9rZW46RkIxdGJkWjJYb0JJMWh4UWlCcWNHWGw1bkhjXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)

# 追一下

继续追进调用的函数

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=YTRmYTVhZTZkNzZkOWQ4M2E3ZGI4ODk4ZWJlMjM0MGNfNGs5RjN4eXVWSnR6MDU4Rk11dDNVbVJSOFh2MTdGeFBfVG9rZW46VDVpQmIyOTFXb0lETTd4QkxVQ2N3TmV6bkRnXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)

# 再断一下

Try 函数 ez！

到这里发现了 e 和 n 应该是 RSA 加密

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=ZmNmMzQzOTM1Mzk2MDM0Y2Q3MjYyM2M2ZDVkNTQ2MmJfMTNyU0ZKZVVUVkZqam00MjBMaU1reWpoR3Q4UVVnZnFfVG9rZW46TFludGJMTVQ0b05YOUx4c2hWZGMySDBCbkJlXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)

# 还可以拿到值

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=MGM5ODcxZDJjOThlY2M3NjY5OWQ0N2Y1OGQ0YWFkMzZfVU9KaWF0YWQ4WFVJbnU2YjBuZWdrUlZQdHZyUVhja1JfVG9rZW46S0Nla2IzUWFwb2h4aVF4REdObGNobTd2bmVkXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)

RSA 加密的核心是**公钥****（n, e）** 和**私钥****（n, d）**：

| 字段 | 含义（JS 逆向中常见叫法） | 作用 |
| --- | --- | --- |
| n | 模数（Modulus） | RSA 的核心大整数，公钥 / 私钥都依赖它，通常是几百位的十进制大数 |
| t（0-36） | 大概率是n的分段拆分值 | 前端为了传输 / 处理方便，会把超大的n拆成多个小段存储（比如按位数 / 长度拆分） |
| s:0 | 状态位（成功标识） | 表示参数生成 / 拆分成功 |
| t:37 | 分段总数 | 说明n被拆成了 37 段（0-36） |

这里的 n 被拆分了

# 转为十六进制还原加密逻辑

还原`n` + 转十六进制

`在控制台使用 this.n.toString(16)`和`this.e.toString(16)`，就是把 RSA 的`n`（模数）和`e`（公钥指数）从**十进制数转为十六进制字符串**

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=N2UyZTQwZjJmYzg1OGE4ZWM3Yzg4MzgwNDEzNzk4NjVfN2JNTGVGUWRHTFdSV0FtelhPcVp1em9KYjB0NGdoeDZfVG9rZW46TzNPdmJnRmlHb2xzNFV4MWN5bWNUYmhvbmdlXzE3NzM5MTc3OTg6MTc3MzkyMTM5OF9WNA)
