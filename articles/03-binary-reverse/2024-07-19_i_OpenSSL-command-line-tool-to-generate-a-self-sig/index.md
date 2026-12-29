---
title: OpenSSL command line tool to generate a self signed certificate.
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2024/07/openssl
published_at: '2024-07-19'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Fun
- CS
summary: 创建 san.cnf 配置文件，用于定义证书的详细信息，包括国家、组织、域名等。 定义扩展属性，如 subjectAltName。 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
  20 21 22 23 24 25 26 27 28 [ req ] default_bit...
license: 版权归原作者所有
content_hash: sha256:62007be08dbec71aa4fb6a7edeb5e576b4f73979990e1c0b979cb685952cb7a5
---

> **原文标题**：OpenSSL command line tool to generate a self signed certificate.
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2024/07/openssl>
> **发布日期**：2024-07-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

July 19, 2024

[#Fun](/tags/Fun/)
[#CS](/tags/CS/)

6 min read

目录

### 创建 `san.cnf`

- 配置文件，用于定义证书的详细信息，包括国家、组织、域名等。
- 定义扩展属性，如 subjectAltName。

```
[ req ]
default_bits       = 256
default_md         = sha256
default_keyfile    = key.pem
prompt             = no
encrypt_key        = no
distinguished_name = dn
req_extensions     = req_ext
x509_extensions    = v3_ca

[ dn ]
C=HK
ST=Hong Kong
L=Hong Kong
O=Example Organization
OU=IT Department
emailAddress=[email protected]
CN = example.hk

[ req_ext ]
subjectAltName = @alt_names

[ v3_ca ]
subjectAltName = @alt_names

[ alt_names ]
IP.1 = 192.168.1.1
DNS.1 = example.hk
```

### 生成 ECDSA 私钥：

```sh
openssl ecparam -genkey -name prime256v1 -out ecdsa_private.key
```

### 生成证书签名请求 (CSR)：

```sh
openssl req -new -key ecdsa_private.key -out ecdsa.csr -config san.cnf
```

### 生成自签名证书：

```sh
openssl x509 -req -in ecdsa.csr -signkey ecdsa_private.key -out ecdsa_certificate.crt -days 365 -extensions v3_ca -extfile san.cnf
```

自签名 ECDSA 证书和私钥就生成完成了

### 检查生成的证书：

```sh
openssl x509 -in ecdsa_certificate.crt -text -noout
```

[#Fun](/tags/Fun/)
[#CS](/tags/CS/)

### Similar articles:

- [PWNable.kr 肥肠适合初学者](/2023/07/pwnablekr/)
- [It happened after Ubuntu Auto-Remove iproute2](/2024/07/auto-remove-network-manager/)
- [My Nix Journey - Use Nix on Ubuntu](/2024/07/my-nix-journey-use-nix-on-ubuntu/)
- [小众点评](/2024/07/dianping/)
- [旅游相关的一些 list](/2024/07/travel-list/)
