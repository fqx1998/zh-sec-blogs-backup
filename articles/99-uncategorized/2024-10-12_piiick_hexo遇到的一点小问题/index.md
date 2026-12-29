---
title: hexo遇到的一点小问题
author: piiick
blog_name: piiick的博客
blog_url: https://piiick.github.io/
source_url: https://piiick.github.io/2024/10/13/hexo%E9%81%87%E5%88%B0%E7%9A%84%E5%B0%8F%E9%97%AE%E9%A2%98
published_at: '2024-10-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: '缘由太懒了好久没更新博客，刚好想更新一下就在部署时出现了问题，在找遍网络后，最后找到一个解决办法 摇：ssh: connect to host github.com port 22: Connection refused -
  知乎 (zhihu.com) 22端口超时，只能用443端口了 12345678910$ vi...'
license: 版权归原作者所有
content_hash: sha256:c3b0bb41739d617b42e0a8806f8350fc8fc9d6e237d871ff678bb9c7c8b6f9ab
---

> **原文标题**：hexo遇到的一点小问题
> **作者 / 博客**：piiick（[piiick的博客](https://piiick.github.io/)）
> **原文链接**：<https://piiick.github.io/2024/10/13/hexo%E9%81%87%E5%88%B0%E7%9A%84%E5%B0%8F%E9%97%AE%E9%A2%98>
> **发布日期**：2024-10-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

###

## 缘由

太懒了好久没更新博客，刚好想更新一下就在部署时出现了问题，在找遍网络后，最后找到一个解决办法

[摇：ssh: connect to host github.com port 22: Connection refused - 知乎 (zhihu.com)](https://zhuanlan.zhihu.com/p/521340971)

22端口超时，只能用443端口了

````bash
$ vim ~/.ssh/config
```
# Add section below to it
Host github.com
  Hostname ssh.github.com
  Port 443
```
$ ssh -T git@github.com
Hi xxxxx! You've successfully authenticated, but GitHub does not
provide shell access.
````

修改.ssh/中的config，如果没有新建一个即可。

完美解决！
