---
title: M-LAG跨设备链路聚合组
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/posts/ebab
published_at: '2026-09-04'
archived_at: '2027-01-01'
category: 13-network-system
tags:
- 计算机网络
- M-LAG
- 堆叠
- iStack
- 跨设备链路聚合
- lololowe
- 渗透测试
- 网络安全
summary: 文章摘要
license: 版权归原作者所有
content_hash: sha256:42c119829096499c49571f398006af62b3706ed1d3941fbc372c4d8035d84bab
---

> **原文标题**：M-LAG跨设备链路聚合组
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/posts/ebab>
> **发布日期**：2026-09-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[计算机网络](/categories/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/)[网络设备配置](/categories/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E9%85%8D%E7%BD%AE/)[计算机网络](/tags/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/)[eNSP](/tags/eNSP/)[M-LAG](/tags/M-LAG/)lololowe2026-09-042026-09-04

在认识M-LAG之前，推荐先阅读以下文章：

[引用地址

![favicon](./images/01.webp)

iStack 堆叠原理及配置

lololowe](https://blog.lololowe.com/posts/70d7/)

[引用地址

![favicon](./images/01.webp)

Eth-Trunk 原理及配置

lololowe](https://blog.lololowe.com/posts/1d77/)

[引用地址

![favicon](./images/01.webp)

单板级可靠性与设备级可靠性

lololowe](https://blog.lololowe.com/posts/a583/)

# 1. 堆叠 VS M-LAG

M-LAG（Multichassis Link Aggregation Group，跨设备链路聚合组），顾名思义，提供**跨设备链路聚合**功能，从而[将链路可靠性从单板级提高到设备级](https://blog.lololowe.com/posts/a583/)。

堆叠其实已经包含了跨设备链路聚合功能，而M-LAG与堆叠的主要区别在于，**M-LAG的控制平面完全独立**，这使得主备设备的CPU负载平均分担，不会全部落到主设备上，并且**网络割接时可以做到秒级无感中断**，而堆叠却会造成20s-60s左右的中断。

| 对比维度 | 堆叠 | M-LAG |
| --- | --- | --- |
| 虚拟化平面与耦合度 | 控制平面和转发平面全实现虚拟化，设备间耦合度高 | 仅在部分数据平面和控制平面实现虚拟化，设备间耦合度低 |
| 可靠性 | 故障可能在成员设备上扩散 | 控制平面独立，故障域隔离，可靠性更高 |
| 运维 | 管理节点数减少，配置简单 | 需要管理两台交换机，运维复杂度稍高 |
| 故障收敛性能 | 收敛性能与单设备接近 | 需通过协议传递故障切换信息，收敛性能稍弱于堆叠 |
| 升级复杂度与中断时间 | 升级操作时间长、风险高，业务中断约 20 秒～1 分钟（与业务量强相关） | 两台交换机可独立升级，不中断业务访问，流量毫秒级中断，应用无感知 |
| 适用场景 | 对软件版本升级中断时间无要求、要求维护简单的场景 | 对升级中断时间要求高、可靠性要求高且可接受一定维护复杂度的场景，数据中心多采用 M-LAG |

# 2. M-LAG组网

M-LAG只支持**2台设备**进行一主一备的组网方式，两设备通过**动态交换服务组DFS Group**（Dynamic Fabric Service Group）进行配对并协商出主备关系（优先级高的为主，若优先级相同，则MAC地址小的为主），完成主备协商后，再通过两设备间的**peer-link链路**实时同步同步MAC和ARP等表项。

M-LAG本身具有[防环机制](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vZW50ZXJwcmlzZS96aC9kb2MvRURPQzExMDAzNDI2NjMvYWI2ODk1N2U)，多条peer-link链路不会导致环路，对于广播报文，也能进行单方向隔离。

但是M-LAG在和其他接入设备或者网络侧设备进行STP组网时，**通常需要对外呈现为一台设备进行STP协议计算**，因此还需要用到[V-STP](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vZW50ZXJwcmlzZS96aC9kb2MvRURPQzExMDAzNDI2NjMvOWNkNDI1NDc)将两台设备的STP协议虚拟成一台设备的STP协议。

和堆叠类似，M-LAG也需要[MAD多主检测](/go.html?url=aHR0cDovL2xvY2FsaG9zdDo0MDAwL3Bvc3RzLzcwZDcvIzEtNC0lRTUlQTAlODYlRTUlOEYlQTAlRTUlODglODYlRTglQTMlODIlRUYlQkMlODglRTglODQlOTElRTglQTMlODIlRUYlQkMlODk)来阻止peer-link链路失效后的网络故障。

# 3. M-LAG实验

使用eNSP Pro进行实验，拓扑如下：

 实验拓扑图

![alt text](./images/02.webp)

## 3.1. M-LAG配置

拓扑图SW1: M-LAG配置SW2: M-LAG配置SW1:验证结果SW2:验证结果DAD双主检测

![alt text](./images/03.webp)

```network
sysname SW1

vlan 100

# 配置V-STP同步STP状态
stp mode rstp  # V-STP只支持STP/RSTP
stp v-stp enable  # 开启V-STP模式
stp bpdu-protection  # 开启BPDU保护（可选）
stp tc-protection  # 开启TC保护（可选）

# 管理口做双主检测DAD链路
interface MEth0/0/0
 ip address 172.16.1.1 255.255.255.252

# 配置DFS Group,协商主备
dfs-group 1
 priority 150  # 大于默认优先级100，成为主设备
 authentication-mode hmac-sha256 password Admin!123  # 配置验证模式及验证口令
 dual-active detection source ip 172.16.1.1 peer 172.16.1.2  # 配置DAD双主链路检测，通过管理口直连检测
 consistency-check enable mode strict  # 配置一致性检查，严格模式

# 配置peer-link链路
interface Eth-Trunk1
 mode lacp-static
 trunkport GE 1/0/1  # 关联物理接口
 trunkport GE 1/0/2
 peer-link 1  # 配置接口为peer-link接口，绑定DFS组1
 port vlan exclude 1  # peer-link接口不允许通过vlan 1，防止心跳失效

# 配置M-LAG成员接口
interface Eth-Trunk2
 port link-type trunk
 port trunk allow-pass vlan 100
 mode lacp-static
 dfs-group 1 m-lag 1  # 绑定DFS Group和M-LAG ID
 trunkport GE 1/0/3
```

```network
sysname SW2

vlan 100

# 配置V-STP同步STP状态
stp mode rstp  # V-STP只支持STP/RSTP
stp v-stp enable  # 开启V-STP模式
stp bpdu-protection  # 开启BPDU保护（可选）
stp tc-protection  # 开启TC保护（可选）

# 管理口做双主检测DAD链路
interface MEth0/0/0
 ip address 172.16.1.2 255.255.255.252

# 配置DFS Group,协商主备
dfs-group 1
 authentication-mode hmac-sha256 password Admin!123  # 配置验证模式及验证口令
 dual-active detection source ip 172.16.1.2 peer 172.16.1.1  # 配置DAD双主链路检测，通过管理口直连检测
 consistency-check enable mode strict  # 配置一致性检查，严格模式

# 配置peer-link链路
interface Eth-Trunk1
 mode lacp-static
 trunkport GE 1/0/1  # 关联物理接口
 trunkport GE 1/0/2
 peer-link 1  # 配置接口为peer-link接口，绑定DFS组1
 port vlan exclude 1  # peer-link接口不允许通过vlan 1，防止心跳失效

# 配置M-LAG成员接口
interface Eth-Trunk2
 port link-type trunk
 port trunk allow-pass vlan 100
 mode lacp-static
 dfs-group 1 m-lag 1  # 绑定DFS Group和M-LAG ID
 trunkport GE 1/0/3
```

查看v-stp配置`display stp v-stp`：

![alt text](./images/04.webp)

查看dfs组配置`display dfs-group 1`：

![alt text](./images/05.webp)

查看M-LAG全局状态`display dfs-group 1 m-lag`：

![alt text](./images/06.webp)

查看Peer-Link状态`display Eth-Trunk 1`:

![alt text](./images/07.webp)

设备一致性检查`display dfs-group consistency-check global`：

![alt text](./images/08.webp)

查看v-stp配置`display stp v-stp`：

![alt text](./images/09.webp)

查看dfs组配置 `display dfs-group 1`：

![alt text](./images/10.webp)

查看M-LAG全局状态 `display dfs-group 1 m-lag`：

![alt text](./images/11.webp)

查看Peer-Link状态`display Eth-Trunk 1`:

![alt text](./images/12.webp)

设备一致性检查`display dfs-group consistency-check global`：

![alt text](./images/13.webp)

SW1上shutdown掉peer-link接口g1/0/1和g1/0/2，使peer-link链路断开：

![alt text](./images/14.webp)

`dis interface brief`可以看到SW2的M-LAG成员接口被error-down：

![alt text](./images/15.webp)

通信不受影响：

![alt text](./images/16.webp)

## 3.2. 配置双活网关

拓扑图PCACC双活网关：SW1双活网关：SW2双活网关配置验证

![alt text](./images/17.webp)

![alt text](./images/18.webp)

```network
# 接入交换机的上行做双归接入
interface Eth-Trunk1
 port link-type trunk
 port trunk allow-pass vlan 100
 mode lacp-static
 trunkport GE 1/0/9
 trunkport GE 1/0/10

# 下连PC
interface GE1/0/1
 port link-type access
 port default vlan 100
```

```network
# 配置双活网关
# 主备设备的M-LAG成员接口对应的VLANIF接口的IP地址以及MAC地址都必须相同，才能成为双活网关
interface Vlanif100
 ip address 192.168.100.254 24
 display bridge mac-address  # 获取SW1的桥MAC地址，用作主备设备的vlanif 100的MAC地址
 mac-address fac7-f460-0020
```

```network
# 配置双活网关
# 主备设备的M-LAG成员接口对应的VLANIF接口的IP地址以及MAC地址都必须相同，才能成为双活网关
interface Vlanif100
 ip address 192.168.100.254 24
 mac-address fac7-f460-0020  # 等同于主设备SW1的Vlanif100的MAC地址
```

PC可以ping通自己的网关:

![alt text](./images/19.webp)

将SW1的g1/0/3 shutdown，通信不受影响：

![alt text](./images/20.webp)

原因是SW2的g1/0/3作为M-LAG的成员接口，还能正常工作：

![alt text](./images/21.webp)

将SW2的g1/0/3也shutdown，通信会失败：

![alt text](./images/22.webp)

将SW1的g1/0/3恢复，通信恢复：

![alt text](./images/23.webp)

## 3.3. OSPF + NAT

拓扑图SW1SW2ARISP配置验证

![alt text](./images/24.webp)

```network
interface GE1/0/10
 undo portswitch
 ip address 10.0.1.1 30

# OSPF邻接出口AR设备
ospf 1 router-id 2.2.2.2
 area 0
  network 10.0.1.0 0.0.0.3
  network 192.168.100.0 0.0.0.255
```

```network
interface GE1/0/10
 undo portswitch
 ip address 10.0.2.1 30

# OSPF邻接出口AR设备
ospf 1 router-id 3.3.3.3
 area 0
  network 10.0.2.1 0.0.0.0
  network 192.168.100.0 0.0.0.255
```

```network
interface GE0/0/1
 ip address 10.0.1.2 30

interface GE0/0/2
 ip address 10.0.2.2 30

interface GE0/0/9
 ip address 6.6.6.5 30
 nat enable  # 出接口做Easy IP NAT

# 内网vlan 100的源NAT策略
nat-policy
 rule name snat
  source-address 192.168.100.0 mask 255.255.255.0
  action source-nat easy-ip

# OSPF邻接M-LAG设备
ospf 1 router-id 1.1.1.1
 default-route-advertise always  # 下发默认路由
 area 0
  network 10.0.1.0 0.0.0.3
  network 10.0.2.0 0.0.0.3

# 出口默认路由
ip route-static 0.0.0.0 0.0.0.0 6.6.6.6
```

![alt text](./images/25.webp)

出口AR上面可以看到已建立邻接关系：

![alt text](./images/26.webp)

去往内网的路由条目也同步到了：

![alt text](./images/27.webp)

M-LAG设备也获取到了默认路由条目：

![alt text](./images/28.webp)

PC可以通过Easy IP NAT访问外网：

![alt text](./images/29.webp)

出口AR可以捕获到NAT会话日志：

![alt text](./images/30.webp)

# 4. 参考&推荐阅读

[https://info.support.huawei.com/info-finder/encyclopedia/zh/M-LAG.html](/go.html?url=aHR0cHM6Ly9pbmZvLnN1cHBvcnQuaHVhd2VpLmNvbS9pbmZvLWZpbmRlci9lbmN5Y2xvcGVkaWEvemgvTS1MQUcuaHRtbA)
[https://support.huawei.com/enterprise/zh/doc/EDOC1100366635/aa9d7fc6](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vZW50ZXJwcmlzZS96aC9kb2MvRURPQzExMDAzNjY2MzUvYWE5ZDdmYzY)
[https://mp.weixin.qq.com/s/r0WGApsuyR6LqIv7oRYYHw](/go.html?url=aHR0cHM6Ly9tcC53ZWl4aW4ucXEuY29tL3MvcjBXR0Fwc3V5UjZMcUl2N29SWVlIdw)
[https://support.huawei.com/hedex/hdx.do?docid=EDOC1100511682&id=ZH-CN_TASK_0000001513168790](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vaGVkZXgvaGR4LmRvP2RvY2lkPUVET0MxMTAwNTExNjgyJmlkPVpILUNOX1RBU0tfMDAwMDAwMTUxMzE2ODc5MA)
[https://cn.o3community.huawei.com/h5/blog-detail?blogId=dd2bd644-6b11-4fc9-ba82-b4b2bc46441a&lang=zh_CN](/go.html?url=aHR0cHM6Ly9jbi5vM2NvbW11bml0eS5odWF3ZWkuY29tL2g1L2Jsb2ctZGV0YWlsP2Jsb2dJZD1kZDJiZDY0NC02YjExLTRmYzktYmE4Mi1iNGIyYmM0NjQ0MWEmbGFuZz16aF9DTg)
