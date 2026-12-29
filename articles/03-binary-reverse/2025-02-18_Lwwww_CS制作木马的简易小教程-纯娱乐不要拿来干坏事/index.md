---
title: CS制作木马的简易小教程（纯娱乐不要拿来干坏事！）
author: Lwwww
blog_name: Lwwww's Blog
blog_url: https://lwwww.top/
source_url: https://lwwww.top/2025/02/18/CS%E5%88%B6%E4%BD%9C%E6%9C%A8%E9%A9%AC%E7%9A%84%E7%AE%80%E6%98%93%E5%B0%8F%E6%95%99%E7%A8%8B%EF%BC%88%E7%BA%AF%E5%A8%B1%E4%B9%90%E4%B8%8D%E8%A6%81%E6%8B%BF%E6%9D%A5%E5%B9%B2%E5%9D%8F%E4%BA%8B%EF%BC%81%EF%BC%89
published_at: '2025-02-18'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Hexo Theme Keep
summary: Hexo Theme Keep
license: 版权归原作者所有
content_hash: sha256:b315444c8d9fc33c15492b89ef1e6084e8a283c221abf3bda1b7185861aafc99
---

> **原文标题**：CS制作木马的简易小教程（纯娱乐不要拿来干坏事！）
> **作者 / 博客**：Lwwww（[Lwwww's Blog](https://lwwww.top/)）
> **原文链接**：<https://lwwww.top/2025/02/18/CS%E5%88%B6%E4%BD%9C%E6%9C%A8%E9%A9%AC%E7%9A%84%E7%AE%80%E6%98%93%E5%B0%8F%E6%95%99%E7%A8%8B%EF%BC%88%E7%BA%AF%E5%A8%B1%E4%B9%90%E4%B8%8D%E8%A6%81%E6%8B%BF%E6%9D%A5%E5%B9%B2%E5%9D%8F%E4%BA%8B%EF%BC%81%EF%BC%89>
> **发布日期**：2025-02-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

想要制作小木马控制一下你的亲朋好友或者窥探一下女神的隐私吗

那就让我来教教你

首先就是得有个VPS云服务器，我就只学了cs制作exe文件的木马还有一种shellcode我还没研究所以就以window下的exe当例子咯

先去极核那边把这个cs下上<https://get-shell.com/1554.html>

强烈推荐极核网站真的很好🤩

然后先说一下这个的原理，我找到的几个教程全是步骤没有原理导致我笨笨的在kali里面捯饬

cs的使用是分为客户端和服务端的，服务端必须是linux环境，然后按照公网的来的话，就是需要你在Linux环境下开启server的服务，让cs客户端能够和服务端连接上去，只有这样cs才能启动，

然后放几个我看的教程链接 [工具分享 | CobaltStrike安装与简单使用](https://mp.weixin.qq.com/s/5uZiJECpPw8pfLc0JstZ0g)

我的服务器的环境是centos 这个是[centos的java环境配置](https://blog.csdn.net/Xx47585874/article/details/124849471?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522e28769ae6fb6d0ed23b60bd85ff4db25%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=e28769ae6fb6d0ed23b60bd85ff4db25&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~top_positive~default-1-124849471-null-null.142%5Ev101%5Epc_search_result_base3&utm_term=centos%E5%AE%89%E8%A3%85java&spm=1018.2226.3001.4187)

首先就是服务端需要Java环境,具体的其他操作可以去网上查，我只说我用的最方便无脑的方法

利用[yum](https://so.csdn.net/so/search?q=yum&spm=1001.2101.3001.7020)源来安装jdk（此方法不需要配置环境变量）
 查看yum库中的java安装包 ：`yum -y list java*`
 安装需要的jdk版本的所有java程序：yum -y install java-1.8.0-openjdk* (安装完之后，默认的安装目录是在: /usr/lib/[jvm](https://so.csdn.net/so/search?q=jvm&spm=1001.2101.3001.7020)/java-1.8.0-openjdk-1.8.0.151-1.b12.el7_4.x86_64)

然后输入java -version

![image](http://images.lwwww.top/images/20250218190410161.png)

这样就是正常了

然后这个时候你的安装包应该是下好了解压之后是这样的

![image](http://images.lwwww.top/images/20250218190415756.png)

去把Server想办法放到服务端里面，用什么协议也好，传zip也行，我是直接finalshell拖进去的，完成后进入到Server的目录下对teamserver文件增加执行权限 `chmod +x teamserver` 然后就得把这个服务端的服务起来了

在下一步之前你要知道如果你是买的云服务器的话，你必须要干的一件事就是去安全组里面把入规则改一下，运行all 对你设定的端口进行tcp连接，如果不太懂得话那就按照我这个样子改一下就欧克

![image](http://images.lwwww.top/images/20250218190420845.png)

记得也要在Linux本机上面开放端口

开放端口

**firewall-cmd –zone=public –add-port=5672/tcp –permanent** # 开放5672端口

**firewall-cmd –zone=public –remove-port=5672/tcp –permanent** #关闭5672端口

**firewall-cmd –reload** # 配置立即生效

改成50050端口就行这是cs默认得，记得一定要进行配置立即生效的命令要不然要等很久

1、启动服务端。

./teamserver 127.0.0.1 passwd #127.0.0.1服务端真实IP（最好写公网ip） 后面密码随意。

![image](http://images.lwwww.top/images/20250218190513450.png)

大概是这样，如果报错了记得问ai解决，应该是问题不大了

然后就是去客户端把cs连上了

![image](http://images.lwwww.top/images/20250218190426297.png)

![image](http://images.lwwww.top/images/20250218190429273.png)

HOST就是你服务器的公网ip port都是自定义的不被占用就是，默认都是50050 password就是你命令里面设置那个

以上属于是调试cs了，然后下面才是目的—生成木马

![image](http://images.lwwww.top/images/20250218190439982.png)

![image](http://images.lwwww.top/images/20250218190443691.png)

![image](http://images.lwwww.top/images/20250218190449174.png)

然后有监听了就去生成exe

![image](http://images.lwwww.top/images/20250218190501079.png)

![image](http://images.lwwww.top/images/20250218190455140.png)

然后你就可以有一个小木马咯

记得不要扔到微步或者别的云沙箱 赵师傅告诉我说如果扔进去了你的这个exe的服务器ip会被记住然后就很难过免杀了

以后有空我再去研究一下如果过免杀哈哈
