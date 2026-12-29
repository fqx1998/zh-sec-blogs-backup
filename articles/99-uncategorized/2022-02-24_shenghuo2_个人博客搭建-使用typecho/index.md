---
title: 个人博客搭建-使用typecho
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/16
published_at: '2022-02-24'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hugo
- FixIt
- 知识
summary: '##新建网站## 宝塔搭建完后，使用安全访问地址访问宝塔面板 点击网站栏，添加站点 填入要绑定的域名和新建数据库 然后记得保存你的数据库账号密码 ##下载typecho 接下来点击根目录地址，进入网站文件存放的文件夹 删掉里面的文件
  user.ini删不掉就不用管他 点击远程下载按钮 输入typecho官方的下载地址h'
license: 版权归原作者所有
content_hash: sha256:3c4b31abb5ee42a421f4936ae08b09f0acabb0910d745b2c2467782ff0ad97b7
---

> **原文标题**：个人博客搭建-使用typecho
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/16>
> **发布日期**：2022-02-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

##新建网站##

宝塔搭建完后，使用安全访问地址访问宝塔面板

点击网站栏，添加站点

填入要绑定的域名和新建数据库

[![新建站点](http://blog.shenghuo2.top/usr/uploads/2022/02/1232556471.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/1232556471.png?size=large)

然后记得保存你的数据库账号密码

##下载typecho

接下来点击根目录地址，进入网站文件存放的文件夹

[![根目录](http://blog.shenghuo2.top/usr/uploads/2022/02/3480391494.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/3480391494.png?size=large)

删掉里面的文件 *user.ini删不掉就不用管他*

点击远程下载按钮 输入typecho官方的下载地址`http://typecho.org/downloads/1.1-17.10.30-release.tar.gz`

下载完成后将其解压在本目录下，会出现一个build文件夹

将build文件夹内的所有文件都剪切-粘贴到网站根目录下

最后应该是这样的

[![根目录文件](http://blog.shenghuo2.top/usr/uploads/2022/02/4293663323.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/4293663323.png?size=large)

如果觉得已经解压完的压缩包和build文件夹不顺眼也可以删掉

##安装typecho##

打开你所绑定的域名，如果看到这样的页面说明前面的步骤没有错误

[![安装页面](http://blog.shenghuo2.top/usr/uploads/2022/02/1890262190.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/1890262190.png?size=large)

然后点击下一步

填入之前第一步所得到的数据库账号密码

以及修改下面的账户设置就可以了

**不懂的就不要动了**

[![最后一步](http://blog.shenghuo2.top/usr/uploads/2022/02/2763544676.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/2763544676.png?size=large)

点击完成安装就大功告成了
