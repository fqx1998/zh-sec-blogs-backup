---
title: Aspack手动脱壳笔记
author: 3zureus
blog_name: 3zureusの小屋
blog_url: https://azureussimu.github.io/
source_url: https://azureussimu.github.io/2022/03/27/Aspack%E6%89%8B%E5%8A%A8%E8%84%B1%E5%A3%B3%E7%AC%94%E8%AE%B0
published_at: '2022-03-27'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- CTF
- Re
summary: 很早之前的一次手脱壳记录
license: 版权归原作者所有
content_hash: sha256:03e50163643d89a994ffef4d2d1b192c02b46f0effeac7aa40a000a16324179f
---

> **原文标题**：Aspack手动脱壳笔记
> **作者 / 博客**：3zureus（[3zureusの小屋](https://azureussimu.github.io/)）
> **原文链接**：<https://azureussimu.github.io/2022/03/27/Aspack%E6%89%8B%E5%8A%A8%E8%84%B1%E5%A3%B3%E7%AC%94%E8%AE%B0>
> **发布日期**：2022-03-27 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

﻿最近打了buu的DASCTF的比赛，但我是菜狗，就只做出了re的签到题（雾），还是学到了不少东西，就是Aspack的手动脱壳，记录下。

首先是用peid查壳，可以看到是aspcak壳。（exeinfope也可以，就是启动没有那么快）

![在这里插入图片描述](./images/01.webp)

 然后在lordPE里面选特征值旁边的三个点

![在这里插入图片描述](https://img-blog.csdnimg.cn/9624e6f7a2744ba48e3921a057e1e588.png?x-oss-process=image/watermark,type_d3F5LXplbmhlaQ,shadow_50,text_Q1NETiBAQXp1cmV1c19zaW11,size_16,color_FFFFFF,t_70,g_se,x_16)

 设置重定位已分离，保存即可

![在这里插入图片描述](https://img-blog.csdnimg.cn/970aca8f86624de79048e76df50bf7c4.png?x-oss-process=image/watermark,type_d3F5LXplbmhlaQ,shadow_50,text_Q1NETiBAQXp1cmV1c19zaW11,size_8,color_FFFFFF,t_70,g_se,x_16)

 然后用ollydbg进行动调找函数的入口： 会弹出一个窗口：

> 压缩代码？ 模块“XXXX”的快速统计报告标明其代码段要么被压缩、加密，要么包含大量的嵌入数据，代码分析的结果可能非常不可靠或者完全错误。是否继续分析？

![在这里插入图片描述](./images/02.webp)

在这里插入图片描述

**这里选否**

然后程序就会停在一个push处

![在这里插入图片描述](./images/03.webp)

 用**F8**单步进入一下，就会停在一个call处，查看此时旁边的ESP的地址是红的，右键其打个硬件断点：

![在这里插入图片描述](./images/04.webp)

 然后F9运行到断点处。可以看到停在了一个jnz处

![在这里插入图片描述](https://img-blog.csdnimg.cn/f14f81139d4841cebbf29d896c0a3af8.png)

 用F7单步到push处再F7两次，就跳转到另一个界面

![在这里插入图片描述](./images/05.png)

 F7步入到**call**处。此时按下回车可以看到四个安全函数，能确定函数入口就在后面

![在这里插入图片描述](./images/06.webp)

 摁esc返回。 此时右键刚刚那个call的位置，从这里开始脱壳

![在这里插入图片描述](./images/07.webp)

 有两处需要特别注意，一处就是取消勾选重建输入表，另一处是要记下修正为后面那传数字。

![在这里插入图片描述](./images/08.webp)

 然后脱壳，起个随便的名字。

***现在不要退出ollydbg***

以**管理员身份**运行**ImportREConstructor** 不是管理员就有可能看不到要脱壳的程序运行

![在这里插入图片描述](https://img-blog.csdnimg.cn/aabbd96f56354947beb4a8307d536e15.png)

 此处找到要脱壳的文件

![在这里插入图片描述](./images/09.webp)

 还记得刚刚要记住的那串数字吗？ OEP处填入，点击iat自动搜索。 获取导入表，

![在这里插入图片描述](./images/10.webp)

 然后修正转储到刚刚ollydbg脱壳出的那个文件。 好了到此脱壳结束，可以正常使用ida，F5了。
