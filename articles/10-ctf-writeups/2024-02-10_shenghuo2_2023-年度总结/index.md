---
title: 2023 年度总结
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/2023-%E5%B9%B4%E5%BA%A6%E6%80%BB%E7%BB%93
published_at: '2024-02-10'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- wp
- Life
- Skills
summary: Intro 趁大年初一有空，写了一下年度总结 顺便推荐一下今年的拜年纪，还不错
license: 版权归原作者所有
content_hash: sha256:44c6d5a1a2f938433cbc0a7b5cfe514aeaa8777ffc38dda80ab743ac8ac05920
---

> **原文标题**：2023 年度总结
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/2023-%E5%B9%B4%E5%BA%A6%E6%80%BB%E7%BB%93>
> **发布日期**：2024-02-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2025-01-31，文中内容可能已过时。

Intro

> 趁大年初一有空，写了一下年度总结
>
> 顺便推荐一下今年的[拜年纪](https://www.bilibili.com/festival/bnj2024)，还不错

2024拜年纪(点我展开)

> 我的年度歌单

## Service & Software

### E5 Developer Subscription

在4月的时候，发生了 [Microsoft 365 E5 开发人员订阅大面积封号](https://www.google.com/search?q=e5+%E5%A4%A7%E9%9D%A2%E7%A7%AF%E5%B0%81%E5%8F%B7) 事件

我用了两年不到的E5账号被续期失败了

![image-20240210031200856](./images/01.webp)

不过也没有什么重要的服务，主要就是

1. 白嫖E5 365的office全家桶
2. 每个账号5T上限的OneDrive云盘，配合某些服务挂载成为私人网盘，用于分享一些材料[1](#fn:1)
3. outlook企业邮，托管我的`shenghuo2.cn`的域名邮箱

### E-Mail

由于e5过期

在年末(2024.2)终于转战了[Migadu](https://www.migadu.com/)，将我的域名邮箱托管到此处

顺便申请了学生优惠，50% off

至少在 <https://www.mail-tester.com/> 上的打分比QQ邮箱高

欢迎通过 [study@shenghuo2.cn](mailto:study@shenghuo2.cn) 联系我

#### SMTP

为了验证SHCTF的邮箱有效性，启用邮箱验证来进行账号验证

我选择了阿里云作为SMTP服务的提供商，价格真的非常低[2](#fn:2)

我总计发了两千多条邮件，

### SSH Client

4月份，选择了[WindTerm](https://github.com/kingToolbox/WindTerm)作为新的SSH Client

主要是开源免费和SFTP目录自动跟随终端

以及多终端管理方便

在用了接近一年后，为了使用带有U2F的安全密钥进行认证(提高安全性)

> U2F/FIDO are open standards for inexpensive two-factor
> authentication hardware that are widely used for website
> authentication. In OpenSSH FIDO devices are supported by new public
> key types “ecdsa-sk” and “ed25519-sk”, along with corresponding
> certificate types.

我将ssh key换成了 `ecdsa-sk` [3](#fn:3)

但是`WindTerm`并没有对于U2F硬件的支持接口

经过一番寻找又转到了[Termius](https://www.termius.com/)作为备用方案，

![GIF 2024-2-10 18-28-21](./images/02.webp)

但并没有完全弃用WindTerm，因为SFTP界面用着没有那么顺手

### Password Manager

由于注册的平台实在是太多，密码难以记住

为了移动端和PC端的跨平台密码同步，选择使用第三方密码管理器

在多家密码管理器中，最终由于价格和自由度选择了

[bitWarden](https://bitwarden.com/)和[vaultwarden(非官方服务端)](https://github.com/dani-garcia/vaultwarden)[4](#fn:4)

用docker配上cloudflared进行内网穿透，进行安全的服务搭建

### Virtual Platform

你说得对，但是PVE是一款基于Debian GNU/Linux的高度调整版本和Linux内核进行开发的开源软件，属于KVM虚拟化

虽然选择主要是因为驱动兼容性问题，但是它的自由度也是非常高

现在上面运行了我的大部分服务

![image-20240210033332052](./images/03.webp)

## Skill

### go

三、四月入门了go语言，后面有断断续续的在用go写题目，很喜欢Go写起来的感觉

### blockchain

10月一边给 SHCTF [5](#fn:5)出题，一边通过打0xGame学习了基于solidity的区块链

比如[cryptoZombies](https://cryptozombies.io/)，以及[solidity私链出题](https://github.com/chainflag/solidctf)

### PTS

帮GZTime师傅测试平台的稳定性

现场学习了一下阿里云的[PTS性能测试](https://pts.console.aliyun.com/)服务

## CTF

### 比赛

5月去了贵阳

6月去合肥打CISCN

7月去北京打某比赛

12月去郑州打强网

### 出题

3月 NKCTF出题 校赛出题

9月 SICTF出题

​ 校赛出题+运维

10月 SHCTF 出题+运维

12月 CTFshow元旦赛出题

## Blog

### 框架

22年用了一年之后，终于放弃了**typecho**

转战静态网页的博客

纠结了一天之后选择了hugo而不是hexo，尽管hexo的主题和用户更多

又花了接近5天迁移博客，配置功能

选择了 [Hugo](https://github.com/gohugoio/hugo) + [FixIt](https://github.com/hugo-fixit/FixIt)

### 写文

这一年写了不少东西，虽然博客只发了20篇

但是光wp就写了很多，大概45篇的样子

年初还给社团内部写了一些入门资料，发布在基于[mkdocs](https://squidfunk.github.io/mkdocs-material/)的Wiki上了

## Academic

从7月中旬开始， 我就去进行升本的集训了，至少有半年是在进行理论知识的学习

但是越学越摆烂，到24年1月都快躺平了，感觉真是没太有学习的动力

### 学校成绩

很出乎意料，我的三年总成绩反而是专业第一

也算是对于我打的比赛获奖有一点心理安慰吧

## Purchase

### 虚拟服务

一月份，在酷安刷到个投票，“2023年你在软件服务上花了多少钱”

一算吓一跳，1400+ **CNY** 的支出，在小说阅读上就占了300￥

买VPS大概又是400+￥的支出

### 迷你主机

2月，在踌躇很久之后

终于选择了*零刻*作为迷你主机的选购品牌

购买了 `Beelink - Ser5Pro` 5800H 准系统，再搭配了90w氮化镓电源，进行超频

因缺乏驱动放弃 Vmware **EXSI**，转战 **PVE(*Proxmox Virtual Environment*)** 作为物理系统

安装了48G内存及1TB SSD

在其上安装了多个操作系统，作为多台环境隔离的VPS使用

以及运行了多台 MC JE 服务器

使用体验还是很不错的

![image-20240210033314131](./images/04.webp)

### 阅读

重度阅读人士，经常性的沉迷小说以至于联系不到我（QQ无弹窗）

为了眼睛着想（戒是不可能戒的，也就书荒的时候停一停这样子）

在年末收了一台**墨水屏**手机 `海信A5Pro` 作为**安卓**系统的小说阅读器

事实证明体验还不错，对于我追更小说来说很方便

电量也很够用，平均来讲电量能用三天（每天十小时阅读）

### YubiKey

在年终的时候，选择这个作为送给自己的新年礼物[6](#fn:6)

但是错过了CF的打折，去亚马逊看了一眼价格， 400+ ￥

加上80￥的邮费，发现单买一个的价格和淘宝店价格相同

最终以550￥的价格在淘宝顺丰包邮拿下 [Yubikey 5c NFC](https://www.yubico.com/us/product/yubikey-5-series/yubikey-5c-nfc/)

目前主要在用Web Oauth for Yubico OTP

FIDO登录，以及普通OTP

PIV和smart Card功能不是很能接触得到，先暂时放过

## Life

流浪地球2 上映，跑去电影院看了

开学在学校发大烧，38.5°c连烧6天

某个周末去了野生动物园，第一次看大熊猫

飞去贵阳逛吃逛吃，糊辣椒的味道真的很神奇，酸汤火锅也很好吃

也吃了土豆小吃，还吃了烤皮蛋，真的是大开眼~~(嘴)~~界

逛吃肯定得去吃淄博烧烤，去了两三趟，感觉蛮不错的

去北京和学长们小聚了一餐，由于北京空气干燥反而能看到好多星星

去青岛尝了尝排骨米饭，然后吃了两个月的外卖和泡面，不得不说这一年真的胖了好多

济南在23年最高温41°C，最低温-19°C，成功躲开了两次温度巅峰

大雪后出行，成功遇上了一趟一共晚点120分钟的高铁，又去了郑州逛吃，免费感受了一波四星级酒店的待遇

然后回来又双叒叕发烧了

---

**感谢你看完我的絮絮叨叨，祝你生活愉快，万事如意**

---

1. 主要是有关MC的文件，比如各大MC服务端的核心 [↩︎](#fnref:1)
2. 邮件发送成功量: 0.002元/条 [↩︎](#fnref:2)
3. <https://www.openssh.com/txt/release-8.2> “Open SSH” [↩︎](#fnref:3)
4. 由于bitWarden官方提供的服务端过于庞大，我选择了占用资源更低并且拥有更丰富的功能的VaultWarden作为服务端 [↩︎](#fnref:4)
5. 山河CTF，高校联合新生赛 [↩︎](#fnref:5)
6. 知道这个的契机是在HSCSEC CTF [↩︎](#fnref:6)
