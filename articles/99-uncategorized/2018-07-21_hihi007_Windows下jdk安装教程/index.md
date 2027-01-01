---
title: Windows下jdk安装教程
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/a636f079
published_at: '2018-07-21'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Jdk
- hihi007
- hihi007's Blog
summary: 下载jdk软件包 Oracle官方jdk下载页面 点击链接前往
license: 版权归原作者所有
content_hash: sha256:1ab6313ba55b3b603a95a4af8524e1febdb7f21046bd3f2f7b7bfc6d79c20127
---

> **原文标题**：Windows下jdk安装教程
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/a636f079>
> **发布日期**：2018-07-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2018-07-21Updated2020-04-06Words254Reading1m

#### 下载jdk软件包

> **Oracle官方jdk下载页面 [点击链接前往](https://www.oracle.com/technetwork/cn/java/javase/downloads/index.html)**
>
> ![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-1.png)

![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-2.png)

#### 安装jdk

> **这个安装正常安装就可以了，不过你要记住你的安装目录，后面有用到！**
>
> ![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-3.png)
>
>
>
> ![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-4.png)
>
>
>
> ![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-5.png)

#### 配置jdk环境

> **安装jdk还没好，默认是没有设置环境变量的，我们可以看到java –version是不可运行程序**
>
> ![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-6.png)

> **添加到你的系统变量**
> **点击我的电脑属性-环境变量-新建系统变量-设置你的java目录**
>
> ![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-7.png)
>
>
> **然后在添加PATH变量，值：`(%JAVA_HOME%\bin; %JAVA_HOME%\jre\bin;)`复制括号内内容**
>
> ![image](https://static-hk.gov-cn.cn/static/images/a636f079/iamge-8.png)
>
>
> **然后在添加CLASSPATH系统变量，值：`(.;%JAVA_HOME%\lib;%JAVA_HOME%\lib\tools.jar)`复制括号内内容**
>
> ![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-9.png)

#### 测试

**到此我们的安全加配置已经全部完成，接下来我们打开cmd命令行测试一下即可！**

![image](https://static-hk.gov-cn.cn/static/images/a636f079/image-10.png)
