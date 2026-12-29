---
title: HNCTF2022 复现 MISC部分
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/176
published_at: '2022-12-25'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 练习
summary: 今天是2022.12.16，为了复习一下misc 我来复现hnctf了
license: 版权归原作者所有
content_hash: sha256:ea147d726d6d3fb7e39faa2307d01949d4c4c64a934da6f7f9a10c87efd6ffb1
---

> **原文标题**：HNCTF2022 复现 MISC部分
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/176>
> **发布日期**：2022-12-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-02-01，文中内容可能已过时。

今天是2022.12.16，为了复习一下misc

我来复现hnctf了

# MISC

python逃逸先放一放，比较麻烦

## week1

### 简单编码

图片文件尾得到一串url编码

```
%54%55%52%46%65%45%31%45%52%58%68%4E%56%45%46%33%54%56%52%46%65%45%31%45%51%58%68%4E%56%45%46%34%54%56%52%46%64%30%31%45%52%58%68%4E%52%45%56%34%54%55%52%42%64%30%31%55%52%58%64%4E%56%45%56%34%54%55%52%46%64%30%31%45%51%58%68%4E%56%45%46%33%54%56%52%46%64%30%31%45%52%58%68%4E%56%45%56%33%54%56%52%46%64%30%31%55%52%58%64%4E%56%45%56%34%54%55%52%42%65%45%31%55%52%58%64%4E%52%45%56%34%54%55%52%46%65%45%31%55%51%58%64%4E%56%45%56%33%54%56%52%46%64%30%31%45%51%58%68%4E%56%45%46%34%54%56%52%46%64%30%31%55%51%58%64%4E%52%45%56%34%54%55%52%42%65%45%31%55%51%58%64%4E%56%45%46%34%54%56%52%46%65%45%31%55%51%58%68%4E%56%45%46%34%54%55%52%42%64%30%31%45%52%58%68%4E%56%45%46%34%54%55%52%46%64%30%31%55%52%58%64%4E%52%45%46%33%54%56%52%42%65%45%31%55%51%58%68%4E%56%45%56%33%54%55%52%46%65%45%31%55%52%58%64%4E%52%45%56%33%54%56%52%46%64%30%31%55%51%58%64%4E%56%45%46%34%54%56%52%42%65%45%31%55%52%58%64%4E%52%45%56%34%54%55%52%42%65%45%31%55%52%58%64%4E%56%45%56%33%54%56%52%46%65%45%31%45%51%58%68%4E%56%45%46%34%54%55%52%42%65%45%31%45%52%58%68%4E%56%45%56%34%54%55%52%46%50%51%3D%3D
```

