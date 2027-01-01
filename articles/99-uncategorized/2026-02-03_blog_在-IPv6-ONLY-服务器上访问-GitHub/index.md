---
title: 在 IPv6 ONLY 服务器上访问 GitHub
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/access-github-from-ipv6-only-server
published_at: '2026-02-03'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 许多仅提供 IPv6 网络的服务器（如 Hetzner ）在使用 GitHub 时会遇到问题，因为 GitHub 的核心服务目前仍未公开 IPv6 AAAA 记录。这会导致 IPv6-ONLY 环境无法直接 git clone、访问
  API 或下载 release 资源。本文介绍了一种非常简单的解决方案：通过在客户端...
license: 版权归原作者所有
content_hash: sha256:b77867ebd5bba4b60dfdfbdf2fd6bf86de1607d737dad72e239c96e6fb71fa84
---

> **原文标题**：在 IPv6 ONLY 服务器上访问 GitHub
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/access-github-from-ipv6-only-server>
> **发布日期**：2026-02-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

许多服务器提供商（例如 **Hetzner**）提供的低价服务器只提供 **IPv6 网络**，但遗憾的是 **GitHub** 目前仍然没有完全开放 IPv6 访问。

这就会带来一些小小的麻烦，比如：

1. IPv6 only 服务器无法直接 `git clone`
2. 无法访问 GitHub API
3. 无法下载 release 或 package

例如这样一条非常普通的命令：

```bash
git clone https://github.com/user/repo
```

在 **IPv6-ONLY** 环境下通常会直接失败。

那有没有什么简单一点的解决办法呢？

其实有的，只需要在 `hosts` 文件里加入几条记录就可以了咪

```bash
# 由双栈服务器转发
2a13:edc0:21:68b7:10e0:0:1000:2 github.com
2a13:edc0:21:68b7:10e0:0:1000:3 api.github.com
2a13:edc0:21:68b7:10e0:0:1000:4 codeload.github.com
2a13:edc0:21:68b7:10e0:0:1000:6 ghcr.io
2a13:edc0:21:68b7:10e0:0:1000:7 pkg.github.com npm.pkg.github.com maven.pkg.github.com nuget.pkg.github.com rubygems.pkg.github.com
2a13:edc0:21:68b7:10e0:0:1000:8 uploads.github.com

# GitHub 的 IPv6 地址（目前似乎不会出现在公共 DNS 解析结果中）
2606:50c0:8000::133 objects.githubusercontent.com www.objects.githubusercontent.com release-assets.githubusercontent.com gist.githubusercontent.com repository-images.githubusercontent.com camo.githubusercontent.com private-user-images.githubusercontent.com avatars0.githubusercontent.com avatars1.githubusercontent.com avatars2.githubusercontent.com avatars3.githubusercontent.com cloud.githubusercontent.com desktop.githubusercontent.com support.github.com
2606:50c0:8000::154 support-assets.githubassets.com github.githubassets.com opengraph.githubassets.com github-registry-files.githubusercontent.com github-cloud.githubusercontent.com
```

这样配置之后，就可以像平常一样使用 GitHub 啦~

服务器端使用 **Nginx stream 模块**进行 TCP 转发，配置文件如下咪：

```bash
stream {

    server {
        listen [2a13:edc0:21:68b7:10e0:0:1000:2]:22 fastopen=100 ipv6only=on;
        proxy_pass github.com:22;
    }

    server {
        listen [2a13:edc0:21:68b7:10e0:0:1000:2]:443 fastopen=100 ipv6only=on;
        proxy_pass github.com:443;
    }

    server {
        listen [2a13:edc0:21:68b7:10e0:0:1000:3]:443 fastopen=100 ipv6only=on;
        proxy_pass api.github.com:443;
    }

    server {
        listen [2a13:edc0:21:68b7:10e0:0:1000:4]:443 fastopen=100 ipv6only=on;
        proxy_pass codeload.github.com:443;
    }

    server {
        listen [2a13:edc0:21:68b7:10e0:0:1000:6]:443 fastopen=100 ipv6only=on;
        proxy_pass ghcr.io:443;
    }

    server {
        listen [2a13:edc0:21:68b7:10e0:0:1000:7]:443 fastopen=100 ipv6only=on;
        proxy_pass pkg.github.com:443;
    }

    server {
        listen [2a13:edc0:21:68b7:10e0:0:1000:8]:443 fastopen=100 ipv6only=on;
        proxy_pass uploads.github.com:443;
    }

}
```

另外一个好玩的地方是, GitHub 的部分基础设施其实已经支持 IPv6，比如：

- `objects.githubusercontent.com`
- `githubassets.com`

但核心服务仍然没有公开 AAAA 记录, 咱认为 GitHub 很可能已经在内部部署了 IPv6, 只是暂时没有正式发布到公共 DNS

这也意味着 **IPv6 支持可能随时上线**。等到 GitHub 正式提供 IPv6 时，这种小技巧大概也就不再需要啦 喵~

[参考来源](https://danwin1210.de/github-ipv6-proxy.php?lang=en)
