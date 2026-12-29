---
title: 某训练营结营赛
author: fushuling
blog_name: fushulingのblog
blog_url: https://fushuling.com/
source_url: https://fushuling.com/index.php/2023/01/13/%E6%9F%90%E8%AE%AD%E7%BB%83%E8%90%A5%E7%BB%93%E8%90%A5%E8%B5%9B
published_at: '2023-01-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 整理一下比赛里学到的新姿势 S7_analysis 这个题不是很懂，网上搜的时候在大佬的博客里提到可以使用s7…
license: 版权归原作者所有
content_hash: sha256:10f9a1705eaea3f6621a0dceb5755ec865591c9fd9e1612e2673950ab9d6075b
---

> **原文标题**：某训练营结营赛
> **作者 / 博客**：fushuling（[fushulingのblog](https://fushuling.com/)）
> **原文链接**：<https://fushuling.com/index.php/2023/01/13/%E6%9F%90%E8%AE%AD%E7%BB%83%E8%90%A5%E7%BB%93%E8%90%A5%E8%B5%9B>
> **发布日期**：2023-01-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

整理一下比赛里学到的新姿势

## S7_analysis

这个题不是很懂，网上搜的时候在大佬的[博客](https://writeup.ctfhub.com/Challenge/2019/%E5%B7%A5%E4%B8%9A%E4%BF%A1%E6%81%AF%E5%AE%89%E5%85%A8%E6%8A%80%E8%83%BD%E5%A4%A7%E8%B5%9B/%E5%93%88%E5%B0%94%E6%BB%A8%E7%AB%99/awa3GNYZggrLdipmq3pbp8.html
)里提到可以使用s7comm.header.rosctr == 1过滤，我过滤完之后只剩了三个流量，一个一个编号试，最后用399试出来了

![](./images/01.webp)

hsnctf{39}

## extract

这题运气比较好，拿了二血，学了些新姿势。

题目附件是一个Cloakify.txt.zip，解压后得到了一个Cloakify.txt，里面是一堆emoji:

![](./images/02.webp)

网上百度了一下，发现了一个叫Cloakify-Powershell的工具，可以基于文本的隐写术输出来掩盖文件，其中就包括通过emoji进行隐写，使用方法为先在powershell里.\cloakifyFactory.ps1启动(如果启动失败可能是脚本信任的问题，复制报错去百度一下就可以找到解决方法)，然后如下操作即可：

![](./images/03.webp)

![](./images/04.webp)

然后可以看到我们在指定路径输出了一个flag.txt

![](./images/05.webp)

看到PK就知道一眼zip，我们把它重名为1.zip，解压出来得到一个f2332.zip，然后解压出来又得到一个f2331.zip，一眼套娃zip题，改改之前红岩杯那个脚本就行了：

```
import zipfile
import os
for i in range(2330,1,-1):
    zfile=zipfile.ZipFile(f"./f{i}.zip","r")
    zfile.extractall(path=".")
    if i!=1000 or i !=2000 or i !=500 or i !=50:
        os.remove(f"f{i+1}.zip")
```

最后解压到f1.zip拿到flag

![](./images/06.webp)

对于这种持续解压的套娃题，建议不要在解压中停止，因为这样可能导致文件损坏压缩包没法继续解压，所以写脚本的时候千万不要解压一个删一个，最好保持文件夹里至少有两个压缩包同时存在，这样最新的那个寄了还能用上一个，或者直接用我这个脚本改改得了。

## 外星电波

附件是一个flag.zip压缩包，2.3mb，解压出来是一个flag.rar，也是2.3mb，但再解压就只剩下一个flag.txt了，只有1kb，显然这里面有问题，我试了常见的foremost，binwalk之类的啥也没分出来，只好把视线投向这个flag.txt了，里面只有一行：

```
UEsDBBQAAQAAAJWWe1X3LRmUOAAAACwAAAAHAAAAa2V5LnR4dC07SzAm0/65DjqdNiRlBKXO92+KgkCxomKGJLjsGcV7Fue2z4K1sKgxXqQAQJ7R+MbJWT8Zvan2UEsBAj8AFAABAAAAlZZ7VfctGZQ4AAAALAAAAAcAJAAAAAAAAAAgAAAAAAAAAGtleS50eHQKACAAAAAAAAEAGACLClJfTgLZAYsKUl9OAtkBnjjX+k0C2QFQSwUGAAAAAAEAAQBZAAAAXQAAAAAA
```

这个/还有+看起来眼熟的一批，用base64解码了一下，发现了PK，看来是zip，但直接解码会有一大堆奇奇怪怪的字符，显然格式有问题，最后求助于万能的ChatGPT，写了一个可以将base64解码后的数据以16进制保存的python脚本：

```
import base64

# 获取需要解码的base64字符串
base64_str = 'UEsDBBQAAQAAAJWWe1X3LRmUOAAAACwAAAAHAAAAa2V5LnR4dC07SzAm0/65DjqdNiRlBKXO92+KgkCxomKGJLjsGcV7Fue2z4K1sKgxXqQAQJ7R+MbJWT8Zvan2UEsBAj8AFAABAAAAlZZ7VfctGZQ4AAAALAAAAAcAJAAAAAAAAAAgAAAAAAAAAGtleS50eHQKACAAAAAAAAEAGACLClJfTgLZAYsKUl9OAtkBnjjX+k0C2QFQSwUGAAAAAAEAAQBZAAAAXQAAAAAA'

# 将base64字符串解码
decoded_data = base64.b64decode(base64_str)

# 将解码后的数据转换为16进制
hex_data = decoded_data.hex()

# 将转换后的16进制数据写入文件
with open('data.hex', 'w') as f:
    f.write(hex_data)
```

然后将那个data.hex里的16进制数据像之前菜狗杯的一样在010editor里新建一个文件，然后粘贴自16进制，最后保存并重命名为1.zip，这样就是一个正常的压缩包了，里面有一个key.txt，但有压缩包密码，而且还不是伪加密，当时爆破了很久也没爆破出来，赛后复现才知道不是用来爆破的，那个从rar到txt里消失的数据其实是被NTFS隐藏了。

这里要注意一下，只能用winrar解压那个flag.rar，否则会因为损失数据导致检测不出来被ntfs隐藏的文件，我就因为这个赛后复现浪费了很多时间。成功解压后我们使用ntfs神器ntfsstreamseditor即可找到那个flag.txt里消失的数据，原来是隐藏了一个wav文件：

![](./images/07.webp)

导出来之后稍微听一下就知道是SSTV，真的是太太太太常见了，这学期开始接触misc之后，比赛里至少遇到了五次sstv了，参考我之前菜狗杯的教程用虚拟声卡，或者电脑打开音频，手机放旁边用Robot36嗯听也可以，就是有点吵：

![](./images/08.webp)

```
passwd@hillstone
```

用这个密码解压那个压缩包即可拿到flag:

![](./images/09.webp)

## vigenere

```
#enc.py
import string

from secret import flag
from secret import encrypt

import random

dicts = string.ascii_lowercase +"{}"

key = (''.join([random.choice(dicts) for i in range(4)])) * 8

assert(len(flag) == 32)

assert(len(key) == 32)

cipher = encrypt(flag, key)

print(cipher)

# {mvjk}gbxyiutfchpm}ylm}a}amuxlmg
```

```
#table.tsv
  a b c d e f g h i j k l m n o p q r s t u v w x y z { }
a a b c d e f g h i j k l m n o p q r s t u v w x y z { }
b b c d e f g h i j k l m n o p q r s t u v w x y z { } a
c c d e f g h i j k l m n o p q r s t u v w x y z { } a b
d d e f g h i j k l m n o p q r s t u v w x y z { } a b c
e e f g h i j k l m n o p q r s t u v w x y z { } a b c d
f f g h i j k l m n o p q r s t u v w x y z { } a b c d e
g g h i j k l m n o p q r s t u v w x y z { } a b c d e f
h h i j k l m n o p q r s t u v w x y z { } a b c d e f g
i i j k l m n o p q r s t u v w x y z { } a b c d e f g h
j j k l m n o p q r s t u v w x y z { } a b c d e f g h i
k k l m n o p q r s t u v w x y z { } a b c d e f g h i j
l l m n o p q r s t u v w x y z { } a b c d e f g h i j k
m m n o p q r s t u v w x y z { } a b c d e f g h i j k l
n n o p q r s t u v w x y z { } a b c d e f g h i j k l m
o o p q r s t u v w x y z { } a b c d e f g h i j k l m n
p p q r s t u v w x y z { } a b c d e f g h i j k l m n o
q q r s t u v w x y z { } a b c d e f g h i j k l m n o p
r r s t u v w x y z { } a b c d e f g h i j k l m n o p q
s s t u v w x y z { } a b c d e f g h i j k l m n o p q r
t t u v w x y z { } a b c d e f g h i j k l m n o p q r s
u u v w x y z { } a b c d e f g h i j k l m n o p q r s t
v v w x y z { } a b c d e f g h i j k l m n o p q r s t u
w w x y z { } a b c d e f g h i j k l m n o p q r s t u v
x x y z { } a b c d e f g h i j k l m n o p q r s t u v w
y y z { } a b c d e f g h i j k l m n o p q r s t u v w x
z z { } a b c d e f g h i j k l m n o p q r s t u v w x y
{ { } a b c d e f g h i j k l m n o p q r s t u v w x y z
} } a b c d e f g h i j k l m n o p q r s t u v w x y z {
```

本人不太懂密码学，这个脚本来自时维嘉大佬

```
import random
import string
import itertools
dicts = string.ascii_lowercase +"{}"
print(dicts)
# key = (''.join([random.choice(dicts) for i in range(4)])) * 8
enc = '{mvjk}gbxyiutfchpm}ylm}a}amuxlmg'
for k in itertools.product(dicts,repeat=4):
    key = ''.join(k)
# print(key)
    numenc = [dicts.index(i) for i in enc]
    numkey = [dicts.index(i) for i in key]
    flag = ''
    for i in range(len(enc)):
# assert len(numenc) == len(numkey)
        ans = (numenc[i] - numkey[i % 4]) % 28
        flag += dicts[ans]
    if 'hsnctf' in flag:
        print(flag)
        break
#b'hsnctf{wecanalwaystrustvigenere}'
```

## 后记

六道web四道零解，还有一道到比赛最后才有一个人做出来，真的属实有点难绷，web我后面专门写个详细分析，有机会把那些题都研究研究。

不过训练营里发的那个MISC思维导图是真的好用，也算不虚此行了，而且那上面关于rar也写了ntfs，可惜当时我没放在心上

![](./images/10.webp)
