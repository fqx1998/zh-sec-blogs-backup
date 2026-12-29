---
title: 利用闲置 VPS 挂 eBesucher 赚钱 (Debian)
author: imlonghao
blog_name: imlonghao
blog_url: https://imlonghao.com/
source_url: https://imlonghao.com/16.html
published_at: '2017-06-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: eBesucher 是德国一家老牌的挂机网赚以及网站推广的网站，官网号称从 2002 年就开始经营，域名注册于 2005 年 09 月 07 日，经营了也快 10 年的，所以来讲信誉应该来说是值得信赖的。
license: 版权归原作者所有
content_hash: sha256:a34ee10b6e4d13813c1810be1db025368d32b75d84c7c077794bf99be0787489
---

> **原文标题**：利用闲置 VPS 挂 eBesucher 赚钱 (Debian)
> **作者 / 博客**：imlonghao（[imlonghao](https://imlonghao.com/)）
> **原文链接**：<https://imlonghao.com/16.html>
> **发布日期**：2017-06-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 认识 eBesucher

eBesucher 是德国一家老牌的挂机网赚以及网站推广的网站，官网号称从 2002 年就开始经营，域名注册于 2005 年 09 月 07 日，经营了也快 10 年的，所以来讲信誉应该来说是值得信赖的。

**eBesucher 官网带 AFF 地址：<http://www.ebesucher.com/?ref=imlonghao>**

eBesucher 官网不带 AFF 地址：<http://www.ebesucher.com/>

## 为什么要挂这个

如今 VPS 市场非常发达，很多人都不断剁手剁手买了很多 VPS，很多都是看他便宜，于是就买了，但是实际上你并不需要这么多 VPS。于是乎，除了主要用的几个 VPS 外，大多数 VPS 都被你们浪费掉了，他们就一直被你们放着。

钱已经花出去了，为什么不搞点东西来赚赚钱呢？

曾经，挂迅雷矿也是个不错的选择，但是如今，迅雷矿已经宣布停止，所以，我们已经不能再挂迅雷矿了。

所以，还是挂一个挂机网赚吧。何乐而不为？

## 教程

测试系统 Debian 7/8，建议内存稍微大一点，不然浏览器会被系统自动 kill 掉。

建议你们逐行输入，尽量不要一大段就复制去了 SSH 窗口。

### 安装 VNC

```
apt-get update
apt-get install xorg lxde-core tightvncserver -y
```

设置 VNC 密码，并进行窗口配置。

其中我们需要自己设置以下密码，会有提示出现，输入两次即可。

```
tightvncserver :1
```

重启桌面

```
tightvncserver -kill :1
echo "lxterminal & /usr/bin/lxsession -s LXDE &">>~/.vnc/xstartup
tightvncserver :1
```

安装火狐浏览器并安装 Flash，浏览器在 Debian 中叫 `iceweasel` 。

```
echo "deb ftp://ftp.debian.org/debian stable main contrib non-free">>/etc/apt/sources.list
apt-get update
apt-get install iceweasel flashplugin-nonfree -y
```

设置重启脚本，将下列代码保存到 `/root` ，并命名为 `ebesucher.sh`

请注意你要把浏览的页面改成你自己的，不然就帮我挂了。

```
export DISPLAY=localhost:1.0
rm -rf ~/.vnc/*.log /tmp/plugtmp* > /dev/null
killall /usr/bin/x-www-browser >> /dev/null 2>&1
/usr/bin/iceweasel -new-tab http://www.ebesucher.com/surfbar/imlonghao > /dev/null 2>&1 &
```

设置自动重启，这里我设置每 2 小时重启一次

```
chmod +x /root/ebesucher.sh
echo "0 */2 * * * root /root/ebesucher.sh" >>/etc/crontab
service cron restart
```

重启 VNC 并启动浏览器，运行

```
/root/ebesucher.sh
```

到此，我们的安装就已经完成了。

## 优化

### 安装官方 Firefox Add-On

使用 VNC 连接到我们的服务器，在浏览器中直接打开 <https://www.ebesucher.com/data/firefoxaddon/latest.xpi，他就会自动安装下载了，在插件里面设置好我们的用户名，并且将三个选项都选上即可。>

### 关闭 Firefox 的浏览记录

由于我们在不断的浏览器会产生大量的日志，会占用大量的硬盘空间，因此我们需要关闭浏览记录。

### 关闭 Firefox 安装提示

在部分我们的挂的网页中，Firefox 可能会提示风险网站，这样会导致我们的挂机中断，建议关闭这个功能。

（请主要不要将重要的东西存放在 VPS 上避免不测）
