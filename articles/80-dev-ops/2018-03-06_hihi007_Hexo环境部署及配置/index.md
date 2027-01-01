---
title: Hexo环境部署及配置
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/58b88d7f
published_at: '2018-03-06'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Hexo
- hihi007
- hihi007's Blog
summary: Hexo环境部署及配置 前言：部署Hexo - 其实部署Hexo环境还是很快速的，一个Nodejs+Git就能构架起你的Hexo环境配置 - 弄过的人都知道，最麻烦的就是配置，搞都能搞半个小时那种，就是安装3分钟，配置半小时迁移
  - 其实说过来，部署几分钟就完事，配置也就一次的事情，如果你换了电脑环境，你总不可能在重新...
license: 版权归原作者所有
content_hash: sha256:04805c2791d81b9166b4b0e065e3beb1af469b24ff09cd744bf5ccab23cf81b1
---

> **原文标题**：Hexo环境部署及配置
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/58b88d7f>
> **发布日期**：2018-03-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2018-03-06Updated2020-04-06Words910Reading6m

# Hexo环境部署及配置

**前言：**

- **部署Hexo** - 其实部署*Hexo*环境还是很快速的，一个Nodejs+Git就能构架起你的Hexo环境
- **配置** - 弄过的人都知道，最麻烦的就是配置，搞都能搞半个小时那种，就是安装3分钟，配置半小时
- **迁移** - 其实说过来，部署几分钟就完事，配置也就一次的事情，如果你换了电脑环境，你总不可能在重新配置吧，所以我们需要做的就是迁移，这样就不用很麻烦的去在配置一次了，你只要记得你的模块插件都有拿一些，后面的事情就省去很多步骤

---

## 环境部署

> 这边主要给大家看的就是Windows下部署Hexo，平时就是本地写博客然后利用Hexo生成静态上传到Github然后展示给大家看，这样子就免去了很大的一个维护成本，Github是完全免费的开源的代码托管平台，我们就不需要买什么服务器，然后部署环境等等这些步骤

### 安装Nodejs

##### Windows for Nodejs

点击下载 [Nodejs for Windows](https://nodejs.org/zh-cn/)

##### Mac for Nodejs

点击下载 [Nodejs for Mac](https://nodejs.org/en/download/) 或使用homebrew安装 ：`brew install node`

##### Linux

`yum -y install node`
`apt-get install nodejs`

---

### 安装Git

##### Windows for Git

点击下载 [Git for Windows](https://git-scm.com/download/win)

##### Mac for Git

点击下载 [Git for Mac](https://git-scm.com/download/mac) 或使用homebrew安装 ：`brew install git`

##### Linux

`yum -y install git`
`apt-get install git`

---

### 初始化Hexo环境

##### 安装Hexo

```bash
# 创建一个文件夹,例如：C:/Blog/,然后右键鼠标菜单点Git Bash Here
# 查看你的Git和Nodejs是否安装成功
$ npm -v
$ git --version
# 安装Hexo环境
$ npm install hexo-cli -g
# 测试是否安装成功
$ hexo --version
# 显示出相关版本信息就代表安装成功了
```

#### 初始化博客

# 创建一个文件夹,例如：C:/Blog/,然后右键鼠标菜单点Git Bash Here
# 初始化博客
`$ hexo init <blogfile>`
# 结果如下

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-1.png)

# 安装Hexo需要的插件
`$ cd <blogfile>`
`$ npm install`

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-2.png)

# 至此你的环境就初始化完成了,执行`$ hexo server`然后访问`localhost:4000`即可访问你初始化的目录

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-3.png)

---

### 配置Hexo

#### 配置Hexo+Github

# 首先我们先创建一个Github的项目

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-4.png)

# 然后你就看得到你的项目了，首先你要配置你的SSH秘钥，选择全局设置-SSH and GPG Keys然后选择new SSH key

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-5.png)

# 获取秘钥`ssh-keygen -t rsa -C "your's email address"`

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-6.png)

# 你的秘钥在你C盘用户目录的`.ssh`目录下，然后复制到你的Github

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-7.png)

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-8.png)

# 秘钥复制上去之后呢，在配置你的Git全局配置
`$ git config --global user.name "Your's name"`
`$ git config --global user.email "Your's email address"`

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-9.png)

# 测试你的秘钥是否能登录Github，出现Hi 你的用户名就代表成功了
`$ ssh -T git@github.com`

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-10.png)

# 启动GitHub Pages，这是一个Github上面的一个网站项目，这样子hexo编译到github的页面就会被解析成网站

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-11.png)

# 然后修改hexo的全局配置文件_config.yml的deploy选项，修改

```
# Deployment
## Docs: https://hexo.io/docs/deployment.html
deploy:
  type: git
  repository: 你创建的项目git地址
  branch: master
```

![image](https://static-hk.gov-cn.cn/static/images/58b88d7f/image-12.png)

# 上传代码到Github查看你的新网站吧
`$ hexo g -d`

#### 配置主题模板、炫酷的样式等操作

**关于主题模板、样式等操作我就不一一演示，我这边推荐一个链接，包含了很多配置：[hexo的next主题个性化教程:打造炫酷网站](https://www.jianshu.com/p/f054333ac9e6)**
