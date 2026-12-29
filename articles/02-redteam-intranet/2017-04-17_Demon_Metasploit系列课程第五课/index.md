---
title: Metasploit系列课程第五课
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/Metasploit%E7%B3%BB%E5%88%97%E8%AF%BE%E7%A8%8B%E7%AC%AC%E4%BA%94%E8%AF%BE.html
published_at: '2017-04-17'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Metasploit
- kali
summary: 'Metasploit系列课程第五课 1.msfvenom 模块实例讲解 2.编写上次未完成的脚本，参考我的编写思路 3.bypass_server绕过某安全防护，并建立坚挺返回回话。 由于忙于工作/加班和学习，断更了这么长时间，也是非常抱歉！！！个人水平有限，讲的不是很到位，望各位多多包涵！！！！！链接:
  https:...'
license: 版权归原作者所有
content_hash: sha256:541deb3ac3500703dc9a1ec7e9ed7fdacf6da3ad4f9eeaca0f6eb57e334583f0
---

> **原文标题**：Metasploit系列课程第五课
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/Metasploit%E7%B3%BB%E5%88%97%E8%AF%BE%E7%A8%8B%E7%AC%AC%E4%BA%94%E8%AF%BE.html>
> **发布日期**：2017-04-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Metasploit系列课程第五课

1.msfvenom 模块实例讲解

2.编写上次未完成的脚本，参考我的编写思路

3.bypass_server绕过某安全防护，并建立坚挺返回回话。

由于忙于工作/加班和学习，断更了这么长时间，也是非常抱歉！！！个人水平有限，讲的不是很到位，望各位多多包涵！！！！！
链接: <https://pan.baidu.com/s/1nvRsd1v> 密码: ebpy ——————————ppt+编写的脚本+视频

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/msf5.png)

## 彩蛋：个人编写完善该脚本！

<https://github.com/demonsec666/secist_script.git>

secist_script
v1.3
增加了 web_delivery 整个模块自动化填写ip和端口
增加主菜单，二级菜单，多个banner
增加自动检测msf等程序是否存在
增加循环菜单（主菜单、二级菜单）
菜单进行排版
增加将msf木马payload 注入正常文件
新增bypass_server（powershell）模块过免杀

更改代码请注明原作者

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/v.1.32.png)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/v1.31.png)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/v1.33.png)

## 我们团队—-墨 根据我的一些框架 做的一些功能 v2.0

<https://github.com/Szrzvdny/secist_script/>

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/v2.0.png)

## bypas_sserver 模块演示视频

继web_delivery之后的绕过某安全防护的模块
