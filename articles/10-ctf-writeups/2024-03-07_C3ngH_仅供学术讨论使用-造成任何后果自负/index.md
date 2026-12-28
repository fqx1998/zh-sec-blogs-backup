---
title: 仅供学术讨论使用 造成任何后果自负
author: C3ngH
blog_name: C3ngH's B10g
blog_url: https://c3ngh.top/
source_url: https://c3ngh.top/post/usevpn
published_at: '2024-03-07'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF-Misc
- DFIR
- Pentest
- Web Security
summary: 仅供学术讨论使用 造成任何后果自负代理软件Clash VergeGitHub Releases地址：Releases · clash-verge-rev/clash-verge-rev 适用于Windows、MacOS、Linux
  Clash Meta For AndroidGitHub
license: 版权归原作者所有
content_hash: sha256:b127b7203c260d90d8acbc7f5a08a62ef0a23c058599e0026f1b17b1cc0f57f7
---

> **原文标题**：仅供学术讨论使用 造成任何后果自负
> **作者 / 博客**：C3ngH（[C3ngH's B10g](https://c3ngh.top/)）
> **原文链接**：<https://c3ngh.top/post/usevpn>
> **发布日期**：2024-03-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 代理软件

#### Clash Verge

GitHub Releases地址：[Releases · clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev/releases)

适用于Windows、MacOS、Linux

#### Clash Meta For Android

GitHub Releases地址：[Releases · MetaCubeX/ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid/releases)

适用于Android

#### Surfboard

[Releases · getsurfboard/surfboard](https://github.com/getsurfboard/surfboard/releases)

适用于Android

#### Shadowrocket

[‎Shadowrocket on the App Store](https://apps.apple.com/us/app/shadowrocket/id932747118) （售价2.99美元不含税）

注：iOS需美区ID，此处仅提供App Store链接

### 机场购买

此处可使用现有机场或进行新购买，这里不推荐任何机场，请自行上网搜索。接下来步骤将以Clash For Windows + 某机场为例

### 配置

- 购买订阅后，在星云仪表盘中选择一键订阅，在展开框中选择复制订阅地址。

![image-20250410113702905](./images/01.webp)

- 下载并安装完成Clash Verge后，选择左侧第三个订阅，复制订阅地址后选择导入，点击出现的星云方框后左侧会显示蓝色，此时代表选中。

![image-20250410113841223](./images/02.webp)

- 在左侧第二个代理中选择可连通且延迟较低的节点并选中。顶部可选择：全局代理，所有流量都会经过代理进行访问，规则代理，访问部分网站时会根据已有规则不经代理访问，直连为直接连接，所有流量不走代理。

![image-20250410113947586](./images/03.webp)

- General界面中，System Proxy为系统代理开关，开启后状态栏内小猫会变成黄色，其他选项如图配置即可，注意Clash默认端口为7890，和宽带连接上网相同，且由于Clash问题，若宽带连接名称为中文也会失效，故需要使用PPPoE的用户建议修改Clash端口，并将宽带连接名称改为英文，如PPPoE。

![image-20240307223716267](./images/04.webp)

- Clash Verge同理，但是Clash Verge默认端口为7897，所以不会存在上述问题

![image-20250410114107049](./images/05.webp)

![image-20240307223843654](./images/06.webp)

- 配置完成后可访问[Google](https://www.google.com/)进行连通性测试，如果成功连通则会正常显示。

![image-20240307224342765](./images/07.webp)

TUN模式：虚拟网卡模式，本机所有流量（包括浏览器、APP、终端、虚拟机等）都会经过一张“虚拟网卡”再进行代理，可以简单理解为“真·全局模式”，但是部分古久版本开启TUN后会使得网络图标变成小地球，新版本会显示为以太网，这些都是正常选项
