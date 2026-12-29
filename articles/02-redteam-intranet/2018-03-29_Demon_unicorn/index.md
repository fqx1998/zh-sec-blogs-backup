---
title: unicorn
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/unicorn.html
published_at: '2018-03-29'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Metasploit
summary: 独角兽是使用PowerShell降级攻击并直接将shellcode插入内存的简单工具。基于Matthew Graeber的PowerShell攻击和由David Kennedy（TrustedSec）和Josh Kelly在Defcon
  18提供的PowerShell旁路技术。 用法很简单，只需运行Magic Unic...
license: 版权归原作者所有
content_hash: sha256:6e872b1a42375196ef4b479c059e0a4cd107f71223811af48443688c5c3142ea
---

> **原文标题**：unicorn
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/unicorn.html>
> **发布日期**：2018-03-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/A1AD5A55650233CB348CED3EDADABB20.jpg)

## 视频演示：

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/E082C7CCF73ECE8B70821370D5F20497.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1576F05082484EC46728F8F7A14285A5.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/FB04BA3559E021548BC7D695AC92E556.jpg)

独角兽是使用PowerShell降级攻击并直接将shellcode插入内存的简单工具。基于Matthew Graeber的PowerShell攻击和由David Kennedy（TrustedSec）和Josh Kelly在Defcon 18提供的PowerShell旁路技术。

用法很简单，只需运行Magic Unicorn（确保在使用Metasploit方法并在正确的路径中安装Metasploit），魔术独角兽会自动生成一个PowerShell命令，您只需将PowerShell代码剪切并粘贴到命令行窗口或通过有效载荷传送系统。独角兽支持你自己的shellcode，和Metasploit
 Github: <https://github.com/trustedsec/unicorn>
