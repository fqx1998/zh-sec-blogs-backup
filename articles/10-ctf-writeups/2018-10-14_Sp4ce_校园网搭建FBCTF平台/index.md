---
title: 校园网搭建FBCTF平台
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/41ca.html
published_at: '2018-10-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- Linux
summary: 记录下校园网内搭建FBCTF那些坑
license: 版权归原作者所有
content_hash: sha256:c160b779c4624c9833e685ca775b3f0c14d04f258382b522d13598db8009b2c6
---

> **原文标题**：校园网搭建FBCTF平台
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/41ca.html>
> **发布日期**：2018-10-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录下校园网内搭建FBCTF那些坑

测试通过的环境：

> 全新安装的Ubuntu 16.04

# Ubuntu配置

## 启用ROOT账户

1. 使用:`sudo passwd root`设置root的密码
2. 使用`su root`来测试是否可以进入root用户，如果出现#说明已经设置root用户的密码成功
3. 进入到`/usr/share/lightdm/lightdm.conf.d/`目录，使用`gedit 50-unity-greeter.conf &`命令打开`50-unity-greeter.conf` 文件
4. 文件末尾添加

```
user-session=ubuntu
greeter-show-manual-login=true
allow-guest=false
```

5. 保存重启
6. 此时会出现读取/root/.profile时发现错误的对话框，点击确定按钮，进入系统，使用`vi /root/.profile`命令修改文件，找`到mesg n`，修改为：`tty -s && mesg n`
   如下图

   ![](./images/01.webp)

   > 具体参考<https://blog.csdn.net/sunxiaoju/article/details/51993091>

# 允许ROOT连接SSH

1. 编辑`sudo vi /etc/ssh/sshd_config`

```
# Authentication:
LoginGraceTime 120
PermitRootLogin prohibit-password
StrictModes yes
```

更改为：

```
# Authentication:
LoginGraceTime 120
#PermitRootLogin prohibit-password
PermitRootLogin yes
StrictModes yes
```

2. 重启ssh

`sudo service ssh restart`

# 搭建FBCTF

## 注意！

> 由于众所周知的原因，以下部分内容需要梯子来进行【会注明】

## 安装git

`apt-get install git`

## 抓取仓库

`git clone https://github.com/facebook/fbctf`

## 上传lang_zh-cn到src_language汉化

下载地址：<https://blog.ctftools.com/2017/03/post106/>

> 以下内容为需要梯子的部分

## 解决dl.hhvm.com超时问题

```
echo '140.211.166.134 dl.hhvm.com' >> /etc/hosts
wget -O - http://dl.hhvm.com/conf/hhvm.gpg.key | sudo apt-key add -
echo deb http://dl.hhvm.com/ubuntu trusty main | sudo tee /etc/apt/sources.list.d/hhvm.list
apt-get update
apt-get install hhvm
```

安装composer国内镜像加速下载:

```
curl -sS https://getcomposer.org/installer | php
mv composer.phar /usr/local/bin/composer
composer config -g repositories.packagist composer http://packagist.phpcomposer.com
composer install --profile --no-dev
```

## 安装nodejs

从<https://nodejs.org/en/download/> 下载源码压缩包

```
tar zxvf ./xxxxxx
apt-get install build-essential   //安装G++
./configure
make
make install
```

## 创建目录

`mkdir -p /var/www/fbctf`

## 开始安装

`./extra/provision.sh -m prod -s $PWD`

> 具体参考
> <https://github.com/facebook/fbctf/wiki/Quick-Setup-Guide>
> <https://blog.0wning.me/2017/10/21/%E5%9B%BD%E5%86%85%E6%90%AD%E5%BB%BAFBCTF%E5%B9%B3%E5%8F%B0/>

# 成果

![](./images/02.webp)

主页

![](./images/03.webp)

后台

# 参考

> <https://blog.csdn.net/sunxiaoju/article/details/51993091>
>
> <https://blog.ctftools.com/2017/03/post122/>
>
> <https://blog.ctftools.com/2017/03/post106/>
>
> <https://blog.0wning.me/2017/10/21/%E5%9B%BD%E5%86%85%E6%90%AD%E5%BB%BAFBCTF%E5%B9%B3%E5%8F%B0/>
>
> <https://brucetg.github.io/2018/04/30/ubuntu14-04%E8%99%9A%E6%8B%9F%E6%9C%BA%E4%B8%AD%E6%90%AD%E5%BB%BAfbctf%E7%BA%BF%E4%B8%8A%E6%AF%94%E8%B5%9B%E5%B9%B3%E5%8F%B0/>
>
> <https://blog.csdn.net/wy_97/article/details/78294562>
>
> <http://www.chengweiyang.cn/2016/03/07/transparent-cache-cause-apt-get-hash-sum-mismatch/>
>
> <http://dockone.io/article/366>
