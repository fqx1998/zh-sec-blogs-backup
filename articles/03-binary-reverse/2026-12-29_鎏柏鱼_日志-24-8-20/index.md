---
title: 日志 24-8-20
author: 鎏柏鱼
blog_name: C_LBY's BLOG
blog_url: https://c-lby.top/
source_url: https://c-lby.top/2024/diary/24-8-20
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: bat命令的安装与使用（batcat）支持语法高亮，相当于升级版的cat命令，可以自定义高亮主题。 linux kernel题目中的cpio文件是一种备份文件，解压流程如下： 123456c_lby@laptop:/core$
  lscore.cpioc_lby@laptop:/core$ mv core.cpio co...
license: 版权归原作者所有
content_hash: sha256:94787a5e7ccfc43905e545e773df8427efa3c4de6c958d36eaf18d6f7cf00878
---

> **原文标题**：日志 24-8-20
> **作者 / 博客**：鎏柏鱼（[C_LBY's BLOG](https://c-lby.top/)）
> **原文链接**：<https://c-lby.top/2024/diary/24-8-20>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[bat命令的安装与使用（batcat）](https://www.cnblogs.com/zhuminghui/p/16396100.html)支持语法高亮，相当于升级版的cat命令，可以自定义高亮主题。

linux kernel题目中的cpio文件是一种备份文件，解压流程如下：

```shell
c_lby@laptop:/core$ ls
core.cpio
c_lby@laptop:/core$ mv core.cpio core.cpio.gz
c_lby@laptop:/core$ gunzip core.cpio.gz
c_lby@laptop:/core$ cpio -idm < core.cpio
104379 blocks
```

感觉今天唯一学会的就是如何使用宝塔搭建站点，虚拟机里搭建环境的话，一般域名就设置成虚拟机的内网IP就行。记得要设置默认页面。如果是MVC模式的框架，一般就一个像index.php这样的入口文件，就设置一个就行。然后数据库的设置，一定要设置好密码用户名和数据库名，一定要和站点配置对得上，不然会报错。

本博客采用 [知识共享署名-非商业性使用-相同方式共享 4.0
国际许可协议(CC BY-NC-SA 4.0) 发布.](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh)
因本人技术水平和知识面有限, 内容如有纰漏或者需要修正的地方, 欢迎大家指正。转载请注明来自[C_LBY's blog](https://c-lby.github.io)！
