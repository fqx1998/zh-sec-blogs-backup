---
title: vps上kali最小化安装
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/ecada0e2
published_at: '2020-02-24'
archived_at: '2027-01-01'
category: 81-essays-life
tags:
- kali
- vps
- hihi007
- hihi007's Blog
summary: kali作为渗透测试系统在我们日常渗透过程中是离不开的，如msf、cs、sqlmap、等工具都集成在kali里面
license: 版权归原作者所有
content_hash: sha256:f5360801aa5f55985ef5df14535824a43f1e1045d64f46f38170b10dd029590e
---

> **原文标题**：vps上kali最小化安装
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/ecada0e2>
> **发布日期**：2020-02-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2020-02-24Updated2020-04-07Words774Reading4m

**kali作为渗透测试系统在我们日常渗透过程中是离不开的，如msf、cs、sqlmap、等工具都集成在kali里面**

![images](https://www.kali.org/wp-content/uploads/2015/09/kali-2.0-website-logo.png)

**在实战过程中，比如我们需要使用到msf和cs，公网环境下，msf和cs监听等服务都需要公网ip，所以在这篇文章中为大家带来的是如何在vps上安装kali[这次主要是以vultr为例子]**

## 0x01 前期准备工作

*vultr比较好的功能就是可以自定义上次iso镜像，以便我们自定义安装操作系统。*

> 关于kali的iso镜像我们可以在他的官网镜像下载，如果访问不了或者下载资源慢，可以移步到国内的阿里、中科大等镜像中心下载。

官方地址：[kali.org](https://www.kali.org/downloads/)
中国科学技术大学：[mirrors.ustc.edu.cn](https://developer.aliyun.com/mirror/)
阿里巴巴开源镜像站：[opsx.alibaba.com](https://developer.aliyun.com/mirror/)

下载好镜像上传至Vultr控制面板的ISOs

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-1.png)

## 0x02 拉起一个kali服务器

### 选择上传kali的ISO镜像

> 选择地区、配置大小我这就不陈述了

下拉至Server Type选择你上传的ISO

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-2.png)

## 0x03 安装kali

**拉起服务器后我们需要安装他，打开控制面板点击终端界面**

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-3.png)

> 即打开一个新的标签页面如下图

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-4.png)

> 选择第二项Install，因为图形化比较消耗资源[后面不重要的步骤我就不截图了]

选项

- 语言：English[你选中文也可以，但是汉化的一般般]
- 国家地区：US[United States，你选择Hong Kong也可以，选择other然后在选择China也可以]
- 键盘：选择默认的American English
- 接下来就是输入hostname
- 然后是Domain name，这个随意，空白即可

下一步会让你输入一个用户名和密码，既是使用该系统的用户，这里随便输入即可

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-5.png)

- 时区：Eastern[默认，如果选择了China则是Beijing、Shanghai等地区]

> 接下来则是分配磁盘，这里有四个选项，我这里推荐第二个LVM

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-6.png)

> 然后选择第一选项，所有文件都分在同一个磁盘里边，如果你想设置单独分区也可以

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-7.png)

*最后选择yes，则接下来系统会自动去分配磁盘，安装配置系统。这个过程需要一点时间，我们坐等即可*

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-8.png)

> 安装到一半的时候，它会弹出一个框，让你设置http代理，默认是不需要设置的。

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-9.png)

*为了减少网络流量，默认预定义只安装了一小部分的软件包。如果你要添加另外的服务或功能，可以在这个界面做选择。*

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-10.png)

> 最后安装GURB到磁盘即完成所有安装

![image](https://static-hk.gov-cn.cn/static/images/ecada0e2/image-11.png)

*最后，如果你也使用的是vultr，安装完成后仍然是进入到安装界面，则到服务器的控制面板把服务器的ISO删除即可。*

### End*
