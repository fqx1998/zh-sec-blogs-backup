---
title: 【Talk】使用Typora+gitee搭建图床
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/typoragitee
published_at: '2021-07-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Typora + gitee图床，香！
license: 版权归原作者所有
content_hash: sha256:3ee5f972cb058bb9b0db34a4f646316321bbdee950de6da6074776d2095c3bf9
---

> **原文标题**：【Talk】使用Typora+gitee搭建图床
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/typoragitee>
> **发布日期**：2021-07-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 使用Typora+gitee搭建图床

## 前言

咱们在用typora写博客的时候总会遇到一个问题，那就是图片问题。

如果你的typora是没有设置过图床的，那么和设置过图床的typora判若两人。

没有设置过的显示路径是本地磁盘的绝对路径，引用的图片是本地图片，一旦我们想将文章发布到博客网站上时，常常无法正常显示图片

![image-20210707174046171](./images/01.webp)

所以我们需要设置一个图床来解决上述问题！

## 1、准备工作

以下是我们需要的工具：

- Typora——[下载地址](https://www.typora.io/)
- PicGo ——[下载地址](https://github.com/Molunerfinn/PicGo/releases)，macos下.dmg，window下.exe（推荐在Typora上下载）
- Gitee ——[注册地址](https://gitee.com/)

图床的搭建地方有很多，github、smms、gitee还有各种云都可以，然后使用的核心工具是PicGo。

typora最新的版本是自带图床设置功能的

![image-20210707174747931](./images/02.webp)

当然我们可以选择PicGo或者PicGo-core

![image-20210707174851531](./images/03.webp)

两者的差别就是一个GUI的区别，PicGo-core就是PicGo的核心部分，免去了交互界面

PicGo的界面如下：

![image-20210707175135719](./images/04.webp)

两者的重要区别就是：

- PicGo可以直接管理你上传的图片，可以删除、重命名
- PicGo-core就是只有PicGo的配置文件，只能上传，如果想删除要上gitee仓库删除
- PicGo上传速度较慢，PicGo-core的速度是PicGo的两倍

所以给出的建议是，如果仅仅是写博客需要搭建图床，那么用PicGo-core就可以了

如果是有其他的图床用途，那么可以选择PicGo-core

在这里我还想多说一句，gitee图床是GitHub图床的替代品，但是如果真的有条件的，可以搭建GitHub的图床

**因为gitee的图床不支持显示1M以上的图片**

而GitHub的图床设置好是没有限制的！

## 2、创建gitee图床仓库

### 1.注册账号

首先没有gitee账户的，先注册一个gitee仓库

### 2.新建仓库

然后再右上角的+号处，新建仓库

![image-20210707180246114](./images/05.webp)

按照如图的样式创建仓库

![image-20210707180544743](./images/06.webp)

### 3.获取私人令牌（token）

首先右上角进入设置

![image-20210707180735511](./images/07.webp)

在安全设置中找到私人令牌

![image-20210707180805851](./images/08.webp)

点击生成新令牌

![image-20210707180838177](./images/09.webp)

选择projects权限即可

![image-20210707180957448](./images/10.webp)

得到的token只会出现一次，一定要保管好。（建议放到win10自带的便笺里面）

## 3、PicGo+gitee搭建图床

### 1.配置PicGo

现在github上或者typora上下载PicGo，双击exe运行

在插件设置里搜素`gitee`，安装gitee-uploader

![image-20210707175528514](./images/11.webp)

下载安装即可

然后我们会发现图床设置中多了一个gitee，打开

![image-20210707175754869](./images/12.webp)

在`repo`处填写你的仓库位置，在`gitee`中仓库对应的网址为`gitee.com/仓库位置`。

在`branch`填写master

在`token`处填写你申请的个人令牌。

`path`是图片保存在仓库下的位置

### 2.配置typora

点开typora的偏好设置，找到图像

![image-20210707181420071](./images/13.webp)

上传服务选择PicGo，路径选择你下载的exe位置

点击验证图片上传

![image-20210707181616211](./images/14.webp)

![20210707181552](./images/15.webp)

我们发现我们的PicGo中有了这两张测试图片

![image-20210707181729900](./images/16.webp)

## 4、PicGo-core+gitee搭建图床

### 1.安装nodejs

我们是用PicGo-core的前提是可以用npm指令，这需要我们安装nodejs

这里我就不赘述nodejs的安装了，可以参考这篇博客

[廖雪峰博客——nodejs](https://www.liaoxuefeng.com/wiki/1022910821149312/1023025597810528)

### 2.安装插件

我们在typora的图像设置中下载PicGo-core

我下载的路径是`C:\Users\木鲸\AppData\Roaming\Typora\picgo\win64\picgo.exe`

将上面的username更改为自己的就是下载的路径了

我们在打开这个`win64`目录

在红框这里输入cmd

![image-20210707182051855](./images/17.webp)

![image-20210707182059672](./images/18.webp)

回车进入cmd界面

输入`.\picgo.exe install gitee-uploader`和`.\picgo.exe install super-prefix`

![image-20210707183041761](./images/19.webp)

![image-20210707183156814](./images/20.webp)

我这里爆红是因为已经安装过了，只要出现PicGo SUCCESS就成功了！

### 3.编辑配置文件

我们打开图像设置，点击打开配置文件

![image-20210707183505697](./images/21.webp)

将以下的代码复制进去

```json
{
  "picBed": {
    "uploader": "gitee",
    "current": "gitee",
    "transformer": "path",
    "gitee": {
      "repo": "", // 仓库名，格式是 user/repo 必填
      "token": "", // gitee 私人令牌 必填
      "path": "", // 自定义存储路径，比如 img/ ，但是前提是仓库有这个文件路径，如 user/repo/img
      "customUrl": "", // 没有自己的域名的话，可以默认为空就行； 如果自定义域名，注意要加http://或者https://，
      "branch": "" // 分支名，默认是 master
    }
  },
  "picgoPlugins": {
    "picgo-plugin-gitee-uploader": true,
    "picgo-plugin-super-prefix": true
  },
  "picgo-plugin-super-prefix": {
    "prefixFormat": "YYYYMMDDHHmmss"
  }, //super-prefix插件配置: prefixFormat 或者 fileFormat，注意别使用:（英文的冒号）在文件名里面，因为更新仓库到本地时会失败，windows不支持含特殊符号的文件名
  "picgo-plugin-gitee-uploader": {
    "lastSync": ""
  }
}
```

保存配置后退出，验证图片上传，显示上传成功！

![image-20210707181616211](./images/22.webp)
