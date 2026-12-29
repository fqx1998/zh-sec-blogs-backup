---
title: Tomcat 开启 https支持
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2017-08-21/1
published_at: '2017-08-21'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web安全
summary: 0x00 配置keystore 要使用ssl connector，必须先创建一个keystore。他包含了服务器中被客户端用于验证服务器的数字证书。一旦客户端接受了这个证书，客户端就可以使用public key去加密他们要发送的数据。而服务器，拥有一个private
  key，作为唯一解密数据的密钥。 进入JDK环境的b...
license: 版权归原作者所有
content_hash: sha256:2c6223de47a8f257676c368cabe6aabbf57c029e91139b20c46e507b748ab199
---

> **原文标题**：Tomcat 开启 https支持
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2017-08-21/1>
> **发布日期**：2017-08-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2017.08.21·
倾旋

## 0x00 配置keystore

要使用ssl connector，必须先创建一个keystore。他包含了服务器中被客户端用于验证服务器的数字证书。一旦客户端接受了这个证书，客户端就可以使用public key去加密他们要发送的数据。而服务器，拥有一个private key，作为唯一解密数据的密钥。

进入JDK环境的bin目录，调用keytool来完成我们的证书生成：

`keytool -genkey -alias tomcat -keyalg RSA`

- -genkey:创建一个public-private key pair
- -alias tomcat：用户别名为tomcat
- -keyalg RSA： 使用RSA算法。 MD5算法也是被支持的，但是建议使用RSA获得更好的兼容。

[![生成证书](./images/01.webp)](https://images.payloads.online/e5c1e982-4f5e-11ec-93d0-00d861bf4abb.jpg)

生成证书后，此证书会被保存在当前用户主目录下。

## 0x01 修改配置文件

找到tomcat目录下的`conf/server.xml`，将原来的`Connector` 更改一下即可。

```xml
<!--

    <Connector port="8443" protocol="HTTP/1.1" SSLEnabled="true"

               maxThreads="150" scheme="https" secure="true"

               clientAuth="false" sslProtocol="TLS" />

    -->
```

改成：

```xml
<Connector port="端口" protocol="org.apache.coyote.http11.Http11Protocol"
                maxThreads="150" SSLEnabled="true" scheme="https" secure="true"
                clientAuth="false" sslProtocol="TLS"
                keystoreFile="keystore文件路径"
          keystorePass="口令" />
```

重启tomcat后生效~

[←Windows下命令行下载文件总结](https://payloads.online/archivers/2017-11-08/1/)[记一次某Cms的审计→](https://payloads.online/archivers/2017-08-18/1/)
