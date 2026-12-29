---
title: 解决 After Effects 软件非正版弹窗问题
author: zeroqing
blog_name: ZeroQing's blog
blog_url: https://www.zeroqing.com/
source_url: https://www.zeroqing.com/?p=162
published_at: '2025-03-26'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Adobe
- 代理
- 工具问题
- 弹窗
- 疑难杂症
- 网络问题
summary: 前言：请支持正版！！！！ 本文章仅以解决问题，分享解决思路为主，不提倡使用盗版软件！！！如需使用，请购买正版！…
license: 版权归原作者所有
content_hash: sha256:973ec0732e683522f14290ed7688815701a7c242bc3551fcc442d11987c39089
---

> **原文标题**：解决 After Effects 软件非正版弹窗问题
> **作者 / 博客**：zeroqing（[ZeroQing's blog](https://www.zeroqing.com/)）
> **原文链接**：<https://www.zeroqing.com/?p=162>
> **发布日期**：2025-03-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言：请支持正版！！！！

> 本文章仅以解决问题，分享解决思路为主，不提倡使用盗版软件！！！
> 如需使用，请购买正版！

## 教程适用范围

1.为Windows系统用户（Mac系统尚不清楚）

2.在使用代理软件/加速器的时候同时使用 Adobe After Effects 软件

3.没有安装/修改 过Windows/三方防火墙

## 弹窗问题原因分析

After Effects 软件会出现非正版提示弹窗的原因：

1.使用的软件为盗版软件

2.使用了代理工具/加速器

3.修改了Windows防火墙的配置或使用了三方杀毒软件等的防火墙

## 弹窗问题解决方法

现在国内的网站关于解决After Effects的非正版报错的教程全是使用windows自带的防火墙，添加Adobe系的禁止访问规则。

**但****如果你使用了代理工具/三方加速器等，这个办法会失效**（因为不走Windows那边的流量）

这个时候我们就需要在我们的代理/加速器中添加相应的规则去阻止Adobe系列软件连接服务器

这里以某代理软件为例：请按照如下目录寻找

软件左侧栏Settings–>Profiles–>Paser–>edit 输入以下代码

```
parsers: # array
  - url: 你的订阅链接
    yaml:
      prepend-rules:
        - PROCESS-NAME,AfterFX.exe.exe,REJECT
        - DOMAIN-KEYWORD,adobe,REJECT
        - DOMAIN-KEYWORD,Adobe,REJECT
```

其他Adobe软件 其他代理工具/加速器等自行参照上文描述进行修改

这时我们已经完成了网络屏蔽，重启代理软件和Adobe后发现已经没有非正版提示了。

大功告成！！！

## 声明

文章内容部分参考自网络 ，相关链接：

<https://blog.csdn.net/S1even_2hang/article/details/132163565>
