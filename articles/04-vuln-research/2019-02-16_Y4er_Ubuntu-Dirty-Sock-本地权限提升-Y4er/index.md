---
title: Ubuntu Dirty Sock 本地权限提升 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/ubuntu-dirty-sock
published_at: '2019-02-16'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- CVE
- ubuntu
summary: 在2019年1月，由于snapd API中的错误，多个版本的Ubuntu被发现本地权限提升漏洞。
license: 版权归原作者所有
content_hash: sha256:1139246d08fea1e4843fc99af59ba96e8ddfecd649ad63df4fe3574eabd4c565
---

> **原文标题**：Ubuntu Dirty Sock 本地权限提升 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/ubuntu-dirty-sock>
> **发布日期**：2019-02-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[漏洞复现](/categories/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/)

# Ubuntu Dirty Sock 本地权限提升

在2019年1月，由于snapd API中的错误，多个版本的Ubuntu被发现本地权限提升漏洞。

Y4er2019年2月16日2 分钟阅读

[#CVE](/tags/CVE/)[#ubuntu](/tags/ubuntu/)

文章目录

[漏洞原因](#漏洞原因)[影响版本](#影响版本)[漏洞利用](#漏洞利用)[方法一](#方法一)[方法二](#方法二)[参考链接](#参考链接)

在2019年1月，由于snapd API中的错误，多个版本的Ubuntu被发现本地权限提升漏洞。

## 漏洞原因

默认情况下，Ubuntu附带了snapd，但是如果安装了这个软件包，任何发行版都应该可利用。运行以下命令，如果你`snapd`是2.37.1或更高，你是安全的。

```bash
$ snap version
snap    2.34.2
snapd   2.34.2
series  16
ubuntu  16.04
kernel  4.15.0-29-generic
```

![image.jpg](./images/01.webp)

## 影响版本

- Ubuntu 18.10
- Ubuntu 18.04 LTS
- Ubuntu 16.04 LTS
- Ubuntu 14.04 LTS

## 漏洞利用

poc链接：<https://github.com/initstring/dirty_sock>

### 方法一

先在[Ubuntu SSO](https://login.ubuntu.com/)创建账号，然后本地生成密钥：

```bash
ssh-keygen -t rsa -C "<you email>"
```

![image.jpg](./images/02.webp)

然后把当前用户下`/.ssh/`目录下的`id_rsa.pub`（公钥）拷到你账户的[ssh-keys](https://login.ubuntu.com/ssh-keys)中。

![image.jpg](./images/03.webp)

执行第一个poc

```bash
python3 dirty_sockv1.py -u "you@yourmail.com" -k "id_rsa的路径"
```

![image.jpg](./images/04.webp)

出现错误，因为没有开启ssh服务。

```bash
sudo apt install openssh-server
```

重新执行下

![image.jpg](./images/05.webp)

如果成功，`sudo -i`即可获取root权限。

### 方法二

直接执行poc

```bash
python3 ./dirty_sockv2.py
```

![image.jpg](./images/06.webp)

如果成功，会创建一个账号密码都为`dirty_sock`的用户，su命令切换过去，然后通过sudo就可以切换为root了。

如果遇到了`No passwd entry for user 'dirty_sock'`的问题，则查看下图中的任务进度，等到doing任务执行完之后再进行尝试，如果仍不行，请使用方法一。

![image.jpg](./images/07.webp)

## 参考链接

<https://usn.ubuntu.com/3887-1/>

<https://wiki.ubuntu.com/SecurityTeam/KnowledgeBase/SnapSocketParsing>

<https://github.com/initstring/dirty_sock>

[← 上一篇**记一次渗透之从后台到提权**](/posts/pentest-03-12/)

[下一篇 →**PHP利用Apache、Nginx的特性实现免杀Webshell**](/posts/apache-nginx-webshell/)

Continue reading

## 相关文章

[漏洞复现](/categories/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/)2019年1月7日1 分钟阅读

## [CVE-2017-8570 自动化](/posts/cve-2017-8570/)

CVE-2017-8570是一个PowerPoint演示文稿的漏洞，利用方法简单且危害较大。攻击者只需要将生成的恶意ppsx（ppsx是office2007版以后的演示文稿的保存格式）文档发送给用户，用户打开放映后就会中招。

[#CVE](/tags/CVE/)

[→](/posts/cve-2017-8570/)

[漏洞复现](/categories/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/)2018年12月20日3 分钟阅读

## [Typora Remote Command Execution](/posts/typora-exec/)

Typora是一个颜值和实力并存的markdown编辑器，我也在用。Typora基于Electron框架进行开发，今天看到了就复现下这个漏洞。

[#remote](/tags/remote/)[#command](/tags/command/)[#typora](/tags/typora/)

[→](/posts/typora-exec/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年9月26日1 分钟阅读

## [CVE-2023-42793 JetBrains TeamCity 权限绕过](/posts/cve-2023-42793-jetbrains-teamcity-auth-bypass-rce/)

唯一作用就是从RequestInterceptors对象中拿到myPreHandlingDisabled字段值，然后移除掉//RPC2。

[#TeamCity](/tags/TeamCity/)[#JetBrains](/tags/JetBrains/)[#CVE](/tags/CVE/)[#RCE](/tags/RCE/)

[→](/posts/cve-2023-42793-jetbrains-teamcity-auth-bypass-rce/)
