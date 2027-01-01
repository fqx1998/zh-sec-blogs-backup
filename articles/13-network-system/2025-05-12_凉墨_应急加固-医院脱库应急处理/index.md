---
title: 应急加固-医院脱库应急处理
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2025/05/13/%E5%BA%94%E6%80%A5%E5%8A%A0%E5%9B%BA-%E5%8C%BB%E9%99%A2%E8%84%B1%E5%BA%93%E5%BA%94%E6%80%A5%E5%A4%84%E7%90%86
published_at: '2025-05-12'
archived_at: '2027-01-01'
category: 13-network-system
tags: []
summary: 简介1234567891011121314151617by:https://xj.edisec.net/challenges/140wp参考：https://mp.weixin.qq.com/s/QmBXMJ9juDKxD19iVlj95g登录账号密码：administrator/Zhoudi666某医院系统疑似被攻击...
license: 版权归原作者所有
content_hash: sha256:b816245f56fa5b6f7dc10dba43947118cc35ac96d084343958710293453a042a
---

> **原文标题**：应急加固-医院脱库应急处理
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2025/05/13/%E5%BA%94%E6%80%A5%E5%8A%A0%E5%9B%BA-%E5%8C%BB%E9%99%A2%E8%84%B1%E5%BA%93%E5%BA%94%E6%80%A5%E5%A4%84%E7%90%86>
> **发布日期**：2025-05-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/140
wp参考：https://mp.weixin.qq.com/s/QmBXMJ9juDKxD19iVlj95g
登录账号密码：administrator/Zhoudi666
某医院系统疑似被攻击，攻击者常规手段获取到了后台账号密码，在此之前攻击者使用多个IP进行扫描，你作为安全服务工程师需要分析其流量包和日志来快速审计，每个IP的扫描特征并快速归类，并思考在常规渗透中，攻击者是怎么获取到的管理员密码进行登录的后台

