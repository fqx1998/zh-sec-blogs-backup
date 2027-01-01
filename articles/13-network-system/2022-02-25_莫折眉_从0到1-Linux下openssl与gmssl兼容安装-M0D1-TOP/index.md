---
title: 【从0到1】Linux下openssl与gmssl兼容安装 | M0D1.TOP
author: 莫折眉
blog_name: 莫折眉的风暴枢纽 | M0D1.TOP
blog_url: https://m0d1.top/
source_url: https://m0d1.top/2022/02/25/opensslandgmssl
published_at: '2022-02-25'
archived_at: '2027-01-01'
category: 13-network-system
tags:
- linux
summary: 【从0到1】Linux下openssl与gmssl兼容安装
license: 版权归原作者所有
content_hash: sha256:7b7eb603e6673283020766bd6463769c5550bc0624e416891b91835cd8b8f4f4
---

> **原文标题**：【从0到1】Linux下openssl与gmssl兼容安装 | M0D1.TOP
> **作者 / 博客**：莫折眉（[莫折眉的风暴枢纽 | M0D1.TOP](https://m0d1.top/)）
> **原文链接**：<https://m0d1.top/2022/02/25/opensslandgmssl>
> **发布日期**：2022-02-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

先安装openssl！再安装gmssl！

先安装openssl！再安装gmssl！

先安装openssl！再安装gmssl！

为了让这两个东西共存

近日折腾良久，虚拟机快照回溯了无数遍

最终得出结论：gmssl这项目是真不行（

# 0. 背景介绍

[TLS协议分析 与 现代加密通信协议设计 - Tech Explorer (helong.info)](https://blog.helong.info/blog/2015/09/07/tls-protocol-analysis-and-crypto-protocol-design/)

[关于GmSSL](http://gmssl.org/)

[GMSSL - 国密SSL实验室](https://www.gmssl.cn/gmssl/index.jsp)

# 1. openssl 安装

```bash
sudo apt-get install openssl
```

安装好后输入

```bash
openssl version
```

检查是否安装成功：

![](./images/01.webp)

# 2. gmssl安装

进入

<https://github.com/guanzhi/GmSSL>

把整个项目download下来

然后解压、进入相关文件夹：

```bash
unzip GmSSL-master.zip
cd GmSSL-master
```

![](./images/02.webp)

用文本编辑器打开文件Configure:

```bash
vim Configure
```

把第18行改为：

![](./images/03.webp)

(多加个冒号)

保存并退出

然后

```bash
cd /test
vim build.info
```

如法炮制：

![](./images/04.webp)

返回GmSSL-master目录

```bash
./config --prefix=/usr/local/gmssl no-shared
sudo make #可用 -j带一个参数加速，常用 -j4 和 -j8
make install
#添加环境变量↓
echo 'export PATH="$PATH:/usr/local/gmssl/bin"' >> ~/.bash_profile
source ~/.bash_profile
```

最终效果：

![](./images/05.webp)
