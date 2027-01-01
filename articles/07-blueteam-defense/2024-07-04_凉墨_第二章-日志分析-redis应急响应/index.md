---
title: 第二章-日志分析-redis应急响应
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/07/04/%E7%AC%AC%E4%BA%8C%E7%AB%A0-%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90-redis%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94
published_at: '2024-07-04'
archived_at: '2027-01-01'
category: 07-blueteam-defense
tags: []
summary: 简介123456789101112by：https://xj.edisec.net/challenges/22服务器场景操作系统 Linux服务器账号密码 root xjredis任务环境说明 注：样本请勿在本地运行！！！样本请勿在本地运行！！！样本请勿在本地运行！！！
  应急响应工程师小王某人收到安全设备告警服务器被植...
license: 版权归原作者所有
content_hash: sha256:e5f730fe83f663cf389068d32e71233d480eb04124ab8456aec0599108d5db6b
---

> **原文标题**：第二章-日志分析-redis应急响应
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/07/04/%E7%AC%AC%E4%BA%8C%E7%AB%A0-%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90-redis%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94>
> **发布日期**：2024-07-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by：https://xj.edisec.net/challenges/22
服务器场景操作系统 Linux
服务器账号密码 root xjredis
任务环境说明
    注：样本请勿在本地运行！！！样本请勿在本地运行！！！样本请勿在本地运行！！！
    应急响应工程师小王某人收到安全设备告警服务器被植入恶意文件，请上机排查

1.通过本地 PC SSH到服务器并且分析黑客攻击成功的 IP 为多少,将黑客 IP 作为 FLAG 提交;
2.通过本地 PC SSH到服务器并且分析黑客第一次上传的恶意文件,将黑客上传的恶意文件里面的 FLAG 提交;
3.通过本地 PC SSH到服务器并且分析黑客反弹 shell 的IP 为多少,将反弹 shell 的IP 作为 FLAG 提交;
4.通过本地 PC SSH到服务器并且溯源分析黑客的用户名，并且找到黑客使用的工具里的关键字符串(flag{黑客的用户-关键字符串} 注关键字符串 xxx-xxx-xxx)。将用户名和关键字符串作为 FLAG提交
5.通过本地 PC SSH到服务器并且分析黑客篡改的命令,将黑客篡改的命令里面的关键字符串作为 FLAG 提交;
```

### 1.通过本地 PC SSH到服务器并且分析黑客攻击成功的 IP 为多少,将黑客 IP 作为 FLAG 提交;

查看 redis日志

`cat /var/log/redis.log`

![image-20240704214410827](./images/01.webp)

```
192.168.100.13出现次数较多明显是爆破
192.168.100.20是主从复制
flag{192.168.100.20}
```

### 2.通过本地 PC SSH到服务器并且分析黑客第一次上传的恶意文件,将黑客上传的恶意文件里面的 FLAG 提交;

由于查看日志中加载了exp.so 故定位一下 exp.so的位置

`find / -name exp.so`

![image-20240704214805798](./images/02.png)

`strings /exp.so |grep "flag"`

![image-20240704215000474](./images/03.png)

```
flag{XJ_78f012d7-42fc-49a8-8a8c-e74c87ea109b}
```

### 3.通过本地 PC SSH到服务器并且分析黑客反弹 shell 的IP 为多少,将反弹 shell 的IP 作为 FLAG 提交;

`crontab -l`

![image-20240704215319446](./images/04.png)

```
通过计划任务反弹shell
flag{192.168.100.13}
```

### 4.通过本地 PC SSH到服务器并且溯源分析黑客的用户名，并且找到黑客使用的工具里的关键字符串(flag{黑客的用户-关键字符串} 注关键字符串 xxx-xxx-xxx)。将用户名和关键字符串作为 FLAG提交

![image-20240704215703944](./images/05.webp)

![image-20240704215838677](./images/06.webp)

![image-20240704220353417](./images/07.webp)

![image-20240704220331221](./images/08.webp)

```
flag{xj-test-user-wow-you-find-flag}
```

### 5.通过本地 PC SSH到服务器并且分析黑客篡改的命令,将黑客篡改的命令里面的关键字符串作为 FLAG 提交;

黑客篡改了命令
linux命令存放在 /usr/bin 中

`ls -alt /usr/bin/`

![image-20240704221652160](./images/09.webp)

尝试根据时间排序 便于快速定位
很显然是ps命令

![image-20240704221933252](./images/10.png)

```
flag{c195i2923381905517d818e313792d196}
```
