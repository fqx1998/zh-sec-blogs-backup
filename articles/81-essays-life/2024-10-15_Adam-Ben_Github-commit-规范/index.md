---
title: Githubのcommit 规范
author: Adam Ben
blog_name: Adam8enの8log
blog_url: https://adamben.top/
source_url: https://adamben.top/posts/8d089fc2f201
published_at: '2024-10-15'
archived_at: '2027-01-02'
category: 81-essays-life
tags:
- 杂谈
summary: 简要的阐述了github中提交代码的格式规范
license: 版权归原作者所有
content_hash: sha256:f139e4136d89c3b821da466d7b7ad51aaaa7fbfdff50c5e07d427dd0eed83dfb
---

> **原文标题**：Githubのcommit 规范
> **作者 / 博客**：Adam Ben（[Adam8enの8log](https://adamben.top/)）
> **原文链接**：<https://adamben.top/posts/8d089fc2f201>
> **发布日期**：2024-10-15 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 本文转载于[Github提交规范 | WAHAHA’s blog (gngtwhh.space)](https://gngtwhh.space/20248befcc09ef89/)

## 为什么要规定提交规范

团队协作开发时，每个人提交都会编写自己的`commit message`。

如果不加以规范，最终项目就会杂乱不堪,难以管理。

一般的大厂，大型开源项目的`commit message`格式是非常一致的，便于管理，提高效率。

## Git提交规范

为了方便使用，我们避免了过于复杂的规定，格式较为简单且不限制中英文：

```bash
<type>(<scope>): <subject>
// 注意冒号 : 后有空格
// 如 feat(miniprogram): 增加了小程序模板消息相关功能
```

scope选填 表示commit的作用范围，如数据层、视图层，也可以是目录名称。
subject必填 用于对commit进行简短的描述。
type必填 表示提交类型，值有以下几种：

- feat - 新功能 feature
- fix - 修复 bug
- docs - 文档注释
- style - 代码格式(不影响代码运行的变动)
- refactor - 重构、优化(既不增加新功能，也不是修复bug)
- perf - 性能优化
- test - 增加测试
- chore - 构建过程或辅助工具的变动
- revert - 回退
- build - 打包

---

![4C04B4E3A66D79005E4BB402DFC0E397](https://adam8en-blog-image.oss-cn-guangzhou.aliyuncs.com/4C04B4E3A66D79005E4BB402DFC0E397.jpg?x-oss-process=style/blog)
