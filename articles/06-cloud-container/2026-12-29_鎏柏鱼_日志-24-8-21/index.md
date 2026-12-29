---
title: 日志 24-8-21
author: 鎏柏鱼
blog_name: C_LBY's BLOG
blog_url: https://c-lby.top/
source_url: https://c-lby.top/2024/diary/24-8-21
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: docker-ce解决官网无法连接的问题 docker换源之后记得要systemctl daemon-reload systemctl restart docker.service重启一下docker相关的服务。 关于ubuntu22美化的资料：
license: 版权归原作者所有
content_hash: sha256:af03ae4b785b9a8531a7f7b3207bc5a97307895264fb034be75bc97944a16d72
---

> **原文标题**：日志 24-8-21
> **作者 / 博客**：鎏柏鱼（[C_LBY's BLOG](https://c-lby.top/)）
> **原文链接**：<https://c-lby.top/2024/diary/24-8-21>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[docker-ce解决官网无法连接的问题](https://blog.csdn.net/ghostyusheng/article/details/80321483)

docker换源之后记得要`systemctl daemon-reload` `systemctl restart docker.service`重启一下docker相关的服务。

关于ubuntu22美化的资料：

<https://blog.csdn.net/weixin_44348719/article/details/132521680>

<https://blog.csdn.net/2301_76911706/article/details/133000145>

<https://blog.csdn.net/qq_44928822/article/details/129358224>

<https://blog.51cto.com/zhangxueliang/5376229>

<https://www.gnome-look.org/browse/>

<https://www.cnblogs.com/WHU-TD/p/14010786.html>

主界面配置得差不多了，很满意。接下来就是自定义terminal了，交给明天的我来处理吧！

大概给终端加个背景图片就差不多了，还有就是修改一下pwndbg的显示，依然用wsl里用的模板就行，和tmux一起真的是天作之合，可惜还不熟悉tmux的操作，还得多练。

gnome-tweaks是可以直接在终端输入后打开UI界面的。gnome的那些插件在安装之前一定要在火狐或者chrome上安装拓展。打开这个网站`https://extensions.gnome.org`之后就会提示你安装插件了。在火狐上安装插件之后，要手动在插件界面允许与本地gnome交互，不然插件是无效的。然后就可以开始安装拓展了。想要调拓展的设置，要在`installed extends`界面，就有设置可以调了。

哦对，本地还要安装`gnome-chrome-connector`这个软件包。22以前的的软件包名字和23开始名字不一样，但是官网有提示。

全场最佳，那个跟随鼠标的眼睛（

有时间还是详细写一篇博文记录一下吧。

shit忽然想起来时钟插件忘了装，一样明天再装好了。[教程](https://blog.csdn.net/2301_76911706/article/details/133000145)

如果可以，真的像买台笔记本专门装一个ubuntu来使用。一定很舒服

本博客采用 [知识共享署名-非商业性使用-相同方式共享 4.0
国际许可协议(CC BY-NC-SA 4.0) 发布.](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh)
因本人技术水平和知识面有限, 内容如有纰漏或者需要修正的地方, 欢迎大家指正。转载请注明来自[C_LBY's blog](https://c-lby.github.io)！
