---
title: dash分析-0x0环境搭建
author: Suanve
blog_name: Suanve - Blog
blog_url: https://susec.me/
source_url: https://susec.me/2022/03/21/dash%E5%88%86%E6%9E%90-0x0%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA
published_at: '2022-03-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- dash
- vscode
- 调试
summary: '0x0前言虎符比赛遇到了一题极其类似p神做过的题，只是底层操作系统是Debian，无法使用p神的思路解决。 本着遇到了就调一调的精神 尝试了一下调试 验证p神的操作 也试着“完成p神未完成之路” 调试所需环境: Macos
  CLion Vscode'
license: 版权归原作者所有
content_hash: sha256:1d3c1d0310358116240608d7ffc50c800cd1ad729b67215e5e0a15a11101c94b
---

> **原文标题**：dash分析-0x0环境搭建
> **作者 / 博客**：Suanve（[Suanve - Blog](https://susec.me/)）
> **原文链接**：<https://susec.me/2022/03/21/dash%E5%88%86%E6%9E%90-0x0%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA>
> **发布日期**：2022-03-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2022-03-21发表2022-03-21更新[二进制](/categories/%E4%BA%8C%E8%BF%9B%E5%88%B6/)5 分钟读完 (大约801个字)0次访问

### 0x0前言

虎符比赛遇到了一题极其类似p神做过的题，只是底层操作系统是Debian，无法使用p神的思路解决。

本着遇到了就调一调的精神 尝试了一下调试 验证p神的操作 也试着“完成p神未完成之路”

调试所需环境:

1. Macos
2. CLion
3. Vscode

php

```php
<?php (empty($_GET["env"])) ? highlight_file(__FILE__) : putenv($_GET["env"]) && system('echo hfctf2022');?>
```

nginx/default.php

```nginx
server {
        listen 80 default_server;
        listen [::]:80 default_server;
        root /var/www/html;
        index index.html index.htm index.nginx-debian.html;
        server_name _;
        location / {
                try_files $uri $uri/ =404;
        }
        location ~ \.php$ {
                include snippets/fastcgi-php.conf;
                fastcgi_pass 127.0.0.1:9000;
        }
}
```

Dockerfile

```dockerfile
FROM php:7.4.28-fpm-buster

LABEL Maintainer="yxxx"
ENV REFRESHED_AT 2022-03-14
ENV LANG C.UTF-8

RUN sed -i 's/http:\/\/security.debian.org/http:\/\/mirrors.163.com/g' /etc/apt/sources.list
RUN sed -i 's/http:\/\/deb.debian.org/http:\/\/mirrors.163.com/g' /etc/apt/sources.list
RUN apt upgrade -y && \
    apt update -y && \
    apt install nginx -y

ENV DEBIAN_FRONTEND noninteractive

COPY index.php /var/www/html
COPY default.conf /etc/nginx/sites-available/default
COPY flag /flag

EXPOSE 80

CMD php-fpm -D && nginx -g 'daemon off;'
```

### 0x1源码获取

<https://command-not-found.com/>

这个网站可以输入命令来获取该命令对应的软件包

比如我们输入echo 可以发现网站提示了在各种编程语言下获取该软件的方式

![image-20220321100706306](./images/01.webp)

因为赛题环境是debian我们前往[Debian Package](https://www.debian.org/distrib/packages)搜索`coreutils`

![image-20220321100839790](./images/02.webp)

搜索后会发现Debian Package提供了`完整匹配`和`部分匹配`的软件包地址

![image-20220321100912251](./images/03.webp)

点击`完整匹配`对应的软件包路径 可以看到网站右侧即可下载源码

![image-20220321100946695](./images/04.webp)

如果我们想确定我们目标环境中coreutils的版本 可以使用`dpkg -l`的方式来检索软件包版本

![image-20220321101348993](./images/05.webp)

### 0x2dash调试环境搭建

dash源码获取途径如0x1节

解压后进入目录

`cd /Users/su/Desktop/code/c/dash-0.5.10.2/`

我们首先编译dash 并添加调试符号

```shell
CFLAGS="-g" ./configure --prefix=/Users/su/Desktop/code/c/dash-0.5.10.2/  && \
make && \
make install
```

等待编译完成后在当前目录下会出现`bin`目录 目录中存放着dash的可执行文件

![image-20220321102005557](./images/06.webp)

运行一下测试

![image-20220321102315255](./images/07.webp)

我们需要在vscode中安装`c/c++`扩展

![image-20220321102355203](./images/08.webp)

随后在Debug菜单中选择创建launch.json

![image-20220321102450454](./images/09.webp)

然后选择`C++(GDB/LLDB)`

![image-20220321102514176](./images/10.webp)

在生成的json文件中添加调试信息

```json
{
    // 使用 IntelliSense 了解相关属性。
    // 悬停以查看现有属性的描述。
    // 欲了解更多信息，请访问: https://go.microsoft.com/fwlink/?linkid=830387
    "version": "0.2.0",
    "configurations": [{
        "name": "Debug",
        "type": "cppdbg",
        "request": "launch",
        "program": "/Users/su/Desktop/code/c/dash-0.5.10.2/bin/dash", //这里指向编译好的文件
        "args": [		// 这里是运行时的参数。因为赛题执行了dash -c 'echo xxxx' 所以需要配置一下
            "-c",
            "echo suanve"
        ],
        "stopAtEntry": false,
        "cwd": "${fileDirname}",
        "environment": [
            {
                "name": "test",
                "value": "test"
            },
        ],
        "externalConsole": false,
        "MIMode": "lldb"
    }]
}
```

配置完成保存 打开`src/main.c`找到主函数下一个断点 点击调试即可断在main函数

![image-20220321102852964](./images/11.webp)

dash分析-0x0环境搭建

<https://susec.me/2022/03/21/dash分析-0x0环境搭建/>

###### 作者

Suanve

###### 发布于

2022-03-21

###### 更新于

2022-03-21

###### 许可协议

#[dash](/tags/dash/)[vscode](/tags/vscode/)[调试](/tags/%E8%B0%83%E8%AF%95/)
