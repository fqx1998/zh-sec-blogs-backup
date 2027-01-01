---
title: 记一次授权项目中绕过某服WAF成功文件上传
author: 535yx
blog_name: YX'BLOG - 分享信安知识
blog_url: https://535yx.cn/
source_url: https://535yx.cn/index.php/archives/983
published_at: '2022-12-23'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- 渗透
- 绕WAF
- 文件上传
summary: 注意:本次渗透为授权项目，请不要进行未授权等违规操作!本文章仅供安全人员学习攻防技术，请勿用于任何非法行为！！！
license: 版权归原作者所有
content_hash: sha256:7a8a7e9f16afaafc0f5de8cea916dd17ce837f588692d92b2f1000d209f08a3a
---

> **原文标题**：记一次授权项目中绕过某服WAF成功文件上传
> **作者 / 博客**：535yx（[YX'BLOG - 分享信安知识](https://535yx.cn/)）
> **原文链接**：<https://535yx.cn/index.php/archives/983>
> **发布日期**：2022-12-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

注意:本次渗透为授权项目，请不要进行未授权等违规操作!本文章仅供安全人员学习攻防技术，请勿用于任何非法行为！！！
注意:本次渗透为授权项目，请不要进行未授权等违规操作!本文章仅供安全人员学习攻防技术，请勿用于任何非法行为！！！
注意:本次渗透为授权项目，请不要进行未授权等违规操作!本文章仅供安全人员学习攻防技术，请勿用于任何非法行为！！！

## 0x00前言

最近接到了某个紧急任务，要对准备上线的站点进行一番渗透测试。正好感觉这次操作还有点含金量(徒手撕某服的WAF)，遂与各位分享一下。很多东西都是触类旁通的，只需要灵活变通即可。

## 0x01正文

接到任务的时候，我先看了网站底部有个xxxxcms的标志(厚码勿怪)。

![46489-mn96qkxuxy.png](./images/01.webp)

然后就先去网络上翻一下，看看是否存在一些公开的nday

![00073-cf3km8d9ih4.png](./images/02.png)

嗯，还挺多的。然后我继续翻阅了一下。发现网络上曾经有个bro写过这个cms的Nday(由于比较敏感我就不贴出来了~)
直接步入正题吧。
先正常上传个文件看看，这里有没有被修复。

![50507-6ctobter3dv.png](./images/03.webp)

可以发现这里依旧没有做白名单校验。基本上稳了！

![83156-1l9ol7xyd1hh.png](./images/04.webp)

当我想正常文件上传(美滋滋漏洞+1)的时候，发现这里数据包已经被WAF阻断了。

![85916-mjkhs275rsj.png](./images/05.webp)

![47798-mct26p8vmv8.png](./images/06.webp)

ok，ok。奈何还要完成任务，只能尝试绕过WAF了。
我直接一手垃圾数据填充，成功绕过了WAF对文件名的检测(我就不多bb废话了，直接干脆点)

![64451-5h2jj62gtsl.png](./images/07.webp)

![50004-4nmvtp86v73.png](./images/08.webp)

成功！

![01009-g4d12q6amal.png](./images/09.webp)

BUT,在我尝试写入一句话的时候成功又被拦截

![66694-uyuf0hhngn.png](./images/10.webp)

![16336-5zrvvycmztj.png](./images/11.webp)

接下来，同样的，我又打算故技重施使用垃圾大法时
奈何，某服的WAF确实没这么too young,too simple,这时候拦截了。

![58816-1kpm0ilra41.png](./images/12.webp)

我怀疑它对文件内容上出现了问题。然后一段时间里经过不断的尝试，最终直接被ban了~网站都打不开了

![63129-jyyzo7mkgm.png](./images/13.png)

![19980-16dernqz1a6.png](./images/14.webp)

过了一段时间，当我恢复了对网站的请求后忽然灵光一现，想起来WAF有可能匹配到数据包%00地方的时候，就自动取消了对接下来内容的检测。遂继续尝试，发现成功绕过WAF

![76233-wf3z1kusonb.png](./images/15.png)

![58327-wz6rh5jwoe.png](./images/16.webp)

这里要注意一下。如果单凭%00的话是不足以绕过WAF的。需要利用垃圾填充+%00形成组合拳才能绕过绕过。
最后附上一张shell截图吧

![18098-9xluuibvf9.png](./images/17.webp)

## 0x02 结尾

本文就到这里结束了。下次再见。

![85494-lwt3tcw04c.png](./images/18.webp)
