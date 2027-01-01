---
title: 群友靶机之wechat
author: cyl-love
blog_name: cyl 的知识库
blog_url: https://cyl-love.github.io/
source_url: https://cyl-love.github.io/posts/34595.html
published_at: '2025-12-24'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: Web 安全、CTF 与渗透测试学习笔记
license: 版权归原作者所有
content_hash: sha256:efa3ce42bc96fa92fd628164e1df18269e7f6e5347d91ed441d982931ecaf962
---

> **原文标题**：群友靶机之wechat
> **作者 / 博客**：cyl-love（[cyl 的知识库](https://cyl-love.github.io/)）
> **原文链接**：<https://cyl-love.github.io/posts/34595.html>
> **发布日期**：2025-12-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

获取靶机地址：https://maze-sec.com/

QQ群：`660930334`

# 配置：

```mysql
靶机用VirtualBox制作，VMware导入可能网卡不兼容
用户:todd 密码:qq660930334
1. 启动虚拟机时按`e`键进入GRUB编辑模式
2. 修改启动参数：将`ro`改为`rw single init=/bin/bash`
3. 按Ctrl+X启动进入单用户模式
vim /etc/network/interfaces
allow-hotplug ens33
iface ens33 inet dhcp

ip link set ens33 up
dhclient ens33
reboot -f
```

# 端口扫描

![image-20251221190510125](./images/01.webp)

```
经典的22,80端口还提示robots.txt了个1.txt
```

# 80端口探测

## ctf小游戏

![image-20251221190712548](./images/02.webp)

```
进来一眼看到密码的rsa，直接一把梭就好了
```

![image-20251221190741272](./images/03.webp)

```
base64加rot13编码
```

![image-20251221191630551](./images/04.webp)

```
有一张没有显示出来的图片，base64解码，string分析获得的图片
```

```
将三部分的解码之后可以获得登录凭证
flag{welcome:wlc0mE@660930334}
```

# user-flag

![image-20251221192850708](./images/05.webp)

```
发现有一个wechat_files文件，得到一个微信聊天记录的数据库
```

![image-20251221193129460](./images/06.webp)

```
打包出来，用工具进行解密sqlite数据库https://github.com/adysec/wechat_sqlite
```

![image-20251221194948213](./images/07.webp)

# root-flag

![image-20251221195159850](./images/08.webp)
