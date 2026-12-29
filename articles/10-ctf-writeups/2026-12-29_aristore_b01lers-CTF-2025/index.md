---
title: b01lers CTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/b01lersCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: b01lers CTF 2025 解题记录：Web 题通过伪造 Date 请求头碰撞 SHA-256 前两字节为 0xFF 获取 flag，利用 Tampermonkey 操控 React Router 路由跳转；Reverse
  题从宏混淆 C 代码中逆向异或、循环移位与加减变换还原 flag。
license: 版权归原作者所有
content_hash: sha256:c9a3267021c97fbfaa7753dbeb38e4923c592cea1373356af01e71f86a496672
---

> **原文标题**：b01lers CTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/b01lersCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[b01lers CTF 2025](https://b01lersc.tf/)
>
> 比赛时间：19 Apr 2025 07:00 CST - 21 Apr 2025 07:00 CST
>
> 复现的题目用🔁标注

# Web

## when

### Challenge

> web/whenbeginner
>
> author: tillvit
>
> the sunk cost fallacy
>
> <https://when.atreides.b01lersc.tf/>

app.ts

ts

```ts
1import express from 'express'
2import { rateLimit } from 'express-rate-limit'
3import path from "path"
4
5const limiter = rateLimit({
6	windowMs: 60 * 1000,
7	limit: 60, // 60 per minute
8	standardHeaders: 'draft-7',
9	legacyHeaders: false,
10    skip: (req, res) => {
11        return req.path != "/gamble"
12    }
13})
14
15const app = express()
16
17app.use(limiter)
18app.use(express.static(path.join(__dirname, 'static')))
19
20async function gamble(number: number) {
21    return crypto.subtle.digest("SHA-256", Buffer.from(number.toString()))
22}
23
24app.post('/gamble', (req, res) => {
25    const time = req.headers.date ? new Date(req.headers.date) : new Date()
26    const number = Math.floor(time.getTime() / 1000)
27    if (isNaN(number)) {
28        res.send({
29            success: false,
30            error: "Bad Date"
31        }).status(400)
32        return
33    }
34    gamble(number).then(data => {
35        const bytes = new Uint8Array(data)
36        if (bytes[0] == 255 && bytes[1] == 255) {
37            res.send({
38                success: true,
39                result: "1111111111111111",
40                flag: "bctf{fake_flag}"
41            })
42        } else {
43            res.send({
44                success: true,
45                result: bytes[0].toString(2).padStart(8, "0") + bytes[1].toString(2).padStart(8, "0")
46            })
47        }
48    })
49});
50
51app.listen(6060, () => {
52    console.log(`Started express server`);
53});
```

### Solution

检查 `/gamble` 路由的逻辑发现服务端会检查请求头中的 `Date` 字段。如果存在，则将其解析为时间戳；否则使用当前时间。时间戳会被转换为秒级时间（`Math.floor(time.getTime() / 1000)`），然后将时间戳传递给 `gamble` 函数，该函数计算时间戳的 SHA-256 哈希值。如果前两个字节的值分别为 `255` 和 `255`（即二进制表示为 `1111111111111111`），服务器会就返回 flag ，否则服务器会返回前两个字节的二进制表示。

因此我们要做的就是伪造一个 `Date` 请求头，使得时间戳经过 SHA-256 哈希计算后前两个字节恰好是 `255` 和 `255`。

python

```python
1import requests
2import hashlib
3from datetime import datetime
4
5# Step 1: 寻找符合条件的时间戳
6def find_valid_timestamp():
7    # 把上限设置大一点确保有解
8    for timestamp in range(0, 9999999999999999):
9        # 计算时间戳的 SHA-256 哈希值
10        sha256_hash = hashlib.sha256(str(timestamp).encode()).digest()
11        # 检查是否符合条件
12        if sha256_hash[0] == 0xFF and sha256_hash[1] == 0xFF:
13            return timestamp
14    return None
15
16# Step 2: 发送请求
17def send_forged_request(timestamp):
18    url = "https://when.atreides.b01lersc.tf/gamble"
19    # 把时间戳转换日期格式
20    date_header = datetime.utcfromtimestamp(timestamp).strftime('%a, %d %b %Y %H:%M:%S GMT')
21    headers = {"Date": date_header}
22    return requests.post(url, headers=headers).json()
23
24if __name__ == "__main__":
25    valid_timestamp = find_valid_timestamp()
26
27    if valid_timestamp:
28        print(send_forged_request(valid_timestamp))
29    else:
30        print("没找到符合条件的时间戳")
```

得到以下响应

text

```
1{'success': True, 'result': '1111111111111111', 'flag': 'bctf{ninety_nine_percent_of_gamblers_gamble_81dc9bdb}'}
```

flag

```
🚩bctf{ninety_nine_percent_of_gamblers_gamble_81dc9bdb}
```

## trouble at the spa

### Challenge

> web/trouble at the spa
>
> author: ky28059
>
> I had this million-dollar app idea the other day, but I can’t get my routing to work! I’m only using state-of-the-art tools and frameworks, so that can’t be the problem… right? Can you navigate me to the endpoint of my dreams?
>
> <https://ky28060.github.io/>
>
> [trouble_at_the_spa.zip](https://b01lersctf24.storage.googleapis.com/uploads/ee7b2bcf9229573b82a7d2ff7767ca015560c0a8c3dbc6014219474ac88a8ac3/trouble_at_the_spa.zip)

### Solution

关键代码：

tsx

```tsx
1import { StrictMode } from 'react';
2import { createRoot } from 'react-dom/client';
3import { BrowserRouter, Routes, Route } from 'react-router';
4
5// Pages
6import App from './App.tsx';
7import Flag from './Flag.tsx';
8
9import './index.css';
10
11
12createRoot(document.getElementById('root')!).render(
13    <StrictMode>
14        <BrowserRouter>
15            <Routes>
16                <Route index element={<App />} />
17                <Route path="/flag" element={<Flag />} />
18            </Routes>
19        </BrowserRouter>
20    </StrictMode>
21);
```

通过浏览器扩展（Tampermonkey）注入脚本，强制触发路由跳转

js

```js
1// ==UserScript==
2// @name         Force React Router Navigation
3// @author       Aristore
4// @match        https://ky28060.github.io/*
5// ==/UserScript==
6
7(function() {
8    'use strict';
9
10    // 模拟访问 /flag
11    window.history.pushState({}, '', '/flag');
12
13    // 触发 React Router 的路由更新
14    const event = new Event('popstate');
15    window.dispatchEvent(event);
16})();
```

然后直接访问 `https://ky28060.github.io/` 就会跳转到 `https://ky28060.github.io/flag`

![b01lersCTF2025-1](./images/01.webp)

flag

```
🚩bctf{r3wr1t1ng_h1st0ry_1b07a3768fc}
```

# Reverse

## class-struggle

### Challenge

> rev/class-strugglebeginner
>
> author: CygnusX & ky28059
>
> I miss the good old days before OOP, when we lived in a classless, stateless society…
>
> [marx.c](https://b01lersctf24.storage.googleapis.com/uploads/5dcccdd1f3051cdb23751657d648544316c66ffb3f030b62b13f11e6660e9571/marx.c)

c

```c
1#include <stdio.h>
2#include <string.h>
3
4#define The
5#define history
6#define of
7#define all
8#define hitherto       struct tbnlw{int srlpn;}tbnlw_o;
9#define existing       unsigned char tfkysf(unsigned char j,int
10#define society
11#define is             vfluhzftxror){vfluhzftxror&=7;
12#define the
13#define class
14#define struggles      (void)tbnlw_o
15#define Freeman        srlpn;
16#define and
17#define slave          (void)((void)0
18#define patrician      0);
19#define plebeian       (void)((void)0
20#define lord           0);
21#define serf           (void)((void)0
22#define guild
23#define master         0);
24#define journeyman     (void)((void)0
25#define in
26#define a
27#define word           0);(void)((void)0
28#define oppressor      0);
29#define oppressed      (void)((void)0
30#define stood          0);
31#define constant       return (j<<vfluhzftxror)|
32#define opposition     (j>>(8-vfluhzftxror));}
33#define to             unsigned char b(unsigned
34#define one            char j,int vfluhzftxror){
35#define another        (void)((void)0
36#define carried        0);
37#define on             vfluhzftxror&=7;return(j
38#define an             >>vfluhzftxror)|(j<<(8-vfluhzftxror));
39#define uninterrupted  (void)((void)0
40#define now
41#define hidden         0);(void)((void)0
42#define open           0);(void)((void)0
43#define fight
44#define that
45#define each           0);}
46#define time           unsigned char jistcuazjdma(unsigned char jistcuazjdma,int mpnvtqeqmsgc){
47#define ended          (void)((void)0
48#define either         0);
49#define revolutionary  jistcuazjdma^=(
50#define reconstitution mpnvtqeqmsgc *
51#define at             37);
52#define large          (void)((void)0
53#define or             0);
54#define common         jistcuazjdma=
55#define ruin           tfkysf(jistcuazjdma,(mpnvtqeqmsgc+3)%7);
56#define contending     (void)tbnlw_o
57#define classes
58#define In
59#define earlier        srlpn;
60#define epochs         (void)((void)0
61#define we
62#define find           0);
63#define almost
64#define everywhere     jistcuazjdma+=42;
65#define complicated    return jistcuazjdma;}int
66#define arrangement    evhmllcbyoqu(const
67#define into           char
68#define various        *g){
69#define orders         (void)((void)0
70#define manifold       0);
71#define gradation      const unsigned char gnmupmhiaosg[]={0x32,0xc0,0xbf,0x6c,0x61,0x85,0x5c,0xe4,0x40,0xd0,0x8f,0xa2,0xef,0x7c,0x4a,0x2,0x4,0x9f,0x37,0x18,0x68,0x97,0x39,0x33,0xbe,0xf1,0x20,0xf1,0x40,0x83,0x6,0x7e,0xf1,0x46,0xa6,0x47,0xfe,0xc3,0xc8,0x67,0x4,0x4d,0xba,0x10,0x9b,0x33};int
72#define social         guxytjuvaljn=strlen(g);
73#define rank           (void)tbnlw_o
74#define ancient        srlpn;
75#define Rome           if(guxytjuvaljn!=sizeof
76#define have           (gnmupmhiaosg)){
77#define patricians     (void)((void)0
78#define knights        0);(void)((void)0
79#define plebeians      0);(void)((void)0
80#define slaves         0);(void)(0?0
81#define Middle         0);
82#define Ages           (void)((void)0
83#define feudal
84#define lords          0);(void)((void)0
85#define vassals        0);(void)((void)0
86#define masters        0);(void)((void)0
87#define journeymen     0);(void)((void)0
88#define apprentices    0);(void)((void)0
89#define serfs          0);(void)(0?0
90#define these          0);(void)((void)0
91#define again          0);(void)((void)0
92#define subordinate    0);
93#define gradations     (void)tbnlw_o
94#define modern         srlpn;
95#define bourgeois      return  0;}for(int mpnvtqeqmsgc=0;mpnvtqeqmsgc<guxytjuvaljn;mpnvtqeqmsgc++){
96#define has
97#define sprouted       unsigned char z=jistcuazjdma(g[mpnvtqeqmsgc],
98#define from           mpnvtqeqmsgc);unsigned
99#define ruins          char e=b((z&0xF0)|((~z)&0x0F),
100#define not            mpnvtqeqmsgc%8);if(e!=gnmupmhiaosg
101#define done           [mpnvtqeqmsgc]){
102#define away           return 0;}}
103#define with           return 1;
104#define antagonisms    (void)tbnlw_o
105#define It             srlpn;
106#define but            }int main(void){
107#define established    (void)((void)0
108#define new
109#define conditions     0);
110#define oppression     (void)((void)0
111#define forms          0);
112#define struggle       char cmdcnwrnjxlp[64];printf("Please input the flag: ");fgets(cmdcnwrnjxlp,sizeof(cmdcnwrnjxlp),stdin);
113#define place          char*nl=strchr(cmdcnwrnjxlp,'\n');if(nl){*nl=0;}if(evhmllcbyoqu(cmdcnwrnjxlp)){puts("Correct!");}else{
114#define old            puts("No.");}
115#define ones           return 0;}
116
117The history of all hitherto existing society is the history of class struggles.
118
119Freeman and slave, patrician and plebeian, lord and serf, guild-master and
120journeyman, in a word, oppressor and oppressed, stood in constant opposition
121to one another, carried on an uninterrupted, now hidden, now open fight, a
122fight that each time ended, either in a revolutionary reconstitution of society
123at large, or in the common ruin of the contending classes.
124
125In the earlier epochs of history, we find almost everywhere a complicated
126arrangement of society into various orders, a manifold gradation of social
127rank. In ancient Rome we have patricians, knights, plebeians, slaves: in the
128Middle Ages, feudal lords, vassals, guild-masters, journeymen, apprentices,
129serfs: in almost all of these classes, again, subordinate gradations.
130
131The modern bourgeois society that has sprouted from the ruins of feudal society
132has not done away with class antagonisms. It has but established new classes,
133new conditions of oppression, new forms of struggle in place of the old ones
```

### Solution

ChatGPT 一把梭

这道题通过一系列宏定义把「输入字符串 g[i]」经过三步变换后，与给定的字节数组比较。我们要做的是把这三步变换**反过来**，从目标数组还原出原始的 g[i]。

**一、理解正向变换**

对于每个索引 `i` 和字符 `j = g[i]`，正向变换分三步：

1. **异或与旋转**

   c

   ```c
   1j ^= (i * 37);                // XOR 运算，结果截断到 8 位
   2j = rol(j, (i + 3) % 7);      // 向左循环移位 r = (i+3)%7
   ```
2. **加常数 42**

   c

   ```c
   1j = (j + 42) & 0xFF;          // 加法并截断到 8 位
   ```
3. **提取高低 4 位后再旋转**

   c

   ```c
   1x = (j & 0xF0) | ((~j) & 0x0F);  // 高 4 位保留，低 4 位取 ~j 的低 4 位
   2e = ror(x, i % 8);               // 向右循环移位 r = i%8，得到最终字节
   ```

   最终的 `e` 就存储在给定数组中。

**二、反向还原算法**

1. **逆向第二次旋转**

   python

   ```python
   1# 已知 e 和 r2=i%8
   2x = rol(e, r2)      # 旋转方向相反：向左旋转 r2 位
   ```
2. **逆向高低位提取**
   由 `x = (z & 0xF0) | ((~z) & 0x0F)`，可解得

   python

   ```python
   1z_high = x & 0xF0
   2x_low  = x & 0x0F
   3z_low  = 0xF - x_low     # 因为 (~z_low)&0x0F = x_low ⇒ z_low = 0xF - x_low
   4z = z_high | z_low
   ```
3. **逆向加 42**

   python

   ```python
   1t1 = (z - 42) & 0xFF
   ```
4. **逆向第一次旋转**

   python

   ```python
   1r1 = (i + 3) % 7
   2t2 = ror(t1, r1)     # 向右循环移位的逆运算
   ```
5. **逆向异或**

   python

   ```python
   1j = t2 ^ ((i * 37) & 0xFF)
   ```

   得到的 `j` 就是当时的 `g[i]`。

python

```python
1# 8 位循环移位函数
2def rol(v, r): return ((v << r) & 0xFF) | (v >> (8 - r))
3def ror(v, r): return (v >> r) | ((v << (8 - r)) & 0xFF)
4
5# 给定的目标数组
6cipher = [
7    0x32,0xc0,0xbf,0x6c,0x61,0x85,0x5c,0xe4,
8    0x40,0xd0,0x8f,0xa2,0xef,0x7c,0x4a,0x02,
9    0x04,0x9f,0x37,0x18,0x68,0x97,0x39,0x33,
10    0xbe,0xf1,0x20,0xf1,0x40,0x83,0x06,0x7e,
11    0xf1,0x46,0xa6,0x47,0xfe,0xc3,0xc8,0x67,
12    0x04,0x4d,0xba,0x10,0x9b,0x33
13]
14
15flag_bytes = []
16for i, e in enumerate(cipher):
17    # 1. 逆向第二次循环右移
18    x = rol(e, i % 8)
19    # 2. 逆向高低位混合
20    z = (x & 0xF0) | (0xF - (x & 0x0F))
21    # 3. 逆向加 42
22    t1 = (z - 42) & 0xFF
23    # 4. 逆向第一次循环左移
24    t2 = ror(t1, (i + 3) % 7)
25    # 5. 逆向异或
26    j = t2 ^ ((i * 37) & 0xFF)
27    flag_bytes.append(j)
28
29flag = bytes(flag_bytes).decode('ascii')
30print(flag)
```

运行后即可得到 flag

flag

```
🚩bctf{seizing_the_m3m3s_0f_pr0ducti0n_32187ea8}
```
