---
title: 河南省工业互联网安全职业技能竞赛 S1 2022 复赛 WriteUp
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/841.html
published_at: '2022-11-03'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Wankko Ree's Blog
summary: 开局直接疯狂上分的那两队是真的牛逼，这解题速度，都比得上刷过原题了。 不过主办方依然拉跨，刚开始题目全放，我就先去看lcs了，结果回来一看，我tm的reverse和crypto呢？怎么都只剩下一题了...本来以为是上错题了给下了，结果十点多又重新上了？我他妈..…
license: 版权归原作者所有
content_hash: sha256:e0c729114a19618c2a6a27b542d96ce95e01a6ffb77f1f41615c2987d4d5c349
---

> **原文标题**：河南省工业互联网安全职业技能竞赛 S1 2022 复赛 WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/841.html>
> **发布日期**：2022-11-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 开局直接疯狂上分的那两队是真的牛逼，这解题速度，都比得上刷过原题了。
> 不过主办方依然拉跨，刚开始题目全放，我就先去看lcs了，结果回来一看，我tm的reverse和crypto呢？怎么都只剩下一题了...本来以为是上错题了给下了，结果十点多又重新上了？我他妈...那你还不如一开始就别下题了，什么迷惑操作😅

## lcs

### HNGK-流量分析

打开过滤`mms`，然后直接搜索`flag`发现有个列目录的返回结果。

![图 1](./images/01.webp)

再往下找有个`fileOpen`的操作。

![图 2](./images/02.webp)

继续往后找也是上面这俩个操作，那么就过滤一下`fileOpen`的操作去拿打开后的标识符然后看看用哪了。

有4次打开操作。

![图 3](./images/03.webp)

那就过滤出这几个的返回包，拿到标识符。

![图 4](./images/04.webp)

不过有个返回包没解析出来，先不管，看看能不能用过滤出来的三个标识符找到其`fileFead`操作。

![图 5](./images/05.webp)

成功找到，那就看看这个请求的响应是什么。

结果没过滤出来东西。

![图 6](./images/06.webp)

猜测是`wireshark`没解析成功，那就去掉过滤看看下一个包是什么，这个流量包里的请求和响应都是挨在一起的。

![图 7](./images/07.webp)

似乎是因为长度没解析对。

反正看见`base64`格式的图片了，先提取出来。

发现图片内容就是flag。

![图 8](./images/08.webp)

> `flag{ICS-mms104}`

### HNGK-MMS

拿到流量包后发现打不开，扔到`010`发现其实是个压缩包，于是再解压一次。

![图 9](./images/09.webp)

遍历一遍`mms`，发现有两条请求的`item`比较奇怪。

![图 10](./images/10.webp)

而`66`正好是`f`的ascii。

所以猜测可能是有位移，但是十六进制的字母必然不可能有`ij`这种东西，所以猜测可能是先把字母往小移，但是不知道具体偏移是多少，那就一个一个试过去，然后移完之后解一下hex看看能出来啥。

先从偏移为`4`开始，因为至少要`4`才能让`ij`移到`ef`这种合理的hex。

```python
import string

flag = bytearray(b"666i5250356j4249"b"616732557968356j")
for i in range(len(flag)):
    if flag[i] in string.ascii_lowercase.encode():
        flag[i] -= 4
print(flag)
print(bytes.fromhex(flag.decode()))
```

![图 11](./images/11.webp)

但是好像没啥规律，继续尝试到偏移为`6`的时候发现`fl`和`ag`。

![图 12](./images/12.webp)

尝试将前后半段每两字节拼接，得到`flagRP2U5myhBI5m`，拼上括号提交发现正确。

> `flag{RP2U5myhBI5m}`

### HNGK-modbus

这题筛选`modbus`之后发现`function`是有规律循环的：`17, 109, 65, 1, 1, 3, 3, 67`。

![图 13](./images/13.webp)

于是尝试提取发送方所有的`func_code`和帧id，然后跑一轮看看有没有多了或者少了的。

