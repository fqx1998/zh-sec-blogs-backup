---
title: Windows信息收集
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/11/24/windows-xin-xi-shou-ji
published_at: '2026-11-24'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: Windows信息收集 不 管 是 在 外 网 中 还 是 在 内 网 中 ， …
license: 版权归原作者所有
content_hash: sha256:1eb3b67d294a10d170cd98d91452cfc639d84297088a436acea8f718c523417e
---

> **原文标题**：Windows信息收集
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/11/24/windows-xin-xi-shou-ji>
> **发布日期**：2026-11-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年11月24日2026年11月24日[工具与笔记](https://grrchmy.cn/category/%e5%b7%a5%e5%85%b7%e4%b8%8e%e7%ac%94%e8%ae%b0/)

# Windows信息收集

不 管 是 在 外 网 中 还 是 在 内 网 中 ， 信 息 收 集 都 是 重 要 的 第 一 步 。 对 于 内 网 中 的 一 台 机 器 ， 其 所 处 内 网 的 结 构 是 什 么 样 的 、 其 角 色 是 什 么 、 使 用 这 台 机 器 的 人 的 角 色 是 什 么 ， 以 及 这 台 机 器 上 安 装 了 什 么 杀 毒 软 件 、 这 台 机 器 是 通 过 什 么 方 式 上 网 的 、 这 台 机 器 是 笔 记 本 电 脑 还 是 台 式 机 等 问 题 ， 都 需 要 通 过 信 息 收 集 来 解 答

## 查询网络配置信息

```bash
ipconfig /all
```

![image-20261121173645046](./images/02.webp)

## 查询操作系统及其软件的信息

```bash
systeminfo
systeminfo | findstr /B /C:"OS Name" /C:"OS Version"
```

![image-20261121174038143](./images/03.webp)

## 查看系统体系结构

```bash
echo %PROCESSOR_ARCHITECTURE%
```

![image-20261121174712473](./images/04.webp)

## 查看软件安装的版本路径

```bash
wmic product get name,version # 新版本cmd powershell已经删除
Get-CimInstance Win32_Product | Select-Object Name,Version
```

![image-20261121175320414](./images/05.webp)

## 查看系统进程

```bash
tasklist
```

![image-20261121175349658](./images/06.webp)

![image-20261121175407633](./images/07.webp)

## 查看程序启动信息

```bash
wmic startup get command,caption #新windows无效
Get-CimInstance Win32_StartupCommand | Select-Object Caption,Command
```

![image-20261121175607595](./images/08.webp)

## 查看计划任务

```bash
schtasks /query /fo LIST /v
```

![image-20261121175955209](./images/09.webp)

## 查看主机开机时间

```bash
net statistics workstation
```

![image-20261121180117584](./images/10.webp)

## 查询用户列表

```bash
net user
```

![image-20261121180202196](./images/11.webp)

执行下面命令可以获得admin权限：

```bash
net localgroup adminstrators
```

![image-20261121180451130](./images/12.webp)

[Windows信息收集](https://grrchmy.cn/2026/11/24/windows-xin-xi-shou-ji/)
<https://grrchmy.cn/2026/11/24/windows-xin-xi-shou-ji/>

作者
:   清屿

发布于
:   2026年11月24日

更新于
:   2026年11月24日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际
