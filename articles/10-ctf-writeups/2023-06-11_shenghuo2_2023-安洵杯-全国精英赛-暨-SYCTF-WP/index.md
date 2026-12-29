---
title: 2023 安洵杯 全国精英赛 暨 SYCTF WP
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/2023-%E5%AE%89%E6%B4%B5%E6%9D%AF-%E5%85%A8%E5%9B%BD%E7%B2%BE%E8%8B%B1%E8%B5%9B-%E6%9A%A8-syctf-wp
published_at: '2023-06-11'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- wp
- Misc
summary: P.S. 看完数独就看着二进制 看麻了 misc手坐大牢，还做了web1和cry1，等后面再补
license: 版权归原作者所有
content_hash: sha256:0c7dfd3e381366ff64829e962c2627aea277c85e262c711f9e4ca470129a5f1a
---

> **原文标题**：2023 安洵杯 全国精英赛 暨 SYCTF WP
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/2023-%E5%AE%89%E6%B4%B5%E6%9D%AF-%E5%85%A8%E5%9B%BD%E7%B2%BE%E8%8B%B1%E8%B5%9B-%E6%9A%A8-syctf-wp>
> **发布日期**：2023-06-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-06-11，文中内容可能已过时。

P.S.

> 看完数独就看着二进制 看麻了
>
> misc手坐大牢，还做了web1和cry1，等后面再补

### 烦人的压缩包

先爆破，密码是645321

在love.jpg文件尾发现zip

解压显示crc错误

修enum COMPTYPE deCompression和frCompression

改store为deflate (0->8)

解压即可

然后解Ook!得到flag

```
我测，你居然解出了这个压缩包
作为奖励，flag就给你吧

SYC{Yxx_Say_Thank3Q_v3ry_much}

还有，yxx说太谢谢你啦！
```

### easy_sudoku

用sage解数独即可

```
from pwn import *
# context.log_level=('debug')
p = remote('47.108.165.60','30460')

def get_score():
    p.recvuntil('Please input:')
    p.sendline('1')
    p.recvuntil('Please select the level:')
    p.sendline('5')
    p.recvuntil('start\n',drop=True)
    x = p.recvuntil('now')
    print(x.decode().replace('\n','').replace('-','').replace('now',''))
    B = matrix(ZZ,9, [int(i) for i in su])
    # B
    res = sudoku(B)
    print(str(res).replace('[','').replace(']','').replace(' ',''))
    p.sendlineafter('give me you solve:\n',str(res).replace('[','').replace(']','').replace(' ',''))

for i in range(24):
	get_score()
p.interactive()
```

也可以难度选120分

会给全是0的数独

```
123456789
789123456
456789123
312845697
697312845
845697312
231564978
978231564
564978231
```

传这个即可

### speedrun_sudoku

**二血**

一边nc，另一半解出完整的路径复制即可

不知道为什么我的pwntools收不到数据，只能半手工了

```
# sage

su = input("input> ")

for i in range(12):
    su += input()

su= su.replace('\n','').replace('-','').replace('|','').replace(' ','')
B = matrix(ZZ,9, [int(i) for i in su])

res = sudoku(B)
res = str(res).replace('[','').replace(']','').replace(' ','')
# print(res)
res = res.split()
# res
path = []
for i1,r in enumerate(res):

    if i1 == len(res)-1:
        for i,v in enumerate(r):
            path.append( v + "d")
            if i == len(r)-1:
                path = path[:-1]
                path.append( v)
    elif i1 %2 == 0:

        for i,v in enumerate(r):
            path.append( v + "d")
            if i == len(r)-1:
                path = path[:-1]
                path.append( v + "s")
    else:
        r=r[::-1]
        for i,v in enumerate(r):
            path.append( v + "a")
            if i == len(r)-1:
                path = path[:-1]
                path.append( v + "s")

# print(path)

for i in path:
    print(i,end='')
```

![image-20230610221511085](./images/01.webp)

### cancellation

![image-20230610213203645](./images/02.webp)

![image-20230610213214128](./images/03.webp)

mkv文件，用mkvtoolnix处理一下

![image-20230610213304929](./images/04.webp)

可以看到有两个PCM

分别导出，可以听出来是sstv

用RXSSTV转成图片看一下

分别是

![image-20230610214003525](./images/05.webp)

![image-20230610214103394](./images/06.webp)

可以看出来有二维码的那张图的背景是下面这张图，图片异或肯定是不行

联想noise这个名字，应该是通过一定的方法去给这个noise去掉

经测试不是diff，是在1的值大于2的时候，相减

先把提取出来的mkv用ffmpeg转成wav，用scipy处理方便

```
ffmpeg -i "noise.mka" 1.wav
ffmpeg -i "noise (1).mka" 2.wav
```

然后让ai写个脚本

```
import scipy.io.wavfile as wav

# 读取wav文件
wav1 = wav.read('1.wav')
wav2 = wav.read('2.wav')
result = wav1

# 相减
for i in range(len(wav1[1])):
    if wav1[1][i] > wav2[1][i]:

        result[i] = wav1[1][i] - wav2[1][i]

# 生成wav文件
wav.write('result.wav', wav1[0], result)
```

![image-20230610220644201](./images/07.webp)

扫码得到的base64，转成png即可

![image-20230610220716502](./images/08.webp)

```
SYC{1_L0V3_5P4C3_7R4V3L}
```
