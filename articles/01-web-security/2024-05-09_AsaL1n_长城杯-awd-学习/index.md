---
title: 长城杯 awd 学习
author: AsaL1n
blog_name: A day in AsaL1n
blog_url: https://asal1n.github.io/
source_url: https://asal1n.github.io/2024/05/10/%E9%95%BF%E5%9F%8E%E6%9D%AF%E5%8D%8A%E5%86%B3%E8%B5%9B%20awd%20%E5%AD%A6%E4%B9%A0
published_at: '2024-05-09'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 长城杯 awd 学习 由于学校不报销相关的比赛 很可惜没有去到广州参加这次线下赛 在别的师傅手上拿到了一些附件 只能本地审计下学习 教务系统jsp构建的网站 后门老样子 直接上d盾 forget.jsp存在rce 一个很明显的jsp马
  未授权的文件上传接口出现在/teacher/personal.jsp 这个uploa...
license: 版权归原作者所有
content_hash: sha256:a62fc19d1a63854f98997cdfbbfdbbeb34cfd9de610919bc9ac542368a674bc2
---

> **原文标题**：长城杯 awd 学习
> **作者 / 博客**：AsaL1n（[A day in AsaL1n](https://asal1n.github.io/)）
> **原文链接**：<https://asal1n.github.io/2024/05/10/%E9%95%BF%E5%9F%8E%E6%9D%AF%E5%8D%8A%E5%86%B3%E8%B5%9B%20awd%20%E5%AD%A6%E4%B9%A0>
> **发布日期**：2024-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 由于学校不报销相关的比赛 很可惜没有去到广州参加这次线下赛
>
> 在别的师傅手上拿到了一些附件 只能本地审计下学习

## 教务系统

jsp构建的网站

### 后门

老样子 直接上d盾

![image-20240511144550445](./images/01.webp)

forget.jsp存在rce

![image-20240511144607937](./images/02.webp)

一个很明显的jsp马

### 未授权的文件上传接口

出现在/teacher/personal.jsp

![image-20240511150922253](./images/03.webp)

这个upload_Teacher接口没有任何权限鉴定就可以直接上传文件

直接可以打文件上传

![image-20240511152056095](./images/04.webp)

访问//userImg/shell.jsp即可执行命令

![image-20240511152119444](./images/05.webp)

## DocToolkit

java的项目 idea反编译看看

### 后门

注意到 存在直接的后门

![image-20240511160248703](./images/06.webp)

### shiro反序列化

注意到是低版本的shiro

直接给出了shirokey

![image-20240511163213276](./images/07.webp)

直接脚本跑就好了

![image-20240511163330994](./images/08.webp)

## CMS

还是php顺手 拿到手检查下

### 后门

d盾一扫就扫出来了

![image-20240511163625445](./images/09.webp)

### 文件读取

在Ajax.php下存在任意文件读取

![image-20240511171325665](./images/10.webp)

这里可以直接目录穿越读取文件

> 最近太忙了 水一篇博客
