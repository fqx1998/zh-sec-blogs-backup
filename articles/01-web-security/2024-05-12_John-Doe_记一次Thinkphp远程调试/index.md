---
title: 记一次Thinkphp远程调试
author: John Doe
blog_name: ycxlo's Blog
blog_url: https://ilikeoyt.github.io/
source_url: https://ilikeoyt.github.io/2024/05/12/%E8%AE%B0%E4%B8%80%E6%AC%A1Thinkphp%E8%BF%9C%E7%A8%8B%E8%B0%83%E8%AF%95
published_at: '2024-05-12'
archived_at: '2027-01-02'
category: 01-web-security
tags: []
summary: 首先在你的项目中输出一个phpinfo()
license: 版权归原作者所有
content_hash: sha256:ff1cc48e72ce414802c1df9d1f90f0dc02d41f691fc79e0811634c4aeb59d606
---

> **原文标题**：记一次Thinkphp远程调试
> **作者 / 博客**：John Doe（[ycxlo's Blog](https://ilikeoyt.github.io/)）
> **原文链接**：<https://ilikeoyt.github.io/2024/05/12/%E8%AE%B0%E4%B8%80%E6%AC%A1Thinkphp%E8%BF%9C%E7%A8%8B%E8%B0%83%E8%AF%95>
> **发布日期**：2024-05-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

首先在你的项目中输出一个phpinfo()

将其全部复制下来，然后粘贴到这个网站，点击分析，它就会给你步骤

![image-20240512105514855](https://ilikeoyt.github.io/image/image-20240512105514855.png)

先按照这里面的步骤弄

Xdebug配置

```
[Xdebug]
zend_extension=D:/phpstudy_pro/Extensions/php/php7.3.4nts/ext/php_xdebug.dll
xdebug.collect_params=1
xdebug.collect_return=1
xdebug.auto_trace=On
xdebug.trace_output_dir=D:/phpstudy_pro/Extensions/php_log/php7.3.4nts.xdebug.trace
xdebug.profiler_enable=On
xdebug.profiler_output_dir ="D:\phpstudy_pro\Extensions\tmp\xdebug"
xdebug.remote_enable=On
xdebug.remote_host=localhost
xdebug.remote_port=9003
xdebug.mode=debug
xdebug.remote_handler=dbgp
xdebug.remote_autostart=1
xdebug.remote_enable=On
xdebug.remote_autostart = on
xdebug.idekey="PHPSTORM"
```

phpstorm配置

![image-20240512105626567](https://ilikeoyt.github.io/image/image-20240512105626567.png)

下面这个是你服务器的ip和端口

![image-20240512105638885](https://ilikeoyt.github.io/image/image-20240512105638885.png)

![image-20240512105703100](https://ilikeoyt.github.io/image/image-20240512105703100.png)

启动配置

![image-20240512105819609](https://ilikeoyt.github.io/image/image-20240512105819609.png)

ez_tp是我的项目名称

然后在你想调试的地方下个断点，并点击

![image-20240512105919735](https://ilikeoyt.github.io/image/image-20240512105919735.png)

侦听也要开启，就是那个电话图标

![image-20240512110014491](https://ilikeoyt.github.io/image/image-20240512110014491.png)

[Windows权限维持](https://ilikeoyt.github.io/2024/04/17/Windows%E6%9D%83%E9%99%90%E7%BB%B4%E6%8C%81/)

[Polar2024夏季赛-java题目](https://ilikeoyt.github.io/2024/06/04/Polar2024%E5%A4%8F%E5%AD%A3%E8%B5%9B-java%E9%A2%98%E7%9B%AE/)

© 2024 ycxlo

Powered by [Hexo](https://hexo.io/) & [NexT.Muse](https://muse.theme-next.org/)
