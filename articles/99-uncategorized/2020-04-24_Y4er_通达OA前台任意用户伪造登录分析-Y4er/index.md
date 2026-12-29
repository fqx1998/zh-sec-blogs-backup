---
title: 通达OA前台任意用户伪造登录分析 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/tongda-fake-user
published_at: '2020-04-24'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 通达OA
summary: 在logincheckcode.php中UID可控，当UID为1时，用户默认为admin管理员。
license: 版权归原作者所有
content_hash: sha256:66abc90bb6ea5f2c2cea8257d78cadfb8d63e3566aff45c53abdc9f23b9b8a4b
---

> **原文标题**：通达OA前台任意用户伪造登录分析 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/tongda-fake-user>
> **发布日期**：2020-04-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# 通达OA前台任意用户伪造登录分析

在logincheckcode.php中UID可控，当UID为1时，用户默认为admin管理员。

Y4er2020年4月24日2 分钟阅读

[#通达OA](/tags/%E9%80%9A%E8%BE%BEOA/)

文章目录

[环境](#环境)[复现](#复现)[分析](#分析)[总结](#总结)

通达OA又爆洞了

## 环境

通达OA历史版本下载：<https://cdndown.tongda2000.com/oa/2019/TDOA11.4.exe>

解密工具：<https://pan.baidu.com/s/1c14V6pi>

## 复现

![image.png](./images/01.webp)

![image.png](./images/02.webp)

拿到UID为1及管理员的SESSION直接登陆

![image.png](./images/03.webp)

## 分析

![image.png](./images/04.webp)

在logincheck_code.php中UID可控，当UID为1时，用户默认为admin管理员。

![image.png](./images/05.webp)

在其后180行左右将信息保存到SESSION中。那么只要绕过了18行的exit()就可以了。

```php
$CODEUID = $_POST["CODEUID"];
$login_codeuid = TD::get_cache("CODE_LOGIN" . $CODEUID);
if (!isset($login_codeuid) || empty($login_codeuid)) {
	$databack = array("status" => 0, "msg" => _("参数错误！"), "url" => "general/index.php?isIE=0");
	echo json_encode(td_iconv($databack, MYOA_CHARSET, "utf-8"));
	exit();
}
```

login_codeuid 从redis缓存中`TD::get_cache()`获取`"CODE_LOGIN" . $CODEUID`，搜索下可不可控

![image.png](./images/06.webp)

跟进`general\login_code.php`

```php
<?php

include_once "inc/utility_all.php";
include_once "inc/utility_cache.php";
include_once "inc/phpqrcode.php";
$codeuid = $_GET["codeuid"];
$login_codeuid = TD::get_cache("CODE_LOGIN" . $codeuid);
$tempArr = array();
$login_codeuid = (preg_match_all("/[^a-zA-Z0-9-{}\/]+/", $login_codeuid, $tempArr) ? "" : $login_codeuid);

if (empty($login_codeuid)) {
	$login_codeuid = getUniqid();
}

$databack = array("codeuid" => $login_codeuid, "source" => "web", "codetime" => time());
$dataStr = td_authcode(json_encode($databack), "ENCODE");
$dataStr = "LOGIN_CODE" . $dataStr;
$data = QRcode::text($dataStr, false, "L", 4);
$data = serialize($data);
if (($data != "") && ($data != NULL)) {
	if (unserialize($data)) {
		$matrixPointSize = 1.5;
		QRimage::png(unserialize($data), false, $matrixPointSize);
	}
	else {
		$im = imagecreatefromstring($data);

		if ($im !== false) {
			header("Content-Type: image/png");
			imagepng($im);
		}
	}
}

TD::set_cache("CODE_LOGIN" . $login_codeuid, $login_codeuid, 120);
$databacks = array("status" => 1, "code_uid" => $login_codeuid);
echo json_encode(td_iconv($databacks, MYOA_CHARSET, "utf-8"));
echo "\r\n\r\n\r\n";

?>
```

当`$login_codeuid`为空时会`getUniqid()`生成一个存入redis缓存并且在最后echo出来。所以我们可以通过直接get请求`general\login_code.php`拿到`CODEUID`

![image.png](./images/07.webp)

使用之前的CODEUID即可绕过if条件的exit()。

## 总结

很蠢的错误。通达真的不考虑抛弃全局变量覆盖吗？

拓展下的话，尝试寻找下通过get_cache()获取的变量影响到sql语句什么的。另外不同版本可能有一些不一样，比如11.3根本没走redis验证- -。

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**Fastjson 反序列化RCE分析**](/posts/fastjson-learn/)

[下一篇 →**Javassist 学习**](/posts/javassist-learn/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月26日6 分钟阅读

## [dnlib使用](/posts/dnlib-usage/)

前言 看了老外的白皮书兴高采烈去挖洞了，然后发现人家挖洞是黑名单，我挖洞是白名单。需要自己找gadget，可是一个一个找构造函数、getter、setter是真的慢，干脆学一下 看能不能整个.net的tabby出来算求。

[#.NET](/tags/.NET/)[#dnlib](/tags/dnlib/)

[→](/posts/dnlib-usage/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月26日2 分钟阅读

## [Apache ActiveMQ RCE](/posts/apache-activemq-rce/)

这里可以调用任意类的一个string类型的有参公有构造函数，很容易想到ClassPathXmlApplicationContext。

[#ActiveMQ](/tags/ActiveMQ/)[#RCE](/tags/RCE/)

[→](/posts/apache-activemq-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月23日5 分钟阅读

## [dotnet反序列化新链学习](/posts/dotnet-new-gadget/)

@chudyPB在Hexacon 2023会议上发布了他的dotnet反序列化的研究白皮书，一个长达124页的pdf，这是我看过最强的一篇关于dotnet序列化漏洞的文章。

[#.NET](/tags/.NET/)

[→](/posts/dotnet-new-gadget/)
