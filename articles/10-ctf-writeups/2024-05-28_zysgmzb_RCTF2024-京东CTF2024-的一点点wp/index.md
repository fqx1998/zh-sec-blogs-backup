---
title: RCTF2024 & 京东CTF2024 的一点点wp
author: zysgmzb
blog_name: zysgmzb's BLOG - zys的小站
blog_url: https://zysgmzb.club/
source_url: https://zysgmzb.club/index.php/archives/313
published_at: '2024-05-28'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- WriteUp
summary: 周末打了打RCTF和京东ctf，感觉题都还可以，就是量太少了，发个wp玩玩 RCTF FindAHacker (雪殇的天才想法 pslist发现idap64进
license: 版权归原作者所有
content_hash: sha256:e7045a8fe4e535c7542231df249aeca18ecc2bd8688538ba05d832b364173f7c
---

> **原文标题**：RCTF2024 & 京东CTF2024 的一点点wp
> **作者 / 博客**：zysgmzb（[zysgmzb's BLOG - zys的小站](https://zysgmzb.club/)）
> **原文链接**：<https://zysgmzb.club/index.php/archives/313>
> **发布日期**：2024-05-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 周末打了打RCTF和京东ctf，感觉题都还可以，就是量太少了，发个wp玩玩

## RCTF

### FindAHacker

(雪殇的天才想法

pslist发现idap64进程

dump下来拖gimp随便调调

![](./images/01.webp)

猜测上下两个xor发现全是明文，最后包上RCTF{}

![](./images/02.webp)

### sec-image

每张图分40x40，然后中间的12*14是要注意的地方，每一张里面都写了四个字符，第一张图里可以模糊的看到RCTF字样

![](./images/03.webp)

里面再分2x2，左上角代表第一个字符，右上角代表第二个，以此类推

Exp

```bash
from PIL import Image

ORIGINAL_WIDTH, ORIGINAL_HEIGHT = 800, 800
SUB_IMAGE_SIZE = 20

def check_left_top(sub_image):
    box = (4, 4, 16, 18)
    sub_sub_image = sub_image.crop(box)
    result = ""
    for yy in range(0, 14, 2):
        for xx in range(0, 12, 2):
            result += "1" if (sub_sub_image.getpixel((xx, yy)) %
                              2 == 0) else "0"
    if ("0" not in result):
        return True
    return False

def check_right_top(sub_image):
    box = (4, 4, 16, 18)
    sub_sub_image = sub_image.crop(box)
    result = ""
    for yy in range(0, 14, 2):
        for xx in range(0, 12, 2):
            result += "1" if (sub_sub_image.getpixel((xx+1, yy)) %
                              2 == 0) else "0"
    if ("0" not in result):
        return True
    return False

def check_left_bottom(sub_image):
    box = (4, 4, 16, 18)
    sub_sub_image = sub_image.crop(box)
    result = ""
    for yy in range(0, 14, 2):
        for xx in range(0, 12, 2):
            result += "1" if (sub_sub_image.getpixel((xx, yy+1)) %
                              2 == 0) else "0"
    if ("0" not in result):
        return True
    return False

def check_right_bottom(sub_image):
    box = (4, 4, 16, 18)
    sub_sub_image = sub_image.crop(box)
    result = ""
    for yy in range(0, 14, 2):
        for xx in range(0, 12, 2):
            result += "1" if (sub_sub_image.getpixel((xx+1, yy+1)) %
                              2 == 0) else "0"
    if ("0" not in result):
        return True
    return False

for pic in range(10):
    img_left_top = Image.new("L", (40, 40), 'white')
    img_right_top = Image.new("L", (40, 40), 'white')
    img_left_bottom = Image.new("L", (40, 40), 'white')
    img_right_bottom = Image.new("L", (40, 40), 'white')
    image = Image.open(f'./test/flag{pic}.png').convert('L')
    res = ""
    for y in range(0, ORIGINAL_HEIGHT, SUB_IMAGE_SIZE):
        for x in range(0, ORIGINAL_WIDTH, SUB_IMAGE_SIZE):
            box = (x, y, x + SUB_IMAGE_SIZE, y + SUB_IMAGE_SIZE)
            sub_image = image.crop(box)
            if (check_left_top(sub_image)):
                img_left_top.putpixel((x//20, y//20), 0)
            if (check_right_top(sub_image)):
                img_right_top.putpixel((x//20, y//20), 0)
            if (check_left_bottom(sub_image)):
                img_left_bottom.putpixel((x//20, y//20), 0)
            if (check_right_bottom(sub_image)):
                img_right_bottom.putpixel((x//20, y//20), 0)
    img_left_top.save(f"./out/{pic}_0_0.png")
    img_right_top.save(f"./out/{pic}_0_1.png")
    img_left_bottom.save(f"./out/{pic}_1_0.png")
    img_right_bottom.save(f"./out/{pic}_1_1.png")
```

结果

![](./images/04.webp)

### gogogo

pslist发现一堆的firefox，于是去dump了places.sqlite并发现了里面的百度网盘地址，提取码则在剪切板里

```bash
https://pan.baidu.com/s/1ZllFd8IK-oHvTCYl61_7Kw
提取码：cwqs
```

下载下来文件名是pwd=?，于是去内存里全局搜索pwd=，发现了一个b站用户的名字，然后密码为其uid

![](./images/05.webp)

解开压缩包后再解键盘流量，结果如下

```bash
niuo ybufmefhui kjqillxdjwmi uizebuui
dvoo
udpn uibuui jqybdm vegeyisi
vemeuoll jxysgowodmnkderf dbmzfa hkhkdazi
zvjnybufme hkwjdeggma
na mimajqueviig
kyllda doqisl ba
pnynqrpn
qrxcxxzimu
```

结合流量包名lqld进行“合理脑洞”后猜测可能是连起来打或者是连起来读，尝试后发现为双拼输入，手打结果如下

```bash
你说 有什么方式 看起来像加密
是这不是 对哦
双拼 是不是 就有点 这个意思
这么说来 借用过我电脑的人 都没法 好好打字
最近有什么 好玩的跟妈 那 密码就设置成
快来打 夺旗赛 吧
拼音全拼 全小写字母
```

因此得到密码为kuailaidaduoqisaiba，解开压缩包拿到flag，可以说是很套题了

## 京东ctf

### flag_video_version

udp12345端口传奇怪协议，和去年一样

开头传了个sdp.txt，简单了解一下，得知是sdp协议，并且这里是H264编码

对着udp流右键选decode as，然后选rtp就可以清晰的看到协议格式了

![](./images/06.webp)

同时可以清楚的看到还分序列号

先全部提取出来

```bash
tshark -r challenge.pcapng -T fields -Y "udp" -e data.data | sed '/^\s*$/d' > 1.txt
```

然后根据wireshark的解析提纯，再按照序列号进行排序

```bash
f = open("1.txt").readlines()

all = {}
for i in f:
    ii = i.strip()
    seq = int(ii[4:8], 16)
    data = ii[24:]
    all[seq] = data

with open("out.mp4", "wb")as out:
    for i in range(1246):
        out.write(bytes.fromhex(all[i]))
```

就得到flag了
