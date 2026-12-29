---
title: HANCITOR_WITH_COBALT_STRIKE
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/HANCITOR-WITH-COBALT-STRIKE.html
published_at: '2021-10-17'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Windows
- 恶意样本分析
summary: 下载大神抓到的样本与流量。点开查看邮件，与流量包。 邮件中下载doc，而使用olevba对doc分析宏，而宏中加载了dll，也就是说rundll32 kikus.dll,GBSLWSDVGOE。 同时可以看到该文档隐藏了一个对象。
  拖到x32dbg中进行动态分析第一个阶段的payload。 下几个断点。 断到断点处进过...
license: 版权归原作者所有
content_hash: sha256:9777e49ff42d5772fac4ab2c49abf643e352326ed482cee66a05e6d40eb035a8
---

> **原文标题**：HANCITOR_WITH_COBALT_STRIKE
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/HANCITOR-WITH-COBALT-STRIKE.html>
> **发布日期**：2021-10-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/use-msfconsoles-generate-command-obfuscate-payloads-evade-antivirus-detection.1280x600.jpg)

下载大神抓到的样本与流量。点开查看邮件，与流量包。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634437579658.png)

邮件中下载doc，而使用olevba对doc分析宏，而宏中加载了dll，也就是说rundll32 kikus.dll,GBSLWSDVGOE。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634437081531.png)

同时可以看到该文档隐藏了一个对象。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634438360548.png)

拖到x32dbg中进行动态分析第一个阶段的payload。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634434181044.png)

下几个断点。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634432744916.png)

断到断点处进过几次的对EAX内存转储，可以看到像MZ一样的头。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634433951527.png)

往下走点就可以看到真正的pe头文件了。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634432706390.png)

保存转储后的文件，第二个阶段的payload。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634434063443.png)

丢到010编辑器中，并搜索4d 5a，发现在436fh中。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634434402890.png)

将其余前面部分删除。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634434477817.png)

拖到pestudio中，可以在导出表中看到真正的函数入口点。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634434554610.png)

拖到IDA中，找到函数入口。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634434781078.png)

进入sub_10001870函数。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634439597489.png)

sub_10001AA0获取计算机信息，获取外网ip，发送c2服务器。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634439708507.png)

sub_100025B0函数复制一些字符串。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634436768608.png)

sub_10002CD0函数。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634435668717.png)

第二个阶段的payload重新拖到x32dbg中，设置sub_100025B0和sub_10002CD0的虚拟地址为断点，断到断点处在eax中对其进行内存转储。发现转储的内容为下图几个地址。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634436961174.png)

并可以看到对其往外发送本计算机的信息。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634437015162.png)

在流量包中可以看到HANCITOR C2 流量。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634437361292.png)

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634437452980.png)

COBALT STRIKE HANCITOR 流量

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634437733547.png)

COBALT STRIKE 流量

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1634437860573.png)

参考链接：<https://www.malware-traffic-analysis.net/2021/06/17/index.html>
