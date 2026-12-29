---
title: 为 ssh 增加两步验证
author: virusdefender
blog_name: virusdefender's blog
blog_url: https://strcpy.me/
source_url: https://strcpy.me/index.php/archives/539
published_at: '2015-10-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 2015-10-11 最近不小心把服务器 ssh 密码给开源了，觉得应该使用一个更安全的方法登录 ssh。其实使用 ssh key 是一种方法，但是在别人的电脑上就不行了，后来想到两步验证。 其实我在很多地方都使用了两步验证，比如
  qq、微博之类的，包括本博客的后台。而两步验证的 app 一般使用 Google Aut...
license: 版权归原作者所有
content_hash: sha256:a7f55f033f3bab47e1dda9836ac91623511d91109815574b95e1bc14fbbcda24
---

> **原文标题**：为 ssh 增加两步验证
> **作者 / 博客**：virusdefender（[virusdefender's blog](https://strcpy.me/)）
> **原文链接**：<https://strcpy.me/index.php/archives/539>
> **发布日期**：2015-10-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*2015-10-11*

最近不小心把服务器 ssh 密码给开源了，觉得应该使用一个更安全的方法登录 ssh。其实使用 ssh key 是一种方法，但是在别人的电脑上就不行了，后来想到两步验证。

其实我在很多地方都使用了两步验证，比如 qq、微博之类的，包括本博客的后台。而两步验证的 app 一般使用 Google Authenticator，但是因为是通用算法，我一般使用国内的洋葱，更方便一些。

这个过程折腾了我很久，因为我登录的时候总是不提示输入动态密码，后来发现使用 apt-get 安装的就可以，而我是编译的源代码。很奇怪。

**在开始之前，务必注意先多开几个窗口，然后 ssh 登录进去，防止发生意外，无法再登录了。**

步骤很简单

```
sudo apt-get install libpam-google-authenticator
```

然后

```
vim /etc/pam.d/sshd
```

把`auth required pam_google_authenticator.so`加到文件开头。

```
vim /etc/ssh/sshd_config
```

把`ChallengeResponseAuthentication no`改成`ChallengeResponseAuthentication yes`。

运行`google-authenticator`，可以都选择`y`，其中第一步完成后会有一个 url 和一堆数字代码，打开那个 url，使用洋葱扫描添加网站就好了。

最后别忘了`service ssh restart`

效果图

![QQ20151011-0.png](./images/01.webp)

---

[#安全](https://strcpy.me/tags/%E5%AE%89%E5%85%A8/)
|
微信打赏 |
转载必须注明原文链接

![微信打赏二维码](./images/02.webp)

## 欢迎评论

昵称

邮箱

评论内容

提交
