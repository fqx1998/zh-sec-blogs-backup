---
title: 绕过CDN寻找真实IP常用方法
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/01/%E7%BB%95%E8%BF%87CDN%E5%AF%BB%E6%89%BE%E7%9C%9F%E5%AE%9EIP%E5%B8%B8%E7%94%A8%E6%96%B9%E6%B3%95
published_at: '2024-01-01'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 渗透测试
summary: 绕过CDN寻找真实IP常用方法 通过目标网站用户注册或RSS订阅，查看邮件、寻找邮件头中邮件服务器域名IP。 扫描网站测试文件，如phpinfo、test 分站可能没有挂CDN，ping二级域名获分站IP，可能分站和主站不是同一个IP但在同一个C段。
  国内CDN只对国内用户访问加速，国外CDN不一定，通过国外在线代理网...
license: 版权归原作者所有
content_hash: sha256:31c85edb6c5adcbc66602f49cd0839307f82d22b36b9ba4aea901b34b386bb79
---

> **原文标题**：绕过CDN寻找真实IP常用方法
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/01/%E7%BB%95%E8%BF%87CDN%E5%AF%BB%E6%89%BE%E7%9C%9F%E5%AE%9EIP%E5%B8%B8%E7%94%A8%E6%96%B9%E6%B3%95>
> **发布日期**：2024-01-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

1. 通过目标网站用户注册或RSS订阅，查看邮件、寻找邮件头中邮件服务器域名IP。
2. 扫描网站测试文件，如phpinfo、test
3. 分站可能没有挂CDN，ping二级域名获分站IP，可能分站和主站不是同一个IP但在同一个C段。
4. 国内CDN只对国内用户访问加速，国外CDN不一定，通过国外在线代理网站App Synthetic Monitor访问。
5. 目标很久以前可能没有用过CDN，通过NETCRAFT观察域名IP历史记录。
6. 如果网站有自己的APP，Fiddler或bp抓包。
7. 尝试通过CloudFlareWatch对客户网站进行真实IP查询。
