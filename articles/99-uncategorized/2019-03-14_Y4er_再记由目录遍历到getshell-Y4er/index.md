---
title: 再记由目录遍历到getshell | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/pentest-03-14
published_at: '2019-03-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- pentest
summary: 在上一篇文章之后，大家的反应出乎我的意料，可能是因为出于某些问题，此类文章较少较小众。我希望我可以通过文章记录的形式，来将经验和思路分享给大家，也欢迎大家找我交流经验。文笔不好，如有错误，欢迎斧正。
license: 版权归原作者所有
content_hash: sha256:a38136b8e69b7012c37937f193709c2025dfa1b037a7d01ae7c90fbf2925dff4
---

> **原文标题**：再记由目录遍历到getshell | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/pentest-03-14>
> **发布日期**：2019-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# 再记由目录遍历到getshell

在上一篇文章之后，大家的反应出乎我的意料，可能是因为出于某些问题，此类文章较少较小众。我希望我可以通过文章记录的形式，来将经验和思路分享给大家，也欢迎大家找我交流经验。文笔不好，如有错误，欢迎斧正。

Y4er2019年3月14日4 分钟阅读

[#pentest](/tags/pentest/)

文章目录

[峰回路转](#峰回路转)[写在文后](#写在文后)

在[上一篇文章](https://y4er.com/post/pentest-03-12/)之后，大家的反应出乎我的意料，可能是因为出于某些问题，此类文章较少较小众。我希望我可以通过文章记录的形式，来将经验和思路分享给大家，也欢迎大家找我交流经验。文笔不好，如有错误，欢迎斧正。

全文纯属虚构，如有雷同，就雷同吧。

目标国外站<http://xxx.xx.com/>

云悉指纹

| Web指纹 | PHP/5.3.3，CentOS，Apache/2.2.15 |
| --- | --- |
| 语言 | PHP/5.3.3 |
| 数据库 | 无 |
| Web容器 | Apache/2.2.15 |
| 服务器 | 无 |
| 全球排名 | 无 |
| 操作系统 | CentOs |

ip：`175.117.xxx.xxx` 无cdn无waf

概览全局

访问直接跳转到<http://xxx.xx.com/member/login.php>

![image.jpg](./images/01.webp)

手动测试万能密码，尝试无果。

查看源代码寻找敏感路径或敏感api

![image.jpg](./images/02.jpg)

发现敏感路径

访问仍然跳转到登陆界面，放弃。

目录有迹可循，没有加特殊前缀后缀，掏出御剑

![image.jpg](./images/03.webp)

`http://xxx.com/admin`

![image.jpg](./images/04.webp)

简陋后台，尝试万能密码，无果。

查看源代码，无果。(有些账号密码会写在源代码中！)

<http://xxx.com/member>

![image.jpg](./images/05.webp)

发现目录遍历，大部分都被重定向到登陆页面。看下御剑扫出的另外几个

`xxx.com/temp/`

![image.jpg](./images/06.webp)

`http://xxx.com/html/` 404

`http://xxx.com/data/` 看到这个我知道这个站死定了

![image.jpg](./images/07.webp)

被扫描器扫描之后创建了很多文件夹，并且时间都是最近的。很有可能后台编辑器不登陆就能用。

三个目录遍历点，我们需要耐心找下可以利用的文件或者目录。注意留意`upload`字样的文件夹，因为很有可能会有前人的脚印。这里说一点就是如果你找到前人的马但是不知道密码，你可以尝试下载同名的图片用记事本打开。

测试之后总结下可能被利用的点

`http://xxx.xxx/data/imagesfile/upload/`文件上传的目录

`http://xxx.xxx/data/log/error_201511.log`MySQL错误日志爆出绝对路径

`http://xxx.xxx/member/check_userid.php`

`http://xxx/member/message.php`

![image.jpg](./images/08.webp)

唯一没打码的黄字导航存在注入，post搜索框存在注入，无任何过滤

`http://xxx/board/?bid=1`

到这里我想的是root权限+绝对路径写shell，美滋滋？

然后sqlmap报了这个，非root，非dba，服了

![image.jpg](./images/09.webp)

那只能跑后台管理员账号密码了。。然后没找到管理员表。。。国外站就是太卡，让他先跑着，回头继续看目录遍历，我们现在的目的要转向上传点上。

然后我在目录遍历之中没找到上传点。服了。

## 峰回路转

在之前的注入点之中，

![image.jpg](./images/10.webp)

我忽略了一个细节，而这个细节是**谷歌翻译**帮助我发现的- -

![image.jpg](./images/11.webp)

这个注入点是查看帖子，那么与之相对应的右下角既是发布/创建帖子。

上传点

![image.jpg](./images/12.webp)

![image.jpg](./images/13.webp)

上传点可用

![image.jpg](./images/14.webp)

尝试getshell apache+php5.3 图片白名单 上传重命名 尝试解析漏洞和截断，无果。

发现编辑器还有一个上传点

![image.jpg](./images/15.webp)

![image.jpg](./images/16.webp)

抓包

![image.jpg](./images/17.webp)

未重命名！

![image.jpg](./images/18.webp)

apache解析漏洞getshell

![image.jpg](./images/19.webp)

访问404？？？

发现不存在`_thumb`这个目录，不知道怎么回事。

借助之前的目录遍历找到shell

![image.jpg](./images/20.webp)

蚁剑

![image.jpg](./images/21.webp)

权限是apache，

![image.jpg](./images/22.jpg)

脏牛获取root，懒得截图了。

## 写在文后

总结：扫描=》发现目录遍历=》发现注入点=》发现编辑器=》解析漏洞=》getshell=》回马枪目录遍历找到shell=》脏牛

这篇文章花了半个小时去复现截图写稿，但是渗透的整个过程花掉了我两天时间，期间拐过各种坑，总而言之就是自己的经验不足，不够细心，谷歌翻译这个我是真的无语。实战是最好的老师。

文笔不好，写的很乱，见谅。

> 对文中1.php.rar_1_1.jpg的疑问，Apache解析漏洞是从右向左解析，格式识别不到才往前读啊，jpg格式Apache能解析到鸭，为啥继续往前读了，并且读到了php…

![image.jpg](./images/23.webp)

如果在 Apache 的 conf 里有这样一行配置 AddHandler php5-script .php 这时只要文件名里包含.php 即使文件名是 test2.php.jpg 也会以 php 来执行。**不算解析漏洞，算是用户配置错误**。文中本意是用解析漏洞，但是图截的有问题，抱歉。

[← 上一篇**如何禁止PHP脚本跨站跨目录**](/posts/php-anti-cross-site-dir/)

[下一篇 →**记一次渗透之从后台到提权**](/posts/pentest-03-12/)

Continue reading

## 相关文章

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2022年9月30日2 分钟阅读

## [梦游一次从jmx到rce](/posts/from-jmx-to-rce/)

service:jmx:rmi:///jndi/rmi://1.1.1.157:9003/jmxrmi jconsole连上去之后发现一些敏感的账号密码。

[#jmx](/tags/jmx/)[#RCE](/tags/RCE/)[#pentest](/tags/pentest/)

[→](/posts/from-jmx-to-rce/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2019年3月12日2 分钟阅读

## [记一次渗透之从后台到提权](/posts/pentest-03-12/)

四处上传，首先尝试编辑器处上传图片，经验告诉我越low的编辑器越好拿shell。

[#pentest](/tags/pentest/)

[→](/posts/pentest-03-12/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2023年9月1日1 分钟阅读

## [devtunnel 微软的隧道工具](/posts/devtunnel-the-tunneling-tool-of-microsoft/)

当我本地有个python起的web服务时，可以通过devtunnel转发出去。

[#devtunnel](/tags/devtunnel/)[#隧道](/tags/%E9%9A%A7%E9%81%93/)[#工具](/tags/%E5%B7%A5%E5%85%B7/)

[→](/posts/devtunnel-the-tunneling-tool-of-microsoft/)
