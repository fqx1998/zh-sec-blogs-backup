---
title: 2025蓝桥线下部分wp
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/ctf/2025%E8%93%9D%E6%A1%A5%E7%BA%BF%E4%B8%8B%E9%83%A8%E5%88%86wp.html
published_at: '2026-10-08'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 蓝桥杯
- Writeup
- CTF
summary: 本来是抱着爆零的心态去的，结果很意外地出了6道题。 image-20250621114458133image-20250621114458133 image-20250621114508984image-20250621114508984
  image-20250621114519214image-20250621114...
license: 版权归原作者所有
content_hash: sha256:cdddac7418c30db3cd3eec84e80c2e93ae9c5359ca48097d3c378f0318bb3963
---

> **原文标题**：2025蓝桥线下部分wp
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/ctf/2025%E8%93%9D%E6%A1%A5%E7%BA%BF%E4%B8%8B%E9%83%A8%E5%88%86wp.html>
> **发布日期**：2026-10-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/10/8大约 2 分钟CTFWriteupMiscCTFWriteup蓝桥杯

---

本来是抱着爆零的心态去的，结果很意外地出了6道题。

![image-20250621114458133](./images/01.webp)

image-20250621114458133

![image-20250621114508984](./images/02.webp)

image-20250621114508984

![image-20250621114519214](./images/03.webp)

image-20250621114519214

![image-20250621114531810](./images/04.webp)

image-20250621114531810

![image-20250621114542026](./images/05.webp)

image-20250621114542026

#

```python
import random

iii111 = [
    4417023,
    5690625,
    9639225,
    1327718,
    4417023,
    5085550,
    5752075,
    9556690,
    5240080,
    6431679,
    3428007,
    3189766,
    3438336,
    5757818,
    3189766,
    5690625,
    4148389,
    2254831,
    6292433,
    2122126,
    5240080,
    6431679,
    9488271,
    2464675,
    7216908,
    5757818,
    3189766,
    5690625,
    3438336,
    6431679,
    2360475,
    6002055,
    5240080,
    9040261,
    8655414,
    9347278,
    3438336,
    2254831,
    2122126,
    5135281,
    2360475,
    9347278,
    4417023,
    1327718,
    3438336,
    3448715,
    9488271,
    5501611,
    5240080,
    5757818,
    9488271,
    5501611,
    5240080,
    9347278,
    4148389,
    1714134,
    9923116,
    4267438,
    4263793,
    5752075,
    2464675,
    7777627,
    6002055,
    3485900]
for i in iii111:
    for j in range(33,127): # 可打印字符范围
        random.seed(j)
        ii = random.randint(1000000, 9999999)
        if ii == i:
            print(chr(j),end="")
```

#

把enc.dat改名为flag.txt，再跑一下程序即可

![image-20250621124355388](./images/06.webp)

image-20250621124355388

#

cyberchef按照给出的内容逆向列一下即可

![image-20250621124328579](./images/07.webp)

image-20250621124328579

#

给了工具，可以自己手动撞

```powershell
.\fastcoll_v1.0.0.5.exe -p .\1.txt
```

![image-20250621124924283](./images/08.webp)

image-20250621124924283

撞出来两个文件1_msg1.txt，1_msg2.txt. 用cyberchef直接读这两个文件转base64，然后再贴上去

#

![image-20250621115032123](./images/09.webp)

image-20250621115032123

提示了密码格式。

那么就

![image-20250621115054931](./images/10.webp)

image-20250621115054931

这样配置payload

![image-20250621115116410](./images/11.webp)

image-20250621115116410

碰出来密码是admin0621

然后就能拿到flag了

#

1. 攻击者使用的SSH用户名和IP
2. 植入的恶意服务名称
3. 泄露机密文件时使用的DNS域名

提交形式：flag{SSH用户名_IP_恶意服务名称(不包括后缀)_DNS域名(固定部分)}

SSH用户名和IP都可以在/var/log/auth.log中找到，分别是attacker 192.168.42.77

![image-20250621124417863](./images/12.webp)

image-20250621124417863

恶意服务名在/etc/systemd/system中有一个hidden_backdoor.service，这个就是后门服务。按照要求，提取出hidden_backdoor

![image-20250621124446415](./images/13.webp)

image-20250621124446415

dns域名可以在/var/log/dnsmaq.log中找到，是data.leak.ev

![image-20250621124428222](./images/14.webp)

image-20250621124428222

最近更新: 2026/12/23 14:20

贡献者: NAC_PROMIX,kanaDE

[下一页

BUU Pwn Writeup _Day7.28](/ctf/BUU%20Pwn%20Writeup%20Day7.28.html)
