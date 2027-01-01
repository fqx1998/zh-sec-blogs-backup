---
title: DVWA01
author: MooSe
blog_name: MooSe的小窝
blog_url: https://mooseqaq.github.io/
source_url: https://mooseqaq.github.io/2024/03/21/DVWA01
published_at: '2024-03-21'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF-Web 1
- Docker复现 1
- Linux 1
- Web-SSRF 1
- Web-awd 1
- Web-文件包含 1
- ctfshow 2
- 前端 2
- 数据库 1
- 文件包含 1
- 比赛 1
summary: DVWAhttp://124.70.99.199:1111 这是一个DVWA靶场！账号是admin，密码是什么？你猜猜？该靶场的flag就是密码经过md5加密后的字符串，格式如下：ROIS{md5加密后的字符串} 首先打开网址，进入一个登录界面
  我们来使用bp抓包 小技巧：先打开bp，后开启
license: 版权归原作者所有
content_hash: sha256:c030a63fb0aae10d99afc9d72d824c0019bedca4b6391576f4ae9cf14d93e0bf
---

> **原文标题**：DVWA01
> **作者 / 博客**：MooSe（[MooSe的小窝](https://mooseqaq.github.io/)）
> **原文链接**：<https://mooseqaq.github.io/2024/03/21/DVWA01>
> **发布日期**：2024-03-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

MooSe2024-03-212024-03-22

# DVWA

[http://124.70.99.199:1111](http://124.70.99.199:1111/)

这是一个DVWA靶场！账号是**admin**，密码是什么？你猜猜？
该靶场的flag就是密码经过md5加密后的字符串，格式如下：
ROIS{md5加密后的字符串}

- 首先打开网址，进入一个登录界面

![image-20240227224043270](./images/01.webp)

- 我们来使用bp抓包
- 小技巧：先打开bp，后开启拦截，最后点login拦截

![image-20240227224127832](./images/02.webp)

![image-20240227224154363](./images/03.webp)

![image-20240227224214213](./images/04.webp)

- 将拦截到的HTTP发送到intruder进行爆破

![image-20240227224337934](./images/05.webp)

- 首先对**password**和**user_token**添加payload

![image-20240227224410186](./images/06.webp)

- 由于是含user_token的弱密码爆破，所以选用**Pitchfork**作为攻击类型

![image-20240227224444109](./images/07.webp)

- 导入密码字典

![image-20240227224527487](./images/08.webp)

- Payload2类型用**Recursive grep**

![image-20240227224604892](./images/09.webp)

- 重点：这里有个小坑，必须开启重定向才能找到token值
- 所以设置一个跟随重定向

![image-20240227224637209](./images/10.webp)

- 添加value值

![image-20240227224742006](./images/11.webp)

- 将刚刚复制的payload粘贴到这里

![image-20240227224855887](./images/12.webp)

- **创建一个新的资源池，最大并发请求数为1**

![image-20240227224938640](./images/13.webp)

- 最后进行爆破就行了

![image-20240227231136153](./images/14.webp)

- 成功进入界面，密码为password，将其进行md5加密

![image-20240227231242926](./images/15.webp)

- 经过尝试，发现flag为32位小写字符串

![image-20240227231336478](./images/16.webp)

#
