---
title: 为kazumi设置多设备同步 – 配置WebDav
author: 9vvert
blog_name: 9vvert
blog_url: https://9vvert.github.io/
source_url: https://9vvert.github.io/posts/explore-webdav
published_at: '2026-12-05'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- web
summary: 最近发现kazumi上的同步功能支持配置WebDav来做多设备同步，正好有一台vultr服务器，打算试试.
license: 版权归原作者所有
content_hash: sha256:4bf29f698e54a3f11ee9187c544532261b23180206e2b15baee53ae2854cc0bc
---

> **原文标题**：为kazumi设置多设备同步 – 配置WebDav
> **作者 / 博客**：9vvert（[9vvert](https://9vvert.github.io/)）
> **原文链接**：<https://9vvert.github.io/posts/explore-webdav>
> **发布日期**：2026-12-05 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 为kazumi设置多设备同步 -- 配置WebDav

Posted  Dec 5, 2026

By  *[9vvert](https://github.com/9vvert)*

*11 min* read

为kazumi设置多设备同步 -- 配置WebDav

 Contents

为kazumi设置多设备同步 -- 配置WebDav

最近发现kazumi上的同步功能支持配置WebDav来做多设备同步，正好有一台vultr服务器，打算试试.

### 配置webdav服务

```
1
```

WebDAV 是对 HTTP 的扩展，除了常规的 GET、POST 等方法之外，还提供了`DELETE`, `PROPFIND`, `LOCK`等文件管理方法.

刚才下载的`rclone`就是webdav的一种实现.

首先增加一个系统服务用户，叫做`webdav`:

```
1
2
3
```

然后在`/srv`下为其增加目录，后续bangumi的数据就存放在这里.

```
1
2
3
4
```

而webdav服务也是有”用户/密码”这一说法的. 我们后续会给webdav增加一个叫作aya的用户，这里先用`htpasswd`这个命令来配置该用户的密码文件.

```
1
2
```

> htpasswd用来创建一个包含用户名和密码哈希值的文件，为HTTP Basic Authentication所用. 常用在webserver中

设置一下权限，让webdav服务能访问：

```
1
2
```

然后就可以用rclone启动webdav服务了：

```
1
2
3
```

`sudo -u webdav`是以该用户执行命令`rclone`. `serve webdav`指定webdav服务, `/srv/webdav`指定webdav根目录，`--addr`指定监听地址(选择`0.0.0.0`而不是`127.0.0.1`，这样能外部设备才能用服务器ip的方式访问)，`--htpasswd`指定用户/密码文件.

我们在本机测试：

```
1
2
3
4
```

这会要求我们输入密码，成功后会返回一个xml. 后续就是用这种方式来传输数据的.

然后对防火墙开启对应端口，即可在其他设备登录.

```
1
```

登录后可以看到下面有`/bangumi`目录.

### 用certbot设置证书 + 自动续签

虽然我们配置好了服务，但是外部通过服务器的公网访问的时候，却是通过http进行的. 这意味着存在密码泄露的风险.

> 我们ssh登录服务器的时候，也是http. 但是这个过程用到了ssh自己规定的加密协议(ssh transport)和身份验证方式(RSA公私钥).

如果要进行https通信，就需要在服务器上存储密钥，然后在其他设备导入信任的证书. 但是前一段时间我知道了许多安卓app是不会信任用户导入的证书的，那么有没有一种方法能够签发证书，而且足够权威、不用我们手动导入而被默认信任呢？`Let's encrypt`就是提供这种服务的一个Certificate Authority.

先在服务器上安装`certbot`:

```
1
```

但是申请公网证书的certbot有版本要求，我服务器上用apt安装的版本太低，选择卸载后用snap安装新版：

```
1
2
3
4
```

在申请证书之前，先确保服务器开放了80(http)端口.

申请过程中还是遇到了问题，原来是80端口被占用：

```
1
2
3
4
5
```

发现是nginx,

```
1
2
3
4
```

虽然可以暂时kill掉nginx来进行验证，但是后续如果每次进行证书续签时都进行kill, 会比较繁琐. 新版certbot支持通过Webroot进行签发.

先创建证书验证目录：

```
1
2
```

我的原始nginx配置如下：

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
```

> `location /.well-known/acme-challenge/` 当外部访问”http:///.well-known/acme-challenge/"开头的网址时，交给这一部分处理.
>
> `root /var/www/apple.tree;` 告诉nginx去服务器的`/var/www/apple.tree`找对应的文件. 最后完整路径会拼接成`/var/www/apple.tree/.well-known/acme-challenge/<filename>`.

现在在`server_name`后加入本机的ip, 让lets encrypt签发证书时访问的url能够被nginx处理:

`nginx -t`检查配置，没有问题后重新加载配置`systemctl reload nginx`

```
1
2
3
4
5
```

注意`--webroot-path`要和实际nginx中配置的路径一致.

最后成功获得证书：

```
1
2
3
```

安装好的证书目录受到root保护，复制到到webdav目录：

```
1
2
3
4
5
6
7
```

然后就可以在webdav启动的时候指定key和cert了：

```
1
2
3
4
5
6
7
```

接着设置一个自动服务来启动, 增加`/etc/systemd/system/webdav.service`

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
```

重新加载并启动服务：

```
1
2
3
```

测试：在服务器运行https版本的webdav请求：

```
1
2
3
4
```

成功触发.

还记得当时我们在申请证书时选择了`shortlived`吗？使用ip申请时必须用这个参数(160h)，这也造成了我们需要频繁地续签.

接着做一个脚本来自动续签、并使用新的证书.

默认情况下，安装certbot后会自动安装certbot.renew的定时任务，通过执行`certbot renew`来续签. 相关配置文件有`/etc/letsencrypt/renewal/<ip>.conf`

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
```

但是这这是更新`/etc/letsencrypt/live/`下的文件，我们还需要将更新后的证书迁移到webdav目录下.

我们可以利用certbot自带的hook控制在续签后执行的脚本.

> `certbot renew --run-deploy-hooks`会自动扫描三个目录：
>
> ```
> 1
> 2
> 3
> 4
> ```
>
> pre: 尝试续签前
>
> deploy: 成功续签后
>
> post: 续签后，不论成功或失败

```
1
2
```

然后填入:

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
```

给予x权限：

```
1
```

接着测试自动续签：

```
1
2
3
4
```

到现在可以在kazumi中填入：

```
1
2
3
```

[idea&try](/categories/idea-try/), [daily-programming](/categories/daily-programming/)

[web](/tags/web/)

This post is licensed under  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  by the author.

Share
