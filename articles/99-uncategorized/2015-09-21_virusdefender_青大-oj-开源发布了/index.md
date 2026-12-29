---
title: 青大 oj 开源发布了
author: virusdefender
blog_name: virusdefender's blog
blog_url: https://strcpy.me/
source_url: https://strcpy.me/index.php/archives/475
published_at: '2015-09-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: '2015-09-21 链接: <https://qduoj.com> github: <https://github.com/QingdaoU/OnlineJudge> 三个小伙伴忙碌了一个多月，qduoj 终于是完成了第一个可以基本稳定运行的版本了，大功能没什么问题，但是需要迭代重构的还是不少。
  我们常用的 oj 是...'
license: 版权归原作者所有
content_hash: sha256:f886b2dcecb8e0321969cfd536d6266486664bfb1bf6436d5edc75c6b1030c55
---

> **原文标题**：青大 oj 开源发布了
> **作者 / 博客**：virusdefender（[virusdefender's blog](https://strcpy.me/)）
> **原文链接**：<https://strcpy.me/index.php/archives/475>
> **发布日期**：2015-09-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*2015-09-21*

链接: <https://qduoj.com>

github: <https://github.com/QingdaoU/OnlineJudge>

三个小伙伴忙碌了一个多月，qduoj 终于是完成了第一个可以基本稳定运行的版本了，大功能没什么问题，但是需要迭代重构的还是不少。

我们常用的 oj 是杭电的，但是有些不是很满意的地方。

首先是界面，国内的前辈 oj 除了 pat 、 codevs 等大多数都很丑很丑， 10 多年前的风格，可能因为 oj 就是 10 年前写的吧。

用起来也有些不是很方便的地方，比如提交题目要新开页面，要再选择题号，再手动刷新看结果。自己内部比赛有些规则也没办法去设置，自己没法去添加题目去查看测试用例等等。

同时，我们的定位不仅仅是 ACM 训练，还有学校平时教学的作业考试等也可以在上面进行。 老师作为普通管理员可以创建小组，相当于一个班级，内部举办比赛，创建修改题目，外人不可见，超级管理员才可以管理公开的题目和比赛。

后端涉及到的技术有 Python 、 Django 、 Docker 、 MySQL 、 Redis 、 Celery 等，后台的前端是一个 SPA 页面，使用 avalon js 。

---

[#其他](https://strcpy.me/tags/%E5%85%B6%E4%BB%96/)
|
微信打赏 |
转载必须注明原文链接

![微信打赏二维码](./images/01.webp)

## 欢迎评论

昵称

邮箱

评论内容

提交
