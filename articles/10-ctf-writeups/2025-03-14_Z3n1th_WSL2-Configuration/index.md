---
title: WSL2 Configuration
author: Z3n1th
blog_name: Z3n1th Blog
blog_url: https://z3n1th1.com/
source_url: https://z3n1th1.com/2025/03/wsl2-configuration
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Miscellaneous
summary: 没想到啊没想到,CISCN前捣鼓WSL2
license: 版权归原作者所有
content_hash: sha256:d51e22a80f2444ab13af410c7969d0ebcf0d6fda4dff89f938a55b54e48fef5d
---

> **原文标题**：WSL2 Configuration
> **作者 / 博客**：Z3n1th（[Z3n1th Blog](https://z3n1th1.com/)）
> **原文链接**：<https://z3n1th1.com/2025/03/wsl2-configuration>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

没想到啊没想到,CISCN前捣鼓WSL2

本文参考此文并感谢 [KengWang](https://github.com/kengwang) 师傅的指点

<https://c3ngh.top/post/WSL/>

## Enable Windows Functions

Windows键全局搜索"启用或关闭Windows功能",有的可能会没有翻译成中文,记得仔细对照,然后根据要求重新启动Windows系统

![image.png](./images/01.webp)

## Download WSL2

打开Windows PowerShell(管理员)然后输入一下命令后系统会自动安装不带任何发行版的Linux虚拟机

```powershell
wsl --install --no-distribution
wsl -v #查看WSL版本
wsl --install Ubuntu-22.04
```

也可以 MicroSoft Store 安装,但是我们这里要解除 UWP(即能无痛快速打开 MS Store),这里我直接用 Clash Verge 的新版本功能的 UWP Tool(没有的话可以自己用 fiddler),这里我选的 Exampt All 然后 Save 就行

![image.png](./images/02.webp)

然后装完之后就是简单输入用户名和密码,如果遇到以下报错的话我们可以在 WSL Setting 打开然后把网络换成 Mirrored 模式然后 `wsl --shutdown` 然后重启就行(因为默认 NAT 然后和本机 Clash 的 127.0.0.1 的地址会冲突)

```
wsl：检测到localhost代理配置，但未镜像到WSL。NAT模式下的WSL不支持localhost代理。
```

## Change Source

```bash
sudo su
bash <(curl -sSL https://linuxmirrors.cn/main.sh)
```

**Tips**

如果是用 docker desktop 和 docker compose 的话因为 docker compose 不大会走代理,所以每次新终端前先跑一下 Clash Verge 的复制环境变量一下
