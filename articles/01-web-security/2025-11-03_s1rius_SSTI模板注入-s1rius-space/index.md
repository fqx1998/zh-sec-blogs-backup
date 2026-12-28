---
title: SSTI模板注入 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2022/10/SSTI%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5
published_at: '2025-11-03'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: SSTI模板注入
license: 版权归原作者所有
content_hash: sha256:2ef1487837d154a1852d7c30b71b6281d4b837eee5d5b9b0e119b99337c37199
---

> **原文标题**：SSTI模板注入 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2022/10/SSTI%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5>
> **发布日期**：2025-11-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章主要讨论了两个CTF比赛中的安全问题及其解决方案。首先，文章指出在SSTI模板注入的案例中，通过msg注入了一个特定的字符串，并提到了一个关于cookie_secret的提示信息缺失的问题。接着，文章详细解释了handler对象、RequestHandler对象以及Application对象之间的关系，以及如何通过这些对象获取和处理设置。最后，文章提供了一个关于如何使用MD5加密传递参数和生成文件hash的建议。

SSTI模板注入

![在这里插入图片描述](./images/01.webp)

## [护网杯 2018]easy_tornado

ssti 注入点在 msg
注入{{7*7}}出现 orz 应该是有过滤
{{1}}正常
hint 里缺 cookie_secret
该项在 handler.settings

> Handler 这个对象，Handler 指向的处理当前这个页面的 RequestHandler 对象
> RequestHandler 中并没有 settings 这个属性，与 RequestHandler 关联的 Application 对象（Requestion.application）才有 setting 这个属性
> handler 指向 RequestHandler
> 而 RequestHandler.settings 又指向 self.application.settings
> 所有 handler.settings 就指向 RequestHandler.application.settings 了！

![在这里插入图片描述](./images/02.webp)

然后按 hint 里的 MD5 加密过后传参

![在这里插入图片描述](./images/03.webp)

Shell

```shell
?filename=/fllllllllllllag&filehash=ff92d5623223cadc00efabfc7676f9fe
```

filehash 不同 请自行加密

![在这里插入图片描述](./images/04.webp)

## [BJDCTF2020]The mystery of ip

![在这里插入图片描述](./images/05.webp)

PHP

```php
<?php
	require_once('header.php');
	require_once('./libs/Smarty.class.php');
	$smarty = new Smarty();
	if (!empty($_SERVER['HTTP_CLIENT_IP']))
	{
		   $ip=$_SERVER['HTTP_CLIENT_IP'];
	}
	elseif (!empty($_SERVER['HTTP_X_FORWARDED_FOR']))
	{
	    $ip=$_SERVER['HTTP_X_FORWARDED_FOR'];
	}
	else
	{
	    $ip=$_SERVER['REMOTE_ADDR'];
	}
	//$your_ip = $smarty->display("string:".$ip);
	echo "<div class=\"container panel1\">
				<div class=\"row\">
				<div class=\"col-md-4\">
				</div>
				<div class=\"col-md-4\">
				<div class=\"jumbotron pan\">
					<div class=\"form-group log\">
						<label><h2>Your IP is : ";
	$smarty->display("string:".$ip);
	echo "				</h2></label>
					</div>
				</div>
				</div>
				<div class=\"col-md-4\">
				</div>
				</div>
			</div>";
	?>
```

![在这里插入图片描述](./images/06.webp)

## [BJDCTF2020]Cookie is so stable

![在这里插入图片描述](./images/07.webp)

[#web](/tags/web/) [#SSTI](/tags/SSTI/) [#模板注入](/tags/%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2022/10/SSTI%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
