---
title: Windows应急-应急与研判训练计划 一
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/6a860d4
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:6993a180ea51839c3fa998d2efa25f8bca9b6e928bc9247bdc0ecfd70e1a8754
---

> **原文标题**：Windows应急-应急与研判训练计划 一
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/6a860d4>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![/posts/6a860d4/images/8debf0c317d064845d5c1a246072fefc.png](./images/01.webp)

远程连接一下桌面，看一下题目要求

```
请找出攻击者攻击成功的端口，如多个端口，则从小到大{x,x,x,}进行提交
请找出攻击者上传的恶意文件名
请找出攻击者最终攻击成功的端口
请找出攻击者最终攻击成功端口的IP
请找出攻击者最后接管服务器的IP
```

先检查一下本地开启了什么服务

```shell
netstat -nao
```

![/posts/6a860d4/images/94387aae53d5f869724b52db903c0dff.png](./images/02.png)

目前看不出来哪个端口是攻击成功的端口，再去看看日志吧
小皮面板的php和Apache文件的日志没有东西，Nginx的日志文件，大多数是ip访问失败，统计一下。

```
awk "{print $1}" access.log | sort | uniq -c
```

![/posts/6a860d4/images/0625467981a425efc2e783f2279b62d9.png](./images/03.webp)

发现除了127.0.0.1就是`192.168.18.133`，可以确定攻击者的ip是这个，再去看一下日志中执行的命令

```
awk "{print $7}" access.log | uniq -c
```

![/posts/6a860d4/images/d839dd43fec1f3019671854267f7516a.png](./images/04.webp)

发现尝试访问phpinfo，由此可以推断，恶意文件的命名时`newfile1.php`
在`C:\phpstudy_pro\WWW\dedecms\a`找到了这个文件，查看一下

![/posts/6a860d4/images/52645ea5b6f13e90d605563598cef543.png](./images/05.webp)

确信是一句话木马，恶意文件是`newfile1.php`

打开流量包文件，过滤`ip.dst == 192.168.18.133`，过滤出攻击机，统计攻击端点，

![/posts/6a860d4/images/e036e7a58e347b5aeb8dd24cf49687b2.png](./images/06.png)

发现最后攻击的端口

打开桌面的`FullEventLogView`发现有许多与攻击机同段的ip，猜测为托管的服务器ip

![/posts/6a860d4/images/255c597cbc5e79fe040f73ee33c93dc9.png](./images/07.webp)

最后得到的端口为21，3389，8080

1 请找出攻击者攻击成功的端口，如多个端口，则从小到大{x,x,x,}
flag{21,3389,8080}

2 请找出攻击者上传的恶意文件名
flag{newfile1.php}

3 请找出攻击者最终攻击成功的端口
flag{3389}

4 请找出攻击者最终攻击成功端口的IP
flag{192.168.18.133}

5 请找出攻击者最后接管服务器的IP
flag{192.168.18.1}
