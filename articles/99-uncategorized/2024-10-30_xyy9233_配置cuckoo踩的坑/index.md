---
title: 配置cuckoo踩的坑——
author: xyy9233
blog_name: 求知欲，好奇心，勇毅前行
blog_url: https://xyy9233.github.io/
source_url: https://xyy9233.github.io/2024/10/30/pei-zhi-cuckoo-cai-de-keng
published_at: '2024-10-30'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 配置cuckoo踩的坑——
- 求知欲
- 好奇心
- 勇毅前行
summary: 配置cuckoo踩的坑——//TODO：[这里跳过了*jupyter]* 尽量以事情需要完成的先后排列，配置时候给电脑说点好话配的又快又顺√ win7配置需要看虚拟机头上的报错！！！！ 主要参考的配置文章：Ubuntu
license: 版权归原作者所有
content_hash: sha256:a61a7cf996570adcf1fc413619f435732a1257805cda402bd67137805c86e61e
---

> **原文标题**：配置cuckoo踩的坑——
> **作者 / 博客**：xyy9233（[求知欲，好奇心，勇毅前行](https://xyy9233.github.io/)）
> **原文链接**：<https://xyy9233.github.io/2024/10/30/pei-zhi-cuckoo-cai-de-keng>
> **发布日期**：2024-10-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[cuckoo](/tags/cuckoo/)

发布日期:   2024-10-30

---

*//TODO：[这里跳过了**jupyter**]*

**尽量以事情需要完成的先后排列，配置时候给电脑说点好话配的又快又顺√**

**win7配置需要看虚拟机头上的报错！！！！**

主要参考的配置文章：
[Ubuntu 20.04安装cuckoo sandbox - drc01or - 博客园](https://www.cnblogs.com/drc01or/p/18303840#8%E8%AE%BE%E7%BD%AEvirtualbox%E7%8E%AF%E5%A2%83)

这个师傅写的很详细，跟着没问题

## 宿主机硬盘大小——至少40G

会安装很多东西，30G左右，能大一点大一点吧……

> low disk space on filesystem root

解决方法：

<https://blog.csdn.net/Xin_101/article/details/125929428?fromshare=blogdetail&sharetype=blogdetail&sharerId=125929428&sharerefer=PC&sharesource=m0_73495245&sharefrom=from_link>

查看使用情况命令

```
df -h
```

安装分区工具

```
sudo apt-get install gparted -y
```

启动分区工具

```
sudo gparted
```

选中分区右键resize，之后拖动上面宽边调整大小（或者直接改数值）

![image-20241030003738200](./images/01.webp)

记得点击**绿色对勾保存**

## 宿主机(20.04)先打开虚拟化选项

> VT-x is not available(VERR_VMX_NO_VMX)
>
> ![image-20241030003103511](./images/02.webp)

![image-20241030002940125](./images/03.webp)

## 换源-选对版本

> 相关报错：hub 2-2:1.0: hub_ext_port_status failed (err = -110)

<https://blog.csdn.net/csdhell/article/details/129419353?fromshare=blogdetail&sharetype=blogdetail&sharerId=129419353&sharerefer=PC&sharesource=m0_73495245&sharefrom=from_link>

![image-20241030002702080](./images/04.webp)

## 设置共享文件夹需要关闭虚拟机，可以先装…

往下划两个问题就是如何安装

## 我虚拟机里的鼠标！！！失灵了！！！！！

我知道没多少人会看这个…

![image-20241030013450350](./images/05.webp)

![image-20241030013531524](./images/06.webp)

![image-20241030013456169](./images/07.webp)

点击”Right Ctrl“或者按右边的Ctrl键都可以

## 为什么！win7 x86 以光盘打开始终报错！VirtualBox: Fatal: Could not read from Boot Medium! System Halted

**先以压缩包形式打开，看看是哪种：**！！很感谢师傅做成安装助手的样子！！但是文件名后缀为iso真的一直没发现问题出现在哪里，debug了两个小时！！！！

![img](./images/08.webp)

## 关于win7设置共享文件夹—扩展版本对应

<https://www.cnblogs.com/bobyin/p/13227041.html>

> 扩展安装失败（orz

![image-20241030012121049](./images/09.webp)

## 扩展文件夹未出现

扩展放在VitrualBox安装目录下，

确保Virtualbox和win7都安装了扩展（两个地方）！！！

![image-20241030024350489](./images/10.webp)

**然后看报错！！！**

## pillow版本没有了

![image-20241030022210846](./images/11.webp)

这里直接在win7 虚拟机里：

```cmd
sudo python pip install pillow==6.2.2
```

---

*文章作者:* [W3nL0u](/about)

*文章链接:* <https://github.com/xyy9233/xyy9233.github.io.git/2024/10/30/pei-zhi-cuckoo-cai-de-keng/>

*版权声明:* 本博客所有文章除特別声明外，均采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh) 许可协议。转载请注明来源 [W3nL0u](/about) !

[cuckoo](/tags/cuckoo/)

上一篇

[![网鼎杯2024部分赛题](./images/12.webp)

 网鼎杯2024部分赛题](/2024/10/31/doing-wang-ding-bei-2024-bu-fen-sai-ti/)

2024-10-31  W3nL0u

[wdb 2024](/tags/wdb-2024/)

下一篇

[![ISITDTU CTF 2024 | Reverse](./images/13.webp)

 ISITDTU CTF 2024 | Reverse](/2024/10/28/isitdtu-ctf-2024-reverse/)

This blog is encrypted.

2024-10-28  W3nL0u

目录
