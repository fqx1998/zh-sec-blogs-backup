---
title: 关于我在hexo d部署新文章的时候出现的报错解决
author: Kwansh_RL
blog_name: Kwansh_RL's blog
blog_url: https://3a0.top/
source_url: https://3a0.top/p/%E5%85%B3%E4%BA%8E%E6%88%91%E5%9C%A8hexo-d%E9%83%A8%E7%BD%B2%E6%96%B0%E6%96%87%E7%AB%A0%E7%9A%84%E6%97%B6%E5%80%99%E5%87%BA%E7%8E%B0%E7%9A%84%E6%8A%A5%E9%94%99%E8%A7%A3%E5%86%B3
published_at: '2025-08-27'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Cyberspace Security
- CTF
- Web Security
- AI Security
- Penetration Testing
- Journal
- 生活
summary: 关于我在hexo -d更新文章的时候遇到的一些问题，网上查了几个方法发现并不管用，所以来记录一下自己是怎么修复的
license: 版权归原作者所有
content_hash: sha256:661e82cccdb8ce39ac17ec4b8dafb5385f03089529d7163f78f56494f2cd2275
---

> **原文标题**：关于我在hexo d部署新文章的时候出现的报错解决
> **作者 / 博客**：Kwansh_RL（[Kwansh_RL's blog](https://3a0.top/)）
> **原文链接**：<https://3a0.top/p/%E5%85%B3%E4%BA%8E%E6%88%91%E5%9C%A8hexo-d%E9%83%A8%E7%BD%B2%E6%96%B0%E6%96%87%E7%AB%A0%E7%9A%84%E6%97%B6%E5%80%99%E5%87%BA%E7%8E%B0%E7%9A%84%E6%8A%A5%E9%94%99%E8%A7%A3%E5%86%B3>
> **发布日期**：2025-08-27 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 起因

起因是煮波今天把Nodejs的vm沙箱逃逸这个坑填上之后，美滋滋准备更新一下

突然间pwn的一下，hexo d的时候出现了

```bash
FATAL Something's wrong. Maybe you can find the solution here: https://hexo.io/docs/troubleshooting.html
Error: Spawn failed
    at ChildProcess.<anonymous> (E:\blogs\myblog\node_modules\hexo-deployer-git\node_modules\hexo-util\lib\spawn.js:51:21)
    at ChildProcess.emit (node:events:519:28)
    at cp.emit (E:\blogs\myblog\node_modules\cross-spawn\lib\enoent.js:34:29)
    at ChildProcess._handle.onexit (node:internal/child_process:294:12)
```

随后就上网查了几种解决方法
[暴力型](https://plctey.github.io/2025/01/24/%E8%A7%A3%E5%86%B3%20Spawn%20failed%20%E9%97%AE%E9%A2%98%E7%9A%84%E4%B8%89%E7%A7%8D%E6%96%B9%E6%B3%95/)
[网络掉线+重装hexo-deployer-git](https://ti-fdgg.github.io/2025/02/04/SpawnFailed/#%E5%8F%82%E8%80%83%E5%86%85%E5%AE%B9)

然而并没有什么卵用

随后又去[官方文档](https://hexo.io/docs/troubleshooting.html)查了一圈,发现根本没有解决这种情况的方法

然后用ChatGPT给的几种方法自测了一下

1. 测试ssh的22端口

```bash
ssh -T git@github.com
```

如果成功的话会返回Hi &mldr;
但是我没成功
2. 测试github的443端口

```bash
ssh -T -p 443 git@ssh.github.com
```

发现这个是通过了
3. 测试https是否能通

```bash
git ls-remote https://github.com/你的用户名/你的仓库名.git
```

发现不通

那结果就很显然了，我在_comfig.yml中把deploy的方法改为了

```bash
deploy:
  type: git
  repo: ssh://git@ssh.github.com:443/你的用户名/你的仓库名.git
  branch: main
```

最后再来hexo三部曲，成功部署上去了

(不懂是不是网太差了，但是起码是解决了问题)

后续我应该还是会换hugo的，hexo的速度太慢了
