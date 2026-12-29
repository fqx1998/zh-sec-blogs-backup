---
title: 第一章 应急响应-Linux日志分析
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/fa2a8a9
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:239e3eaf4a6b93f18e3fe64bdb0ce355438e3bed5e16f997d7136a2323bb2959
---

> **原文标题**：第一章 应急响应-Linux日志分析
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/fa2a8a9>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
1.有多少IP在爆破主机ssh的root帐号，如果有多个使用","分割
2.ssh爆破成功登陆的IP是多少，如果有多个使用","分割
3.爆破用户名字典是什么？如果有多个使用","分割
4.登陆成功的IP共爆破了多少次
5.黑客登陆主机后新建了一个后门用户，用户名是多少
```

首先了解一下Linux系统的日志文件存在位置及其所记录的内容

```
/var/log/syslog：记录系统的各种信息和错误。
/var/log/auth.log：记录身份验证相关的信息，如登录和认证失败。
/var/log/kern.log：记录内核生成的日志信息。
/var/log/dmesg：记录系统启动时内核产生的消息。
/var/log/boot.log：记录系统启动过程中的消息。
/var/log/messages：记录系统的广泛消息，包括启动和应用程序信息。
/var/log/secure：记录安全相关的消息。
/var/log/httpd/：记录Apache HTTP服务器的访问和错误日志（若安装了Apache）。
/var/log/nginx/：记录Nginx服务器的访问和错误日志（若安装了Nginx）。
```

首先目录切换到`/var/log`，列出所有的日志文件

```
cd /avr/log
ls -l
```

![/posts/fa2a8a9/images/aa93437f8ad51b6c5d06e19cf84e7289.png](./images/01.webp)

第一个任务：查找爆破SSH的IP，所以我们需要分析auth日志，判断爆破的账号为root，且多次失败，会出现`Failed password for root`

```gdscript3
cat /var/log/auth.log /var/log/auth.log.1 | grep -a "Failed password for root" | awk '{print $11}' | sort | uniq -c | sort -nr
```

使用 `awk` 只提取日志中第 11 列的数据，通常这是尝试登录的源 IP 地址。
`sort`对提取出的ip进行排序。
`uniq -c`排序后的ip去重。
`sort -nr`从大到小排序（n按数字大小排序，r代表逆序）

![/posts/fa2a8a9/images/d35521cd6637cd8e0136362e8965c386.png](./images/02.webp)

1：flag{192.168.200.2,192.168.200.31,192.168.200.32}

第二个任务：查找爆破成功的ip。依旧是auth日志，只不过成功时会回显`Accept`

```gdscript3
cat /var/log/auth.log /var/log/auth.log.1 | grep -a "Accept" | awk '{print $11}' | sort | uniq -c |sort -nr
```

![/posts/fa2a8a9/images/6b46aaf58995bf585f22a27624b61564.png](./images/03.webp)

下面是自己登陆的ip，
2：flag{192.168.200.2}

第三个任务：查找用户名字典
要求查找爆破时的用户名字典，也就是查找爆破过的用户名

```
cat auth.log.1|grep -a "Failed password"| grep -o 'for .* from'|sort -nr|uniq -c
```

`grep -o 'for .* from'`筛选包括`for ... from`的部分

![/posts/fa2a8a9/images/5abb4434bdd0c4416000509b013a6462.png](./images/04.webp)

3：flag{user,hello,root,test3,test2,test1}

第四个任务：查找爆破次数
也就是`192.168.200.2`被爆破了多少次，第一问时就得到了答案

![/posts/fa2a8a9/images/f94e277138d75a3c8702098878c0a04f.png](./images/05.webp)

4：flag{4}

第五个任务：查找后门用户。
可以查找/etc/passwd

```
cat /etc/passwd
```

找到不是系统命名的，且uid在`0~499`开外的

![/posts/fa2a8a9/images/c2315446921cbfe8f501a1bd195ee38a.png](./images/06.webp)

5：flag{test2}
