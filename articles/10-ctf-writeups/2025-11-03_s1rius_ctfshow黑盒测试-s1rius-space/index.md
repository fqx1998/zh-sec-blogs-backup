---
title: ctfshow黑盒测试 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2023/01/ctfshow%E9%BB%91%E7%9B%92%E6%B5%8B%E8%AF%95
published_at: '2025-11-03'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: ctfshow黑盒测试
license: 版权归原作者所有
content_hash: sha256:bb21a97ca8621f7d134d7d129ec568b67b8a0726072e3ff5abb76a0e4ec08065
---

> **原文标题**：ctfshow黑盒测试 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2023/01/ctfshow%E9%BB%91%E7%9B%92%E6%B5%8B%E8%AF%95>
> **发布日期**：2025-11-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章主要介绍了CTFshow的黑盒测试过程，包括对web380至web387各个环节的攻击和检测方法。在web380环节，通过SQL注入找到了flag；web381环节通过分析CSS文件中的特殊地址找到了后台位置；web382-383环节则通过暴力破解密码成功获取flag；web384环节提供了密码的构造方法和爆破思路；web385环节发现了安装目录中的敏感信息并重置了密码；web386环节解决了lock.bat文件导致的前端无法访问问题。整个测试过程充满了挑战和技巧，展示了黑盒测试在CTFshow比赛中的应用价值。

ctfshow黑盒测试

## web380

先看源码没发现啥

然后再点点看看功能

发现文章页的格式为

`page_n.php`

猜测为 sql 注入

直接在 n 处注入无效

尝试`?id=`处注入

发现报错

`file_get_contents(1'.php)`

![image-20221018212038190](./images/01.webp)

直接读取 flag`?id=flag`

flag 出现

## web381

再次尝试上题思路，发现无回显

再次翻看源码

发现到 css 文件中出现了一个特殊地址

![image-20221018212406542](./images/02.webp)

尝试打开，之后回退文件地址

直到退至/alsckdfy/出现 flag

> 一些文件的调用可能会来自某些特殊的地址
>
> 如本题中后台和前站共用同一个 css 文件
>
> 其他如通过 cdn、图床等溯源回网上仓库（github 等）
>
> 即可查到源码，或找到后台等特殊地址

## web382-383

继续访问上题出现的后台地址

发现出现了个后台登陆界面

既然难度是梯度上升

可以考虑弱密码或者万能密码

进入

flag get√

## web384

> hint:密码前 2 位是小写字母，后三位是数字

再次进入后台登录页面

用户名肯定是 admin

然后就是爆破密码

方法一：写个脚本生成密码字典

方法二：使用 burp 爆破时

将 password 设为两个变量

![image-20221019153048062](./images/03.webp)

$1 设置成小写字母长度：2

![image-20221019153017681](./images/04.webp)

$2 设置成 3 位数字

![image-20221019153029106](./images/05.webp)

`password=xy123`

## web385

登陆界面进不去

扫目录

发现有 install 没删

重置管理员密码

![image-20221028144108992](./images/06.webp)

> 一些网页模板的安装通常通过/install 目录进行安装
>
> 部分开发人员忘记删除 install 等目录就会暴露出一些特殊的功能点
>
> 如重置密码功能点
>
> 模板名、版本号、配置信息等敏感信息

重置后密码为 admin888

## web386

再次访问 install 发现有个 lock.bat 给锁定住了

![image-20221028151039705](./images/07.webp)

最开始几道题是前端用了后端文件

这题回去访问前端的同名文件 即本来应该调用的前端页面

发现第一行注释

![image-20221028150737179](./images/08.webp)

访问 clear ：“清理成功”

回想到，install 里的 lock，直接删

`clear.php?file=./install/lock.dat`

这次访问 install 能重置了

![image-20221028151345438](./images/09.webp)

返回后台登录初始账户

## 387

发现 robots

![image-20221028151846193](./images/10.webp)

提示 debug，访问

提示 file 不存在

尝试 get 进去个 file

![image-20221028152040695](./images/11.webp)

![image-20221028152143283](./images/12.webp)

使用 log 执行命令将 lock 删除

`<?php unlink('/var/www/html/install/lock.dat')；?>`

![image-20221028155008033](./images/13.webp)

还有种执行方式是将命令通过读取文件显示回显

`<?php system('==shell== > /var/www/html/1.txt');?>`

[#web](/tags/web/) [#ctfshow](/tags/ctfshow/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2023/01/ctfshow%E9%BB%91%E7%9B%92%E6%B5%8B%E8%AF%95/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
