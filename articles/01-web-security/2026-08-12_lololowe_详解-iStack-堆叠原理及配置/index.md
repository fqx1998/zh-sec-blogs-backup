---
title: 详解 iStack 堆叠原理及配置
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/posts/70d7
published_at: '2026-08-12'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- 计算机网络
- iStack
- 堆叠
- lololowe
- 渗透测试
- 网络安全
summary: 这篇文章介绍了iStack堆叠技术的原理与配置方法。堆叠可将最多九台同型号交换机通过专用线缆在逻辑上虚拟成一台设备，具备高可靠性、扩展端口、增大带宽和简化组网等优势。文章阐述了成员角色为主备从交换机，说明了堆叠ID、优先级与MAC地址等选举参数，以及链型与环形连接拓扑和堆叠卡、业务口等多种堆叠方式，
license: 版权归原作者所有
content_hash: sha256:8b3ea59ec0a8fd2388c463d01cedc9c70a4981f3562de8c7b5d9c44a4976fc0e
---

> **原文标题**：详解 iStack 堆叠原理及配置
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/posts/70d7>
> **发布日期**：2026-08-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[计算机网络](/categories/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/)[网络设备配置](/categories/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E9%85%8D%E7%BD%AE/)[计算机网络](/tags/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/)[eNSP](/tags/eNSP/)[iStack](/tags/iStack/)lololowe2026-08-122026-08-31

# 1. iStack（堆叠）理论

## 1.1. 堆叠优势

传统组网通常会在多台交换机设备之间利用[Eth-Trunk](https://blog.lololowe.com/posts/1d77/)捆绑链路带宽，利用VRRP虚拟一个默认网关，并利用MSTP破除环路。

这种场景下链路利用率偏低，并且维护成本偏高，而**堆叠(iStack)**的优势便显露出来，堆叠可以将最多9台同系列的设备，通过专用堆叠线缆连接起来，使这些设备在**逻辑上虚拟成一台设备**，共同参与数据转发，共用一套配置，极大简化了管理成本以及扩展了端口数量。

主要突出特性如下：

1. 高可靠性：堆叠组中的交换机可以实现**跨设备链路聚合**，例如参与堆叠的是两台框式交换机，而链路聚合的成员端口分布在两台设备的不同板卡上，这样即使某台设备的板卡故障，甚至整机故障，另一台设备也能保障链路聚合不中断。这样就实现了[将链路可靠性从单板级提高到了设备级](https://blog.lololowe.com/posts/a583/)。
2. 扩展端口数量
3. 增大带宽：可以将多台交换机的多个端口聚合成一个链路聚合组，提高链路带宽
4. 简化组网：多台设备虚拟成一台设备，在逻辑上只需要对一台设备进行管理，简化了管理成本，并且不需要STP等协议进行破环

堆叠技术实际包含iStack(盒式堆叠)和CSS(框式堆叠)，但通常称呼iStack为堆叠，而称CSS为集群。

## 1.2. 堆叠概念

### 1.2.1. 成员角色

| 角色 | 定义 |
| --- | --- |
| 主交换机（Master） | 管理整个堆叠系统，一个堆叠系统只有一台主交换机 |
| 备交换机（Standby） | 主交换机故障时接替其工作，一个堆叠系统只有一台备交换机 |
| 从交换机（Slave） | 除了主交换机和备交换机以外的所有设备都是从交换机，备交换机故障时，会接替其工作 |

堆叠系统的**控制平面**由主交换机统一管理；
所有成员交换机（Master + Standby + Slave）都参与**转发平面**进行业务流量转发。

### 1.2.2. 选举参数

| 参数 | 释义 |
| --- | --- |
| 堆叠 ID | 范围0~8，用于标识每台成员交换机，也做为每台交换机的槽位号（如1/0/0和2/0/0的1和2），因此不能重复 |
| 堆叠优先级 | 用于选举交换机的角色，值越大，优先级越高 |
| 堆叠MAC地址 | 由系统MAC地址(`display system mac-address`)决定，堆叠优先级一致时，系统MAC地址越小，优先级越高 |

### 1.2.3. 连接拓扑

**链型连接**: 串行链路，适合长距离堆叠，节省成本以及端口

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-10_20_2.png)

**环形连接**: 首尾相连，具有更高的可靠性，成本也更高

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-10_20_3.png)

