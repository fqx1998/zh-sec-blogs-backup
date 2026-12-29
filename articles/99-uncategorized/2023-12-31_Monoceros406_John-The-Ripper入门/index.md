---
title: John-The-Ripper入门
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/12/31/John-The-Ripper%E5%85%A5%E9%97%A8
published_at: '2023-12-31'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 渗透测试
summary: John-The-Ripper入门哈希破解自动破解： 1john --wordlist=/usr/share/wordlists/rockyou.txt hash_to_crack.txt 如果不能很好的自动识别哈希类型，需要hash-identifier识别，并使用指定语法破解：
  1john --format=raw...
license: 版权归原作者所有
content_hash: sha256:ae992c3a99c462f4f3c58b7dccf64936f81cd806ffab4798ed81d7258f2ba951
---

> **原文标题**：John-The-Ripper入门
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/12/31/John-The-Ripper%E5%85%A5%E9%97%A8>
> **发布日期**：2023-12-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 哈希破解

自动破解：

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt hash_to_crack.txt
```

如果不能很好的自动识别哈希类型，需要hash-identifier识别，并使用指定语法破解：

```bash
john --format=raw-md5 --wordlist=/usr/share/wordlists/rockyou.txt hash_to_crack.txt
```

查看所有支持的格式：

```bash
john --list=formats
```

## 破解Windows身份验证

```bash
john --format=nt --wordlist=/usr/share/wordlists/rockyou.txt ntlm.txt
```

## 破解shadow

其中local_passwd和local_shadow分别为/etc/passwd和/etc/shadow的副本：

```bash
unshadow loca_passwd local_shadow > unshadowed.txt
```

提供给john破解：

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt --format=sha512crypt unshadowed.txt
```

## 单哈希破解模式

将哈希改为john的文件格式，例如更改文件hashes.txt：

```
mike:1efee03cdcb96d90ad48ccc7b8666033
```

然后丢给john：

```bash
john --single --format=xxx hashes.txt
```

## 自定义规则

略。

## zip、rar、ssh密码破解

```bash
zip2john zipfile.zip > zip_hash.txt
john --wordlist=/usr/share/wordlist/rockyou.txt zip_hash.txt

rar2john rarfile.rar > rar_hash.txt
john --wordlist=/usr/share/wordlists/rockyou.txt rar_hash.txt

ssh2john id_rsa > id_rsa_hash.txt
john --wordlist=/usr/share/wordlists/rockyou.txt id_rsa_hash.txt
```
