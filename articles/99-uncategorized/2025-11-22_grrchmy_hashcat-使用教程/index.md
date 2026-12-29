---
title: hashcat 使用教程
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2025/11/22/hashcat-shi-yong-jiao-cheng
published_at: '2025-11-22'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 使用 Hashcat 获取压缩包的 Hash 值 要使用 Hashcat 破解压…
license: 版权归原作者所有
content_hash: sha256:3143e77084b12bea5fc39af9a351812a88d528515e0433b99ec8ec65802baf0b
---

> **原文标题**：hashcat 使用教程
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2025/11/22/hashcat-shi-yong-jiao-cheng>
> **发布日期**：2025-11-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2025年11月22日2025年11月22日[工具与笔记](https://grrchmy.cn/category/%e5%b7%a5%e5%85%b7%e4%b8%8e%e7%ac%94%e8%ae%b0/)

**使用 Hashcat 获取压缩包的 Hash 值**

要使用 Hashcat 破解压缩包（如 RAR、ZIP）的密码，首先需要提取压缩包的 Hash 值。Hashcat 本身无法直接提取 Hash 值，因此需要借助其他工具（如 John the Ripper 提供的工具）来完成这一步。以下是具体步骤：

### **1. 准备工具**

- **John the Ripper**：包含提取 Hash 的工具，例如 `rar2john`、`zip2john`。
- **Hashcat**：用于暴力破解或字典破解。

### **2. 提取 Hash 值**

#### **（1）RAR 文件**

- 使用

`rar2john`

提取 Hash：

“`bash
Bash

复制代码rar2john yourfile.rar > hash.txt
“`

这会将 RAR 文件的 Hash 值保存到

`hash.txt`

文件中。

#### **（2）ZIP 文件**

- 使用

`zip2john`

提取 Hash：

“`bash
Bash

zip2john yourfile.zip > hash.txt
“`

#### **（3）7z 文件**

- 使用

`7z2john.pl`

（Perl 脚本）提取 Hash：

“`bash
Bash

复制代码perl 7z2john.pl yourfile.7z > hash.txt
“`

### **3. 使用 Hashcat 破解**

- 确保 Hash 值已保存到 `hash.txt` 文件中。
- 使用 Hashcat 运行破解命令：

“`bash
Bash

hashcat -m -a hash.txt wordlist.txt
hashcat -m 13600 -a 0 hash.txt rockyou.txt
“`

- `<hash_type>`

  ：根据文件类型选择合适的模式，例如：

  - RAR：`-m 12500`
  - ZIP：`-m 13600`
  - 7z：`-m 11600`
- `<attack_mode>`：攻击模式，例如字典攻击（`-a 0`）。
- `wordlist.txt`：字典文件路径。

[hashcat 使用教程](https://grrchmy.cn/2025/11/22/hashcat-shi-yong-jiao-cheng/)
<https://grrchmy.cn/2025/11/22/hashcat-shi-yong-jiao-cheng/>

作者
:   清屿

发布于
:   2025年11月22日

更新于
:   2025年11月22日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#hashcat](https://grrchmy.cn/tag/hashcat/)