### 1.2.4. 堆叠方式

| 堆叠方式 | 效果 |
| --- | --- |
| 堆叠卡堆叠 | 使用堆叠线缆互连两台交换机自带的堆叠口（或者堆叠插卡），然后自动组建堆叠 |
| 业务口专用堆叠线缆堆叠 | 使用堆叠线缆互连两台交换机的业务口，然后自动组建堆叠 |
| 业务口普通线缆堆叠 | 使用普通线缆互连两台交换机的业务口，然后手动配置堆叠逻辑端口与相关参数以组建堆叠 |

## 1.3. 堆叠选举

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-10_21.png)

主交换机选举完成后，主交换机会收集所有成员交换机的拓扑信息，并分配堆叠ID（槽位号），然后按照相同的规则选举备交换机和从交换机。

角色选举和拓扑收集完成之后，所有成员交换机会同步主交换机的系统软件版本和配置文件。

## 1.4. 堆叠分裂（脑裂）

由于堆叠系统中的所有成员设备的IP和MAC都相同，因此当堆叠系统之间的链路故障时，会导致堆叠分裂（又称脑裂），从而产生多个具有相同IP地址和MAC地址的设备。

为此建议配置[MAD多主检测功能](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vZW50ZXJwcmlzZS96aC9kb2MvRURPQzEwMDAxNzgxNjEvY2Q4NjUyMGY)来降低脑裂对业务的影响。

多主检测方式有两种：直连检测方式和Relay代理检测方式。

