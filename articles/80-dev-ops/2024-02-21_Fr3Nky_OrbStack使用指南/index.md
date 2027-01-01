---
title: OrbStack使用指南
author: Fr3Nky
blog_name: Fr3Nky's Blog
blog_url: https://fr3nky.uk/
source_url: https://fr3nky.uk/2024/02/21/OrbStack
published_at: '2024-02-21'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 笔记
- 虚拟机
- OrbStack
summary: macOS的docker desktop太臃肿了，占地大而且小号资源多，最近发现一个软件叫OrbStack，轻量且资源占用少，还可以在mac上实现类似Windows中WSL的功能，十分强大，在此推荐
license: 版权归原作者所有
content_hash: sha256:656f84dfd5d8372ea2a6fd29fa1b2ac2d8025636e1d22f6a86a73ef44671a06b
---

> **原文标题**：OrbStack使用指南
> **作者 / 博客**：Fr3Nky（[Fr3Nky's Blog](https://fr3nky.uk/)）
> **原文链接**：<https://fr3nky.uk/2024/02/21/OrbStack>
> **发布日期**：2024-02-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

macOS的docker desktop太臃肿了，占地大而且小号资源多，最近发现一个软件叫OrbStack，轻量且资源占用少，还可以在mac上实现类似Windows中WSL的功能，十分强大，在此推荐

# 下载

安装包地址 <https://orbstack.dev/download>

或者brew一键安装

```
brew install orbstack
```

# 使用

进入linux虚拟机指令

```
orb #进入默认机器
orb -m [machine_name] #进入指定机器
```

OrbStack创建的linux机器都是轻量化的的，很少东西，要自己apt install

以kali的举例

```
kali@kali:~$ sudo apt update
kali@kali:~$
kali@kali:~$ sudo apt full-upgrade -y
kali@kali:~$
kali@kali:~$ sudo apt install -y kali-linux-default
kali@kali:~$
```

许可协议

本文采用 [署名-非商业性使用-相同方式共享 4.0 国际](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可协议，转载请注明出处。
