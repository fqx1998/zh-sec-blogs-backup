---
title: 记一次在内网中从OSS微服务打到SSO主服务的操作
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/880.html
published_at: '2023-02-18'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Wankko Ree's Blog
summary: 前言 这不2月份开学得回学校写毕设了嘛，然后学弟问起来之前学校SSO系统的那个路径穿越导致任意文件读取的漏洞，就顺手重新打了一下。 因为之前是在公网上打的，学校的龟缩策略确实好使，公网IP内网使用是真的无懈可击，这回我都在内网了，看看能不能打出点…
license: 版权归原作者所有
content_hash: sha256:201aa6855503563649873503ac87aa7f3c7cd7d53b49db115fa6668023cd76ab
---

> **原文标题**：记一次在内网中从OSS微服务打到SSO主服务的操作
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/880.html>
> **发布日期**：2023-02-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

这不2月份开学得回学校写毕设了嘛，然后学弟问起来之前学校SSO系统的那个路径穿越导致任意文件读取的漏洞，就顺手重新打了一下。

因为之前是在公网上打的，学校的龟缩策略确实好使，公网IP内网使用是真的无懈可击，这回我都在内网了，看看能不能打出点什么。

## 开打

其实主要就一个`authserver.xxx.xxx`的子域名，是个SSO服务的入口，里面的头像功能存在路径穿越，（去年自己把这个洞用php复现到国赛决赛里拿了个创新单项，还行），但是因为只能`cat`不能`ls`导致睁眼瞎，打不出啥东西。

自然是先看看`/proc/self/cmdline`是个啥东西。

![file](./images/01.webp)

![file](./images/02.webp)

![file](./images/03.webp)

有用的信息其实不是很多，也就`/minos-fundation-oss/minos-fundation-oss-core-3.5.3.SP2-SNAPSHOT.jar`、`/minos-fundation-oss/library/`需要注意一下。

再看看`/proc/self/environ`。

![file](./images/04.webp)

可知有个`/minos-fundation-oss/start.sh`，那就去看看。

![file](./images/05.webp)

感觉像是`docker`环境，那去看看`pid=1`的`/proc/1/cmdline`是啥。

![file](./images/06.webp)

有个`/minos-fundation-oss/container.sh`，既然1进程是这种，那容器是肯定了。

看看内容。

![file](./images/07.webp)

有个高频路径`/opt/settings/`，感觉是配置目录，看了下出现的文件名，就`deploy.info`感觉有点用。

![file](./images/08.webp)

那再看看`/proc/self/maps`吧，应该能有`/minos-fundation-oss/library/`目录的东西。

![file](./images/09.webp)

果然，于是写脚本把主程序和这些jar包都给拉下来逆向看看。

> 脚本不公开，毕竟不难

![file](./images/10.webp)

发现是个`spring`的东西，但是路由没几个，看来是打到头像文件存储的微服务去了。

那既然是微服务，尝试找找怎么下发配置项的，不论是文件还是在线都肯定有地址。

搜了下刚才那个关键目录，发现确实是下发的。

![file](./images/11.webp)

那个`nodeHost.info`倒是没啥用，就是本地地址，应该是注册自身用来关联的。

这个路径倒是用了好几回。

![file](./images/12.webp)

不过实际上除了第一个，其他几个文件都是上面出现过了的，所以重点观察第一个。

![file](./images/13.webp)

`appName`这个应该是`appId`，跟了一连串调用后发现是读取的jar包配置项。

![file](./images/14.webp)

所以就是`minos-oss`，文件路径就是`/opt/settings/minos-oss.properties`，读取下看看。

![file](./images/15.webp)

东西挺多，应该是主配置了。

但是密码大概是加密了，因为`base`解不出来，而且上面那个`system.encrypt.fields`几乎已经明示了。

先看看这个文件哪来的吧，因为开头有个日期，应该是配置落地的时候自动带的。

![file](./images/16.webp)

这大大的链接！`deployHost`应该就是之前`deploy.info`里面的，构造一下上面的`ConfigRequest(appId, localhost, envId)`参数访问一下发现可以直接访问，没验证。

![file](./images/17.webp)

内容嘛，自然是上面那个`minos-oss.properties`咯。

再看看密码解密的逻辑，应该好找，直接找`system.encrypt.fields`关键字就行。

![file](./images/18.webp)

![file](./images/19.webp)

![file](./images/20.webp)

尝试性地解密了下，发现确实可以。

![file](./images/21.webp)

于是尝试连到配置里面的`elasticsearch`、`rabbitmq`、`redis`，前者就一些消息通知，后面俩应该是`spring`附带的，更加没用了。

于是尝试看看其他的服务能不能搞到配置项，先看看jar包里面有没有其他的名字出现。

![file](./images/22.webp)

试了下`minos-gateway`也能拿到东西。

![file](./images/23.webp)

有个`oracle`，但是连上去发现也没啥有用的。

然后`minos-stata`也有配置项。可惜依旧没有啥有用的。

然后推测了下应该有个主服务是`minos`、`minos-sso`、`minos-vpn`、`minos-auth`、`minos-authserver`这类的，试了一下发现`minos-authserver`可以出来东西。

![file](./images/24.webp)

好家伙，`ldap`这也太有年代感了吧，现找了个连接工具，然后试了半天怎么连接（这种和域一样的用户名是真头一回见）。

连上去之后，成功拿下`sso`的数据库。

![file](./images/25.webp)

# 后记

本来还想通过拿到的`lib`看看有没有老依赖组件的洞可以打的，结果发现承包公司还挺敬业的，组件都拉到了挺新的版本，所以寄。

然后上面那个`oracle`因为是普通用户，版本又还行，所以也没啥命令执行的机会。

---

The End
