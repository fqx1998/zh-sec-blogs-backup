---
title: Linux Shell 设置 Proxy
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/f44c3b52
published_at: '2018-09-10'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Git
- Shell
- Proxy
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍 Linux Shell 设置代理的方法，包括 Git 命令代理配置（含 Windows 下 Clash 代理 Github 方式）、终端环境变量代理设置及相关测试与配置命令。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:a5a2a425313ad997399283cc8cd636c59a7f4255bfecc972ae3f5956cb7496b3
---

> **原文标题**：Linux Shell 设置 Proxy
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/f44c3b52>
> **发布日期**：2018-09-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一、Git Proxy

如果不需要终端下全局代理，仅仅只是代理 Git 相关的命令，则有一个简单的方案：

```sh
git config --global http.proxy 'socks5://127.0.0.1:1080'
git config --global https.proxy 'socks5://127.0.0.1:1080'
```

更新：Windwos 下使用 Clash 代理 Github：

```sh
git config --global http.https://github.com.proxy socks5://127.0.0.1:7890
```

使用 hosts 解析方式反而影响了正常的访问，[GitHub520](https://github.com/521xueweihan/GitHub520) 这个项目实际体验上带来了负面影响，按照 [#53](https://github.com/521xueweihan/GitHub520/issues/53) 的说明，运营商采用了随机丢包方式，也就是温水煮🐸，这样子如果只是使用修改 hosts 文件可能会更容易出现链接失败。

## 二、Terminal Proxy

需要修改终端（Shell）的环境变量，修改（相应的）文件并追加以下内容：

```sh
export http_proxy=socks5://127.0.0.1:1080
export https_proxy=socks5://127.0.0.1:1080
# 注意：wget 不支持的协议类型 “socks5”
# bashrc or zshrc
```

然后接下来只需要使其生效即可：

```sh
source ~/.bashrc # 或者 .zshrc
```

可以使用 curl 命令进行测试：`curl ip.cn`

## 三、Other

```sh
git config --global user.name "xxxx"
git config --global user.email "xxxx@xxx.com"
ssh-keygen -t rsa -C "xxxx@xxx.com"
ssh git@github.com
```
