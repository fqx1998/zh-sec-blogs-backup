---
title: 【从0到1】为github.io博客绑定企鹅云域名 | M0D1.TOP
author: 莫折眉
blog_name: 莫折眉的风暴枢纽 | M0D1.TOP
blog_url: https://m0d1.top/
source_url: https://m0d1.top/2021/04/21/bind-domainname-forhexo
published_at: '2021-04-21'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- hexo
summary: 【从0到1】为github.io博客绑定企鹅云域名
license: 版权归原作者所有
content_hash: sha256:0b3a4a74f8916183664301b5c488f50c5fe0c5fb8650c5900d487b16718a0de3
---

> **原文标题**：【从0到1】为github.io博客绑定企鹅云域名 | M0D1.TOP
> **作者 / 博客**：莫折眉（[莫折眉的风暴枢纽 | M0D1.TOP](https://m0d1.top/)）
> **原文链接**：<https://m0d1.top/2021/04/21/bind-domainname-forhexo>
> **发布日期**：2021-04-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文只列出过程，有任何原理性的累赘或不妥之处还望斧正。

2021年4月亲测有效。

# 1.前置准备

## 1.1. 搭建博客

首先根据以下教程搭建好博客

[c10udlnk:如何从无到有搭建属于你的hexo博客](https://c10udlnk.top/2021/03/06/blogsFor-Enjoying-hexo/)

假设博客仓库为

`xxx.github.io`

## 1.2. 申请域名

在[腾讯云](https://cloud.tencent.com/act/domainsales)上完成**个人实名认证**，选用合适的域名后缀并购买

（查看域名相关信息：[域名检测](https://www.dnspod.cn/tech) ）

P.S. 购买的时候注意是否附带(DNS)解析和(SSL)证书

![](./images/01.webp)

假设申请到的域名为

`xxx.top`

## 1.3. 添加文件

在本地blog的 /source目录下添加文件CNAME（必须大写且无后缀）

CNAME文件中只需要一行即可。填入刚才申请的域名

```
xxx.top
```

# 2.配置域名

## 2.1.

①等待腾讯云发送“域名注册成功”的站内信,点击进入该站内信（一般在腾讯云域名页面的右上角）

②点击域名管理控制台

![](./images/02.webp)

③进行**域名实名认证**，等待认证成功

P.S. 域名实名认证和个人实名认证不是一个东西

④确保域名的服务状态和DNS状态正常

![](./images/03.webp)

## 2.2.

返回刚才的站内信，点击进入解析控制台

①确保解析状态为正常解析

②前往DNSPod控制台

![](./images/04.webp)

③点击xxx.top

![](./images/05.webp)

再点击添加记录

分别**添加**两条解析，格式如下

P.S. 不需要删除或覆盖一开始就附带的两个解析

![](./images/06.webp)

![](./images/07.webp)

其中

a. 仓库名:

[xxx.github.io](http://xxx.github.io)

b. ip地址：

进入 [www.ipaddress.com](http://www.ipaddress.com) 点击 IP Address Lookup

![](./images/08.webp)

look up 一下 [xxx.github.io](http://xxx.github.io) 的 ip

在弹出的多个地址中选一个填

填写完毕后，点击右侧SSL按钮申请SSL证书

## 2.3

进入xxx.github.io仓库

①点击右上角setting

②再点击左侧pages

③填入之前申请的域名

④把enforce https勾上

![](./images/09.webp)

进入本地文件夹的_config.yml文件

把url修改成申请的域名

**(注意斜杠！)**

![](./images/10.png)

P.S. 关于URL的更多配置请看[官方文档](https://hexo.io/zh-cn/docs/permalinks)

# 3.使用

在blog的根目录，全局更新一下：

```powershell
hexo clean
hexo g -d
```

……

等待若干时间

……

打开powershell 或 cmd

输入命令

```powershell
ping xxx.top
```

注意反馈是

![](./images/11.webp)

而不是

![](./images/12.webp)

换言之，输出信息是xxx.top而不是xxx.github.io就算成功

随便打开一个浏览器，输入域名

![](./images/13.webp)

从现在开始，对不起，我要起飞

![](./images/14.webp)

# 4.进阶设置

定制化live2d (页面右下角的喵 😃

[c10udlnk:自定义多交互live2d喂饭式教程](https://c10udlnk.top/2021/05/02/blogsFor-My-twisty-experience-on-Live2d/)

# 注意

## 问题一：是否需要备案？

如果仅仅是Github网页做后台，是不用备案的。备案的网站主要是指在中国大陆开展网站服务的网站，由于我们使用的是国外的服务器，所以暂时是不需要备案的。但是依旧要注意网页的使用，避免非法信息的传播。

## 问题二： SSL证书和DNS解析有什么用？

证书是能让你直接访问不会被浏览器拦的

域名解析就是将人们惯用的域名转换成为机器可读的IP地址的过程

# 鸣谢

## 参考文章

[yanqs_whu : Github博客+腾讯云域名](https://blog.csdn.net/u012348774/article/details/79577333)

**P.S. 本文基于参考文章并结合2021年的实际情况进行创作(图片自截)。**
