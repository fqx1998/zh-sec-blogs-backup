---
title: Cobalt Strike Spear Phish
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/spear_phish.html
published_at: '2019-06-05'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- cobaltstrike
- phishing
summary: 此博客主要用来记录自己技术生涯中所学的一些知识,用来分享和备忘。
license: 版权归原作者所有
content_hash: sha256:51443412a7f8dfdc3a5c8bcf5b41225d4ed1c3793b34fc40a602508f850ecb64
---

> **原文标题**：Cobalt Strike Spear Phish
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/spear_phish.html>
> **发布日期**：2019-06-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

## 0x00 简介

关于Spear phish 和发件人伪造的工具有很多个，比如[gophish](https://getgophish.com/)、[SimpleEmailSpoofer](https://github.com/lunarca/SimpleEmailSpoofer)、命令行工具swaks等，每个工具都有其特点，当然Cobalt Strike也有此功能。官方介绍[戳我](https://cobaltstrike.com/help-spear-phish)。今天主要来介绍一下CS里面的此功能怎么使用。

## 0x01 CS Spear Phish

CS的Spear Phish位置在：

![-w274](./images/02.webp)

一张图说明功能：

![](./images/03.webp)

使用此功能的前提是需要有一个smtp服务器来供我们来转发邮件，当然可以使用公共smtp服务，另外也可以参考[《Something about email spoofing》](https://evi1cg.github.io/archives/Email_spoofing.html) 中提到的方法来搭建。
这里的使用很简单，首先构造目标列表，使用：

```applescript
mail    name
mail    name
```

> 中间的分隔符为[tab],可以不添加name

添加好以后就是这个样子：

![-w551](./images/04.webp)

下面，要配置发件模板，这里配置很简单，只需要复制一份原始邮件即可，比如一份密码重置邮件：

![-w1115](./images/05.webp)

选择显示原始邮件，并将其内容保存。

在这里如果要伪造发件人，需要修改`From:`

![-w333](./images/06.webp)

否则就不需要做什么别的修改。之后，配置对应的`Mail server`，就可以进行发送邮件了，这里需要注意一点,为了绕过SPF的检查，`Bunce to`需设置为与`Mail server`同域，如`Mail server`为 `mail.evi1cg.me`,`Bunce to`可设置为[`admin@evi1cg.me](mailto:`admin@evi1cg.me)`。

之后点击`Send`则可发送邮件，收到的邮件与模板一致。

![-w991](./images/07.webp)

另外查看SRF为`PASS`状态：

![-w1062](./images/08.webp)

另外，CS也有发送附件的功能，但是原版本的CS发送附件有一个Bug，即如果附件为中文名称，则会在最后的邮件中显示乱码附件：

![-w1008](./images/09.webp)

所以在这里我们需要对CS动刀了，经过调试，成功定位到`mail\Eater.java`，需要对此类中的`createAttachment`方法进行修改：

```haxe
private BodyPart createAttachment(String name) throws IOException {
   File file = new File(name);
   String namez = file.getName();
   String filename = new String(namez.getBytes("utf-8"),"ISO8859-1");
   Body body = (new StorageBodyFactory()).binaryBody((InputStream)(new FileInputStream(name)));
   Map temp = new HashMap();
   temp.put("name", filename);
   BodyPart bodyPart = new BodyPart();
   bodyPart.setBody(body, "application/octet-stream", temp);
   bodyPart.setContentTransferEncoding("base64");
   bodyPart.setContentDisposition("attachment");
   bodyPart.setFilename(filename);
   return bodyPart;
}
```

这样就可以解决附件乱码问题了:

![-w1005](./images/10.webp)

## 0x02 Web clone

另外在这里还有一个与Web Clone结合的地方，首先，我们先Clone一个需登录的网站，如网易邮箱：

![-w409](./images/11.webp)

这里可以选择开启键盘记录功能。

开启Clone：

![-w276](./images/12.webp)

设置spear phish:

![-w981](./images/13.webp)

Embed URL选择刚刚克隆的url，发送邮件，此时用户点击重置按钮，则会跳转到Clone的站点：

![mai](./images/14.gif)

此时，用户输入会被记录：

![keylog](./images/15.webp)

emmm. 大概就介绍这么多吧。
