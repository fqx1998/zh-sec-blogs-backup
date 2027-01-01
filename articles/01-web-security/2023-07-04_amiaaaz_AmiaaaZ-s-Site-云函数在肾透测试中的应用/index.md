---
title: AmiaaaZ's Site | 云函数在肾透测试中的应用
author: amiaaaz
blog_name: AmiaaaZ's Site
blog_url: https://amiaaaz.github.io/
source_url: https://amiaaaz.github.io/2023/07/04/scf-in-pentest
published_at: '2023-07-04'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- PENTEST
summary: 边实操边更新，绝不会太监的（确信 最近测站遇到一个套了阿里云盾的目标，访问频率快会封，sqlmap/被动扫描会封，到后面挂burp也会封，甚至对Firefox浏览器还做了特殊对待……wifi和流量都被封，想到了之前看过的云函数相关技巧，遂试一试
  项目地址：scf-proxy 设置事件函数+API网关触发，记得把集成响应...
license: 版权归原作者所有
content_hash: sha256:f05cfa9244ca62e4bff6c8b67bf32cf8fb20693b7c72a210acf9834f11b54ff9
---

> **原文标题**：AmiaaaZ's Site | 云函数在肾透测试中的应用
> **作者 / 博客**：amiaaaz（[AmiaaaZ's Site](https://amiaaaz.github.io/)）
> **原文链接**：<https://amiaaaz.github.io/2023/07/04/scf-in-pentest>
> **发布日期**：2023-07-04 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*边实操边更新，绝不会太监的（确信

---

最近测站遇到一个套了阿里云盾的目标，访问频率快会封，sqlmap/被动扫描会封，到后面挂burp也会封，甚至对Firefox浏览器还做了特殊对待……wifi和流量都被封，想到了之前看过的云函数相关技巧，遂试一试

## 做http代理

项目地址：[scf-proxy](https://github.com/hashsecteam/scf-proxy)

设置事件函数+API网关触发，记得把集成响应打开！云函数会将自动把json格式的返回包处理成http响应报文 起到类似反向代理的效果

![image-20230705000704102](https://amiz-1307622586.cos.ap-chongqing.myqcloud.com/images/image-20230705000704102.png)

![image-20230705000748807](https://amiz-1307622586.cos.ap-chongqing.myqcloud.com/images/image-20230705000748807.png)

几个坑点：

1. 集成响应一定要开……不开的话返回内容就是4个字段的JSON，惨不忍睹
2. 这是http代理，不是socks5代理！！！用作burp的代理前请三思
3. 自行开发的话，云函数本体的参数和返回值都要严格遵守JSON格式要求

![image-20230705001411027](https://amiz-1307622586.cos.ap-chongqing.myqcloud.com/images/image-20230705001411027.png)

有如此“反向代理”的能力之后，我们可以借助它隐藏webshell请求真实地址、做dirsearch/sqlmap等扫描器的代理防止被ban、隐藏c2，原理都是一样的 只是代码稍有区别

## 隐藏c2

*哈哈 别急 等我买一手vps 去去就来
