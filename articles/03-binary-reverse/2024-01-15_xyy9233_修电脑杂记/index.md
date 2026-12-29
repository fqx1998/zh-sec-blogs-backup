---
title: 修电脑杂记
author: xyy9233
blog_name: 求知欲，好奇心，勇毅前行
blog_url: https://xyy9233.github.io/
source_url: https://xyy9233.github.io/2024/01/15/xiu-dian-nao-za-ji-win
published_at: '2024-01-15'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 修电脑杂记
- 求知欲
- 好奇心
- 勇毅前行
summary: '2024/1/14 嘿嘿早上把家里的电脑修好了问题：ntfs.sys丢失或损坏蓝屏原因：U盘在开机前启动，导致win7系统没起来，系统文件被修改了解决：命令行：chkdsk C: /f /r ,然后Y，重启后修复就ok了'
license: 版权归原作者所有
content_hash: sha256:dff283f173e56423959c7afd30f57acbbf599f3156a1e77fcddc524627bdfd61
---

> **原文标题**：修电脑杂记
> **作者 / 博客**：xyy9233（[求知欲，好奇心，勇毅前行](https://xyy9233.github.io/)）
> **原文链接**：<https://xyy9233.github.io/2024/01/15/xiu-dian-nao-za-ji-win>
> **发布日期**：2024-01-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[MISC](/tags/MISC/)

发布日期:   2024-01-15

---

2024/1/14

## 嘿嘿早上把家里的电脑修好了

问题：ntfs.sys丢失或损坏蓝屏
原因：U盘在开机前启动，导致win7系统没起来，系统文件被修改了
解决：命令行：`chkdsk C: /f /r` ,然后`Y`，重启后修复就ok了

修改磁盘大小

[官方win7修改磁盘分区方法](https://support.microsoft.com/zh-cn/topic/microsoft-%E6%94%AF%E6%8C%81-%E5%A6%82%E4%BD%95%E5%9C%A8%E4%B8%8D%E9%94%80%E6%AF%81%E6%95%B0%E6%8D%AE%E7%9A%84%E6%83%85%E5%86%B5%E4%B8%8B%E9%87%8D%E6%96%B0%E5%88%86%E5%8C%BA-c3d64de0-4672-b21f-de4e-b4908fb35ae3)
差不多，还好要删除的F盘在C盘右侧，直接删除F盘，C盘扩展就ok了

## DNS

Domain Name System

DNS服务器

2.4GHz频段具备强大的穿墙能力和广阔的覆盖范围，而5GHz频段则更注重速度和稳定性。

2024/01/20

## win7系统ip地址冲突

当同一网络上的两台或多台设备分配了相同的IP地址时，就会发生IP地址冲突

```cmd
>ipconfig/release
>ipconfig/renew
```

## win7防火墙0x80070422问题

win+r–services.msc–windows firewall–启动类型为手动，应用后服务状态改启动，ok了

## Kali

df：查看系统整体空间剩余情况

du:查看每个文件夹占用情况，或查看当前目录下磁盘用量

### dev/sha1满了

```cmd
sudo apt-get autoclean   //清理旧版本软件缓存

sudo apt-get clean      //清理所有软件缓存

sudo apt-get autoremove  //删除系统不再使用的孤立软件
```

## VM-ubuntu没网

折腾了两天，重装解决一切问题。

伤心。

---

*文章作者:* [W3nL0u](/about)

*文章链接:* <https://github.com/xyy9233/xyy9233.github.io.git/2024/01/15/xiu-dian-nao-za-ji-win/>

*版权声明:* 本博客所有文章除特別声明外，均采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh) 许可协议。转载请注明来源 [W3nL0u](/about) !

[MISC](/tags/MISC/)

上一篇

[![花指令&反调试](./images/01.webp)

 花指令&反调试](/2024/01/19/20240117-hua-zhi-ling-fan-diao-shi/)

2024-01-19  W3nL0u

[花指令 逆向学习 反调试](/tags/%E8%8A%B1%E6%8C%87%E4%BB%A4-%E9%80%86%E5%90%91%E5%AD%A6%E4%B9%A0-%E5%8F%8D%E8%B0%83%E8%AF%95/)

下一篇

[![x32/64dbg](./images/02.webp)

 x32/64dbg](/2024/01/14/20240114-15-16-ke/)

2024-01-14  W3nL0u

[逆向 UPX壳](/tags/%E9%80%86%E5%90%91-UPX%E5%A3%B3/)

目录
