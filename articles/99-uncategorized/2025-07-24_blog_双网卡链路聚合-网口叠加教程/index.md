---
title: 双网卡链路聚合，网口叠加教程
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/dual-nic-teaming-setup-on-windows
published_at: '2025-07-24'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 在一些对网络性能要求比较高的场景里，单网卡可能就有点力不从心了。这时候，双网卡链路聚合（也叫网卡绑定）就派上用场啦～简单来说，它就是把两张或多张网卡“打包”成一个虚拟接口，一起工作，让网络表现更上一层楼。 它带来的好处有两个非常实用的点：
  带宽叠加，速度更快：多块网卡同时跑流量，相当于开了多车道高速公路，传输大文件、跑...
license: 版权归原作者所有
content_hash: sha256:9f04e8775be26aa28adc16e3eb684daa49536aad38fee23d530073a46df75456
---

> **原文标题**：双网卡链路聚合，网口叠加教程
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/dual-nic-teaming-setup-on-windows>
> **发布日期**：2025-07-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 双网卡链路聚合是一种网络技术，它将两个或多个网络接口卡结合成一个虚拟接口，从而提高网络带宽和可靠性。使用双网卡链路聚合，可以同时利用多个网络接口卡提供的带宽，从而提高网络性能。

#### ​​具体来说，双网卡链路聚合可以实现以下功能：

#### ​​1.增加网络带宽：将两个或多个物理网卡绑定成一个虚拟接口，可以将宽带进行叠加，提高网速和吞吐量。这对需要大流量数据传输的企业或个人用户尤为适用。

#### ​​2.提高网络可靠性：在使用多个物理网卡时，双网卡链路聚合可以实现多条链路的负载均衡，抵抗单个网络链路故障的影响，从而提高网络的可靠性和稳定性。

#### ​​总之，双网卡链路聚合可以在一定程度上改善网络效率和性能，从而为用户提供更好的网络体验。

#### ​​操作步骤：

#### 1.首先需要把两个网卡改下名字，比如叫做net1,net2，右键开始菜单按钮，点击【运行】

![c04a89548c02328403b3477797d56b85.png](./images/01.webp)

2.输入 ncpa.cpl​​​​ ​​​ 打开网络链接控制面板

![53d4c2d7792ef4fec83ae9ed4a14ebbc.png](./images/02.webp)

3.右键以太网卡-重命名两张网卡为net1和net2

![4ad2e5e02fd9568cd331f668a712e1ed.png](./images/03.webp)

4.右键开始菜单按钮，打开终端管理员（Win10下叫PowerShell）

![38ec21433f301c4fd2518a68e2e2170e.png](./images/04.webp)

5.使用  ​​​​Get-NetAdapter​​​​ 命令列出网卡名称,net1和net2是我们需要聚合的两张有线网卡

![b3b218cdf03c3ae5ba089ca906062c56.png](./images/05.webp)

6.创建网卡聚合组命令 ​​​​New-NetSwitchTeam​​​​ ，按回车之后，系统会提示先输入聚合网卡名称可以随意填写，再输入需要加入网卡组的网口，根据提示输入两个网口名称，当系统继续提示输入时留空并按回车结束

![2cfce11fdd177d996bd3bd3829efce34.png](./images/06.webp)

7.打开网络链接控制面板发现网卡这里多出来一个链路聚合的网卡，就说明已经成功了！

![1a4e30d7e67af01c52de72e1babcd17c.png](./images/07.webp)

8.删除NIC Teaming，创建完NIC Teaming之后，如果要删除，可以使用​​​​  Remove-NetSwitchTeam xxxxx​​​​  命令删除
