---
title: GitHack安装和配置（Windows）
author: sunempty
blog_name: sunempty
blog_url: https://sun1028.top/
source_url: https://sun1028.top/2025/01/06/githack%E5%AE%89%E8%A3%85%E5%92%8C%E9%85%8D%E7%BD%AE%EF%BC%88windows%EF%BC%89
published_at: '2025-01-06'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web
- Java
- CTF
- 学习笔记
- sunempty
- 工具
summary: ​ GitHack工具介绍 ‌GitHack  ‌是一个利用.git文件夹泄露的Python工具，主要用于从 […]
license: 版权归原作者所有
content_hash: sha256:9d5d7db24e3d31f569a82c48e3f6e64d626bf9f19bec3d3731f5acb2ef1ac54e
---

> **原文标题**：GitHack安装和配置（Windows）
> **作者 / 博客**：sunempty（[sunempty](https://sun1028.top/)）
> **原文链接**：<https://sun1028.top/2025/01/06/githack%E5%AE%89%E8%A3%85%E5%92%8C%E9%85%8D%E7%BD%AE%EF%BC%88windows%EF%BC%89>
> **发布日期**：2025-01-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

​

# GitHack工具介绍

‌GitHack  ‌是一个利用.git文件夹泄露的Python工具，主要用于从公开的Git泄漏信息中还原历史版本的源代码，保持原有的目录结构不变，可以进一步审计代码，挖掘：文件上传，SQL注入等web安全漏洞。

# python环境下载和配置

GitHack使用需要用到python环境，所以要优先配置python环境，建议使用python2的版本

python官方网址：[Welcome to Python.org](https://www.python.org/)

查找过去所有版本，下载python2系列版本即可，安装过程中记住文件下载的路径

![](./images/01.webp)

python2详细下载安装教程：

[Python2的下载安装和环境配置【CTF工具/渗透测试/网络安全/信息安全】_python2 下载-CSDN博客](https://blog.csdn.net/m0_75203410/article/details/131075620)

下载后可手动配置python2环境：

打开Windows设置——搜索“查看高级系统设置”——点击环境变量，选中系统变量中的path，点击编辑——新建加入python环境

如图

![](./images/02.png)

![](./images/03.webp)

注：若系统变量中没有path变量，则需新建path变量后，再进行编辑。新建变量path，变量值是你安装python2时候选择的路径，因为要添加两个变量值，所以你可以先添加一个，然后复制一份粘贴之后在末尾加上\Scripts。记住中间记得添加“；”隔开，一定要是英文状态下的分号！

![](./images/04.webp)

![](blob:http://39.107.115.191/0f802c33-ac4c-415d-9e3e-5c9d53bdcad3)

# GitHack配置文件

GitHack下载地址：[GitHub – BugScanTeam/GitHack: .git 泄漏利用工具，可还原历史版本](https://github.com/BugScanTeam/GitHack)

进入网站后，下载zip文件即可

![](./images/05.webp)

![](blob:http://39.107.115.191/f2fb58b3-4a89-43a8-a948-12138a26c76a)

然后将zip文件解压到你所下载的python2文件夹当中的Tools文件夹内，解压完成后如图：

![](./images/06.webp)

![](blob:http://39.107.115.191/88c17ca9-b9e6-484f-9674-06f2885fdb25)

# Git下载和配置

Git下载网址：<https://git-scm.com/downloads>

选择为Windows下载，选择64-bit下载

![](./images/07.webp)

![](blob:http://39.107.115.191/309b4fa1-f55d-47c0-9992-796d8cb9d3b1)

Git详细安装教程：[Git下载和安装（Window）【CTF工具/渗透测试/网络安全/信息安全】_wingit下载-CSDN博客](https://blog.csdn.net/m0_75203410/article/details/131076907?spm=1001.2014.3001.5501)

![](./images/08.png)

![](blob:http://39.107.115.191/48799c63-9155-434a-a4cd-abd6ef3729fb)

不要勾选此选项，下一步中选择Git的安装路径，选择安装路径应选择Git-Hack-master文件夹内，一定将Git安装至此文件夹中

![](./images/09.webp)

![](blob:http://39.107.115.191/37ddc08a-c478-465f-b460-cf45c4b0da27)

下载完成后，配置Git环境，同样打开环境变量配置，点击编辑系统变量中的path变量，新建两条分别在你Git所在的路径后加上\bin和\cmd即可

![](blob:http://39.107.115.191/5012df0e-ad26-4251-8754-8e06d19ff93c)

![](./images/10.png)

# GitHack安装

在Git-Hack-master文件夹，在窗口输入cmd指令打开控制窗口

首先可输入一下代码进行克隆项目，将克隆GitHack项目到本地：

```
git clone https://github.com/BugScanTeam/GitHack.git
```

然后输入一下代码安装GitHack

```
python GitHack.py http://www.openssl.org/.git/
```

到此就完成了GitHack的安装了

安装效果：

![](./images/11.webp)

![](blob:http://39.107.115.191/efa5285a-b763-4c5b-b6b2-423a48551ada)

![](blob:http://39.107.115.191/6f16ac03-4735-4a5b-94ba-bfdd850350d9)

本文章仅代表个人安装方法，如有错误请大家指出

注意事项

    在实际应用中，使用GitHack应当遵守合法合规的原则，不得非法入侵他人服务器或未经允许分析私有数据。
    请在自己的测试环境中演练，不要对不确定权限的网站运行此类工具。 ​
