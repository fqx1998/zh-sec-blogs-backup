---
title: 记一次文件上传
author: baozongwi
blog_name: baozongwi's blog
blog_url: https://baozongwi.xyz/
source_url: https://baozongwi.xyz/p/file-upload-case-study
published_at: '2024-09-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 0x01 前言 之前一般遇到的文件上传，仅仅考虑header等操作就可以了，但是前几天却遇到了一个与流量包相关联的，那么，让我想起了墨者杯，顺便也来记录一下
license: 版权归原作者所有
content_hash: sha256:50afc56414f751dad6591dfe46625fced5079de85905ce73f31e261fb22b3f27
---

> **原文标题**：记一次文件上传
> **作者 / 博客**：baozongwi（[baozongwi's blog](https://baozongwi.xyz/)）
> **原文链接**：<https://baozongwi.xyz/p/file-upload-case-study>
> **发布日期**：2024-09-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 0x01 前言

之前一般遇到的文件上传，仅仅考虑header等操作就可以了，但是前几天却遇到了一个与流量包相关联的，那么，让我想起了墨者杯，顺便也来记录一下

# 0x02 question

这道题目，是和一个师傅交流之后(由于没有电脑)，由那位师傅打通

## whereisfilepath

既然是文件上传而且给了流量包，我们先看看流量包，

![image](./images/01.webp)

貌似是没有发现什么,跟踪一下，

```
http.request.method == "POST"
```

文件上传是`POST`发包，这个众所周知吧

![image](./images/02.webp)

发现确实是有可疑流量包

跟进TCP流量

![image](./images/03.webp)

很明显看到了确实是进行了文件的上传，红色为发，蓝色为回，之前有道流量题(~~我还是了解的~~),但是这个路径如果用`url`的话怎么弄呢

算了先上传，由流量包找到了可上传路径这里我们打一个哥斯拉`jsp`进去

![image](./images/04.webp)

可以看到路径是在`webapps`下面

直接连接就可以了

```
http://eci-2zedu7d3qqdb8rieq7xc.cloudeci1.ichunqiu.com:8080/202409/shell.jsp

password:pass
```

然后`RCE`即可拿到`flag`

# 0x03 小结

在正常路径下拿不到文件成功上传，看看给的流量包进行追踪或许更有收获