```shell
tshark -r .\modbus.pcap -Y "modbus && ip.src==172.31.14.123" -T fields -e "frame.number" -T fields -e "modbus.func_code" > data.txt
```

发现`1648`帧多了个`1`。

```python
data = []
with open("data.txt", 'r') as f:
    for line in f:
        data.append(line.strip().split('\t'))

base = ['17', '109', '65', '1', '1', '3', '3', '67']
p = 0
for i in data:
    if i[1] != base[p % len(base)]:
        print(i)
    p += 1
```

![图 14](./images/14.webp)

过去看了下发现确实是多了个`1`，不过上下对比一下发现实际上多出来的是`1642`数据包，因为这个`1541`在其他地方没出现过。

而`1642`数据包在提取结果里是`539`条，直接忽略这条再跑一遍看看还有没有异常的。

```python
data = []
with open("data.txt", 'r') as f:
    for line in f:
        data.append(line.strip().split('\t'))

base = ['17', '109', '65', '1', '1', '3', '3', '67']
p = 0
for i in data:
    if p == 539:
        continue
    if i[1] != base[p % len(base)]:
        print(i)
    p += 1
```

直接跑完没有异常。

![图 15](./images/15.webp)

尝试提交`flag{1642}`或者`flag{1642+1643}`但是都不对。

于是怀疑可能数据包异常点不是`func`而是其内容。

那么只能挨个`func`的数据筛选过去看看有没有异常了。

先把`17`给发送和返回过滤一遍：`(modbus.func_code == 17) && !(!modbus.data) && !(modbus.data == 06:00:00)`。

![图 17](./images/16.webp)

发现没有异常的，那就再看`109`的：`((modbus.func_code == 109) && !(modbus.data == 54)) && !(modbus.data == 00)`。

![图 18](./images/17.webp)

发现也没有，再看`65`的：`((modbus.func_code == 65) && !(modbus.data == a8:b9:09:00:0c:01:06:02:06:03:06:04:06:05:06:06:06:07:06:00:06)) && !(modbus.data == 02:fe:00)`。

![图 19](./images/18.webp)

还是没有，再看`1`的：`((((modbus.func_code == 1) && !(modbus.reference_num == 0)) && !(modbus.reference_num == 1536)) && !(frame[63] == 00)) && !(frame[63] == fe)`。

![图 20](./images/19.webp)

发现两对数据包有异常，比之前找的多了一对，所以实际上异常是多了一个和改了一个。

尝试提交`flag{1642+5485}`，发现正确。

> `flag{1642+5485}`

### HNGK-奇怪的工控协议

看了下协议分布，最主要的`modbus`，不过`iec60870_104`和`iec60870_asdu`也不算少。

![图 21](./images/20.webp)

在`modbus`里面翻了半天也没看到啥有用的东西，然后去`iec60870_104`翻了下直接发现了flag。

![图 22](./images/21.webp)

> `flag{sort__104}`

## Crypto

### HNGK-HardRSA

这题刚开始打算爆破`e`然后用`e, d, n`去求`p, q`，但发现好像不太行。

然后去`factordb`看了下，发现`n`居然能直接分解。

![图 23](./images/22.webp)

所以直接求`flag`就完事。

```python
from hashlib import md5
p=8134764250316914977240939055123307507750874306113160101218096577677584025654326282630936230074917597921184142227850055873398652706587349895667411302286629
q=9258376341398185999350718486678388748086924961707902231684477676159974982924771328403762590710189676719483651720152226906035715671461950810512232162187317
print "Flag: flag{%s}" %md5(str(p + q)).hexdigest()
```

![图 24](./images/23.webp)

> `flag{77d93d7406e76acbd8fc571296beba37}`

## Reverse

### HNGK-cool

拿到个`exe`，看图标是`pyinstaller`打包的。

![图 25](./images/24.webp)

直接`python pyinstxtractor.py cool.exe`走一波提取`pyc`。

![图 26](./images/25.webp)

打开`cool`发现文件头缺了一部分，属于是正常情况。

![图 27](./images/26.webp)

