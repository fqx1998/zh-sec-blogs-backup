---
title: 开源的 OnlineJudge
author: virusdefender
blog_name: virusdefender's blog
blog_url: https://strcpy.me/
source_url: https://strcpy.me/index.php/archives/657
published_at: '2016-02-04'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 2016-02-04 qduoj 是 青岛大学开源的一个 OnlineJudge，GitHub 地址 <https://github.com/QingdaoU/OnlineJudge> acmer 常用的 oj 是 hduoj
  、 poj 等等，但是有些不是很满意的地方。 首先是界面，国内的前辈 oj 大多数都很丑很丑...
license: 版权归原作者所有
content_hash: sha256:44578989d53d6c6026b04c281eff5d78e54eca6fb4bcc04ab90157b10158658f
---

> **原文标题**：开源的 OnlineJudge
> **作者 / 博客**：virusdefender（[virusdefender's blog](https://strcpy.me/)）
> **原文链接**：<https://strcpy.me/index.php/archives/657>
> **发布日期**：2016-02-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*2016-02-04*

qduoj 是 青岛大学开源的一个 OnlineJudge，GitHub 地址 <https://github.com/QingdaoU/OnlineJudge>

acmer 常用的 oj 是 hduoj 、 poj 等等，但是有些不是很满意的地方。

首先是界面，国内的前辈 oj 大多数都很丑很丑， 10 多年前的风格，可能因为 oj 就是 10 多年前写的吧。

用起来也有些不是很方便的地方，比如提交题目要新开页面，要再选择题号，再手动刷新看结果。自己内部比赛有些规则也没办法去设置，自己没法去添加题目去查看测试用例等等。

当然，qduoj 的定位不仅仅是 ACM 训练，还有学校平时教学的作业考试等也可以在上面进行。 老师作为普通管理员可以创建小组，相当于一个班级，内部举办比赛，创建修改题目，外人不可见，超级管理员才可以管理公开的题目和比赛。

oj 后端涉及到的技术有 Python 、 Django 、 Docker 、 MySQL 、 Redis 、 Celery 等，后台的前端是一个 SPA 页面，使用 avalon js 。

欢迎感兴趣的小伙伴搭建试用~

---

## 评论区

- @Acmer_ly 2019-12-31

  请问博主，本人想做一个OJ，不是引用开源的OJ，就是自己写一个OJ，如果博主有时间，能否告知一下，需要哪些技术呢，从底层沙箱到前端。小白非常感谢！
- @小迷妹 2020-3-14

  大神，我是冲着你的OJ文档看到的~ ~ ~

---

---

[#其他](https://strcpy.me/tags/%E5%85%B6%E4%BB%96/)
|
微信打赏 |
转载必须注明原文链接

![微信打赏二维码](./images/01.webp)

## 评论区

**小迷妹**

2020-04-14 17:48:51

大神，我是冲着你的OJ文档看到的~ ~ ~

昵称

邮箱

评论内容

提交
