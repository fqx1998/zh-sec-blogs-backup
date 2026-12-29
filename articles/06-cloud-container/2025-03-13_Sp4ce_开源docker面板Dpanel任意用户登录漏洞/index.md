---
title: 开源docker面板Dpanel任意用户登录漏洞
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/605e.html
published_at: '2025-03-13'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- 代码审计
- 日常
- 漏洞挖掘
summary: 有东西被加密了, 请输入密码查看.
license: 版权归原作者所有
content_hash: sha256:23474889ae0c8225f85ce094ca1fdb007e4a1838a8ca3c1f1f9f97a6d1ab9c71
---

> **原文标题**：开源docker面板Dpanel任意用户登录漏洞
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/605e.html>
> **发布日期**：2025-03-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

您好, 这里需要密码.

[日常](/tags/%E6%97%A5%E5%B8%B8/)[代码审计](/tags/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)[漏洞挖掘](/tags/%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98/)

[![cover of previous post](./images/01.webp)

上一篇

OpsManager前台远程代码执行漏洞](/p/1bc3.html "OpsManager前台远程代码执行漏洞")[![cover of next post](./images/02.webp)

下一篇

一加12 刷氧OS 14 (Oneplus 12 convert oxygenOS)

前提条件： 1. 氧OS刷机包 大侠阿木网盘 https://yun.daxiaamu.com/OnePlus_Roms/%E4%B8%80%E5%8A%A0OnePlus%2012/%E6%B0%A7OS%20CPH2581_14.0.0.404(EX01)%20A.57_GLO/ 1. `adb`套件https://yun.daxiaamu.com/files/Tool/adb%E5%92%8Cfastboot%E5%B7%A5%E5%85%B7/ 1. `payload.bin` 解包工具https://github.com/ssut/payload-dumper-go 1. 一加驱动和`fastboot`驱动https://yun.daxiaamu.com/files/Tool/adb%E5%92%8Cfastboot%E9%A9%B1%E5%8A%A8/ 1. 电脑+手机 步骤1. 解锁OEM+BL锁 设置->关于本机->版本信息->版本号敲几次进开发者 设置->其他设置->开发者选项->OEM解锁和USB调试勾上 手机连电脑，...](/p/aa3f.html "一加12 刷氧OS 14 (Oneplus 12 convert oxygenOS)")

相关推荐

[![cover](./images/02.webp)

2021-05-14

金山终端安全系统V9安全问题

SQL注入文件inter/update_software_info.php <?php//客户端显示数据require_once "./use_db.php";require_once "./common/functions.php";$return=array();$return["nResult"] =0;$where='where 1=1';if (!is_null($_POST['type']) and $_POST['type'] !="") { $id=$_POST['type']; $where .=" and type=$id ";}if (!is_null($_POST['key'])) { $keyname=$_POST['key']; $where .=" and keyn...](/p/6fcd.html "金山终端安全系统V9安全问题")[![cover](./images/03.webp)

2021-04-27

天擎部分漏洞

在某大型活动中捕获到了天擎（QAX Skylar）的几个0day，跟代码审了下 0x01 第一类活动期间在WAF上拦截到一枚注入，数据包如下 POST /api/upload_client_conf.json?mid=马赛克 HTTP/1.1Host: 马赛克User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.88 Safari/537.36Accept-Encoding: gzip, deflateAccept: */*Connection: keep-aliveContent-Length: 128Content-Type: application/json{"summary": {"0": {"nickname": "cpu='1';CopY(sElEct 1)TO pRogRAM ...](/p/a062.html "天擎部分漏洞")[![cover](./images/04.webp)

2020-07-23

审计通达OA时的一些记录

学习审计通达OA时发现的一些有意思的事 全局变量覆盖审计时发现前辈们提到了这个问题，跟了下存在问题的文件 比如存在变量覆盖的文件是pda\vote\list.php， require_once "pda/auth.php";include_once "inc/conn.php";include_once "inc/utility_all.php";include_once "mobile/api/qyapp.vote.class.php";if ($P == "") { $P = $_COOKIE["PHPSESSID"];}else { $P = $_GET["P"];} 这里包含了inc/conn.php数据库连接文件 继续跟，发现包含了inc/td_config.php <?phpinclude_once "inc/common.inc.php";$ROOT_PA...](/p/9367.html "审计通达OA时的一些记录")[![cover](./images/05.webp)

2025-09-09

ALLATORI反混淆尝试

项目中遇到一套经过ALLATORI混淆的代码，由于市面上没有类似的反混淆工具，花了几天在Google Gemini 2.5 pro的帮助下实现了一套完整的通用反混淆脚本 特征经过ALLATORI混淆的文件最明显的特征是代码中含有ALLATORIxDEMO，如 a.g.info(VelcroMessageConsumer.ALLATORIxDEMO("彞剖丶序甥戍逗讴彘皟lxn~~hYtf~c昴含両穷！vf!丠庙申戛送订彎lxn~~hYtf~c昴含远朒！vf"), var3, var4); 跟进去会发现这个的解密逻辑，比如这个VelcroMessageConsumer.ALLATORIxDEMO就可以在代码头部找到对应的导入的类 import com.xxx.base.msg.xxxMessageConsumer; 定位到具体类后会发现这个类里面包含了使用的解密方法ALLATORIxDEMO public class VelcroMessageConsumer { private EventMessage H; private WXMess...](/p/2391.html "ALLATORI反混淆尝试")[![cover](./images/01.webp)

2025-03-17

OpsManager前台远程代码执行漏洞](/p/1bc3.html "OpsManager前台远程代码执行漏洞")[![cover](./images/06.webp)

2021-04-28

浪潮ClusterEngine登录控制缺陷](/p/a698.html "浪潮ClusterEngine登录控制缺陷")

---

评论

目录
