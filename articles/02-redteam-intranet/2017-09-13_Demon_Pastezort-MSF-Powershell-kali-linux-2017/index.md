---
title: Pastezort|MSF|Powershell |kali linux 2017
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/pastezort.html
published_at: '2017-09-13'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Metasploit
summary: 今天看到一个国外不错的视频是通过讲msf的payload，生成powershell以及base64代码，嵌入到js当中，js复制 内容到剪贴板，比较隐蔽。那个payload 我之前http://www.ggsec.cn/Metasploit6.html
  msf第6课有出现 过，但是没有像他那样出现在网页当中，思路也是不...
license: 版权归原作者所有
content_hash: sha256:caa798aa61522890af82399ad6dfc3f655917d523ab56093ffef61079c4277d7
---

> **原文标题**：Pastezort|MSF|Powershell |kali linux 2017
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/pastezort.html>
> **发布日期**：2017-09-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
今天看到一个国外不错的视频是通过讲msf的payload，生成powershell以及base64代码，嵌入到js当中，js复制
内容到剪贴板，比较隐蔽。那个payload 我之前http://www.ggsec.cn/Metasploit6.html msf第6课有出现
过，但是没有像他那样出现在网页当中，思路也是不错的。
```

GitHub： <https://github.com/ZettaHack/PasteZort>
youtube：<https://www.youtube.com/watch?v=3Q0xqbDP1Cc>

## 视频演示：

## 1.下载并运行

```
git clone https://github.com/ZettaHack/PasteZort.git
```

```
python PasteZ0rt.py
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505383015483.jpg)

## 2.选择平台

选择目标平台，我这里已windows为主，选择1号 windows。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505383578206.jpg)

## 3.选择payload

选择msf的payload，我这边选择的还是1，（个人还是比较喜欢以windows/meterpreter/reverse_tcp为主）

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505383636049.jpg)

## 4.填写IP和端口

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505383836319.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505383879631.jpg)

## 5.随意填写一些网页信息，并同时开启apache服务

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505383922766.jpg)

6.可以看到红色字体区域有个地址

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505383939438.jpg)

7.打开地址我们可以看到 我们刚刚随意输入的一些内容

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505383984321.jpg)

8.可以看到 内容隐藏这一些powershell的恶意代码，如果用户不小心点击 或者复制其内容 ，却容易中招

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505384146550.jpg)

9.开启msf监听 ，选择y

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505384364997.jpg)

已经自动化帮我们设置完毕

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505384574985.jpg)

10.将demon secist这些文字内容复制到cmd中运行，得到会话

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505384314337.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505385071941.jpg)

powershell进程开启，杀软并无反应

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505385328692.jpg)

得到最终会话

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1505385603886.jpg)
