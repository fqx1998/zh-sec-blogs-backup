---
title: Linux中的open命令
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2020/02/23/Linux%E4%B8%AD%E7%9A%84open%E5%91%BD%E4%BB%A4
published_at: '2020-02-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
summary: Linux中的open命令在macOS中常用open 命令，在终端直接用系统默认的应用程序打开相关文件，从而实现一个简单的，终端到可视化界面的切换。在Linux中其实也有类似的命令，为xdg-open。使用方式和功能与macOS中类似。
  主要功能 打开文件 1$ xdg-open ./xxx 打开文件夹 1$ xdg-...
license: 版权归原作者所有
content_hash: sha256:f1a3158f0d36186fa2ec965348b0a59af5f2be2a6a2adbfdaf242ceef0da8f95
---

> **原文标题**：Linux中的open命令
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2020/02/23/Linux%E4%B8%AD%E7%9A%84open%E5%91%BD%E4%BB%A4>
> **发布日期**：2020-02-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在macOS中常用`open` 命令，在终端直接用系统默认的应用程序打开相关文件，从而实现一个简单的，终端到可视化界面的切换。在Linux中其实也有类似的命令，为`xdg-open`。使用方式和功能与macOS中类似。

## 主要功能

- 打开文件

  ```bash
  $ xdg-open ./xxx
  ```
- 打开文件夹

  ```bash
  $ xdg-open .
  ```
- 打开URL（使用系统默认的应用软件打开，比如Firfox）

  ```bash
  $ xdg-open www.bing.com
  ```
- SFPT连接远程服务器

  ```bash
  $ open ssh://[email protected]
  ```

  注：SFTP 是一个独立的 SSH 封装协议包，通过安全连接，同FTP类似的方式工作。

## 添加别名

`xdg-open`这个命令打起来比较费力，我们可以直接在终端配置文件中给它添加别名为`open`或者其它你觉得适合的。具体修改的配置文件要根据你使用的终端工具而定。例如`.bashrc`文件。

```bash
$ vim .bashrc
  ...
  # 添加下面一行到文件中任意位置，推荐在文件的头尾
  alias 'open'='xdg-open'
```