在V200R003C00版本之前，S系列交换机的多主检测(MAD)还是叫做双主检测(DAD)：
[https://support.huawei.com/hedex/hdx.do?docid=EDOC1000017231&id=dc_fd_istack_0006](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vaGVkZXgvaGR4LmRvP2RvY2lkPUVET0MxMDAwMDE3MjMxJmlkPWRjX2ZkX2lzdGFja18wMDA2)
因此 DAD 和 MAD 是同一功能在不同版本中的不同名称。

### 1.4.1. MAD直连检测

堆叠成员设备间通过专用直连链路进行双主检测:

![alt text](https://blog.lololowe.com/posts/70d7/c39f8299-f6a3-4dbd-915a-ec5694aa4814.png)

### 1.4.2. MAD代理检测

Relay代理检测方式在堆叠系统跨设备Eth-Trunk上启用DAD检测，在指定的中间设备上启用DAD代理:

![alt text](https://blog.lololowe.com/posts/70d7/8f9fafd3-f1b6-4d82-9f96-39d7d5c355d2.png)

# 2. 堆叠实验

推荐使用官方的交换机堆叠助手来辅助设备配置：

[引用地址

![favicon](./images/01.webp)

交换机堆叠助手

华为](/go.html?url=aHR0cHM6Ly9pbmZvLnN1cHBvcnQuaHVhd2VpLmNvbS9pbmZvLWZpbmRlci92dWUvdG9vbC96aC9lbnRlcnByaXNlL3ZpcnR1YWw)

## 2.1. 堆叠

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_21.png)

使用ENSP Pro 模拟业务口普通线缆堆叠，S-1为主设备，S-2为备设备，堆叠配置完成前不进行连线。

1. 配置S-12. 配置S-23. 检查堆叠配置4. 连线5. 查看堆叠状态

```network
<HUAWEI>system-view
[HUAWEI]sysname S-1
[S-1]stack
[S-1-stack]stack member 1 priority 150  # 默认优先级为100，值越大，优先级越高
[S-1-stack]quit
[S-1]interface Stack-Port 1/1  # 配置堆叠逻辑接口
[S-1-Stack-Port1/1]port member-group interface GE 1/0/9 to GE 1/0/10   # 绑定物理接口
Warning: After the configuration is complete,
1.The interface(s) (GE1/0/9-1/0/10) will be converted to member of Stack-Port.
2.The current operation will clear all configurations on the interface and save all configurations on the device. Manually back up the configuration file before the operation.
3.The interface(s) may go Error-Down because there is no shutdown configuration on the interfaces. Continue? [Y/N]:y
Warning: All running configurations of the interface will be cleared immediately. Continue? [Y/N]:y
Info: Operating, please wait for a moment.........done.  # 提示端口原有配置将被清除
[S-1-Stack-Port1/1]return
<S-1>save
Warning: The current configuration will be written to the device. Continue? [Y/N]:y
Now saving the current configuration to the slot 1
Info: Save the configuration successfully.
<S-1>
```

```network
<HUAWEI>system-view
[HUAWEI]sysname S-2
[S-2]stack
[S-2-stack]stack member 1 renumber 2  # 默认槽位号为1，这里设为2防止和S-1冲突
[S-2-stack]quit
[S-2]interface Stack-Port 1/2  # S-2的堆叠逻辑口必须和S-1不同
[S-2-Stack-Port1/2]port member-group interface GE 1/0/9 to GE 1/0/10  # 绑定物理接口
Warning: After the configuration is complete,
1.The interface(s) (GE1/0/9-1/0/10) will be converted to member of Stack-Port.
2.The current operation will clear all configurations on the interface and save all configurations on the device. Manually back up the configuration file before the operation.
3.The interface(s) may go Error-Down because there is no shutdown configuration on the interfaces. Continue? [Y/N]:y
Warning: All running configurations of the interface will be cleared immediately. Continue? [Y/N]:y
Info: Operating, please wait for a moment.........done.  # 提示端口原有配置将被清除
[S-2-Stack-Port1/2]return
<S-2>save
Warning: The current configuration will be written to the device. Continue? [Y/N]:y
Now saving the current configuration to the slot 1
Info: Save the configuration successfully.
<S-2>
```

S-1:

```network
<S-1>display stack configuration verbose
---------------Configuration on slot 1 Begin---------------
stack
 stack member 1 renumber 1
 *stack member 1 priority 150
 undo stack member 1 competition-priority-first
 stack member 1 competition-delay 0

interface Stack-Port1/1
 port member-group interface GE1/0/9
 port member-group interface GE1/0/10
----------------Configuration on slot 1 End----------------
<S-1>
<S-1>
```

 S-2:

```network
<S-2>display stack configuration verbose
---------------Configuration on slot 1 Begin---------------
stack
 *stack member 1 renumber 2
 stack member 1 priority 100
 undo stack member 1 competition-priority-first
 stack member 1 competition-delay 0

interface Stack-Port1/2
 port member-group interface GE1/0/9
 port member-group interface GE1/0/10
----------------Configuration on slot 1 End----------------
<S-2>
```

互连S-1和S-2的g1/0/9和g1/0/10，使之形成环形堆叠：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_21.png)

连线后，堆叠优先级小的S-2会自动重启，重启后最直观的改变就是设备名同步变成了主设备的名称”S-1”。之后需要通过槽位号（堆叠ID）来区分设备。

两台设备已通过堆叠合二为一，因此命令输出都将一致。
S-2设备的槽位号变为堆叠ID号2。

 S-1:

```network
<S-1>display stack
-------------------------------------------------------------------------------------
MemberID Role     MAC              Priority   DeviceType              Description
-------------------------------------------------------------------------------------
1        Master   fac7-f460-0010   100        LSW
2        Standby  fac7-f460-0020   100        LSW
-------------------------------------------------------------------------------------
<S-1>
<S-1>display stack configuration verbose
---------------Configuration on slot 1 Begin---------------
stack
 stack member 1 renumber 1
 *stack member 1 priority 150
 undo stack member 1 competition-priority-first
 stack member 1 competition-delay 0

interface Stack-Port1/1
 port member-group interface GE1/0/9
 port member-group interface GE1/0/10
----------------Configuration on slot 1 End----------------

---------------Configuration on slot 2 Begin---------------
stack
 stack member 2 renumber 2
 stack member 2 priority 100
 undo stack member 2 competition-priority-first
 stack member 2 competition-delay 0

interface Stack-Port2/2
 port member-group interface GE2/0/9
 port member-group interface GE2/0/10
----------------Configuration on slot 2 End----------------
<S-1>
```

## 2.2. 跨设备链路聚合(LACP)

堆叠组下连一台接入交换机做[跨设备](https://blog.lololowe.com/posts/a583/)[链路聚合](https://blog.lololowe.com/posts/1d77/)，堆叠组的Eth-Trunk1接口设为二层模式，关联VLAN10，做接入层的网关(地址为192.168.10.254/24)：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_22_1.png)

1. 堆叠系统配置2. 接入设备配置3. 验证

```network
# VLAN 配置
vlan 10
int vlan 10
ip add 192.168.10.254 24

# 链路聚合组配置
int eth1
p l t
p t a v 10
mode lacp-static
trunkport GE 1/0/1  # 将S-1(槽位号为1)的1号口加入链路聚合组
trunkport GE 2/0/1  # 将S-2(槽位号为2)的1号口加入链路聚合组
```

ACC:

```network
vlan 10

# 接入端配置
interface GE1/0/1
port link-type access
port default vlan 10

# 链路聚合组配置
interface Eth-Trunk1
port link-type trunk
port trunk allow-pass vlan 10
mode lacp-static
trunkport GE 1/0/9
trunkport GE 1/0/10  # g1/0/9和g1/0/10分别连接主/备交换机，以实现跨设备链路聚合
```

 PC

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_22.png)

PC可以ping通自己的网关：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_22_2.png)

