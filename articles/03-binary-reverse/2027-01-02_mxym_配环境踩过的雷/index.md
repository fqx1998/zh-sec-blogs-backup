---
title: 配环境踩过的雷
author: mxym
blog_name: mxymの小窝
blog_url: https://mxym.github.io/
source_url: https://mxym.github.io/posts/%E7%8E%AF%E5%A2%83%E8%B8%A9%E9%9B%B7
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 如题
license: 版权归原作者所有
content_hash: sha256:4f2e23074685af10ac366ef6638545d953e190039ee3ac6e8789ff5e05cf13ad
---

> **原文标题**：配环境踩过的雷
> **作者 / 博客**：mxym（[mxymの小窝](https://mxym.github.io/)）
> **原文链接**：<https://mxym.github.io/posts/%E7%8E%AF%E5%A2%83%E8%B8%A9%E9%9B%B7>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

292 字

1 分钟

配环境踩过的雷

1145-01-14

[未分类](/archive/?uncategorized=true)

[环境](/archive/?tag=%E7%8E%AF%E5%A2%83)

##

## Honor笔记本电脑

建议避雷，用着感觉很不爽（

## 随波逐流一把梭

如果你有幸使用honor电脑打ctf并需要使用随波逐流真是有福了（

需要把荣耀电脑管家卸载了才能用。。。

## ida

如果你的ida没有python.exe可能是因为你用的不是ida-pro。。

## ida-mcp

(图像语言)，否则下到的会是阉割版的（

![2d7f9bf9ccb7e8636e4782a939b55b29](./images/01.webp)

## jadx-mcp

codex配置jadx-mcp时不能和ida-pro-mcp一样，如这篇文章所述，在别的地方没什么问题就codex不行（

[codex 安装 JADX-AI-MCP 报错处理 - 开发调优 - LINUX DO](https://linux.do/t/topic/1508247)

需要这样

```
[mcp_servers.jadx-mcp]type = "steamable-http"startupTimeout = 30000toolTimeout = 300000url = "http://127.0.0.1:8651/mcp"
```

然后得手动启动

```
uv run .\jadx_mcp_server.py --http --port 8651 --jadx-port 8650
```

## opencode

登录openai时可能出问题报403

魔法的问题

如这篇文章所述[Windows 下 OpenCode使用 ChatGPT Pro/Plus 鉴权报错 403 的排查与解决_chatgpt 403-CSDN博客](https://blog.csdn.net/m0_63460124/article/details/157400240)

总结是看魔法端口改三个环境变量，我是手动改的，端口改魔法端口

```
$env:HTTPS_PROXY = "http://127.0.0.1:7890"$env:HTTP_PROXY  = "http://127.0.0.1:7890"$env:NO_PROXY    = "localhost,127.0.0.1,::1"
```

然后就可以登录了

## 博客

本地没问题push上去不行

图片斜杠可能打反了（

/ 是对的

配环境踩过的雷

<https://mxym.github.io/posts/环境踩雷/>

作者

mxym

发布时间

1145-01-14

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

[banai-re](/posts/aiban-re/)

© 2026 mxym. All Rights Reserved. /
[RSS](/rss.xml) /
[Sitemap](/sitemap-index.xml)
Powered by
[Astro](https://astro.build) &
[DearNikki](https://github.com/Rabbit0w0/dear-nikki) (a [Fuwari](https://github.com/saicaca/fuwari) fork)
