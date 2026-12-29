---
title: Capture Point 5353 3.0
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/CapturePoint535330
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: CTF writeup分享Capture Point 5353 3.0中多个Misc题解，涉及PDF隐藏链接、图片LSB隐写、零宽字符与StegCloak加密结合的数字密码提取技术。
license: 版权归原作者所有
content_hash: sha256:29ab45e4223a954ad1f0eb32ad09c9483ddceace2685e198b48ddd4a50a7f53f
---

> **原文标题**：Capture Point 5353 3.0
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/CapturePoint535330>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[Capture Point 5353 3.0](https://iiitv.capturepoint5353.tech/)
>
> 比赛时间：31 Mar 2025 02:00 CST - 1 Apr 2025 16:10 CST
>
> 复现的题目用🔁标注

# Misc

## Easy - Peasy

### Challenge

> Easy - Peasy
>
> Yet another beginner friendly problem designed to motivate you all. 🙂 The flag format for this problem is **ctf{LOreM_IpsUM}**.
>
> #we care for you #happy hacking
>
> [motivate.pdf](https://iiitv.capturepoint5353.tech/files/f6fdec0811b3ce517cfde57cfc9427d7/motivate.pdf?token=eyJ1c2VyX2lkIjoyNzgsInRlYW1faWQiOjE5NywiZmlsZV9pZCI6MjB9.Z-ogWA.LIpIXfF4wiObXenIg7eHzDMB1go)

### Solution

![CapturePoint535330-1](./images/01.webp)

打开附件全选，发现这里有一行空白的文字，点击后发现是一个跳转到[let_us_learn_about_flutter.txt - Google 云端硬盘](https://drive.google.com/file/d/1sYu30Y5Vnt1E62Y4kKjo2gq5LKgl9ZQr/view)的链接

![CapturePoint535330-2](./images/02.webp)

直接搜索就找到了

flag

```
🚩ctf{now_you_see_me}
```

## Phantom Flag

### Challenge

> Phantom Flag
>
> Not all secrets are burried in dark !!

![CapturePoint535330-3](./images/03.webp)

### Solution

纯黑色png图片，图片隐写题，用StegSolve打开

![CapturePoint535330-4](./images/04.webp)

flag

```
🚩flag{H3ll0w_W0r1d_W3lc0m3_T0_C@pture_P01nt!}
```

## Operation Blackout

### Challenge

> Operation Blackout
>
> Hackers plan to attack the nuclear grid at 03:00 UTC. A secret payload is hidden in this image—decrypt it before it’s too late! Can you stop the cyber assault?

![CapturePoint535330-5](./images/05.webp)

### Solution

LSB隐写

![CapturePoint535330-6](./images/06.webp)

flag

```
🚩flag{nucl3@r_Gr!d_@ttacK_03UTC_N0de7_c0mpr0mised}
```

## Scenic View

### Challenge

> Scenic View
>
> The beautiful morning hides a secret, can you reveal it ? The format of the flag is *CTF{LoreM_IpSuM}*.

![CapturePoint535330-7](./images/07.webp)

### Solution

又是LSB隐写（？

![CapturePoint535330-8](./images/08.webp)

flag

```
🚩CTF{Go0d_m0rnING_hemKerS}
```

## Happy Doctor’s Day

### Challenge

> Happy Doctor’s Day
>
> silent strive to heal the weak,
>
> tireless tend to those who seek.
>
> endless effort to ease the pain,
>
> guiding gifts that still remain.
>
> caring comfort through the night,
>
> lifting lives with gentle light.
>
> oaths offer hope anew,
>
> always aid with hearts so true.
>
> kindness keeps their promise deep.
>
> #On 30th March, we dedicate this to doctors, who are second to none. Their service a second lifeline to many and a beacon of hope.
>
> [dr_dEhpc19ub19mbGFnX29mYw.cbl](https://iiitv.capturepoint5353.tech/files/648903964f3eb51327bd36f56e06e0cb/dr_dEhpc19ub19mbGFnX29mYw.cbl?token=eyJ1c2VyX2lkIjoyNzgsInRlYW1faWQiOjE5NywiZmlsZV9pZCI6Nn0.Z-t-PQ.6XaxHnNx7gVjRcQCb6N0mmq_vYM)
>
> View Hint
>
> The tool used to crack this is in the first and second letter of the words in the lines of the poem. There is one line in the COBOL file that looks weird. Use the tool, paste the line, and the password is numerical. Concatenate all the numbers that appear in the weird line to get the password.

### Solution

这题不看提示还真想不到…就算想到了隐写工具也很难想到密码

首先根据提示看每行的首字母，连起来是`StegCloak`

经过搜索发现了这个项目[KuroLabs/stegcloak](https://github.com/KuroLabs/stegcloak)，大概就是融合了零宽字符和加密（原来是加密了，我就说怎么零宽字符隐写解出来的不对，原来是加密了啊）

接下来在这个项目的简介找到了它的Demo可以在线使用[StegCloak](https://stegcloak.surge.sh/)

然后打开这个程序，第 549 行比其他行都要长，十分明显

![CapturePoint535330-9](./images/09.webp)

复制下它要display的内容

text

```
1NATIONAL DOCTORS' DAY IS OBSERVED ANNUALLY ON MARCH 30 IN THE UNITED STATES TO HONOR ⁣‍‌‌⁤⁡‍‌⁤⁡⁢‌⁢⁡⁣⁢⁡‍‌⁡‌‍⁢⁣‍⁢⁡⁢‌‍⁡‍⁡⁡⁡‌⁢‍‌‍‌‍⁤⁢⁡⁡⁤⁢‌⁡⁡⁢⁣‌‍⁤⁢⁡⁢⁡⁡⁢‌⁤⁡‍⁡‍⁢‌⁡‍⁢⁡‍⁡⁣⁢⁡⁣‌⁡‌⁣‌⁤⁤⁡⁡‍⁡‌‌⁢⁡‍⁡‌‌⁢⁡‍⁤‌⁡⁢⁡⁡‍⁢‌‌⁢⁣‌⁣⁢‍⁡‍⁢⁣‌‌PHYSICIANS' CONTRIBUTIONS TO SOCIETY. THE INAUGURAL CELEBRATION TOOK PLACE IN 1933 IN WINDER, GEORGIA, INITIATED BY EUDORA BROWN ALMOND, THE WIFE OF DR. CHARLES B. ALMOND. THIS DATE COMMEMORATES DR. CRAWFORD W. LONG'S FIRST USE OF ETHER ANESTHESIA DURING SURGERY ON MARCH 30, 1842. IN INDIA, NATIONAL DOCTORS' DAY IS CELEBRATED ON JULY 1, MARKING THE BIRTH AND DEATH ANNIVERSARY OF DR. BIDHAN CHANDRA ROY, A RENOWNED PHYSICIAN AND FORMER CHIEF MINISTER OF WEST BENGAL.
```

先根据提示从中提取出所有数字作为密码

text

```
13019333018421
```

然后打开网页解密

![CapturePoint535330-10](./images/10.webp)

flag

```
🚩flag{M@gicL_W0oRld#caPturE}
```

---

# 后记

很糟糕的比赛体验。赛题是一坨💩，比赛官方没有Discord😑，赛后还找不到wp🙃，真的服了。
