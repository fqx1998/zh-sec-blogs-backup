---
title: Cobalt Strike Teamserer的搭建
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/eeb3.html
published_at: '2019-11-02'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 日常
summary: 记录下Cobalt Strike Teamserer的搭建
license: 版权归原作者所有
content_hash: sha256:adcef7bc2bc2edcb4b86ed3a37121cd3a0c67bb5ccd9546244732f1ae1473be4
---

> **原文标题**：Cobalt Strike Teamserer的搭建
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/eeb3.html>
> **发布日期**：2019-11-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录下Cobalt Strike Teamserer的搭建

> 环境如下
>
> - Ubuntu 18.04
> - Cobalt Strike 3.14

准备一台Ubuntu 18.04的服务器，下载`Cobalt Strike`完整文件并传到服务器上

![1572710470217](./images/01.webp)

安装`JDK1.8`

`apt install openjdk-8-jdk -y`

装好后尝试执行`./teamserver 10.16.11.55 cSro0t`进行验证

![1572710672368](./images/02.png)

启动成功

# 添加服务

`vi /etc/systemd/system/cobaltstrike.service`

```
[Unit]
Description=CS Service
After=network.target
Wants=network.target

[Service]
Type=simple
PIDFile=/run/CS.pid
WorkingDirectory=/path_to_cobaltstrike_root_directory/
ExecStart=/path_to_cobaltstrike_root_directory/teamserver YOUR_SERVER_IP YOUR_PASSWORD
Restart=on-failure
# Don't restart in the case of configuration error
RestartPreventExitStatus=23

[Install]
WantedBy=multi-user.target
```

启用服务并查看状态

```
systemctl daemon-reload
systemctl start cobaltstrike
systemctl status cobaltstrike.service
```

![1572710927211](./images/03.webp)
