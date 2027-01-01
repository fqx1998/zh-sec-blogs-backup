---
title: 第一章-应急响应-webshell查杀
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/03/19/%E7%AC%AC%E4%B8%80%E7%AB%A0-%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94-webshell%E6%9F%A5%E6%9D%80
published_at: '2024-03-19'
archived_at: '2027-01-02'
category: 01-web-security
tags: []
summary: 简介123456by:https://xj.edisec.net/challenges/25靶机账号密码 root xjwebshell1.黑客webshell里面的flag flag{xxxxx-xxxx-xxxx-xxxx-xxxx}2.黑客使用的什么工具的shell
  github地址的md5 flag{md5}3...
license: 版权归原作者所有
content_hash: sha256:568d1c4f93710ee4755fc8a85715015bf5e425aab3e3575b90013667da085233
---

> **原文标题**：第一章-应急响应-webshell查杀
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/03/19/%E7%AC%AC%E4%B8%80%E7%AB%A0-%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94-webshell%E6%9F%A5%E6%9D%80>
> **发布日期**：2024-03-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/25
靶机账号密码 root xjwebshell
1.黑客webshell里面的flag flag{xxxxx-xxxx-xxxx-xxxx-xxxx}
2.黑客使用的什么工具的shell github地址的md5 flag{md5}
3.黑客隐藏shell的完整路径的md5 flag{md5} 注 : /xxx/xxx/xxx/xxx/xxx.xxx
4.黑客免杀马完整路径 md5 flag{md5}
```

### 1.黑客webshell里面的flag

查找webshell

```
grep -nr "eval" .
```

然后发现 /var/www/html/include/gz.php

还有一个隐藏的shell

/var/www/html/include/Db/.Mysqli.php

```
flag{027ccd04-5065-48b6-a32d-77c704a5e26d}
```

### 2.黑客使用的什么工具的shell

webshell分析
拿去分析
可知是哥斯拉
[BeichenDream/Godzilla: 哥斯拉 (github.com)](https://github.com/BeichenDream/Godzilla)

```
echo -n "date" |md5sum |cut -d " " -f1
flag{39392de3218c333f794befef07ac9257}
```

### 3.黑客隐藏shell的完整路径的md5 flag{md5}

```
同上
/var/www/html/include/Db/.Mysqli.php
flag{aebac0e58cd6c5fad1695ee4d1ac1919}
```

### 4.黑客免杀马完整路径

```
/var/www/html/wap/top.php
查看日志
/var/log/apache2/access.log   发现有RCE 跟进分析
flag{eeff2eabfd9b7a6d26fc1a53d3f7d1de}
```
