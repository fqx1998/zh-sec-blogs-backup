---
title: Linux应急响应
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/be58.html
published_at: '2019-04-11'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- Linux
- 应急响应
summary: 接到个单子，网站被挂博彩
license: 版权归原作者所有
content_hash: sha256:81f815231e9ad4e452f19dbc2953030bd7b365c272f3bf901097f1628d5e26c0
---

> **原文标题**：Linux应急响应
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/be58.html>
> **发布日期**：2019-04-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

接到个单子，网站被挂博彩

# 客户机器环境

- 服务器系统：CentOS 7
- 服务器管理面板：宝塔
- CMS：织梦CMS V57 SP2

# 过程

向客户了解情况后，登录了服务器进行检查，发现历史执行过的命令有些异常，系统帐号被添加了`admin`，用户组为`admin`，向客户确认后为客户所执行，帐号非客户所添加

![20190412235526](./images/01.webp)

![1555084740738](./images/02.webp)

# 网络检查

随后执行了`netstat -anutlp`对当前连接进行了检查，无异常，初步判定没有被留远控

![1555084845254](./images/03.webp)

# SSH检查

对`SSH配置文件`、`SSH应用程序`进行了检查，

`SSH`程序正常

![1555085209260](./images/04.webp)

`SSH配置文件`发现被设置了`ssh key`

![1555084968047](./images/05.webp)

![1555084989451](./images/06.webp)

# 文件检测&日志分析

## 文件检测

由于客户机器上运行着4个站点，所以`down`了相关网站文件和日志，网站文件使用D盾进行了扫描，发现其中2个`织梦CMS`站点都被传了`Shell`

![1555085421641](./images/07.webp)

shell路径

```
/m.xxx.com/anli/list_2.php
/m.xxx.com/data/enums/bodytypes.php
/m.xxx.com/data/module/moduleurllist.php
/m.xxx.com/images/js/ui.core.php
/m.xxx.com/include/ckeditor/plugins/iframe/images/indax.php
/m.xxx.com/install/config.cache.inc.php
/m.xxx.com/member/ajax_loginsta.php
/m.xxx.com/plus/arcmulti.php
/m.xxx.com/plus/img/face/list_2_2.php
/m.xxx.com/templets/default/style/touchslide.1.1.php
/m.xxx.com/tuiguang/18.html.php
/www.xxx.com/anli/list_1.php
/www.xxx.com/images/lurd/button_save.php
/www.xxx.com/include/dialog/img/picviewnone.php
/www.xxx.com/include/inc/funstring.php
/www.xxx.com/jianzhan/list_3.php
/www.xxx.com/jinfuzi-seo/css/menuold.php
/www.xxx.com/plus/img/channellist.php
/www.xxx.com/templets/default/images/banner_03.php
/www.xxx.com/tuiguang/2018/1205/19.php
```

其中一个shell

![1555085541989](./images/08.webp)

## 日志分析

使用`Apache Log Viewer`对日志进行分析，设置了`shell`文件正则后如下图

![1555085600301](./images/09.webp)

寻找第一次访问shell的IP

![1555085633502](./images/10.webp)

最终发现

![1555085667111](./images/11.webp)

`IP:117.95.26.92`为首次使用`网站后门`上传其他`shell`的IP

由于客户的站点是仿站，模板为网上下载，怀疑存在模板后门的情况，综合日志分析，确认为模板后门

![1555085822400](./images/12.webp)

# 处置与意见

1. 网站中的木马文件已经删除，根据访问日志确认是模板后门造成的此次事件。
2. 服务器异常账户已经删除，考虑到该异常账户多次成功登录到服务器，而且历史操作中有切换到root用户痕迹，怀疑服务器密码已经泄漏，已建议客户修改。
3. 数据库检查中发现[http://www.xxx.com](http://www.xxx.com/) 存在一个疑似后门的账户，用户名admin. 密码admin1.2.3.
4. 被篡改的首页已经恢复。

# 附：IOC

```
23.27.103.198
23.27.103.219
23.27.117.179
23.27.117.187
23.27.117.190
23.27.126.154
50.117.40.78
50.117.40.81
50.117.40.85
69.46.80.176
69.46.80.186
113.121.166.74
117.90.0.28
117.91.209.137
117.95.26.92
121.40.20.81
173.245.77.205
205.164.1.197
205.164.1.199
205.164.1.207
205.164.1.208
205.164.1.210
205.164.26.66
205.164.26.81
205.164.26.94
216.172.155.132
216.172.155.148
216.172.155.155
```
