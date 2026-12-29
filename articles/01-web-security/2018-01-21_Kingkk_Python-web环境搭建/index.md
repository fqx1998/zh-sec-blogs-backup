---
title: Python web环境搭建
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/01/python-web%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA
published_at: '2018-01-21'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: centos6.x版本的话 yum install python-pip.noarch centos7.x版本 yum install python2-pip 用于独立每个python环境 pip install virtualenv
  创建virtualenv virtualenv pythonweb 切换virtua...
license: 版权归原作者所有
content_hash: sha256:3e2064352ad88a3bdf8c45bab974ee1f76f03a0569f1f21e0c3d6b839aa47e91
---

> **原文标题**：Python web环境搭建
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/01/python-web%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA>
> **发布日期**：2018-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 安装pip

**centos6.x版本的话**

yum install python-pip.noarch

**centos7.x版本**

yum install python2-pip

### 安装virtualenv

用于独立每个python环境

pip install virtualenv

创建virtualenv

virtualenv pythonweb

切换virtualenv

[root@localhost ~]# source ~/pythonweb/bin/activate
(pythonweb) [root@localhost ~]#

推出virtualenv

deactivate

### 搭建flask

新建一个目录和文件

mkdir pythontest
vim ~/pythontest/index.py

写入如下helloworld程序

from flask import Flask
app=Flask(__name__)

@app.route(‘/‘)
def hello_world():
 return ‘hello world!’

if __name__==’__main__‘:
 app.run(host=’0.0.0.0’)

通过主机浏览一下

![](http://blog.kingkk.com/wp-content/uploads/2018/01/409272fdca611e822875f4f22b755391.png)

### 反向代理pythonweb

可以参考javaweb搭建中的反向代理，这里就暂时不复述

---

- [← Previous Post](/2018/01/python2、3的兼容并切换/ "Python2、3的兼容并切换")
- [Next Post →](/2018/01/java-web环境搭建/ "java web环境搭建")

##### [FEATURED TAGS](/tags/)

---

##### FRIENDS

- [mt](//98587329.github.io)
- [FAtwAER](//www.cflowerth.com)
- [lufei](//lufe1.cn)
- [gd](//0x3f97.github.io)
- [4dmin$5](http://www.lsafe.org)
- [theKingOfNight](http://www.thekingofnight.com/)
- [Hpdoger](http://www.thekingofnight.com/)
- [七月火](//mochazz.github.io/)
- [蒙尘](https://mengsec.com/)
- [Patrilic](https://patrilic.top/)
- [threedr3am](https://threedr3am.github.io/)
- [Ruilin](http://rui0.cn/)
- [zgao](https://zgao.top/)
- [zfjsec](https://www.zfjsec.com/)
