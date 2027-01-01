---
title: 让终端走代理的方法
author: vuln
blog_name: Ca1s1'Blog
blog_url: https://vuln.top/
source_url: https://vuln.top/posts/%E8%AE%A9%E7%BB%88%E7%AB%AF%E8%B5%B0%E4%BB%A3%E7%90%86%E7%9A%84%E6%96%B9%E6%B3%95
published_at: '2019-02-21'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 终端
summary: 把代理服务器地址写入shell配置文件.bashrc或者.zshrc 直接在.bashrc或者.zshrc添加下面内容 1.export http_proxy="http://localhost:port" 2.export
  https_proxy="http://localhost:port" 以使用shadowso...
license: 版权归原作者所有
content_hash: sha256:7b4edbfdd7538841a4f22fd70f99032ffb26bb2f17b9d0c019eb883714538498
---

> **原文标题**：让终端走代理的方法
> **作者 / 博客**：vuln（[Ca1s1'Blog](https://vuln.top/)）
> **原文链接**：<https://vuln.top/posts/%E8%AE%A9%E7%BB%88%E7%AB%AF%E8%B5%B0%E4%BB%A3%E7%90%86%E7%9A%84%E6%96%B9%E6%B3%95>
> **发布日期**：2019-02-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

把代理服务器地址写入shell配置文件.bashrc或者.zshrc

直接在.bashrc或者.zshrc添加下面内容

```
1.export http_proxy="http://localhost:port"
2.export https_proxy="http://localhost:port"
```

以使用shadowsocks代理为例，ss的代理端口为1080,那么应该设置为

```
1.export http_proxy="socks5://127.0.0.1:1080"
2.export https_proxy="socks5://127.0.0.1:1080"
```

或者直接设置ALL_PROXY

```
1.export ALL_PROXY=socks5://127.0.0.1:1080
```

localhost就是一个域名，域名默认指向 127.0.0.1，两者是一样的。

然后ESC后:wq保存文件，接着在终端中执行

```
source ~/.bashrc
```

或者退出当前终端再起一个终端。 这个办法的好处是把代理服务器永久保存了，下次就可以直接用了。

或者通过设置alias简写来简化操作，每次要用的时候输入setproxy，不用了就unsetproxy。

```
1.alias setproxy="export ALL_PROXY=socks5://127.0.0.1:1080"
2.alias unsetproxy="unset ALL_PROXY"
3.alias ip="curl -i http://ip.cn"
```
