---
title: 免费开源的一键化部署方案
author: Dre4m
blog_name: Dre4m
blog_url: https://dre4m017.github.io/
source_url: https://dre4m017.github.io/post/free-and-open-source-oneclick-deployment-solution-5yk6g.html
published_at: '2025-04-01'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 博客搭建
- Hexo
- 思源
summary: 免费开源的一键化部署方案本次部署采用思源+Hexo+GithubActions，本人亲测有效，完全免费，绝对可用 准备工作1.有一个GitHub账号 2.安装Git，hexo部署到GitHub时要用，我这里用的是wsl，wsl自带Git
  3.安装NodeJS，hexo是基于NodeJS编写的，所以需要安装NodeJS和...
license: 版权归原作者所有
content_hash: sha256:be173910e3ba6b1229c69b6e5741bcc3452029e2d0c16d8d669fa0308f95a96a
---

> **原文标题**：免费开源的一键化部署方案
> **作者 / 博客**：Dre4m（[Dre4m](https://dre4m017.github.io/)）
> **原文链接**：<https://dre4m017.github.io/post/free-and-open-source-oneclick-deployment-solution-5yk6g.html>
> **发布日期**：2025-04-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本次部署采用思源+Hexo+GithubActions，本人亲测有效，完全免费，绝对可用

# 准备工作

1.有一个GitHub账号

2.安装Git，hexo部署到GitHub时要用，我这里用的是wsl，wsl自带Git

3.安装NodeJS，hexo是基于NodeJS编写的，所以需要安装NodeJS和npm工具

<https://blog.csdn.net/yaorongke/article/details/119084295>（Windows）

<https://blog.csdn.net/gandongusa/article/details/123010941> （wsl）

# 创建仓库

要创建三个仓库

| 存放图床 | [https://github.com/Dre4m017/Pic](https://github.com/Dre4m017/PicGo) |
| --- | --- |
| **存放markdwn** | <https://github.com/Dre4m017/Blogs> |
| **存放静态页面** | <https://github.com/Dre4m017/Dre4m017.github.io> |

*注意：存放markdown的仓库要设置成私有仓库提高安全性*

# 安装Hexo

这里使用Hexo来搭建博客

```
npm install -g hexo-cli
```

查看版本

```
hexo -v
```

创建一个项目 `hexo-blog`​ 并初始化

```
hexo init hexo-blog
cd hexo-blog
npm install
```

本地启动

```
hexo g
hexo server
```

浏览器访问 <http://localhost:4000，页面默认主图风格如下>

![image](./images/01.webp)

# 更换主题

官方提供了数百种主题供用户选择，可以根据个人喜好更换，官网主题点 [这里](https://hexo.io/themes/) 查看，个人用的是`Fluid`​，后面章节的功能也是以 `Fluid`​ 为基础进行讲解的。

[fluid主题官方介绍](https://github.com/fluid-dev/hexo-theme-fluid)

## 安装主题

下载 [最新 release 版本](https://github.com/fluid-dev/hexo-theme-fluid/releases) 解压到 `themes`​ 目录，并将解压出的文件夹重命名为 `fluid`​。

## 指定主题

如下修改 `Hexo`​ 博客目录中的 `_config.yml`​：

```
theme: fluid  # 指定主题
language: zh-CN  # 指定语言，会影响主题显示的语言，按需修改
```

## **创建「关于页」**

首次使用主题的「关于页」需要手动创建：

```
hexo new page about
```

创建成功后，编辑博客目录下 `/source/about/index.md`​，添加 `layout`​ 属性。

修改后的文件示例如下：

```
---
title: about
date: 2020-02-23 19:20:33
layout: about
---

这里写关于页的正文，支持 Markdown, HTML
```

## **本地启动**

```
hexo g -d
hexo s
```

浏览器访问 [http://localhost:4000](http://localhost:4000/)

# 个性化页面展示

页面的标题等位置显示默认的文字，可以改下显示一些个性化的信息。

## 浏览器tab页名称

修改根目录下 `_config.yml`​ 中的 `title`​ 字段。

![image](./images/02.webp)

## 博客标题

主题目录 `themes\fluid`​ 下 `_config.yml`​ 中的 `blog_title`​ 字段。

![image](./images/03.webp)

## 主页正中间的文字

主题目录 `themes\fluid`​ 下 `_config.yml`​ 中的 `text`​ 字段。

![image](./images/04.webp)

修改好配置后，页面效果如下，可以看到现在显示的内容变成了我们的个人信息。

![image](./images/05.webp)

# 添加阅读量统计

需要借助三方服务来统计阅读量，这里是用 `Leancloud`​ 的免费服务来进行统计。

## 申请LeanCloud账号

进入 [官网](https://console.leancloud.cn/) 注册账号

需实名认证，完成后才能使用各项服务

验证邮箱

创建应用，选择`开发版`​即可，免费的

进入该应用的 `设置->应用凭证`​，找到 `AppID`​ 和 `AppKey`​还有服务器地址，记录下来后面配置要用

![image](./images/06.webp)

## 修改Fluid配置

打开主题目录 `themes\fluid`​下的 `_config.yml`​ 文件，修改如下配置

### 单篇文章阅读量计数

打开统计开关

![image](./images/07.webp)

配置 `leancloud`​的 `app_id`​ 和 `app_key`​

![image](./images/08.webp)

### 页面底部展示网站的 PV、UV 统计数

![image](./images/09.webp)

# 添加评论

打开主题目录 `themes\fluid`​下的 `_config.yml`​ 文件，修改如下配置

启用评论插件

![image](./images/10.webp)

配置 `LeanCloud`​ 的 `appId`​ 和 `appkey`​

![image](./images/11.webp)

# 思源配置

本次需要使用的两个插件为

- [siyuan-plugin-publisher](https://github.com/terwer/siyuan-plugin-publisher)
- [siyuan-plugin-picgo](https://github.com/terwer/siyuan-plugin-picgo)

![image](./images/12.webp)

![image](./images/13.webp)

## PicGo

配置PicGo

![image](./images/14.webp)

参考这张图，完成个人的仓库名，分支

**经过测试完善，要把**​**替换本地链接****和**​**剪切板自动上传****给关掉，插件也可以关掉，避免在断网环境下本地笔记都打不开笔记图片**

以及Token设定

token生成如下：

[Personal Access Tokens (Classic) (github.com)](https://github.com/settings/tokens)

token生成选择**repo,admin:org,workflow,write:packages**

*(很重要，不然图片显示不出来*

完成设置后，可以上传图片测试是否成功

## Publisher

发布工具->设置->平台导入->一键全部导入->发布配置

启用Hexo，选择设置

![image](./images/15.webp)

我这里markdown文档都是统一放到source/_posts下面，所以发布目录选择/source/_posts,图床服务选择PicGo

其余基本默认即可，完成后及时完成测试

# Github Actions

这里将hexo-blog这个目录未编译的文件传到Blogs里面，可参考我的目录结构

<https://github.com/Dre4m017/Blogs>

*（themes文件夹内容过多可能不能直接以拖拽的方式传到网页端github，可以先将项目clone到本地，在本地拖拽进对应的目录，再push上去，wsl可能会遇到网络问题push不上去，可以给wsl挂一个代理）*

存放静态页面的项目什么都不用上传

## 生成密钥

```
ssh-keygen -t ed25519 -f hexo_deploy_key_nopass -N ""
```

在我们第一个存放源码的仓库`Blogs`​中将`hexo_deploy_key_nopass`​放入secret

![image](./images/16.webp)

第二个.github.io的仓库Deploy存放hexo_deploy_key_nopass.pub

![image](./images/17.webp)

完成上述之后，我们实际上为了完成两个仓库之间交互的第一步

## 编写Action脚本

到Blogs下的Actions，New workflow→set up a workflow yourself ，自行编写Action脚本

```
name: HEXO CI

on:
  push:
    branches:
    - main

jobs:
  build:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [20.x]

    steps:
      - uses: actions/checkout@v3

      - name: Use Node.js ${{ matrix.node-version }}
        uses: actions/setup-node@v3
        with:
          node-version: ${{ matrix.node-version }}

      - name: Configuration environment
        env:
          HEXO_EPLOY_PRI: ${{ secrets.HEXO_EPLOY_PRI }} //改成你自己的Blogs secrets名称
        run: |
          mkdir -p ~/.ssh/
          echo "$HEXO_EPLOY_PRI" | tr -d '\r' > ~/.ssh/id_rsa
          chmod 600 ~/.ssh/id_rsa
          ssh-keyscan github.com >> ~/.ssh/known_hosts
          git config --global user.name "Dre4m017"       //改成你自己的github名称
          git config --global user.email "   "           //写上你自己的邮箱

      - name: Install dependencies
        run: |
          npm install -g hexo-cli
          npm install
          npm install hexo-deployer-git --save

      - name: Deploy hexo
        run: |
          hexo clean
          hexo g
          hexo d
```

## 修改_config.yml

如果原來是 http 的，要改為 ssh 格式

- http

  ![image](./images/18.webp)
- ssh

  ![image](./images/19.webp)

到了这步应该就已经完成了笔记自动化部署了

之后就可以将思源的笔记一键发布了

可以在.github.io这个项目下的Settings-Pages找到自己的site

![image](./images/20.webp)

# 参考文章

<https://blog.csdn.net/yaorongke/article/details/119089190>

<https://wh1tej0ker.github.io/>

~~友情客串~~

<https://n1mbus-lock.github.io/post/build-a-personal-blog-of-your-own-1qpsrd.html>