将S-1关机，链路聚合组只会停止断掉的一端（LACP状态变为Unselect），整体不受影响。下图为ACC的状态：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_22_3.png)

PC通信不受影响：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_22_4.png)

S-2变为主交换机：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_22_5.png)

重新将S-1开机，主交换机仍然为S-2，因为**已经运行的交换机比处于启动状态的交换机优先竞争为主交换机**：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-11_22_6.png)

## 2.3. MAD多主检测

删除S-1与S-2之间的堆叠连线，模拟链路故障导致堆叠分裂。分裂后两设备都会成为主交换机，从而导致网络故障（网络中出现重复的IP和MAC地址）：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-12_20.png)

为了解决堆叠分裂后出现多台配置一致的主交换机，还需要配置[多主检测MAD](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vZW50ZXJwcmlzZS96aC9kb2MvRURPQzEwMDAxNzgxNjEvY2Q4NjUyMGY)来实现对堆叠分裂的检测、冲突处理以及故障恢复。

这里采用两端设备业务口g1/0/2直连检测的方式来[配置DAD](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vZW50ZXJwcmlzZS96aC9kb2MvRE9DMTAwMDEyODM5Ni83YTZlYTY2OQ)：

1. S-12. S-23. 验证

```network
[S-1]int g1/0/2
[S-1-GE1/0/2]dual-active detect mode direct  # 开启DAD双主检测直连模式
Warning: The interface will block common data packets, except BPDU packets. Continue? [Y/N]:y  # 提示此接口将只允许BPDU报文通过
<S-1>save
```

```network
[S-1]int g2/0/2
[S-1-GE2/0/2]dual-active detect mode direct  # 开启DAD双主检测直连模式
Warning: The interface will block common data packets, except BPDU packets. Continue? [Y/N]:y  # 提示此接口将只允许BPDU报文通过
<S-1>save
```

S-1:

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-12_22_1.png)

因为检测到了堆叠分裂，两者互发 DAD 竞争报文，最终结果时S-1 关闭（Error-Down）了除保留端口(环回口、黑洞口等)外的所有业务端口：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-12_22_2.png)

 S-2:

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-12_22_3.png)

S-2的业务口则正常运行:

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-12_22_4.png)

恢复S-1和S-2之间的堆叠连线，等待设备自动重启并恢复正常堆叠状态：

![alt text](https://blog.lololowe.com/posts/70d7/2026-08-12_22_5.png)

# 3. 参考

[https://support.huawei.com/enterprise/zh/doc/EDOC1100102782/39614ae1](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmh1YXdlaS5jb20vZW50ZXJwcmlzZS96aC9kb2MvRURPQzExMDAxMDI3ODIvMzk2MTRhZTE)
[https://info.support.huawei.com/info-finder/encyclopedia/zh/%E5%A0%86%E5%8F%A0.html](/go.html?url=aHR0cHM6Ly9pbmZvLnN1cHBvcnQuaHVhd2VpLmNvbS9pbmZvLWZpbmRlci9lbmN5Y2xvcGVkaWEvemgvJUU1JUEwJTg2JUU1JThGJUEwLmh0bWw)
[https://mp.weixin.qq.com/s/xxOefFSiEJ5Riefimlf2Iw](/go.html?url=aHR0cHM6Ly9tcC53ZWl4aW4ucXEuY29tL3MveHhPZWZGU2lFSjVSaWVmaW1sZjJJdw)
