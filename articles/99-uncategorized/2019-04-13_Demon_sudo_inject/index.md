---
title: sudo_inject
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/sudo-inject.html
published_at: '2019-04-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- ATT&CK
- linux
summary: <https://github.com/nongiach/sudoinject> 1.sudo ls等于获取权限 2.sudo id 可以看到sudo等于获取root权限 3.sudo -i 等于获取root权限并以root权限使用shell登录
  4.作者在以上基础增加修改 进行sudo注入
license: 版权归原作者所有
content_hash: sha256:edb905ce548e080bc54ede012ed44bdce66d46719c05f593086237903600e30a
---

> **原文标题**：sudo_inject
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/sudo-inject.html>
> **发布日期**：2019-04-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/IMG_20190414_073022.jpg)

<https://github.com/nongiach/sudo_inject>

## 1.执行作者的exp

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1555198998849.jpg)

## 2.观察sudo的结构体

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1555200616310.jpg)

1.sudo ls等于获取权限
2.sudo id 可以看到sudo等于获取root权限

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1555200312715.jpg)

3.sudo -i 等于获取root权限并以root权限使用shell登录

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1555200580261.jpg)

4.作者在以上基础增加修改 进行sudo注入

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1555200349172.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1555200906444.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/8F38B224551D2A7C519AEC2328D365F0.jpg)
