---
title: 补记域名解析配置
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/articles/%E8%A1%A5%E8%AE%B0%E5%9F%9F%E5%90%8D%E8%A7%A3%E6%9E%90%E9%85%8D%E7%BD%AE.html
published_at: '2026-10-08'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- DNS
- 服务器
- 笔记
summary: 之前买的域名，自己配置了一下往github pages上连接，只顾自己配置没有记笔记，今天记一下以防忘记。 购买域名 这个没啥说的。我在腾讯云上买的域名，自己找个心仪的后缀，想一个能用的名字就行。 DNS配置 准备工作 首先得知道自己github
  pages的域名。一般照网上教程配置好后都是*github用户名.git...
license: 版权归原作者所有
content_hash: sha256:486f035578930cc87290b720d70fc4b457bbc7c752cd20575462fd7d6fd1806b
---

> **原文标题**：补记域名解析配置
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/articles/%E8%A1%A5%E8%AE%B0%E5%9F%9F%E5%90%8D%E8%A7%A3%E6%9E%90%E9%85%8D%E7%BD%AE.html>
> **发布日期**：2026-10-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/10/8大约 1 分钟文章笔记服务器DNS

---

之前买的域名，自己配置了一下往github pages上连接，只顾自己配置没有记笔记，今天记一下以防忘记。

##

这个没啥说的。我在腾讯云上买的域名，自己找个心仪的后缀，想一个能用的名字就行。

##

###

首先得知道自己github pages的域名。一般照网上教程配置好后都是*github用户名.github.io*。

然后得知道github pages服务器的IP地址，一般网上都能查到。

```
185.199.110.153

185.199.109.153

185.199.111.153

185.199.108.153
```

现在我们的准备工作就做好了，可以开始配置了。

###

配置解析在云解析DNS页面里，进去就能找到自己买的域名。我们要做的就是配置一下解析记录即可。

只用配置两个：

| 主机记录 | 记录类型 | 线路类型 | 记录值 |
| --- | --- | --- | --- |
| www | CNAME | 默认 | [github用户名.github.io](http://xn--github-8h6jw94g4v9a.github.io). |
| @ | A | 默认 | 上面给出的4个ip任选其一即可 |

配置好后别忘了保存，完成后等一会就能用了。

##

在博客仓库的设置中找到pages选项，在Custom domain的框里填上你买的域名即可。

最近更新: 2026/10/8 09:05

贡献者: NAC_PROMIX
