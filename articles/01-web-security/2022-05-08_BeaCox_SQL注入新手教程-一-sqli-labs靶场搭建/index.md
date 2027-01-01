---
title: SQL注入新手教程（一）——sqli-labs靶场搭建
author: BeaCox
blog_name: BeaCox's Blog
blog_url: https://blog.beacox.space/
source_url: https://blog.beacox.space/posts/sqli1
published_at: '2022-05-08'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- SQL注入
summary: tech & life
license: 版权归原作者所有
content_hash: sha256:09e39884b4a45589e3b4e00661a2e12688a0a6f89ac99b04983808c6ebeda6c1
---

> **原文标题**：SQL注入新手教程（一）——sqli-labs靶场搭建
> **作者 / 博客**：BeaCox（[BeaCox's Blog](https://blog.beacox.space/)）
> **原文链接**：<https://blog.beacox.space/posts/sqli1>
> **发布日期**：2022-05-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 网站环境搭建 [#](#%e7%bd%91%e7%ab%99%e7%8e%af%e5%a2%83%e6%90%ad%e5%bb%ba)

首先我们要搭建一个（本地）网站环境，如果对搭建网站不是很熟悉的小伙伴们可以使用XAMPP或者PHPstudy来搭建。

这两个软件集成了搭建网站所需要用到的PHP、Apache、MySQL等软件。如果自己用其他方式搭建的话要注意sqli-labs是不支持PHP7的，因为之前版本的一些要用到的函数在PHP7中被删除了。我用的是5.6.9版本。
这里我就用PHPstudy为例（听名字就知道使用起来更简单）:

首先确保没有安装过PHP，Apache或MySQL

前往官网下载PHPstudy：<https://www.xp.cn/>

下载完成后安装，打开面板。

![1-1](./images/01.webp)

![1-2](./images/02.webp)

如图示操作，第一次打开应该点击更多版本，找到php5.6.9或者更低的版本安装。并将php版本切换成你安装的那个版本。接下来回到首页，按图操作：

![1-3](./images/03.webp)

将WAMP、Apache和MySQL启动，其他的停止。这里可能会遇到端口被占用的情况导致某个套件无法启动。遇到这个问题可以去找占用了改端口的进程并将其停止。Windows用户可以参考这篇文章：[链接](https://www.runoob.com/w3cnote/windows-finds-port-usage.html)

如果上述过程都顺利完成，接下来在你的浏览器输入localhost或127.0.0.1就可以进入默认网页。这时就代表网站环境已经搭建成功了！~~芜湖！~~

## sqli-labs下载与配置 [#](#sqli-labs%e4%b8%8b%e8%bd%bd%e4%b8%8e%e9%85%8d%e7%bd%ae)

sqli-labs在GitHub上开源，直接到仓库里下载zip文件：<https://github.com/Audi-1/sqli-labs>

![2-1](./images/04.webp)

下载完成后解压并复制到`phpstudy_pro\www\`目录下

![2-2](./images/05.webp)

我这里将解压好的文件夹重命名为`sqli`方便我之后打开。
**注意：要确保你复制过来的文件夹打开是下图这样，如果打开是一个同名的文件夹，你应该把图中内容剪切出来并删除这个同名的文件夹**

![2-3](./images/06.webp)

接着在`sql-connections`目录下找到`db-creds.inc`文件并打开修改

![2-4](./images/07.webp)

![2-5](./images/08.webp)

使用PHPstudy的话，用户名密码默认都是root，都修改为root即可。要是不喜欢的话可以打开PHPstudy面板点击数据库，按照相应提示修改密码就可以了。**但一定要确保MySQL数据库的用户名密码和该配置中一致！！！**

接下来在浏览器中输入`localhost/sqli/`，这里`sqli`要换成你在Github上下载的那个文件夹解压后改的名字。（可以补充一下，这里搭建的网站其实就是www根目录下的所有文件和目录的集合。在后面加一个sqli/其实就是进入了sqli这个文件夹，然后进这个文件夹默认显示的就是这个文件夹里面的index.html或者index.php）

言归正传，打开后显示如图：

![2-6](./images/09.webp)

点击`setup/reset Database for labs`进行sqli-labs的初始化，初始化成功的页面如图：

![2-7](./images/10.webp)

如果看到这个页面，congratulations！sqli-labs靶场环境已经搭建成功了。接下来只要点击page1/2/3/4就可以去完成挑战了！

## 结语 [#](#%e7%bb%93%e8%af%ad)

还是要强调，不要在不被授权的网站上练习MySQL。
下一期（很快555）我们学习基于报错的的注入，也就是less1-less6。
