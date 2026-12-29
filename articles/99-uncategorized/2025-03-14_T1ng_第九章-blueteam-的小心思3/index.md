---
title: 第九章-blueteam 的小心思3
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/c66da69
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:f8efc1e83009f93b244f9a13733ec6de438974d2b3d9bc5fc3e98b72a2c4f7d3
---

> **原文标题**：第九章-blueteam 的小心思3
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/c66da69>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
账号:root 密码:root123 流量包在/result.pcap

1. 审计日志，攻击者下载恶意木马文件的 ip是多少 flag{ip}
2. 审计流量包，木马文件连接密码是什么? flag{xxx}
3. 审计流量包，攻击者反弹的IP和端口是什么? flag{ip:port}
4. 提交黑客上传恶意文件的 md5 md5sum xxx.so
5. 攻击者在服务器内权限维持请求外部地址和恶意文件的地址 flag{http://xxxxxxxxxx/xx.xxx}
```

ssh连接后，ftp把流量包下到本地进行分析

![/posts/c66da69/images/cfa3f824c4eca918e487561b38925853.png](./images/01.webp)

下载恶意木马，过滤器进行过滤，尝试是否使用curl下载

```
http contains "curl"
```

![/posts/c66da69/images/ae71056e55c092f3e29275e3b0df84cb.png](./images/02.webp)

发现下载恶意木马文件的
1、flag{192.168.150.253}

根据第一问知道了木马文件的命名，过滤器直接过滤，而且利用POST传参

```
http contains "shell.php" && http.request.method == "POST"
```

![/posts/c66da69/images/b633ddd6b3dfef1a27fea5b192f7a4f6.png](./images/03.webp)

2、flag{cmd}

第二问同样的过滤器，，依次查找执行的命令

![/posts/c66da69/images/d1021d7ebaf4f267fbb7ea76c3caa173.png](./images/04.webp)

3、flag{192.168.150.199:4444}

过滤tcp

![/posts/c66da69/images/93255b64f3683affd78288ee06ed08a6.png](./images/05.webp)

找到了这个包，进行追踪

![/posts/c66da69/images/d18ebdcab2ac3f0904848565ece2fbd5.png](./images/06.webp)

`redis`的主从复制上传了`modules.so`文件

![/posts/c66da69/images/e1c3a87a14a5cbbb92a717643d661dae.png](./images/07.webp)

4、flag{d41d8cd98f00b204e9800998ecf8427e}

看到这个就想到了计划任务，查看计划任务中是否有吧

```
cat /etc/crontab
```

![/posts/c66da69/images/a99c2c8ca3d2a64581657218245f8b0e.png](./images/08.webp)

5、flag{http://192.168.150.199:88/shell.php}
