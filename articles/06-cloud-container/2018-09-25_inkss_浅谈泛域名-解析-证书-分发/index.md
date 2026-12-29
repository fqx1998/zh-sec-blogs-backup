---
title: 浅谈泛域名：解析、证书、分发
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/8967398c
published_at: '2018-09-25'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- 腾讯云
- CDN
- SSL
- Nginx
- DNS
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍泛域名相关操作，涵盖 DNS 泛域名解析（主机记录、记录类型等）、基于 Let’s Encrypt 与 acme.sh 的 SSL 泛域名证书申请，以及腾讯云 CDN 泛域名分发，附 CentOS 的 Nginx 安装配置及
  HTTPS 跳转设置。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:bbb3352ad3ee461320342d88160f04eb9908c80960cd75931e826120a15c546b
---

> **原文标题**：浅谈泛域名：解析、证书、分发
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/8967398c>
> **发布日期**：2018-09-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文主要介绍这些内容：
**DNS 泛域名解析**、**SSL 泛域名证书申请**、**CDN 泛域名加速（分发）。**

- 前置：本文中 DNS 服务商 [DNSPod](/link.html?target=https://www.dnspod.cn) ，SSL 证书由 [Let’s Encrypt](/link.html?target=https://letsencrypt.org) 颁发，CDN 使用 [腾讯云 CDN](/link.html?target=https://cloud.tencent.com/product/cdn-scd) 。
- 环境：基础的操作环境：主机: **CentOS 7.4** 、服务器: **Nginx** 、其他：`acme.sh` 。
- 附录：介绍 CentOS 的 Nginx 安装和配置。

## 一、DNS 域名解析

> 谈及 DNS 解析，一般有这几点要素：**主机记录**、**记录类型**、**线路类型**、**记录值**、**TTL** 。

- **主机记录（*@, *,xxx*）** 假设根域名： `domain.com`

| 主机记录 | 解释 | 解析后网址 |
| --- | --- | --- |
| @ | 直接对主域名解析 | `domain.com` |
| ***** | **泛域名解析，匹配所有二级域名** | `*.domain.com` |
| www | 对二级域名为 www 的网址解析 | `www.domain.com` |
| xxx | 对二级域名为 xxx 的网址解析 | `xxx.domain.com` |

- 记录类型 （***A,CNAME,TXT,NS,显性 URL ,隐性 URL***）

`A` 记录：解析到具体的 *服务器 IP 地址* ；`CNAME` ：解析到另一域名（**比如 CDN 的加速域名**），*通过另一域名获取服务器 IP 地址* 。

`显性 URL` 则是使用 301 跳转 *重定向* 域名，而 `隐性URL` 本质上只是一个 *嵌套 iframe* （一个是 DNS 服务器做重定向，一个是 DNS 服务器套一个网页）。`NS` 则是用来换 DNS 服务商时使用。

[![DNS 域名解析 - 记录类型](./images/01.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@浅谈网站泛域名/01.avif)DNS 域名解析 - 记录类型

## 二、SSL 泛域名证书申请

> 支持 **免费** 泛域名证书申请的只有 Let’s Encrypt 了。

有兴趣可以去其官网看看，每次申请可以获取三个月证书时间，所以此处借助工具：[acme.sh](https://github.com/Neilpang/acme.sh)

安装方法也非常简单，见其中文帮助文档：[acme.sh-说明](https://github.com/Neilpang/acme.sh/wiki/%E8%AF%B4%E6%98%8E) ，在本文中简单的记录一下：

### （1）安装 [acme.sh](/link.html?target=http://acme.sh)

```sh
curl https://gcore.jsdelivr.net/gh/Neilpang/acme.sh/acme.sh | INSTALLONLINE=1  sh
```

### （2）生成证书：DNS 方式

需要先登录 dnspod 获取 API 的 ID 和 Key 。

```sh
export DP_Id="1234"
export DP_Key="sADDsdasdgdsf"
acme.sh --issue --dns dns_dp -d domain.com -d *.domain.com
```

### （3）安装证书

```sh
acme.sh --installcert -d domain.com \
 --key-file /etc/pki/nginx/domain.key \
 --fullchain-file /etc/pki/nginx/fullchain.cer \
 --reloadcmd "service nginx force-reload"
```

### （4）更新证书

> 目前证书在 60 天以后会自动更新, 你无需任何操作。

### （5）自动更新 [acme.sh](/link.html?target=http://acme.sh)

```sh
acme.sh --upgrade --auto-upgrade
```

## 三、CDN 泛域名分发

这里使用的是腾讯云的 CDN （阿里云也是可以的），前置条件：**备案 + 验证** 。

[![申请泛域名分发](./images/02.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@浅谈网站泛域名/02.avif)申请泛域名分发

除了需要验证外，其余的添加方法与普通 CDN 域名加速的设置项均相同。但是有一点需要注意：

全站 Https，泛域名的 SSL 证书 **必须要部署到 CDN** 上，否则 CDN 会用腾讯云的证书然后就证书不符报错啦。

[![部署证书（可以不开强制跳转）](./images/03.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@浅谈网站泛域名/03.avif)部署证书（可以不开强制跳转）

## 四、附录

### （1）CentOS 配置 Nginx

#### 1.安装 Nginx

```sh
yum install -y nginx
```

#### 2.启动 Nginx

```sh
systemctl start nginx.service
```

#### 3.设为开机自启

```sh
systemctl enable nginx.service
```

#### 4.Nginx 配置信息

- 网站文件存放默认目录：`/usr/share/nginx/html`
- 网站默认站点配置文件：`/etc/nginx/conf.d/default.conf`
- 自定义站点配置文件：`/etc/nginx/conf.d/`
- 全局配置文件：`/etc/nginx/nginx.conf`

### （2）Nginx 配置 Http 跳转 Https

> 均修改全局配置文件 `nginx.conf` 。

#### 1.开启 443 监听

```
server {
    listen       443 ssl http2 default_server;
    listen       [::]:443 ssl http2 default_server;
    server_name  inkss.cn;
    root         /usr/share/nginx/html;
    ssl_certificate "/etc/pki/nginx/fullchain.cer";
    ssl_certificate_key "/etc/pki/nginx/inkss.key";
    ssl_session_cache shared:SSL:1m;
    ssl_session_timeout  10m;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;
    ...
}
```

#### 2.Http 跳转 Https

在监听 80 的函数内添加 `rewrite ^(.*)$ https://$host$1 permanent;`：

```
server {
    listen       80 default_server;
    listen       [::]:80 default_server;
    server_name  inkss.cn;
    root         /var/www/html;
    rewrite ^(.*)$ https://$host$1 permanent;
    ...
}
```
