---
title: AmiaaaZ's Site | CodeQL学习笔记
author: amiaaaz
blog_name: AmiaaaZ's Site
blog_url: https://amiaaaz.github.io/
source_url: https://amiaaaz.github.io/2023/07/23/codeql-study-notes
published_at: '2023-07-23'
archived_at: '2027-01-02'
category: 05-code-audit
tags:
- CodeQL
summary: 更新中，博客存在更新延迟 - 本体 Visual Studio Code安装CodeQL插件 <https://github.com/github/codeql/tags>下载规则库 - 创建项目 Github项目支持直接url导入，其它的也可以指定文件夹
  哈哈 忍不住开骂了，nmd傻逼vscode就是脑残。这个垃圾插...
license: 版权归原作者所有
content_hash: sha256:596a85da014e0b3f662ea03558f4125dcaa5736edcbdf26a3c536362b7c6ccf9
---

> **原文标题**：AmiaaaZ's Site | CodeQL学习笔记
> **作者 / 博客**：amiaaaz（[AmiaaaZ's Site](https://amiaaaz.github.io/)）
> **原文链接**：<https://amiaaaz.github.io/2023/07/23/codeql-study-notes>
> **发布日期**：2023-07-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*更新中，博客存在更新延迟

---

## 环境配置

- 本体

Visual Studio Code安装CodeQL插件

<https://github.com/github/codeql/tags>下载规则库

- 创建项目

Github项目支持直接url导入，其它的也可以指定文件夹

*哈哈 忍不住开骂了，nmd傻逼vscode就是脑残。这个垃圾插件做的，没有一次是导入一次数据库就可以成功的 一定要导入两次 然后工作区就会多两个文件夹，如果我删除一个 插件页面就会丢失数据库 还需要重新导入，我测死你的🐎

- 执行查询

运行`*.ql`文件时需要当前工作区里存在`qlpack.yml`文件，但那个语法我真的望而生畏（codeql你也司马了）我选择直接打开`codeql-codeql-cli-<version>/<language>/ql`目录，然后在test目录下默默写查询规则
