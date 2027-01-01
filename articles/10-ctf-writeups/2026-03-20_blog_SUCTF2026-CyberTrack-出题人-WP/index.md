---
title: SUCTF2026-CyberTrack 出题人 WP
author: blog
blog_name: Mnzn
blog_url: https://blog.mnzn.me/
source_url: https://blog.mnzn.me/posts/suctf2026-cybertrack-%E5%87%BA%E9%A2%98%E4%BA%BA-wp
published_at: '2026-03-20'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF
- Writeup
- OSINT
summary: SUCTF2026 CyberTrack（OSINT 社工题）出题人视角的官方 WP 与出题手记。
license: 版权归原作者所有
content_hash: sha256:9202b0d6789b0fb9dc342454e72b87f4e5cd8e71cf349d66c1aedb346d149bec
---

> **原文标题**：SUCTF2026-CyberTrack 出题人 WP
> **作者 / 博客**：blog（[Mnzn](https://blog.mnzn.me/)）
> **原文链接**：<https://blog.mnzn.me/posts/suctf2026-cybertrack-%E5%87%BA%E9%A2%98%E4%BA%BA-wp>
> **发布日期**：2026-03-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026-03-20[#CTF](/tags/CTF/)[#Writeup](/tags/Writeup/)[#OSINT](/tags/OSINT/)

目录

## 前言

几个月前，我还只是一名散修，有幸结识了许多实力强劲的师傅，最终顺利加入了 SU。恰逢 SUCTF2026 的举办，很荣幸能够以 SU 成员的身份参与本次比赛的出题工作。

起初，我打算设计一道黑盒题目。因为考虑到近期多场比赛中 AI 展现出毁天灭地般的强硬实力，难免会产生通过提高题目难度来限制完全依赖 AI 自动化解题的想法。但转念一想，这样的做法一方面未必真正有效，另一方面也可能无差别地增加所有选手的负担，对坚持“古法解题”的师傅们同样不够友好。这本身就是一把双刃剑，而我也并不希望出一道让人感到“被为难”的题目，换做是我，我也不愿意去做这样的题目。

同时，注意到本场比赛中尚未有师傅设计社工类题目。于是我转而准备一道偏娱乐性质的 OSINT 题目，尽量弱化技术门槛，更强调趣味性与参与感。
也希望各位师傅在解题过程中能够轻松一些，享受其中的乐趣，顺便想起我们最初为什么会喜欢上 CTF。

不过出题时并未预想到师傅们会这么发散思想… 许多师傅们似乎都将社工目标放到了我本人和其他提到的师傅(比如 2hi5hu)身上，说实话这对我造成了不少的困扰，我的各大社交账号基本都遭到了爆破骚扰，也是感受了一波被网暴的感觉，还挺恐怖的，不过也怨不得其他人，确实是我欠缺考虑了

## 题面

### Site：

<https://evanlin-suctf.github.io/>

### 题目描述

互联网会记住很多人以为已经消失的信息。
你偶然发现了一个个人博客。表面上看，这只是一个记录日常生活和技术笔记的小站，但在这些零散的信息中，似乎隐藏着一些被忽视的线索。
尝试追踪这些数字痕迹，将散落在网络各处的信息拼接起来，看看它们最终会指向哪里。
最终的 **flag 是某个字符串的 MD5 值**。

---

### Flag 规则

该字符串由 **目标人物姓名 与 一个发现的字符串拼接而成**，然后将整个结果 **转换为小写** 后计算 MD5。

姓名需要按照格式拼接：

规则：

- 去掉所有空格
- 姓名之间 **不添加任何分隔符**
- 顺序为 **姓在前，名在后**

最终计算规则

```
md5(lowercase(<姓><名> + "_" + <字符串>))
```

### Flag示例

```
姓名: Sanfeng Zhang字符串: abcd-dcba
拼接结果:zhangsanfeng_abcd-dcba
Flag:SUCTF{md5(zhangsanfeng_abcd-dcba)}
```

## 题解

本题在解题路线上属于双向并行任务，且博客中都有具体的提示：

- 姓名

  1. 通过博客中信息了解邮箱设置了自动回复及 @foxmail.com 的邮箱域名
  2. 通过使用 Gravatar 托管的头像 url 获取邮箱 hash
  3. 使用博客中的已知信息构造社会工程学字典，爆破邮箱明文
  4. 向邮箱发送任意邮件，从自动回复邮件中获得姓名
- 特殊字符串

  1. 通过游戏图片获取到 Mnzn233 的游戏 ID
  2. 结合博客内容以及 Minecraft，搜索到游戏历史 ID
  3. 根据线索，利用搜索工具找到指定社交账号，获取特殊字符串

其中邮箱的获取途径似乎被非预期了，为了方便选手访问博客，使用了 GitPage 托管，却忘记了修改 git 提交记录中的邮箱，意识到的时候决定愿赌服输吧，还是我人菜导致的

这是一道非常传统的社工题，注意留意跟个人身份相关的关键信息
一共存在 7 篇博客日记

- how they found me??
- play with me T_T
- Happy birthday~
- don’t spam…
- normal life
- sad
- today

比较直接的想法就是从里面获取信息然后寻找其他的社交媒体
最先注意到play with me篇中的图片

![](./images/01.webp)

昵称是Mnzn233，结合 Minecraft，Google 一下即可得到

![](./images/02.webp)

![](./images/03.webp)

同时注意到 how they found me?? 篇中提到的，证实了曾用名是正确的方向

```
“最近突然有几个人在留言或者私信里提到我以前用过的一个旧网名。那个名字其实已经很久没用了，所以突然看到有人提起来的时候还是有点意外。
更离谱的是，居然还有人根据这个名字在另一个平台找到了我的账号，然后给我发了消息。虽然内容也只是随便说认出了这个名字，但还是让人感觉有点不太舒服。”
```

思路转向在 namemc 查到的曾用名，尝试 TurbidCloud,使用 <https://instantusername.com/> 来检索其他社媒，检索到了Twitter

![](./images/04.webp)

访问一下账号主页，能看到一个 discord 服务器的邀请链接，名为 Flag@here
说明找对了

![](./images/05.webp)

![](./images/06.webp)

进入discord群聊即可得到字符串 `ddc7-4622-8a97`

![](./images/07.webp)

现在还差姓名没有找到 ,思路转向其他几篇日记，注意到 don’t spam… 篇中的图片

![](https://mnzn.me/upload/Image/94b27f6e-fbac-4960-8b4f-d08287f9ec17.png)

分析这张图片能得到两个点：一个是该邮箱的后缀名是 `@foxmail.com`,另外一个奇怪的点在于Auto Reply is enabled， 邮箱的自动回复是开着的，那么不难注意到应该是要找到这个邮箱地址并且发一封邮件，自动回复的邮件里就会有目标人物的真实姓名了。
梳理已知的线索，浏览还没有得到利用的几篇日记：
today篇提到了叫Momo的布偶猫，检索了一下发现没有什么可用的信息
normal life篇提到了同事shukuang和女朋友kanna.seto 看起来也是干扰信息

sad篇提到更换了头像，那么视角转到头像上

```
"下班回家之后也没什么特别想做的事情，随便做了点吃的，看了会儿视频，尽量不去想工作的事情。后来打开自己的账号页面，突然就想着把头像换掉了。之前那个头像其实已经用了挺久，正好换个新的。"
```

从网站资源发现头像使用 Gravatar 托管
<https://gravatar.com/avatar/105e127d86711d05460e6072f7d809c5c9e0fe095ca7631e4c2e0ffc4acc3fa9>

查阅资料得知：

Gravatar（**Globally Recognized Avatar**）是一个全球通用头像服务，它：

1. 以一个邮箱地址为基础生成一个哈希值。
2. 然后根据这个哈希值返回用户设置的头像。
3. 如果该哈希对应的邮箱没有设置过头像，则可能返回默认图像。

头像 URL 的格式通常是：

```
https://gravatar.com/avatar/<HASH>
```

其中 `<HASH>` 是 **邮箱地址经处理后哈希出来的值**

可以推理得到：这个sha256哈希值应该就是目标邮箱生成的哈希值。
这里使用 cupp 生成社会工程学字典进行爆破
结合一下博客中提供的已知信息

```
Today -> 布偶猫 MomoNormal life -> 同事 shukuangHappy birthday -> ⽣⽇ 2024年11⽉23⽇Play with me t_t -> 游戏ID Mnzn233博客提供的昵称 EvanLin
```

使用这些信息构建字典，然后写如下exp爆破哈希：

```python
import hashlib
target_hash = "105e127d86711d05460e6072f7d809c5c9e0fe095ca7631e4c2e0ffc4acc3fa9"
with open("evan.txt", "r", encoding="utf-8", errors="ignore") as f:    for line in f:        candidate = line.strip()        email = candidate + "@foxmail.com"        sha256_hash = hashlib.sha256(email.encode()).hexdigest()
        if sha256_hash == target_hash:            print("Match found:", email)            break
```

爆破结果：

```
Match found: evanlin1123@foxmail.com
```

向 `evanlin1123@foxmail.com` 发送一封任意内容的邮件，即可收到回复：

![](./images/08.webp)

邮件最后出现了姓名Zeyuan Lin
直接拼接姓名和字符串提交md5即可

flag：`SUCTF{c4d1df3b3dbea17c886b447b7f913048}`

## 结语

这也是我第一次为 XCTF 分站赛这样大规模的赛事参与出题，诚惶诚恐。一方面希望题目能够带来一些新鲜感和乐趣，另一方面也难免担心在设计思路、细节把控或体验上存在考虑不周的地方。

毕竟经验尚浅，能力也有限，题目中如果有不够完善、节奏把握不佳，或未能符合部分师傅预期的地方，还请大家多多包涵与理解。也非常欢迎各位师傅提出宝贵的意见和建议，这对我来说都是非常重要的积累和提升。