但是去`struct`看了下发现也缺了。

![图 28](./images/27.webp)

于是去看看`PYZ-00.pyz_extracted`文件夹里的`pyc`，发现还是缺了4字节，因为`0xe3`应该在`0x10`位置才对。

![图 29](./images/28.webp)

然后随便翻了翻，在`base_library.zip`里面发现了一堆`pyc`。

![图 30](./images/29.webp)

这里面文件头的确实是完整的。

![图 31](./images/30.webp)

于是给`cool`补上文件头。

![图 32](./images/31.webp)

重命名成`cool.pyc`，然后去在线解`pyc`。

![图 33](./images/32.webp)

感觉缩进不是很对，而且也没有输出啥的，感觉是解的不太对，不过大致逻辑有了，也不复杂，直接写个逆向脚本。

```python
import base64

with open("密文.txt", 'rb') as f:
    y = bytearray(f.read())
for i in range(len(y)):
    if i % 2 == 0:
        y[i] = y[i] ^ 34
        continue
    if i % 3 == 0:
        y[i] = y[i] ^ 51
        continue
    if i % 5 == 0:
        y[i] = y[i] ^ 85
        continue
print(base64.b64decode(y[::-1]))
```

直接得到flag。

![图 34](./images/33.webp)

> `flag{Pyth0n_is_c001}`

### HNGK-funning

这题拿到之后发现打不开也没法反编译，结合题目描述猜测是文件头被改了。

幸好作者还给了`dll`，拿这个去对比两个=文件头就知道啥情况了。

![图 35](./images/34.webp)

发现`0x3c`位置不一样，于是也改成`0x80`，发现可以正常打开，但是反编译结果感觉像是有壳。

![图 36](./images/35.webp)

查壳发现是`UPX`

![图 37](./images/36.webp)

尝试直接脱壳失败，猜测是特征被改过。

![图 38](./images/37.webp)

全局找了下`UPX`，发现有个被改成了`FUX`。

![图 39](./images/38.webp)

改回来重新脱壳，成功。

![图 40](./images/39.webp)

反编译发现就是`enc_dec`里面生成完密钥然后直接加密，加密完再在外面来一轮前后异或，最后直接对比加密结果是否预期。

![图 41](./images/40.webp)

![图 42](./images/41.webp)

然后`enc_dec`对数据的操作只有自身异或，所以可以直接把预期加密结果先解了外面那个前后异或，再直接动态调试替换数据，应该就能拿到明文。

```python
a = bytearray.fromhex("2f130a833b03fc15ea15d94748a5ba8b4c8bdefffe2290049d0634")
for i in range(24, -3, -3):
    a[i] ^= a[i+1] ^ a[i+2]
print(a.hex())
```

![图 43](./images/42.webp)

所以`enc_dec`的预期结果应该是`36130abb3b030315ea8bd94757a5ba4c4c8bdffffeb69004af0634`。

直接动调断到输入完成，把输入内容改成上面的预期结果。

![图 44](./images/43.webp)

![图 45](./images/44.webp)

然后在`enc_dec`调用完成的地方下个断，直接运行到这就能拿到flag。

![图 46](./images/45.webp)

> `flag{the_rc4_is_funning!!!}`

### HNGK-guess

这题反编译完的逻辑好像有点问题，不过不太复杂，`encode`就是标准的`base64`加密，过程的话应该是先小写转大写，然后全部偏移`-63`，`base64`完应该就是那一串字符了。所以直接写个逆向脚本按猜测的逻辑来试试。

![图 47](./images/46.webp)

```python
b = "Bw0CCDwKByAa8RYgCBYGFBQgAg8FIBUTGj4="
import base64
b = bytearray(base64.b64decode(b))
for i in range(len(b)):
    b[i] = 0xff & (b[i]+63)
    if 0x61-0x20 <= b[i] <= 0x7a-0x20:
        b[i] += 0x20
print(b)
```

![图 48](./images/47.webp)

直接得到flag。

> `flag{if_y0u_guess_and_try}`

---

The End
