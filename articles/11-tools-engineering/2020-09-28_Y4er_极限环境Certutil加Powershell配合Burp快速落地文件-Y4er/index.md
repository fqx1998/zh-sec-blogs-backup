---
title: 极限环境Certutil加Powershell配合Burp快速落地文件 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/certutil-powershell-write-file
published_at: '2020-09-28'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags:
- Certutil
- PowerShell
- Burp Suite
summary: 而在使用certutil base64通过echo写文件时，echo会在每行的末尾追加一个空格，加上http传输的URL编码问题，有一些傻逼环境总是decode时候出错，而且一些几十几百k的文件，一行一行echo实在是拉跨。
license: 版权归原作者所有
content_hash: sha256:b0c9f8a07593546a9bef2cd316e6999d794899ed3a1d1cc01606b6a194febb5b
---

> **原文标题**：极限环境Certutil加Powershell配合Burp快速落地文件 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/certutil-powershell-write-file>
> **发布日期**：2020-09-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# 极限环境Certutil加Powershell配合Burp快速落地文件

而在使用certutil base64通过echo写文件时，echo会在每行的末尾追加一个空格，加上http传输的URL编码问题，有一些傻逼环境总是decode时候出错，而且一些几十几百k的文件，一行一行echo实在是拉跨。

Y4er2020年9月28日2 分钟阅读

[#Certutil](/tags/Certutil/)[#PowerShell](/tags/PowerShell/)[#Burp Suite](/tags/Burp%20Suite/)

文章目录

[环境问题](#环境问题)[解决](#解决)

## 环境问题

碰到一些极限环境，比如站库分离只出dns的时候，想上线cs的马，但是文件迟迟不能落地，相信很多人都会想到certutil等工具。

## 解决

而在使用certutil base64通过echo写文件时，echo会在每行的末尾追加一个空格，加上http传输的URL编码问题，有一些傻逼环境总是decode时候出错，而且一些几十几百k的文件，一行一行echo实在是拉跨。所以用powershell配合bp的爆破模块来写文件，然后 `certutil -decode` 就完事了，轻松省心。

```powershell
powershell -c "'a' | Out-File C:\1.txt -Append"
```

写文件的时候通过bp的爆破模块去单线程写入文件，举一个请求包的例子。

```
/login HTTP/1.1
Host: baidu.com

cmd=powershell -c "'§§' | Out-File C:\1.txt -Append"
```

设置参数

![image.png](./images/01.webp)

设置certutil encode的txt字典

![image.png](./images/02.webp)

勾上URL编码

![image.png](./images/03.webp)

设置单线程，你也可以设置每次请求之后sleep 1秒。

![image.png](./images/04.webp)

冲完之后落地到目标的txt文件和本地的txt文件hash一致，decode之后的文件hash仍然一致。

本地还原文件的hash

![image.png](./images/05.webp)

落地到目标还原之后的文件hash

![image.png](./images/06.webp)

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**Java Agent实现反序列化注入内存shell**](/posts/javaagent-tomcat-memshell/)

[下一篇 →**Spring Cloud SnakeYAML 一键注册cmd shell和reGeorg**](/posts/spring-cloud-snakeyaml-shell-regeorg/)

Continue reading

## 相关文章

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2020年8月27日3 分钟阅读

## [Cobalt Strike Powershell 过卡巴免杀上线](/posts/cobalt-strike-powershell-bypass/)

把FromBase64String改成FromBase65String就不杀了，那就解决掉FromBase64String，直接改成byte数组。

[#PowerShell](/tags/PowerShell/)

[→](/posts/cobalt-strike-powershell-bypass/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2023年9月1日1 分钟阅读

## [devtunnel 微软的隧道工具](/posts/devtunnel-the-tunneling-tool-of-microsoft/)

当我本地有个python起的web服务时，可以通过devtunnel转发出去。

[#devtunnel](/tags/devtunnel/)[#隧道](/tags/%E9%9A%A7%E9%81%93/)[#工具](/tags/%E5%B7%A5%E5%85%B7/)

[→](/posts/devtunnel-the-tunneling-tool-of-microsoft/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2022年9月30日2 分钟阅读

## [梦游一次从jmx到rce](/posts/from-jmx-to-rce/)

service:jmx:rmi:///jndi/rmi://1.1.1.157:9003/jmxrmi jconsole连上去之后发现一些敏感的账号密码。

[#jmx](/tags/jmx/)[#RCE](/tags/RCE/)[#pentest](/tags/pentest/)

[→](/posts/from-jmx-to-rce/)
