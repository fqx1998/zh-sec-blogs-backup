---
title: 解决vb与vm虚拟机网络问题
author: Kwansh_RL
blog_name: Kwansh_RL's blog
blog_url: https://3a0.top/
source_url: https://3a0.top/p/%E8%A7%A3%E5%86%B3vb%E4%B8%8Evm%E8%99%9A%E6%8B%9F%E6%9C%BA%E7%BD%91%E7%BB%9C%E9%97%AE%E9%A2%98
published_at: '2025-11-12'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- Cyberspace Security
- CTF
- Web Security
- AI Security
- Penetration Testing
- Offensive
- 靶机
summary: 在学习的过程中遇到了这个问题，这里分享一下解决方法
license: 版权归原作者所有
content_hash: sha256:041cb6b0beda97d3b932836a8fc482b6aa53c04d14cde917df4fcb30f71c2fb3
---

> **原文标题**：解决vb与vm虚拟机网络问题
> **作者 / 博客**：Kwansh_RL（[Kwansh_RL's blog](https://3a0.top/)）
> **原文链接**：<https://3a0.top/p/%E8%A7%A3%E5%86%B3vb%E4%B8%8Evm%E8%99%9A%E6%8B%9F%E6%9C%BA%E7%BD%91%E7%BB%9C%E9%97%AE%E9%A2%98>
> **发布日期**：2025-11-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

1. 如果正在使用校园网，请尽快将校园网换成热点(这是至关重要的一步)
2. VM攻击机kali进行如下配置

   ![alt text](./images/01.webp)

![alt text](./images/02.webp)

这样子可以使kali访问外网，且与物理机互通

3. VB虚拟机进行如下配置

![alt text](./images/03.webp)

进入网络配置

![alt text](./images/04.webp)

设置一张vb的hostonly网卡(这一步非必须，如果你只想实现VM与Vb之间的互通，可以设置这张卡，然后vm桥接到这张网卡上即可)

![alt text](./images/05.webp)

再设置一张vb虚拟机用的NAT服务网卡

导入好机器之后，配置网络

![alt text](./images/06.webp)

配置网卡一，接的是物理网卡

![alt text](./images/07.webp)

配置网卡二，用NAT

正常开机即可

通过这样子的设置，可以实现kali出网，目标vb靶机出网，同时kali，vb靶机与物理机之间都是联通的
