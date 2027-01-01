---
title: 有用的项目or网站推荐(更新时间2025/06/02)
author: 535yx
blog_name: YX'BLOG - 分享信安知识
blog_url: https://535yx.cn/
source_url: https://535yx.cn/index.php/archives/1460
published_at: '2024-08-10'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags:
- 提权
- dll劫持
- 资源分享
summary: 本文今后将会用于收集一些有用的网站or github项目
license: 版权归原作者所有
content_hash: sha256:ccb88d0e10fad1ea73ee82855bbc673e4bd3f3f93cf5a516cca25e7a8c425e39
---

> **原文标题**：有用的项目or网站推荐(更新时间2025/06/02)
> **作者 / 博客**：535yx（[YX'BLOG - 分享信安知识](https://535yx.cn/)）
> **原文链接**：<https://535yx.cn/index.php/archives/1460>
> **发布日期**：2024-08-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**本帖今后将会用于收集一些有用的项目**

# hijacklibs

该项目提供了 DLL 劫持候选者的精选列表。DLL 和易受攻击的可执行文件之间的映射将被保留，并且可以通过此网站进行搜索。

![08954-as3kgnenu4p.png](./images/01.webp)

网站地址:<https://hijacklibs.net/#>

# GTFOBins

该项目收集了 Unix 二进制文件的合法功能，这些功能可以被滥用来让 f**k 打破受限制的 shell、升级或维持提升的权限、传输文件、生成绑定和反向 shell，并促进其他后利用任务。

![88683-g2may27izmk.png](./images/02.webp)

网站地址<https://gtfobins.github.io/>

# IP溯源网站(蓝队必备)

这个网站吧，对于办公网的定位挺准的，家庭网什么的不准。大家可以测测看

![57769-ymyv23p5ws.png](./images/03.webp)

网站地址<https://ip.sy/>

# LOLBAS

LOLBAS 项目的目标是记录可用于 Living Off The Land 技术的每个二进制文件、脚本和库。
LOLBin/Lib/Script 必须：

```
是 Microsoft 签名的文件，可以是操作系统的本机文件，也可以是从 Microsoft 下载的。
具有额外的“意外”功能。记录预期的用例并不有趣。
例外情况是应用程序白名单绕过
具有对 APT 或红队有用的功能
```

有趣的功能包括：

```
 执行代码
     任意代码执行
    其他程序（无符号）或脚本（通过 LOLBin）的直通执行
 编译代码
 文件操作
     下载
     上传
     复制
 坚持
    利用现有 LOLBin 的直通持久性
    持久性（例如，在 ADS 中隐藏数据，登录时执行）
 UAC 旁路
 凭据盗窃
 转储进程内存
监控（例如键盘记录器、网络跟踪）
 日志规避/修改
DLL 旁加载/劫持，而无需重新定位到文件系统中的其他位置。
```

项目地址<https://lolbas-project.github.io/#>

![74925-qi08oqcmgpb.png](./images/04.webp)

# Living Off Trusted Sites (LOTS) Project

该项目常用于攻击者在进行网络钓鱼、C&C、渗透和下载工具时使用流行的合法域来逃避检测。

![49574-p3ujrljqzdr.png](./images/05.webp)

项目地址<https://lots-project.com/>

# Unprotect

恶意软件作者花费大量时间和精力来开发复杂的代码来执行恶意操作 针对目标系统。对于恶意软件来说，保持不被发现并避免沙箱分析、防病毒是至关重要的 或恶意软件分析师。通过这种技术，恶意软件能够在雷达下通过并且不被发现 在一个系统上。这个免费数据库的目标是集中有关恶意软件规避技术的信息。

该项目旨在为恶意软件分析师和防御者提供可操作的见解和检测功能 以缩短他们的响应时间。

![86049-m6uox6o6twd.png](./images/06.webp)

项目地址 <https://unprotect.it/techniques/>

# WADComs

WADComs 是一个交互式备忘单，其中包含针对 Windows/AD 环境的攻击性安全工具及其各自命令的精选列表。
这个项目可以辅助安全人员快速查找针对 Windows 或 Active Directory 环境使用的正确命令只需选择您当前拥有的与 Windows 计算机相关的信息（密码、用户名、服务等），它就会显示一个您可以针对该计算机尝试的工具列表，以及一个方便复制/粘贴的模板命令。查看项目和过滤器的完整列表。

![86876-i5j58cr5tq.png](./images/07.webp)

项目地址<https://wadcoms.github.io/>

![2025-06-02T13:52:14.png](./images/08.webp)
