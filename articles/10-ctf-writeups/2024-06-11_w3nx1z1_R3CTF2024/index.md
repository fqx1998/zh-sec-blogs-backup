---
title: R3CTF2024
author: w3nx1z1
blog_name: w3nx1z1
blog_url: https://w3nx1z1.github.io/
source_url: https://w3nx1z1.github.io/posts/362dd452.html
published_at: '2024-06-11'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- misc
- forensics
summary: R3CTFmischideAndSeekBen is a superpower who loves playing hide and seek. He can teleport to anywhere to no one can
  find him, but he seems unaware that his abili...
license: 版权归原作者所有
content_hash: sha256:23847ec66ffff7db7b6cecceb82364a9a4f85d0fb70e90e344b757b8e7c9c7a3
---

> **原文标题**：R3CTF2024
> **作者 / 博客**：w3nx1z1（[w3nx1z1](https://w3nx1z1.github.io/)）
> **原文链接**：<https://w3nx1z1.github.io/posts/362dd452.html>
> **发布日期**：2024-06-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# R3CTF

## misc

### hideAndSeek

```
Ben is a superpower who loves playing hide and seek. He can teleport to anywhere to no one can find him, but he seems unaware that his ability only works within a certain range

Rules:

The adorable Ben will only appear within the range of (0, -50, 0) to (128, 50, 128).
Ben will every 10 seconds and reappear in a new location after 10 seconds.
A "newtp" has been added for all players to teleport to any coordinates.
Connect info: 34.81.163.238

version 1.19.2
```

很抽象的mc游戏题 开始确实是用PCL2模拟器进入游戏去玩

![image-20240611194137010](./images/01.webp)

看到给了个newtp命令 还查了很多教程去学MC的tp命令是如何使用 但是发现没啥用 在地图里面逛了一会儿

用newtp大概传送了一些坐标 命令格式如下

```
想传送到的坐标(x, y, z)
newtp x y z
```

后面直接翻log日志文件 找到flag

![image-20240611194432924](./images/02.webp)

读日志可以发现 这个”Ben”的尸体类型应该是村民 并且他的名称就是flag

```
R3CTF{Jus7_play_m0r3_h1de_2nd_seek_w1th_Ben}
```

### **h1de@ndSe3k**

其实做法和上面差不多 这次就算是Ben隐形了也没关系 我们只需要传送几次 等待一段时间 Ben会自己因为某种原因卡死 我们再从日志里面找他的死亡记录就行 但是因为服务器好像是关掉了 没法复现了 当时也是傻了 应该用上一题的方法再试一下

### Blizzard CN Restarts

但是没玩过魔兽

![image-20240611214939074](./images/03.webp)

找个修改器打开看一下

![image-20240611215201456](./images/04.webp)

全部解压出来 使用FileLocator开搜 找到flag

![image-20240611215156030](./images/05.webp)

## forensics

### TPA 01

e01镜像 直接丢进火眼 分析出个嵌套证据

![image-20240611203233869](./images/06.webp)

其实做这个题的时候分析过程还挺复杂的 感觉想的过于复杂了 归其原因还是经验太少 我甚至仿真起来了

翻文件夹的时候找到wsl 在结合嵌套证据 感觉预期解应该是要把这个系统恢复出来

![image-20240611205056379](./images/07.webp)

但是好在有取证工具 不用恢复出来也可以做 下面就是由于我翻文件系统不仔细发现的另一种途径

010直接把密文翻出来了

![image-20240611205514050](./images/08.png)

但是在火眼里面直接能看到 还能看到一个关于密钥的提示

![image-20240611205601842](./images/09.webp)

```
key：
Do you like watch videos on youtube?Something fun there:https://www.youtube.com/@d3f4u1t-lolol

F14G：
Hi players,welcome !Ops,what's that?2d422fc7f2c628c55520984c0673964eb5454dea72f79b1022a34728294c5bf8I guess u need a key to decrypt it.SELECT something FROM somewhere with the windows10 lol~
```

根据提示 `SELECT something FROM somewhere` 想到应该和sql语句有点关系

先看一下key里面提到的视频

![image-20240611205806214](./images/10.webp)

有个字符串 提出来看看

```
0x6d617962652075206e6565642c746861742773206e6f74206162736f6c7574650a726f6f743a5040357357307264466f7255

maybe u need,that's not absolute
root:P@5sW0rdForU
```

![image-20240611205838309](./images/11.webp)

给了个密码 尝试登陆mysql 成功登陆

![image-20240611211910791](./images/12.png)

![image-20240611211951295](./images/13.png)

```
select * from secret;
```

![image-20240611212016645](./images/14.webp)

FFD8的头 一眼jpg图片 保存下来 给出了AES解密的key

![image-20240611212052560](./images/15.webp)

![image-20240611212115703](./images/16.webp)

其实这里也可以用一个项目[ibd2sql](https://github.com/ddcw/ibd2sql)来解密数据库`secret.ibd`也可以

![image-20240611212802969](./images/17.webp)

![image-20240611212855289](./images/18.webp)

### TPA 02 - 📱

```
Peggy is an employee at a company and, like many others, occasionally uses her personal mobile phone for work-related tasks. Unfortunately, she has become the target of a phishing attack. Your task is to uncover the details of this attack by finding the attacker's phone number and Peggy's password.

Submit your findings in the format r3ctf{number_password}. For the phone number, remove any symbols and spaces. For example, if the attacker's phone number is +1 123-456-7890 and the password Peggy entered is passwd, your flag should be r3ctf{11234567890_passwd}.
```

两部分 一个是找攻击者的手机号码 一个是找Peggy的登陆密码

先看流量 直接追踪tcp流 在第31个流 找到login登录页面

![image-20240611201202596](./images/19.webp)

先找到password:l0v3_aNd_peace

再看给的手机文件夹 直接用火眼分析 分析出两个手机号

![image-20240611201527146](./images/20.webp)

根据语境 可以得知是15555215556这个号码应该是Peggy的同事 来询问Peggy是否也收到了钓鱼信息

那下面的15555215558 应该就是攻击者的手机号码 直接组合起来

```
r3ctf{15555215558_l0v3_aNd_peace}
```