1.首次发起端口扫描的IP是
2.审计流量和日志快速定位扫描次数最多的IP
3.审计流量和日志快速定位扫描次数第二的IP
4.哪个IP使用了AWVS扫描器
5.还有个IP也使用了扫描器进行主机+WEB扫描，提交其扫描次数(以wireshark数量为主)
6.运维人员发现有IP进行了WEB登录爆破，提交其IP
7.运维人员发现有IP进行了WEB登录爆破，提交其爆破次数
8.运维发现数据库疑似被写入了垃圾用户(批量注册)请提交其IP
9.运维发现数据库疑似被写入了垃圾用户(批量注册)请提交注册成功数量
10.请提交攻击者登录成功admin用户的IP及密码，以&连接
11.数据库疑似被脱库，你需要找到漏洞点，如漏洞文件
12.找到攻击者获取医院数据(患者身份信息的数量)
```

> 环境分析
>
> Windows（小皮面板（nginx+mysql））

### 1.首次发起端口扫描的IP是

`tcp.flags.syn == 1 && tcp.flags.ack == 0`

![image-20250513001328240](./images/01.webp)

```
可知首次发起端口扫描的IP为192.168.37.3
网站地址为192.168.37.2
192.168.37.3
```

### 2.审计流量和日志快速定位扫描次数最多的IP

![image-20250513002016356](./images/02.webp)

```
由一得  网站地址为192.168.37.2
然后根据Wireshark 端点统计
能定位192.168.37.3为扫描次数最多的IP
192.168.37.3
```

> 由参考wp学习了一手对Zui的使用

```
介绍也是来自参考wp中
ZUI，前身叫brim，国内关于它的文章很少，我也是学了几天的，这个工具的优点是当我们导入流量包以后，它会将流量数据拆为五元组，我想很多做安服的师傅都多少熟悉，很多设备上都会有五元组的字眼，将流量转为log后，我们可以快速的聚合和查询，几乎不用等待加载的过程
```

`count () by http,status_code, id.orig_h|status_code==404`

```
count () by http,status_code, id.orig_h|status_code==404
通过筛选404 对各IP的情况进行计数
```

![image-20250513004924739](./images/03.webp)

![image-20250513005458656](./images/04.webp)

![image-20250513005421210](./images/05.webp)

```
通过Wireshark结合ZUI辅助定位更加准确
192.168.37.1  共有 28355
192.168.37.3  共有 29137
故次数最多的IP为192.168.37.3
```

### 3.审计流量和日志快速定位扫描次数第二的IP

```
由2得
192.168.37.1
```

### 4.哪个IP使用了AWVS扫描器

> 在正常的AWVS漏洞扫描特征中，除了一些UA的变化还有一个最明显的请求头和路径中有：**acunetix**特征，还有一个域名特征：**bxss.me**

![image-20250513005857288](./images/06.webp)

![image-20250513010045073](./images/07.webp)

```
192.168.37.1
```

### 5.还有个IP也使用了扫描器进行主机+WEB扫描，提交其扫描次数(以wireshark数量为主)

`tcp.flags.syn == 1&& tcp.flags.ack == 0 && ip.addr != 192.168.37.1 && ip.addr !=192.168.37.3`

![image-20250513011418471](./images/08.webp)

![image-20250513011649290](./images/09.webp)

```
过滤主机扫描 以及前面出现的IP
定位到192.168.37.100
192.168.37.177
192.168.37.200
192.168.37.87
```

由题2中

![image-20250513004924739](./images/03.webp)

```
可确定 192.168.37.100
```

`ip.src == 192.168.37.100 && ip.dst == 192.168.37.2`

![image-20250513012842311](./images/10.webp)

```
4812
```

### 6.运维人员发现有IP进行了WEB登录爆破，提交其IP

`http contains "/login.php" && http.request.method == "POST"`

![image-20250513014045752](./images/11.png)

`count () by http,id.orig_h,uri,method|uri == "/login.php" | method=="POST" | sort -r count`

![image-20250513013502183](./images/12.webp)

```
通过跟进IP
192.168.37.87、192.168.37.200
存在爆破行为
即ip为
192.168.37.87&192.168.37.200
```

### 7.运维人员发现有IP进行了WEB登录爆破，提交其爆破次数

`http contains "/login.php" && http.request.method == "POST" && (ip.src == 192.168.37.87 || ip.src ==192.168.37.200)`

![image-20250513015217616](./images/13.webp)

```
由6得或由过滤流量显示次数为112
```

### 8.运维发现数据库疑似被写入了垃圾用户(批量注册)请提交其IP

`http contains "/register.php" && http.request.method == "POST"`

![image-20250513015502820](./images/14.webp)

`count () by http,id.orig_h,uri,method|uri == "/register.php" | method=="POST" | sort -r count`

![image-20250513030944316](./images/15.webp)

```
跟进可确定IP为192.168.37.177
```

### 9.运维发现数据库疑似被写入了垃圾用户(批量注册)请提交注册成功数量

`http contains "/register.php" && http.request.method == "POST" && ip.src == 192.168.37.177`

![image-20250513020438226](./images/16.webp)

```
通过流量对比数据库
可知 攻击者写zhangsan0 一直写到 zhangsan57
即数量为58
```

### 10.请提交攻击者登录成功admin用户的IP及密码，以&连接

`http.request.uri == "/admin/index.php"`

![image-20250513023054617](./images/17.webp)

![image-20250513022733649](./images/18.webp)

```
即192.168.37.200&zhoudi123
```

### 11.数据库疑似被脱库，你需要找到漏洞点，如漏洞文件

`count () by http,status_code,id.orig_h,uri|status_code != 404 | id.orig_h==192.168.37.200 | sort -r count`

![image-20250513024641853](./images/19.webp)

![image-20250513023300881](./images/20.png)

```
大量请求settings.php流量
即/admin/settings.php存在SQL注入
```

### 12.找到攻击者获取医院数据(患者身份信息的数量)

![image-20250513023750641](./images/21.webp)

![image-20250513023905399](./images/22.webp)

![image-20250513025847692](./images/23.webp)

```
sql注入 报错注入
计数为11997
```
