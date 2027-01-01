---
title: 第五章-Windows-实战-evtx-文件分析
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/07/19/%E7%AC%AC%E4%BA%94%E7%AB%A0-Windows-%E5%AE%9E%E6%88%98-evtx-%E6%96%87%E4%BB%B6%E5%88%86%E6%9E%90
published_at: '2024-07-18'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 简介123456by:https://xj.edisec.net/challenges/711.将黑客成功登录系统所使用的IP地址作为Flag值提交；2.黑客成功登录系统后修改了登录用户的用户名，将修改后的用户名作为Flag值提交；3.黑客成功登录系统后成功访问了一个关键位置的文件，将该文件名称（文件名称不包含后缀）作...
license: 版权归原作者所有
content_hash: sha256:e295f4e6bcf53af442734736a9dd70576c6e20d70ecc956332aff5d5bdc83b85
---

> **原文标题**：第五章-Windows-实战-evtx-文件分析
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/07/19/%E7%AC%AC%E4%BA%94%E7%AB%A0-Windows-%E5%AE%9E%E6%88%98-evtx-%E6%96%87%E4%BB%B6%E5%88%86%E6%9E%90>
> **发布日期**：2024-07-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/71
1.将黑客成功登录系统所使用的IP地址作为Flag值提交；
2.黑客成功登录系统后修改了登录用户的用户名，将修改后的用户名作为Flag值提交；
3.黑客成功登录系统后成功访问了一个关键位置的文件，将该文件名称（文件名称不包含后缀）作为Flag值提交；
4.黑客成功登录系统后重启过几次数据库服务，将最后一次重启数据库服务后数据库服务的进程ID号作为Flag值提交；
5.黑客成功登录系统后修改了登录用户的用户名并对系统执行了多次重启操作，将黑客使用修改后的用户重启系统的次数作为Flag值提交。
```

### 1.将黑客成功登录系统所使用的IP地址作为Flag值提交；

查看安全日志(安全.evtx) `4624`筛选登录的日志

![image-20240718190856507](./images/01.webp)

> 查看事件 发现如下IP

```
网络信息:
	工作站名:	WIN-B1B1T3K57G9
	源网络地址:	172.16.1.1
	源端口:		60741
网络信息:
	工作站名:	WIN-B1B1T3K57G9
	源网络地址:	127.0.0.1
	源端口:		0
网络信息:
	工作站名:	WIN-B1B1T3K57G9
	源网络地址:	192.168.36.133
	源端口:		47076
```

```
flag{192.168.36.133}
```

### 2.黑客成功登录系统后修改了登录用户的用户名，将修改后的用户名作为Flag值提交；

继续查看登录日志

![image-20240718192714972](./images/02.webp)

```
新登录:
	安全 ID:		S-1-5-21-17081676-1000286879-1443824681-500
	帐户名:		Adnimistartro
	帐户域:		WIN-B1B1T3K57G9
	登录 ID:		0x1530B9
	登录 GUID:		{00000000-0000-0000-0000-000000000000}

进程信息:
	进程 ID:		0x2878
	进程名:		C:\Windows\System32\winlogon.exe

网络信息:
	工作站名:	WIN-B1B1T3K57G9
	源网络地址:	192.168.36.133
	源端口:		53971
```

`4738`能够筛选更换用户名事件

![image-20240718233902100](./images/03.webp)

```
flag{Adnimistartro}
```

### 3.黑客成功登录系统后成功访问了一个关键位置的文件，将该文件名称（文件名称不包含后缀）作为Flag值提交；

`4663`筛选成功访问的文件
根据时间确定 黑客登录系统后访问的那个关键位置文件，且多次查看

![image-20240718234559961](./images/04.webp)

```
对象:
	对象服务器:	Security
	对象类型:	File
	对象名:	C:\Windows\System32\SMI\Store\Machine\SCHEMA.DAT
	句柄 ID:	0xce0
```

```
flag{SCHEMA}
```

### 4.黑客成功登录系统后重启过几次数据库服务，将最后一次重启数据库服务后数据库服务的进程ID号作为Flag值提交；

![image-20240718235701961](./images/05.webp)

```xml
 <Event xmlns="http://schemas.microsoft.com/win/2004/08/events/event">
- <System>
  <Provider Name="MySQL" />
  <EventID Qualifiers="49152">100</EventID>
  <Level>4</Level>
  <Task>0</Task>
  <Keywords>0x80000000000000</Keywords>
  <TimeCreated SystemTime="2020-10-08T07:53:09.0000000Z" />
  <EventRecordID>313</EventRecordID>
  <Channel>Application</Channel>
  <Computer>WIN-B1B1T3K57G9</Computer>
  <Security />
  </System>
- <EventData>
  <Data>.phpcustom_mysql (mysqld 5.5.62-log) starting as process 8820 ...</Data>
  </EventData>
  </Event>
```

```
flag{8820}
```

### 5.黑客成功登录系统后修改了登录用户的用户名并对系统执行了多次重启操作，将黑客使用修改后的用户重启系统的次数作为Flag值提交。

`1074`筛选出查看计算机的开机、关机、重启的时间以及原因

![image-20240719000408622](./images/06.webp)

有5条重启记录,2条Adnimistartro、2条Administrator、1条SYSTEM
根据题意 黑客修改后的用户重启系统的次数为3次

```
flag{3}
```
