---
title: 为网站配置免费的SSL证书
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2024/12/ssl
published_at: '2024-12-18'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- SSL
summary: 前言 SSL 证书(Secure Socket Layer)用来提供对用户和服务器的认证，对传送的数据进行加密和隐藏，确保数据在传送中不被改变，为网站配置 SSL 证书后，就可以以 https 方式访问网站了。 在很多云厂商处申请
  SSL 证书是收费的。为了省钱，我们可以申请一个免费的 SSL 证书。例如从Let’s...
license: 版权归原作者所有
content_hash: sha256:945ba2476da4ac5fc69a250276bf151f11d34846982cad0a7e7fa6f32c66bcdb
---

> **原文标题**：为网站配置免费的SSL证书
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2024/12/ssl>
> **发布日期**：2024-12-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

SSL 证书(Secure Socket Layer)用来提供对用户和服务器的认证，对传送的数据进行加密和隐藏，确保数据在传送中不被改变，为网站配置 SSL 证书后，就可以以 https 方式访问网站了。

在很多云厂商处申请 SSL 证书是收费的。为了省钱，我们可以申请一个免费的 SSL 证书。例如从[Let’s Encrypt](https://letsencrypt.org/zh-cn/)这里，就能申请到免费的 SSL 证书。Let’s Encrypt 是一个提供 SSL/TLS 证书的非营利证书颁发机构，只需简单几步便可完成 SSL 证书的申请。

## 申请证书

为了省事，我直接用自己的云服务器厂商代申请的方式搞了个 SSL 证书。过程很简单，到后台 DNS 解析页面添加一条`TXT`类型的记录即可，主机名和记录值和他提供的一致就行。等解析生效后再验证就能获得证书了。也可以根据官网文档进行申请，这里不再赘述。

在获得证书后，我们需要下载给出的私钥文件(.key)和证书文件(.pem)，并上传到服务器上。

## 配置证书

假设你已经将私钥文件和证书文件下载到了本地，可以使用`scp`上传这两个文件：

```
scp yoursite.key yoursite.pem user@xxx.xxx.xx.xxx:/home/card
```

我的网站是 Nginx 驱动的，对于 Nginx，需要修改如下配置文件：

```
/etc/nginx/nginx.conf
```

不同情况下配置文件的路径可能也不一样，可以自行查找一下 Nginx 的配置文件在哪。
在 Nginx 配置中添加如下修改：

```nginx
http {
        ##
        # Basic Settings
        ##
        server {
                #监听443端口
                listen 443 ssl;
                #你的域名
                server_name yoursite.top;
                #ssl on;
                #ssl证书文件路径
                ssl_certificate  //card/yoursite.top.pem;
                #ssl私钥文件路径
                ssl_certificate_key /root/card/yoursite.top.key;
                location / {
                        proxy_pass  http://xxx.xxx.xx.xxx:80;
                }
        }
        server {
                listen 80;
                server_name yoursite.top;
                #将请求转成https
                rewrite ^(.*)$ https://$host$1 permanent;
        }
        sendfile on;
        tcp_nopush on;
        tcp_nodelay on;
        keepalive_timeout 65;
        types_hash_max_size 2048;
        server_tokens off;

        # server_names_hash_bucket_size 64;
        # server_name_in_redirect off;

        include /etc/nginx/mime.types;
        default_type application/octet-stream;

        ##
        # SSL Settings
        ##

        ssl_protocols TLSv1 TLSv1.1 TLSv1.2 TLSv1.3; # Dropping SSLv3, ref: POODLE
        ssl_prefer_server_ciphers on;
}
```

记得务必把`server_tokens`设置为`off`,提升你服务器的安全性(报错不提示 Nginx 版本号)。

其它设置如`Logging Settings`等可以自行调整一下，现在应该已经成功配置了你的 SSL 证书了。

使用`systemctl`重启 Nginx 服务：

```bash
systemctl restart nginx | systemctl status nginx.service
```

输出没有报错和警告，再次访问你的网站看看：

![20241221211702-2024-12-21-21-17-02](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20241221211702-2024-12-21-21-17-02.png)

现在就可以以 https 方式访问你的网站了。**不过证书一般有效期只有 90 天，过期需要续签**

> *upd: 由于CA/浏览器论坛已经投票通过 Apple 提议的阶段性缩短证书有效期的方案（SC-081号提案），到2029年，SSL/TLS证书有效期将逐步缩短至47天*

如果不想手动续签，也可以使用`acme.sh`等方案来实现自动续签。

## 错误处理

如果你是按照上述方式配置 Nginx 的，理论上不会出现什么问题。~~坑已经踩好了。~~

我在配置过程中一共遇到了两个问题，都是自己脑抽了：

1. 配置完成后访问网站出现 400 报错
   服务器提示`400 Bad Request`，The plain HTTP request was sent to HTTPS port

查看配置文件

```
listen 443;
```

应改为

```
listem 443 ssl;
```

这是因为高版本的 Nginx 修改了配置语法，修改后用#注释掉`ssl on;`即可

2. 配置完成后访问网站出现 504 报错
   服务器提示`504 Gateway Timeout`

查看配置文件，发现是`location`里的`proxy_pass`配置的端口号错了(应该是 80，我不知道为什么写的是 8080)
