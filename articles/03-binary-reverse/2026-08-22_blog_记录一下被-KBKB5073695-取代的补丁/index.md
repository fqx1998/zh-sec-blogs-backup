---
title: 记录一下被 KBKB5073695 取代的补丁
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/win-nt-6dot1-KB5073695
published_at: '2026-08-22'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- SysOps-&-Maintenance
summary: （转载自无忧论坛）对比 Windows 7 2020 年 1 月月度汇总 KB4534310 与 2026 年 1 月月度汇总 KB5073695，整理出一批已被后者完整取代的历史更新，涵盖安全更新、非安全性热修复、驱动组件及系统功能更新等。
  文章重点记录了部分较为隐蔽、容易在系统整合或精简过程中遗漏的补丁，尤其包括...
license: 版权归原作者所有
content_hash: sha256:bbb3d7d5cacb25950264a329ee0b7a30e1c60239307c265b5a9f0bf5464db264
---

> **原文标题**：记录一下被 KBKB5073695 取代的补丁
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/win-nt-6dot1-KB5073695>
> **发布日期**：2026-08-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

经过验证，相对于2020.1月度汇总KB4534310，被2026.1月度汇总KB5073695完整取代的补丁如下（颜色标注的为比较难发现的，特意标出来避免踩坑）：
参考<https://bbs.wuyou.net/forum.php?mod=viewthread&tid=443351>一贴效果更佳

KB2491683  2011年02月15日远程漏洞。传真程序更新

KB2506212  2011年03月12日远程漏洞。MFC程序库mfc42.dll、mfc42u.dll更新

KB2579686  2011年08月18日远程漏洞。Windows Media Center处理数字电视广播流的解析器相关更新

KB2620704  2011年10月01日远程漏洞。微软联系人程序更新

KB2619497  2011年12月09日三缓补丁。WinSAT.exe更新

KB2621440  2012年02月18日远程漏洞。内置RDP驱动更新，6.1.7601技术栈更新

KB2690533  2012年03月21日本地漏洞。内置分区管理驱动(partmgr.sys)更新

KB2719857  2012年08月23日USB RNDIS设备连接更新。内置RDP网络端口驱动(RNDISMP.sys)更新

KB2705219  2012年09月12日更正Windows Print Spooler及Windows网络组件处理远程管理协议(RAP)响应方式

KB2726535  2012年12月04日增加南苏丹国家/地区列表

KB2799926  2013年01月25日USB存储设备运行BitLocker To Go 时，出现意外关机，导致USB存储设备无法被识别

KB2853952  2013年08月07日虚拟硬盘不一致。内置虚拟机IDE驱动(atapi.sys)等更新

KB2882822  2013年08月29日添加ITraceRelogger接口支持。IE11可选补丁

KB2891144  2013年09月19日通过 RD 会话运行应用程序时，应用程序无法正确绘制折线。内置RDP显卡驱动rdpdd.dll更新。非安全性热修

KB2893294  2013年10月21日远程漏洞。文件系统识别驱动(fs_rec.sys)及数字签名验证基础库(imagehlp.dll)更新

KB2908783  2014年02月04日iSCSI LUN发生数据损坏。内置远程启动(msiscsi.sys)、磁盘转储(Diskdump.sys)驱动更新及I/O日志记录模块(iologmsg.dll)、iSCSI日志记录模块(iscsilog.dll)更新

KB2977292  2014年09月04日支持使用 TLS 的Microsoft EAP更新

KB3011780  2014年11月13日域特权提升漏洞。网络安全及身份验证组件(pku2u.dll)更新

KB3012660  2014年11月19日无法安装安全更新KB2853587。AD LDS补丁五

KB3021674  2014年12月20日Windows用户配置服务漏洞

KB3035126  2015年02月05日图形解码漏洞。Wmphoto.dll更新。见图一、图二

KB3067903  2015年06月03日特权提升漏洞修补。cewmdm.dll更新，用于在PC与CE设备之间同步音频、视频、图像等媒体文件

KB3060716  2015年07月16日特权提升漏洞。Basesrv.dll更新，它提供16位DOS应用程序的兼容性支持和基础的会话管理功能

KB3087873  2015年08月15日NVME补丁，修复KB2990941

KB3109103  2015年11月06日PGM特权提升漏洞。内置PGM协议核心驱动rmcast.sys及助手库wshrm.dll更新

KB3139398  2016年02月05日USB大容量存储驱动特权提升漏洞

KB3138378  2016年03月11日Journal.dll二进制更新。非日记本更新，实际为Microsoft Tablet PC组件更新，它移除冗余代码以提升稳定性（与日记本核心功能无关）

PS：AD LDS其它四个补丁全部被574取代，可提取574版文件替换初始组件，并与KB975541及KB958830整合；非安全性热修KB2918833仅被574取代，也可提取574版文件替换初始组件。

---

本文转载自无忧启动论坛帖子  [Win7 SP1 最新月度汇总KB5073695完整取代的补丁](https://bbs.wuyou.net/forum.php?mod=viewthread&tid=451650&extra=&page=1)
