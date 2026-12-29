---
title: Jeecg（单体）项目部署教程
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/e324e3e4
published_at: '2024-03-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Java
- Bug
- Jeecg
- 湖师大
summary: 毕设是和院里其他老师合作的一个项目，后台已经基本搭完了，结果和甲方交流的时候，说流程要改、全都要换，于是和导师决定直接换新的框架，推倒重做
license: 版权归原作者所有
content_hash: sha256:e9de0269ff0ed6991547c863632ba20e2d5a7b8e58fba705e6aed7d6fb42bc37
---

> **原文标题**：Jeecg（单体）项目部署教程
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/e324e3e4>
> **发布日期**：2024-03-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本教程不建议纯小白食用，需有一定`JavaWeb`基础

## 前言

​ 毕设是和院里其他老师合作的一个项目，后台已经基本搭完了，结果和甲方交流的时候，说流程要改、全都要换，于是和导师决定直接换新的框架，推倒重做

## 参考链接

[🔗 站外链接，请注意甄别

JeecgBoot 文档中心

JeecgBoot](/go.html?u=aHR0cHM6Ly9oZWxwLmplZWNnLmNvbS8%3D)

## 后端部署

环境准备

本地需要安装 Jdk8+（小于17）、Maven、Redis3.2+、Mysql5.7+

### 1. 下载源码

[🔗 站外链接，请注意甄别

jeecg-boot

JeecgBoot](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL2plZWNnYm9vdC9qZWVjZy1ib290)

下载代码后，用`idea`打开该项目

![](./images/01.webp)

### 2. idea配置

打开`⚙`->`Project Structure`，检查`Project`、`Modules`和`SDKs`的`jdk`有没有问题

![](./images/02.webp)

![](./images/03.webp)

![](./images/04.webp)

然后再打开`⚙`->`Setting`->`Editor`->`File Encodings`，将文件编码设置为`UTF-8`

![](./images/05.webp)

再打开`⚙`->`Setting`->`Build, Execution, Deployment`->`Build Tools`->`Maven`，配置好`Maven`

![](./images/06.webp)

### 3. Maven镜像配置

 离谱的Bug

我是搭了本地的`Maven仓库`，然后其他配置都配置好启项目的时候，报错了，十分离谱

![](./images/07.webp)

这里报错说是`yml`配置中的`cas.prefixUrl`有问题，然后我就去找

![](./images/08.webp)

看到后面的地址，我还以为本地要搞个单点登录服务啥的，结果去网上找，一无所获，后面仔细研读官方的文件时，才发现可能是`Maven`的依赖没导进来

找到你本地`Maven`的项目目录，打开`[Root]\conf\settings.xml`，将下面代码复制进去就行

```xml
<mirrors>
       <mirror>
            <id>nexus-aliyun</id>
            <mirrorOf>*,!jeecg,!jeecg-snapshots,!getui-nexus</mirrorOf>
            <name>Nexus aliyun</name>
            <url>http://maven.aliyun.com/nexus/content/groups/public</url>
        </mirror>
 </mirrors>
```

![](./images/09.webp)

配置好后，回到`idea`，点击右侧`Maven`菜单中的刷新按钮即可

![](./images/10.webp)

### 4. 数据库导入

找到`[Root]\db\jeecgboot-mysql-5.7.sql`，用数据库软件打开，我这里用的是`Navicat`，点击运行就行

![](./images/11.webp)

![](./images/12.webp)

![](./images/13.webp)

### 5. yml文件配置

只是个单体项目，配置东西不多，只要配`MySQL`和`Redis`就行

`MySQL`将数据库地址、端口、数据库、用户名、密码改为自己的，`Redis`将地址、端口、密码改为自己的

![](./images/14.webp)

![](./images/15.webp)

后端启动！

启动`[Root]\jeecg-module-system\jeecg-system-start\src\main\java\org\jeecg\JeecgSystemApplication.java`

不出意外的话，应该就可以了

## 前端部署

环境准备

本地需要安装 [pnpm](/go.html?u=aHR0cHM6Ly93d3cucG5wbS5jbi8%3D)、 [Yarn1.x](/go.html?u=aHR0cHM6Ly95YXJucGtnLmNvbS8%3D)、[Node.js](/go.html?u=aHR0cDovL25vZGVqcy5vcmcv)

### 1. 下载源码

[🔗 站外链接，请注意甄别

jeecgboot-vue3

JeecgBoot](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL2plZWNnYm9vdC9qZWVjZ2Jvb3QtdnVlMw%3D%3D)

下载源码后，用`WebStrom`打开

![](./images/16.webp)

### 2. 安装`pnpm`

如果未安装`pnpm`，可以用下面命令来进行全局安装

```shell
# 全局安装pnpm
npm install pnpm -g

# 验证（出现对应版本号即代表安装成功）
pnpm -v
```

打开`[Root]\package.json`，先执行`pnpm install`后，再执行`vite`

![](./images/17.webp)

![](./images/18.webp)

前端启动！

前端应该也没问题了
