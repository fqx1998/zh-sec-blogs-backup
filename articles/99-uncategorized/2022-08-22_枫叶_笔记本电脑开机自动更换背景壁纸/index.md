---
title: 笔记本电脑开机自动更换背景壁纸
author: 枫叶
blog_name: 枫叶
blog_url: https://blog.aqcoder.cn/
source_url: https://blog.aqcoder.cn/posts/e22f
published_at: '2022-08-22'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 必应壁纸
summary: 必应搜索每日都会有一张精美的图片，我们可以每次开机设置最新壁纸到电脑背景。
license: 版权归原作者所有
content_hash: sha256:ad523780ceca6b8956fdd86672718ae183b47137e159b7a46aee09da77a875a4
---

> **原文标题**：笔记本电脑开机自动更换背景壁纸
> **作者 / 博客**：枫叶（[枫叶](https://blog.aqcoder.cn/)）
> **原文链接**：<https://blog.aqcoder.cn/posts/e22f>
> **发布日期**：2022-08-22 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

​ 必应搜索每日都会有一张精美的图片，我们可以每次开机设置最新壁纸到电脑背景

## 前提

​ 1、需拥有python环境

​ 2、需要在有网络环境下运行

​ 3、最好先单独执行set_today_background.py，执行错误则需要pip安装以上导入的包

## 使用说明

1、克隆项目

```yml
git clone git@github.com:flow2000/set-today-background.git
```

2、编辑set_today_background.py的root_path路径，编辑start.bat中path路径（python安装路径）和python文件路径

3、将set_today_background.py放入图片文件中，start.bat放入C:\ProgramData\Microsoft\Windows\Start Menu\Programs\StartUp，开机重启验证即可

至此已实现客户端开机自动下载壁纸并设置电脑背景的需求（有网的情况下）。

## 常见问题

1、本程序有一个缺陷：当开机后没有联网运行set_today_background.py会导致下载壁纸失败。可以在start.bat中set path=xxx前加入：

```bat
timeout 60
```

60是秒数，start.bat内已加入timeout 3，可自行设置时长，限定时间内自行连上网即可

可设置计划任务到0点00分执行该脚本，具体操作可百度查看
