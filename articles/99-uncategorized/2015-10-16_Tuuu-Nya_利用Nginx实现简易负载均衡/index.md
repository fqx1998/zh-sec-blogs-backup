---
title: 利用Nginx实现简易负载均衡
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/study/6.html
published_at: '2015-10-16'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- hexo
- hexo-theme
- hexo-blog
- 负载均衡
- Nginx配置
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:e0fc4850d775f7e7b76a662bab198b24fbb67a6fe933095b450c87b14b1037e2
---

> **原文标题**：利用Nginx实现简易负载均衡
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/study/6.html>
> **发布日期**：2015-10-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

作者：王松_Striker
邮箱：[song@secbox.cn](mailto:song@secbox.cn)
团队：安全盒子团队

基本思路如下：

![](./images/01.webp)

比如我们有三个服务器：

![](./images/02.webp)

其中:
130.251是反向代理转发服务器
130.251和130.238分别是负载服务器
Mysql服务器没有标出来,
为方便区分,我们先把1号负载的首页写成111111111

![1548994390](./images/03.webp)

2号负载的首页写成222222

![196567237](./images/04.webp)

然后我们现在控制130.251, 把nginx配置文件里面原本的server{}全部删掉, 在http{}里面加上:

```
Upstream myweb1{
#定义地址池
Server 192.168.130.238
Server 192.168.130.154
}
server {
        listen       80;
        server_name  www.sohu.com;
#使用www.sohu.com访问
location / {
proxy_pass http://myweb1;
#使用地址池
proxy_set_header Host $host;
#利用HOST变量向后端服务器传递需要解析的客户端访问的域名（传递域名）
proxy_set_header X-Forwarded-For $remote_addr;
#$remote_addr 把客户端真实IP赋予X-Forwarded-For。后端服务器才能获取真实的客户端IP。以便记录日志，要不日志中记录的访问信息都是负载服务器，而不是客户端（传递IP）
}
}
```

保存之后重启nginx即可, 我们来访问[www.sohu.com试试](http://www.sohu.com试试/),

![184893354](./images/05.webp)

刷新一下

![1309741598](./images/06.webp)