[![image-20221216001248868](./images/01.webp)](https://file.shenghuo2.top/typecho/202212160012940.png?size=large)

```
nssctf{nssctf_huanyingni}
```

### 三生三世

一个加密压缩包，爆破密码

[![image-20221216001610293](./images/02.webp)](https://file.shenghuo2.top/typecho/202212160016333.png?size=large)

得到一串data:image开头的base64，直接放到浏览器地址栏

得到一个二维码

[![image-20221216001908220](./images/03.png)](https://file.shenghuo2.top/typecho/202212160019262.png?size=large)

CQR扫码

```
nc{lmTnc}stWceostsfeo__sf
```

N型栅栏密码三栏

[![image-20221216002007181](./images/04.webp)](https://file.shenghuo2.top/typecho/202212160020246.png?size=large)

```
nssctf{Welcome_To_nssctf}
```

### my_png

一个png，文件尾分离出zip

密码提示为四位纯数字

爆破得到6666

解压得到flag

```
NSSCTF{welc0me_t0_StegAn0graphY!!!}
```

### piz.galf

先逆序

得到flag.zip

里面又有个pmb.galf

再次倒序

[![image-20221216132920929](./images/05.webp)](https://file.shenghuo2.top/typecho/202212161329012.png?size=large)

```
NSSCTF{d1r0w_0ll3h}
```

### silly_zip

zip有伪加密，先还原

解压得到一个bmp

修改高度，可以看到flag

[![image-20221216133718633](./images/06.png)](https://file.shenghuo2.top/typecho/202212161337664.png?size=large)

```
NSSCTF{bmp_3ndian}
```

## week2

### Kiana

两张全是马赛克的图

[![image-20221216135520144](./images/07.webp)](https://file.shenghuo2.top/typecho/202212161355179.png?size=large)

用stegslove 两张图合起来xor

[![image-20221216135546252](./images/08.webp)](https://file.shenghuo2.top/typecho/202212161355580.png?size=large)

```
NSSCTF{come_and_play_bh3}
```

### ez_flow

流量包

[![image-20221216135731755](./images/09.webp)](https://file.shenghuo2.top/typecho/202212161357838.png?size=large)

tcp的第5流里看到flag

```
NSSCTF{Hacker!!!!_Y0u_g3t_nny_f10w}
```

### ex_word

一个docx，题目描述说docx的本质是什么

以zip的格式解压

[![image-20221216140834416](./images/10.webp)](https://file.shenghuo2.top/typecho/202212161408518.png?size=large)

在media中找到一个不能正常显示的png

发现是zip，解压得到一串emoji

[![image-20221230133317505](./images/11.webp)](https://file.shenghuo2.top/typecho/202212301333626.png?size=large)

解base100

[![image-20221216141028681](./images/12.webp)](https://file.shenghuo2.top/typecho/202212161410736.png?size=large)

```
nssctf{t01s_1s_th0_tru3_f1ag}
```

### 扫不出来的二维码

一个二维码，扫描得到一个蓝奏链接

```
https://wwz.lanzouy.com/iYZ6v0d8tk3e
```

下载 二维码里只有黑和白.pdf

重命名为zip，解压是一个MAXICODE

zxing解码 再解base64

```
nssctf{I_h0te_the_QRc0de!!!!}
```

### calligraphy

复现不出来

odttf2ttf报错

### Matryoshka

一个pass.txt和一个加密压缩包

[![image-20221216184537129](./images/13.webp)](https://file.shenghuo2.top/typecho/202212161845289.png?size=large)

txt里有零宽，解出来不是压缩包密码，明文是密码

[![image-20221216184638282](./images/14.webp)](https://file.shenghuo2.top/typecho/202212161846326.png?size=large)

得到一串emoji

[![image-20221230133342891](./images/15.webp)](https://file.shenghuo2.top/typecho/202212301333951.png?size=large)

有密码联想到emoji-aes

[![image-20221216184646352](./images/16.webp)](https://file.shenghuo2.top/typecho/202212161846386.png?size=large)

```
NSSCTF{wh4t_1s_th1s_huh}
```

### PDF && PNG

pdf，里面有条很细的颜色线，是npiet

用acrobat提取出来，执行得到一串key

```
d1d_u_f1nd_Th1s_KEy_F1l3
```

再用wbstego4.3解密pdf

得到flag

```
NSSCTF{u_can_use_wbstego_and_find_flag}
```

### Baldi’s Basics

用pwntools写交互脚本，计算1000道题

```
from pwn import *
from tqdm import tqdm
# context.log_level=('debug')
p = remote('43.143.7.97',28712)
p.recvuntil('1000 problems.\n')
for i in tqdm(range(1000)):
    result = str(eval(p.recvline()))
    p.sendline(result)
    p.recvuntil('Correct!\n')
p.interactive()
```

[![image-20221218002108694](./images/17.webp)](https://file.shenghuo2.top/typecho/202212180021747.png?size=large)

```
NSSCTF{Y0u_3sc4ped_fr0m_th3_schoo1}
```

### 4 byte command

简单的python逃逸

[![image-20221218002454796](./images/18.webp)](https://file.shenghuo2.top/typecho/202212180024856.png?size=large)

```
input_data = input("> ")
if len(input_data)>4:
    print("Oh hacker!")
    exit(0)
print('Answer: {}'.format(os.system(input_data)))
```

关键部分源码

## week3

### TaQWaR

给了一张有7x7个二维码的图，逐个扫描然后再合并数据

还是png的raw数据，套娃继续扫就行

问题卡在，python用zxing和pyzbar都不能出原始数据，手改过zxing也会有部分数据损坏

[![image-20221216230948336](./images/19.webp)](https://file.shenghuo2.top/typecho/202212162309466.png?size=large)

有很多数据变成了3F

所以最后还是用了zbarimg

```
#/bin/sh
convert file.png -crop 123x123 ./QR/QR-%02d.png
for i in `seq -w 0 48`;
do
zbarimg --raw -Sbinary ./QR/QR-$i.png > ./QR/$i.data
done
echo "done"
cat ./QR/*.data > 0.png
zbarimg --raw -Sbinary  0.png > 1.png
zbarimg --raw -Sbinary  1.png > 2.png
zbarimg --raw -Sbinary  2.png > 3.png
zbarimg --raw -Sbinary  3.png > 4.png
zbarimg --raw -Sbinary  4.png > flag.txt
cat flag.txt
```

```
NSSCTF{T@nj1Ji_think_U_hv_qu1ck_re3p0nse}
```

### 天书

crc爆破

用cn2an把中文的数字转成阿拉伯数字

```
import zipfile,zlib,itertools,tqdm,cn2an

def crc_gen2():
    crc_list=[]
    crc_value_list = []
    for i in itertools.product(range(256), repeat=2):
        crc_list.append(int(zlib.crc32(bytes(i))))
        crc_value_list.append(bytes(i))
    return crc_list,crc_value_list

def crc_gen3():
    crc_list=[]
    crc_value_list = []
    for i in itertools.product(range(256), repeat=3):
        crc_list.append(int(zlib.crc32(bytes(i))))
        crc_value_list.append(bytes(i))
    return crc_list,crc_value_list

crc2_list ,crc2_value_list = crc_gen2()
crc3_list ,crc3_value_list = crc_gen3()
def solve():
    z = zipfile.ZipFile('flag.zip')
    crcs = [None for i in range(len(z.filelist)-1)]

    for i in z.filelist[1:]:
        filename = i.filename.encode('CP437').decode('gbk')
        index=cn2an.cn2an(filename.rstrip('章册节卷本页话集回部.tx').lstrip('flag/第'))
        crcs[int(index)-1] = i.CRC
    print(crcs)
    crcs[0] = b'Rar!'#注意第一个文件是4字节的
    crcs  =[crc2_value_list[crc2_list.index(j)] if j in crc2_list else j for j in crcs]
    crcs  =[crc3_value_list[crc3_list.index(j)] if type(j) !=bytes and j in crc3_list else j for j in tqdm.tqdm(crcs)]
    open('result1.rar','wb').write(b''.join(crcs))
    return

solve()
```

改进了一下算法，压缩时间到了四分之一，不过内存占用好像高了

### 看不见的代码

由空格和tab组成的隐写

whiteSpace和snow的区别，我觉得主要是长短

whitespace相对更短

找个在线运行

```
flag{you_cant_see}
```

### 神秘的压缩包

[![image-20221217123729577](./images/20.webp)](https://file.shenghuo2.top/typecho/202212171237726.png?size=large)

爆破6位crc为密码

```
passwordisClassicalencryptionishint6
```

密码

```
Classicalencryptionishint6
```

解压得到

```
]cX^r:X\jXiV`jVm\ipV`ek\ijk`e^t
```

rot47爆破得到flag

```
flag{Caesar_is_very_intersting}
```

### symbol

Wakanda symbol

[![image-20221217125508315](./images/21.webp)](https://file.shenghuo2.top/typecho/202212171255419.png?size=large)

```
flag{SYmbol_Substitui0r_Wakanda}
```

## week4

### ez_lsp

png，lsb隐写

[![image-20221217133826737](./images/22.webp)](https://file.shenghuo2.top/typecho/202212171338808.png?size=large)

rgb0层

分离出二维码

[![image-20221217133847952](./images/23.webp)](https://file.shenghuo2.top/typecho/202212171338313.png?size=large)

扫码然后解码

```
NSSCTF{Vi3_BashRc_lS_Fl4g!!!}
```

### Bronya

加密压缩包，注释2016????

掩码爆破得到密码

```
20160818
```

得到两张一样的图，双图盲水印

尝试发现，为python3 的bwm双图盲水印

[![image-20221217140223809](./images/24.webp)](https://file.shenghuo2.top/typecho/202212171402982.png?size=large)

```
nssctf{Th3_P10t_S0_sweet}
```
