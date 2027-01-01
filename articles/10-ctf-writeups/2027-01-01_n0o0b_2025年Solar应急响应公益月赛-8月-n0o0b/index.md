---
title: 2025年Solar应急响应公益月赛-8月 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/solar-8
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- writeup
- 应急响应
- 蓝队
summary: 勒索环境溯源排查 本环境来源于勒索病毒应急响应案例 此环境中涉及的勒索家族ࠤ
license: 版权归原作者所有
content_hash: sha256:18f04df97057166a30bdf9f5cc15046fac87bdf11ea0a22aef328ea7161ed7d2
---

> **原文标题**：2025年Solar应急响应公益月赛-8月 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/solar-8>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![image-20250830223802496](https://oss.n0o0b.com/img/202508302238578.png)

## 勒索环境溯源排查

> 本环境来源于勒索病毒应急响应案例
> 此环境中涉及的勒索家族全版本加密器，思而听(山东)信息科技有限公司、solar应急响应团队已破解
> 在环境中已给出步骤提示，请您一步步完成每一道题目，最终复盘为什么要这么做
> 主要在其中黑客怎么关闭的Windows杀毒软件？可以仔细思考一下
> 排好时间线后可以根据桌面已有的 训练环境介绍-必读 中的溯源报告进行输出相关报告
>
> Administrator 密码为 Sierting789@
>
> 注意：如在环境启动后的一分钟没有看到3306端口开放，可手动启动phpstudy
> 注意：勒索加密原则上会加密所有可读、可运行文件等，但为了提高学习效率和简易程度，所以恢复了一部分文件作为线索，你可以仔细找找哦
> 防勒索官网：[http://应急响应.com](http://xn--vvr70uba61n.com)
>
> 分数
>
> 100 分

### 【任务1】勒索环境溯源排查

> 题目描述
>
> 上机排查提交病毒家族的名称，可访问应急响应.com确定家族名称，以flag{xxx}提交 首字母大写。

LIVE后缀

![image-20250830170639299](https://oss.n0o0b.com/img/202508301706363.png)

solar上搜得Live家族

![image-20250830170857990](https://oss.n0o0b.com/img/202508301708081.png)

### 【任务2】勒索环境溯源排查

> 题目描述
>
> 提交勒索病毒预留的ID，以flag{xxxxxx}进行提交

170605242653

![image-20250830171028606](https://oss.n0o0b.com/img/202508301710646.png)

文件名即为ID

![image-20250830171129094](https://oss.n0o0b.com/img/202508301711165.png)

### 【任务3】勒索环境溯源排查

> 题目描述
>
> 解密并提交桌面中flag.txt.LIVE的flag，以flag{xxxx}提交

[恢复工具-Solar应急响应团队](https://www.solarsecurity.cn/tools/detail?id=35)

![image-20250830171831838](https://oss.n0o0b.com/img/202508301718926.png)

### 【任务4】勒索环境溯源排查

> 题目描述
>
> 提交Windows Defender删除攻击者C2的时间，以flag{2025.1.1_1:10}格式提交

windows Defender 看记录

![image-20250830101249023](https://oss.n0o0b.com/img/202508301012191.png)

### 【任务5】勒索环境溯源排查

> 题目描述
>
> 提交攻击者关闭Windows Defender的时间，以flag{2025.1.1_1:10}格式提交

事件管理器，应用程序和服务日志 → Microsoft → Windows → Windows Defender → Operational，查看5001事件

![image-20250830102002537](https://oss.n0o0b.com/img/202508301020616.png)

![image-20250830101959515](https://oss.n0o0b.com/img/202508301019615.png)

### 【任务6】勒索环境溯源排查

> 题目描述
>
> 提交攻击者上传C2的绝对路径，格式以flag{C:\xxx\xxx}提交

everything查看事发时间新建文件，dm:2025/08/25

![image-20250830172650486](https://oss.n0o0b.com/img/202508301726555.png)

flag{C:\Users\Administrator\Downloads\Wq12D.exe}

### 【任务7】勒索环境溯源排查

> 题目描述
>
> 提交攻击者C2的IP外联地址，格式以flag{xx.x.x.x}提交

沙箱

![image-20250830120356397](https://oss.n0o0b.com/img/202508301203580.png)

### 【任务8】勒索环境溯源排查

> 题目描述
>
> 提交攻击者加密器绝对路径，格式以flag{C:\xxx\xxx}提交

flag{C:\Users\Administrator\Documents\systime.exe}

![image-20250830105313335](https://oss.n0o0b.com/img/202508301053415.png)

### 【任务9】勒索环境溯源排查

> 题目描述
>
> 溯源黑客攻击路径，利用的哪个漏洞并推测验证，提交起运行文件绝对路径，如：flag{C:\xxx\xxx\xxx}

一个pbootcms，一个ruoyi，pbootcms在phpstudy启动，ruoyi bat启动

![image-20250830115114802](https://oss.n0o0b.com/img/202508301151866.png)

木马文件

![image-20250830115140881](https://oss.n0o0b.com/img/202508301151929.png)

打开phpstudy时数据库语法报错，mysql中有ruoyi的数据库，可以猜到是从ruoyi打进来的，同时ruoyi-4.7.1也存在漏洞

![image-20250830114721004](https://oss.n0o0b.com/img/202508301147085.png)

flag{E:\ruoyi\ruoyi-admin.jar}

### strange_downloader(未解出)

追踪socket连接`s`以及`v66`可以找到每次发包的位置sub_1400097D0

![image-20250830123605814](https://oss.n0o0b.com/img/202508301236857.png)

对应请求

开始`42 e5 01 00 00 01 00 00 00 00 00 00 06`

结尾`00 00 10 00 01`

![image-20250830122622055](https://oss.n0o0b.com/img/202508301226119.png)

v3为dns携带的随机数据块，固定8bytes，可以追溯到由该函数第三个参数传入

![image-20250830122756385](https://oss.n0o0b.com/img/202508301227433.png)

发送udp请求

![image-20250830123030773](https://oss.n0o0b.com/img/202508301230832.png)

![image-20250830122834529](https://oss.n0o0b.com/img/202508301228580.png)

回到main，找到

异步接收

![image-20250830123804356](https://oss.n0o0b.com/img/202508301238393.png)

![image-20250830123823773](https://oss.n0o0b.com/img/202508301238832.png)

![image-20250830151141244](https://oss.n0o0b.com/img/202508301511312.png)

![image-20250830151231849](https://oss.n0o0b.com/img/202508301512888.png)

![image-20250830151509914](https://oss.n0o0b.com/img/202508301515956.png)

![image-20250830155157734](https://oss.n0o0b.com/img/202508301551787.png)

运行后patch内存模拟得到

![屏幕截图 2025-08-30 160715](https://oss.n0o0b.com/img/202508302232524.png)

解密出来不是可执行文件

```
import re

with open("data.txt", "r", encoding="utf-8", errors="ignore") as f:
    data = f.read()
# 匹配域名
matches = re.findall(r'\b(?!movies\.dengdualang)([a-z0-9]+\.[a-z0-9]+\.[a-z0-9]+)\.cc', data)

results = ["".join(part.split(".")) for part in matches]

str="ag3k3s9kwaigcy0gikwsg0uao9oisess"
key="acegikmoqsuwy039"
def search_index(chr):
    for i in range(len(key)):
        if key[i] == chr:
            return i

for str in results:
    for i in range(len(str) // 2):
        b1 = hex(search_index(str[2 * i]))[2:]
        b2 = hex(search_index(str[2 * i + 1]))[2:]
        b = b2 + b1
        shellcode=
        print(b, end="")
```
