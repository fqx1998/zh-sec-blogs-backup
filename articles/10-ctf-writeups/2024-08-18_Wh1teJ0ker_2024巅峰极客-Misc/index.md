---
title: 2024巅峰极客-Misc
author: Wh1teJ0ker
blog_name: Wh1teJ0kerのBlog
blog_url: https://wh1tej0ker.github.io/
source_url: https://wh1tej0ker.github.io/post/2024-peak-geekmisc-1xtnfv.html
published_at: '2024-08-18'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Ladder@easy-病毒分析，但是脑洞（
license: 版权归原作者所有
content_hash: sha256:4e0256558dd15302b0f51b89c196238a927b387a18e4fd9445869f9757f8bff2
---

> **原文标题**：2024巅峰极客-Misc
> **作者 / 博客**：Wh1teJ0ker（[Wh1teJ0kerのBlog](https://wh1tej0ker.github.io/)）
> **原文链接**：<https://wh1tej0ker.github.io/post/2024-peak-geekmisc-1xtnfv.html>
> **发布日期**：2024-08-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

August 18, 2024 ·  ·

目录

# 2024巅峰极客-Misc

方案1：

部分说直接运行样本就会存在释放文件的操作，我这边尝试未果

方案2：

upx脱壳

​

![image](./images/01.webp)

​

然后foremost分离出来得到一张图片

​

![image](./images/02.webp)

​

LSB隐写

​

![image](./images/03.webp)

​

http://47.104.129.38/79407f2309b5763fbd0e33dc583c4262/default.a

下载样本

注意观察原始样本中存在大量yyttddd，这个就是密钥

异或出来即得样本

​

![image](./images/04.webp)

​

然后利用下面脚本进行提取的

<https://github.com/CaledoniaProject/pupyrat-config-decoder>

​

![image](./images/05.webp)

​

但是在安装好相对应的库后，发现如上报错

再询问以及查询源码后得知，其中存在一个反编译行为

​

![image](./images/06.webp)

​

但是实际上在tmp这个变量的时候就已经得到相关的结果了

​

![image](./images/07.webp)

​

注释后打印结果即可

​

![image](./images/08.webp)

​

```shell
{'launcher_args': ['--host', '60.177.118.44:3432', '-t', 'ssl']
```

最终flag为

```shell
flag{b57758d5acc923137eef453239ba685b}
```

‍

[2024车联网网络和数据安全CTF竞赛](https://wh1tej0ker.github.io/post/2024-internet-of-vehicles-network-and-data-security-ctf-competition-z1vpry3.html)
[Tryhackme-easy-Basic Pentesting](https://wh1tej0ker.github.io/post/tryhackmeeasybasic-pentesting-21olpr.html)
