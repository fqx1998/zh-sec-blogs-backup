---
title: 利用SourceMap还原网站原始代码(前端)
author: gh0st
blog_name: Chen's Blog
blog_url: https://gh0st.cn/
source_url: https://gh0st.cn/archives/2020-01-08/2
published_at: '2020-01-08'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 利用SourceMap还原网站原始代码(前端)
summary: 利用SourceMap还原网站原始代码(前端)
license: 版权归原作者所有
content_hash: sha256:c888f3e7702fd5ebe49eb8c96f9dd534eaeda39160f9109e7a969999a9afeedf
---

> **原文标题**：利用SourceMap还原网站原始代码(前端)
> **作者 / 博客**：gh0st（[Chen's Blog](https://gh0st.cn/)）
> **原文链接**：<https://gh0st.cn/archives/2020-01-08/2>
> **发布日期**：2020-01-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

January 8, 2020

> **免责声明**
>  本文仅用于技术分享与学习交流，文中涉及的技术、工具及思路仅供安全研究与合法授权测试使用。
>  任何个人或组织不得将本文内容用于非法用途，因滥用本文信息所产生的一切后果由使用者自行承担，笔者不承担任何直接或间接责任。
>  如需转载或引用，请注明出处并保持文章完整性，未经许可不得用于商业用途。

# 利用SourceMap还原网站原始代码(前端)

作者：key

## 说明

现在越来越多网站使用前后端分离技术，利用Webpack技术将JS类拓展语言进行打包，当然很多都是配套使用，例如Vue（前端Javascript框架）+Webpack技术；

这种技术也在普及，并且转向常态化，对渗透测试人员来说极其不友好：

1.增加了前端代码阅读的时间（可读性很差） 2.由原因1间接造成了前端漏洞的审计困难性

但是也具备一定的好处：

1.采用这种模式，后端接口将完全暴露在JS文件中

除此之外，如果生成了Source Map文件可以利用该文件还原网站原始前端代码（关于技术名词的具体含义请自行查询百科）

主流浏览器都自带解析Source Map文件功能（开发者工具-Sources【火狐下是调试器】）：

![-w270](./images/01.webp)

展开可以看见具体文件和代码：

![-w267](./images/02.webp)

但是文件过多的情况下，单个查看繁琐，不便于搜索（浏览器的开发者工具支持全局文件搜索，但搜索速度较慢），使用`restore-source-tree`可以解决这一问题。

## restore-source-tree 安装

原作者的有BUG，使用国外友人修复后的版本：https://github.com/laysent/restore-source-tree，安装步骤如下：

```shell
git clone https://github.com/laysent/restore-source-tree
cd restore-source-tree
sudo npm install -g
```

## Source Map文件还原

在这类JS文件下通常会有一个注释：

![-w568](./images/03.webp)

![-w717](./images/04.webp)

map文件就是js文件所在目录下，拼接URL即可访问，将其下载下来：

`wget http://hostname/static/js/app.fedfe85b2fdd8cf29dc7.js.map`

`restore-source-tree`进行还原：

```shell
# -o 参数是指定输出目录，若不适用则为默认的output目录
restore-source-tree app.fedfe85b2fdd8cf29dc7.js.map
```

![-w611](./images/05.webp)

成功获得原代码：

![-w281](./images/06.webp)

# Reference

https://yukaii.tw/blog/2017/02/21/restore-source-code-from-sourcemap-file/
