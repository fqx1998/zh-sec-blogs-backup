---
title: 树莓派+RTL-SDR搭建个人电台
author: zysgmzb
blog_name: zysgmzb's BLOG - zys的小站
blog_url: https://zysgmzb.club/
source_url: https://zysgmzb.club/index.php/archives/298
published_at: '2024-02-21'
archived_at: '2026-12-29'
category: 14-hardware-iot-ics
tags:
- 杂项
summary: 早就想玩玩业余无线电了，今年终于是买了一套回来，写个文章记录下 考研放松区( 材料 树莓派一个，我的是3B rtl-sdr一个，京东淘宝随便买 杜邦线一根
license: 版权归原作者所有
content_hash: sha256:0d247aacd2eb8a4cf48123933363edf72c8398bc44bdb1f9152dcd922d5e61c9
---

> **原文标题**：树莓派+RTL-SDR搭建个人电台
> **作者 / 博客**：zysgmzb（[zysgmzb's BLOG - zys的小站](https://zysgmzb.club/)）
> **原文链接**：<https://zysgmzb.club/index.php/archives/298>
> **发布日期**：2024-02-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 早就想玩玩业余无线电了，今年终于是买了一套回来，写个文章记录下
>
> 考研放松区(

## 材料

树莓派一个，我的是3B

![](./images/01.webp)

rtl-sdr一个，京东淘宝随便买

![](./images/02.webp)

杜邦线一根

## RTL-SDR部分

这个先到货于是玩了一会，除了偷听广播之外不知道还有啥实用性，家的附近也没有机场之类的东西，只能听听广播

要想达到这一点需要安装驱动以及使用相应的软件，有一篇文章写的很好，文末还有相应的软件资源

--> <https://blog.csdn.net/qq_51139827/article/details/128886355>

只需要用zadig装好驱动就可以了，软件这块我选择用他的官方sdr软件

--> <https://www.sdr-radio.com/download>

软件驱动装完之后只要插上rtl-sdr就可以去偷听广播了(

想听什么广播自己去搜索对应的频率，如果发现指定频率附近有一小团一直动的话大概率就是对的了

## 树莓派部分

折腾的相对较久，主要是老是ssh不上，然后我就直接重刷一遍系统

我买的是标配版的，送盒子，存储卡，读卡器，数据线等等的一套

第一步是拆开存储卡的包装放进读卡器里，先把系统刷上，去树莓派的官网

--> <https://www.raspberrypi.com/software/>

![](./images/03.webp)

然后根据自己的型号选择第一个，第二个的话我是直接选择了other里面的32bit lite版，如果有图形化界面的需求的话就直接装普通版，存储卡选项里面一般来说只有一个，选上就好了

然后就是编辑设置，里面的主机名、初始用户密码、wifi以及开启ssh全部选上就完了，选好后就慢慢等他刷好

然后就插上卡，接通电源，稍等一会就可以扫一下你家内网的端口去找到树莓派，nmap、fscan这些的，相信大家应该都会就不多说了，扫到之后直接用之前设置的默认账号密码登录就好

然后就是常见的换源，更新，装git方便过会下载项目

## 实验开始

rtl-sdr和树莓派搞好之后就简单了，先前准备好的杜邦线剪掉半边的头，另一边插到树莓派的GPIO4引脚上当作天线，然后把这个天线跟rtl-sdr的天线凑近点

![](./images/04.webp)

莫名让人想起某张画.jpg

![](./images/05.webp)

树莓派上我用的是[rpitx](https://github.com/F5OEO/rpitx)这个项目

装好后便可运行easytest.sh，这里会提供一个界面让你选想要发射的信号类型，频率434MHz即可

![](./images/06.webp)

其实信号种类并不算多而且有些信号的质量不高(也有可能是我环境不行，但是拿来玩一玩还是可以的

其中的Spectrum还挺有意思的，会发送一张图片，效果如下

![](./images/07.webp)

别的功能也挺不错，有兴趣可以自己试试

## 参考视频

<https://www.bilibili.com/video/av926697015/>
