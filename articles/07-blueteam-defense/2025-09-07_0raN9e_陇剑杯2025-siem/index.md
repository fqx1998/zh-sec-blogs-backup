---
title: 陇剑杯2025-siem
author: 0raN9e
blog_name: 0raN9e's Blog
blog_url: https://blog.0ran9e.cn/
source_url: https://blog.0ran9e.cn/posts/ctf/%E9%99%87%E5%89%91%E6%9D%AF2025-siem
published_at: '2025-09-07'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- 应急响应
summary: '题目：siem 某企业内网被攻破了，请分析出问题并给出正确的flag 虚拟机系统密码：wazuh-user/wazuh 账号密码admin/admin 介绍 wazuh/wazuh: Wazuh - The Open Source
  Security Platform. Unified XDR and SIEM prot...'
license: 版权归原作者所有
content_hash: sha256:da7b4394903149a9c72a1597f93541d3d96981d623c650e6522b4441d07973ff
---

> **原文标题**：陇剑杯2025-siem
> **作者 / 博客**：0raN9e（[0raN9e's Blog](https://blog.0ran9e.cn/)）
> **原文链接**：<https://blog.0ran9e.cn/posts/ctf/%E9%99%87%E5%89%91%E6%9D%AF2025-siem>
> **发布日期**：2025-09-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 题目：siem

某企业内网被攻破了，请分析出问题并给出正确的flag

虚拟机系统密码：wazuh-user/wazuh

账号密码admin/admin

## 介绍

[wazuh/wazuh: Wazuh - The Open Source Security Platform. Unified XDR and SIEM protection for endpoints and cloud workloads.](https://github.com/wazuh/wazuh)

Wazuh 是一个 **开源的安全平台**，集成了 **XDR（扩展检测与响应）** 和 **SIEM（安全信息与事件管理）** 功能。它通过在终端、服务器、容器和云平台上部署代理，收集系统日志、文件完整性信息、网络事件等数据，再由中心服务器统一分析、存储和告警。

主要能力包括：

- **入侵检测**：发现恶意进程、Rootkit、可疑网络行为。
- **完整性监控**：检测文件和配置篡改。
- **日志分析与威胁情报**：结合规则与情报库进行威胁识别。
- **合规与审计**：支持 PCI DSS、GDPR、HIPAA 等要求。
- **云与容器安全**：监控 Docker、Kubernetes 以及 AWS、Azure 等环境。

它支持本地、虚拟化、Docker、云原生等多种部署方式，配套有可视化仪表板和搜索引擎，适合企业做 **集中化安全监控与响应**。

---

那么本题大概率就是和安全信息与事件管理有关，需要对相关的信息进行排查

## flag1:攻击者的ip是什么

执行`netstat -antlp`看有443端口，访问对应的web端，账户`admin:admin`

Wazuh Agent 会收集原始日志到 `/var/ossec/logs/alerts/alerts.json` 或 `/var/ossec/logs/alerts/alerts.log`

`srcip` → 攻击者 IP

这里直接匹配ip即可

```bash
sudo grep -rEo --include="*.json" '([0-9]{1,3}\.){3}[0-9]{1,3}' /var/ossec/logs/alerts/ | sort | uniq -c | sort -nr | head -n 10
```

![2025-09-07204040](./images/01.webp)

可以cat内容，这里ip应该是`192.168.41.143`

![2025-09-07204401](./images/02.webp)

也可以前端查看，需要将查看的日志时间线拉开

## flag2:在攻击时间段一共有多少个终端会话登录成功

应该会有`PAM: Login session opened`这个字段内容在日志里，也就是对应`rule.description`里的内容

```bash
sudo grep -r '"PAM: Login session opened."' /var/ossec/logs/alerts/ | grep '^.*"timestamp":"2024-12-18'| grep '"uid":"0"' | wc -l
```

这个回显是14，一开始我认为的是直接登录到root权限，但实则不然

```bash
sudo grep -r '"PAM: Login session opened."' /var/ossec/logs/alerts/ | grep '^.*"timestamp":"2024-12-18'| grep '"name":"app"'|wc -l
```

实际通过第一问知道被攻击的服务是app,所以过滤的应该是`agent.name:app`,通过排查日志里的内容对应的`rule.id:5501`所以web端也可以进行简单的过滤获得答案(web端没精准过滤时间)

![2025-09-07212008](./images/03.webp)

## flag3:攻击者遗留的后门系统用户是什么

一般如果写入后门都会尝试提权，那么可以关注`Successful sudo to ROOT executed`

```bash
sudo grep -r '"Successful sudo to ROOT executed."' /var/ossec/logs/alerts/ | grep '^.*"timestamp":"2024-12-18'
```

执行这个命令可以用瞪眼法看到有个明显的用户

![2025-09-07213322](./images/04.webp)

众所周知，在linux环境添加用户的命令是`useradd`,那么也可以web端筛选

在`rule.description`里有一个`Attacks followed by the addition of an user`也可以这么过滤(通过检索信息了解)

![2025-09-07214031](./images/05.webp)

## flag4:提交攻击者试图用命令行请求网页的完整url地址

这个直接在日志里不太好找，首先的问题就是不了解具体文件是啥，也不知道具体的命令，可以配合`agent.name`查询`data.uri`来排查一下信息

![2025-09-07214407](./images/06.webp)

典型的文件加`.`坐简单隐藏，猜测开头的执行命令`id`这个就是对应的内容

![2025-09-07215235](./images/07.webp)

这里完整的ip一个是`agent.ip`

## flag5:提交wazuh记录攻击者针对域进行哈希传递攻击时被记录的事件ID

```bash
sudo grep -r -i -E '"pass the hash"' /var/ossec/logs/alerts/ | grep '^.*"timestamp":"2024-12-18'
```

比较麻烦，看的烦，去web端看具体的内容

对于pth用户应该定位到`dc`或者`pc`

![2025-09-07220549](./images/08.webp)

做题的流程是首先限制对应的用户为`pc`，然后pth是高危行为，设置为10及以上，然后点击第一个一看给了一个`Possible Pass the hash attack`（真巧吧)过滤一下具体看一下信息

pth肯定是针对`administrator`的，那么排除时间最早的

```
data.win.eventdata.targetOutboundUserName	user01
```

剩下来的我没什么好的方法(或者说理由)排除,硬要说的话，正常渗透的流程是先尝试，再明确攻击，所以选择偏后的那个，或者最后提交flag的时候挨个试一下`1734511987.34749419`

## flag6:提交攻击者对域攻击所使用的工具

常见抓取的工具如下

- **mimikatz** （经典的 hash 抓取与 PTH 工具）
- **impacket** （`psexec.py`、`wmiexec.py` 等远程执行模块）
- **evil-winrm** （利用哈希或明文口令远程登录）

那么主要就是看这三个

这里我用的比较狗的方法

![2025-09-07224036](./images/09.webp)

## flag7:提交攻击者删除DC桌面上的文件名

![2025-09-07224233](./images/10.webp)

询问了gpt,这里检索对应的id:553

这里我们先看json的内容，大致需要我们排查的就是`syscheck.path`，那么手动输入`c:\users\administrator\d`会跳出对应的文件信息

![2025-09-07224637](./images/11.webp)

以安全性原则来看`conf`文件通常是配置文件，所以我觉得大概率是这个文件

那么最后的答案应该是

`md5{192.168.41.143-13-hacker-http://192.168.41.136/.back.php?pass=id-1734511987.34749419-mimikatz-ossec.conf}`

`3bfc26f5d9f932ccf73f356019585edf`
