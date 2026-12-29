---
title: BUU—MISC刷题记录 | Blog of AyaN0
author: AyaN0
blog_name: Blog of AyaN0
blog_url: https://ayan0.top/
source_url: https://ayan0.top/blog/buu%E2%80%94misc%E5%88%B7%E9%A2%98%E8%AE%B0%E5%BD%95
published_at: '2024-12-20'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 浅浅记录一下BUU里感觉比较有价值的题目 解压后发现一个bin文件，第一次碰到不知道怎么处理，看了一下别的师傅的wp了解到一种新的工具：RouterPassView(用于破解宽带数据文件的密码)，题目没有提示Flag 那试试用户名
license: 版权归原作者所有
content_hash: sha256:f73b543330887406c6b811285166517413e6a4f86a3121627b9cb136c60b87c3
---

> **原文标题**：BUU—MISC刷题记录 | Blog of AyaN0
> **作者 / 博客**：AyaN0（[Blog of AyaN0](https://ayan0.top/)）
> **原文链接**：<https://ayan0.top/blog/buu%E2%80%94misc%E5%88%B7%E9%A2%98%E8%AE%B0%E5%BD%95>
> **发布日期**：2024-12-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

浅浅记录一下BUU里感觉比较有价值的题目

## 0荷兰宽带泄露

![image-20241207192240105](./images/01.webp)

解压后发现一个bin文件，第一次碰到不知道怎么处理，看了一下别的师傅的wp了解到一种新的工具：`RouterPassView`(用于破解宽带数据文件的密码)，题目没有提示Flag

那试试用户名

![image-20241207192618872](./images/02.webp)

![image-20241207192553975](./images/03.webp)

解压发现是`xls`文件,猜测是`xls`隐写

![image-20241207193031701](./images/04.webp)

![image-20241207193626760](./images/05.webp)

但是010一查发现有pk头,改后缀一查

![image-20241207194005524](./images/06.webp)

`flag{M9eVfi2Pcs#}`

## 1被劫持的神秘礼物

下载是一个流量文件，结合标题应该是流量劫持

![image-20241207194738383](./images/07.webp)

主要是HTTP流量，直接追踪流

![image-20241207194834914](./images/08.png)

用`captfencoder`MD5一下结束战斗

`flag{1d240aafe21a86afc11f38a45b541a49}`

## 2被偷走的文件1

![image-20241207195352502](./images/09.webp)

用`foremost`分离，解压需要密码，先确定流量中没有藏密码，再暴力破解

![image-20241207200247505](./images/10.webp)

`flag{6fe99a5d03fb01f833ec3caa80358fa3}`

## 3藏藏藏

![image-20241207200530486](./images/11.webp)

看到图片结合题目名，感觉图片隐写或者图片里包含文件

![image-20241207200653951](./images/12.webp)

顺利分离出一个压缩包，打开是一个docx文件，隐写无疑了

然而里面是一个二维码（扫兴啊），直接扫就出来了

![image-20241207201042011](./images/13.webp)

## 4佛系青年

![image-20241207201306534](./images/14.webp)

解压文档需要密码，有一张`png`是可以查看的，先010查一下

查完没有藏文件，那应该就是隐写了

结果没有发现隐写，感觉被骗了

看一眼压缩包，是伪加密（这里本来没看见的，后来仔细看才发现，也算学到一点分别伪加密的方法）

![image-20241207204245901](./images/15.webp)

改一下解压，文本里可以看到与佛论禅的加密，用一下随波逐流

![image-20241207204051135](./images/16.webp)

## 5刷新过的图片

附件是一张图片，提醒刷新，本来以为是什么操作，仔细想了以后是F5（刷新）隐写

把项目git clone之后发现jdk17环境下运行直接报错，换jdk11看看

![image-20241208164651743](./images/17.webp)

成功了，打开提取的文件发现有PK头

![image-20241208164742896](./images/18.png)

一开始尝试用复制粘贴的办法在010里重新新建一个文件，但是失败（报错需要分卷，猜测是复制粘贴的过程中有些字符无法被复制）

![image-20241208165127780](./images/19.webp)

那么直接改原文件后缀，压缩包是伪加密，手改或者随波逐流走一下结束

`flag{96efd0a2037d06f34199e921079778ee}`

## 6秘密文件

附件是流量，wireshark启动！

![image-20241208165407266](./images/20.webp)

foremost出一下，要密码，先尝试弱密码爆破

![image-20241208165707184](./images/21.webp)

`flag{d72e5a671aa50fa5f400e5d10eedeaa5}`

## 7你猜我是个啥

![image-20241208165810484](./images/22.webp)

看来是改了后缀，010先查查看

![image-20241208165945001](./images/23.webp)

演都不演了...

## 8鸡你太美

![image-20241208170109877](./images/24.webp)

盯完帧没有东西，看看副本，发现已经损坏

![image-20241208172403139](./images/25.webp)

用010一查是缺少文件头手动补上

![image-20241208171838407](./images/26.webp)

（这里-其实是_）

## 9神奇的二维码

附件是一张二维码，先扫扫看

![image-20241208194745048](./images/27.webp)

看来不在这里，用010查一下

![image-20241208194925593](./images/28.webp)

里面藏了文件，用 `binwalk`分离（foremost会分不出来）

分出来四个包，分别解压

![image-20241208195041436](./images/29.webp)

其中一个包解压是一张jpg和一个压缩包（内含一个同名jpg），有两种想法，一种是压缩可读图片为压缩包明文攻击（`crc`校验值相同），另一种就是暴力拆包

先暴力拆包，结果显示不给拆

![image-20241208205419372](./images/30.webp)

> [!NOTE]
>
> 以下为对题目考察的不是明文攻击的验证，可以跳过

![image-20241208200829953](./images/31.webp)

初步看一下大小是一样的，那么直接查`crc`值

这里我们用ubuntu查，使用`crc32`命令

```bash
sudo apt install libarchive-zip-perl
crc32 flag.jpg
```

![image-20241208202527536](./images/32.webp)

结合压缩包的crc`24A345DA`，得出不是明文攻击

还是看看其他几个解压出来的东西吧

![image-20241208203221291](./images/33.webp)

![image-20241208203324389](./images/34.webp)

到目前为止没有什么用处，看看另一个加密的音频文件和docx文件

![image-20241208203515033](./images/35.png)

这么长的base64还是要忍不住想是不是base64和图像之间的转换的，但是区区8k字符加上还有一个没有解压的包直接让我打消这个念头了，直接`basecrack`伺候

```bash
python3 basecrack.py -m -f flag.txt
```

![image-20241208204133481](./images/36.webp)

解压之后，用Audacity看一下，一眼摩斯

![image-20241208204450830](./images/37.webp)

水平有限，还是手敲罢

```
11 111 010 000 0 00 000 0001 0 010 1011 0001 0 010 1011 0 01 000 1011
```

![image-20241208204944858](./images/38.webp)

大写不对，换个小写

鉴定为图片纯纯的诈骗（恼

## 10梅花香自苦寒来

附件是一张`png`，没有其他明显的提示，看一眼属性

![image-20241209152723027](./images/39.webp)

要画图，那么应该藏了坐标，010查一下

![image-20241209152821648](./images/40.png)

可以看到文件尾藏了一种数据，接下来有两种方法

> 随波逐流

将文件拖入会自动提取并且解码，再用其内置的坐标画图最终得到一张反色的二维码

![image-20241209153156877](./images/41.webp)

这个时候用`stegsolve`反色再扫就出来了

> 脚本画图

选首尾位置复制到记事本，复制到厨子再hex解码，得到一串坐标

![image-20241209154148273](./images/42.png)

贴到txt里，接下来就是画图，参考了别的师傅的wp,有两种做法

​ `*gnuplot*`绘图

贴个脚本先

```
with open('flag.txt', 'r') as res:  # 坐标格式文件比如(7,7)
    re = res.read()
    res.close()

with open('output.txt', 'w') as gnup:   # 将转换后的坐标写入gnuplotTxt.txt
    re = re.split()
    tem = ''
    for i in range(0, len(re)):
        tem = re[i]
        tem = tem.lstrip('(')
        tem = tem.rstrip(')')
        for j in range(0, len(tem)):
            if tem[j] == ',':
                tem = tem[:j] + ' ' + tem[j+1:]
        gnup.write(tem + '\n')
    gnup.close()
```

得到去括号，去逗号的坐标值

![image-20241209155236795](./images/43.webp)

贴一下ubuntu下的下载和使用方法

```bash
sudo apt-get install gnuplot-x11
gnuplot
plot "output.txt"
```

![image-20241209155627592](./images/44.png)

可以扫出来

​ *matplotlib*绘图

把原文本去括号，用脚本跑

```
import matplotlib.pyplot as plt
import numpy as np
with open('flag.txt', 'r') as res:
    re = res.read()
    res.close()

with open('output.txt', 'w') as gnup:  # 将转换后的坐标写入gnuplotTxt.txt
    re = re.split()
    tem = ''
    for i in range(0, len(re)):
        tem = re[i]
        tem = tem.lstrip('(')
        tem = tem.rstrip(')')
        gnup.write(tem + '\n')
    gnup.close()
x, y = np.loadtxt('output.txt', delimiter=',', unpack=True)
plt.plot(x, y, '.')
plt.show()
```

![image-20241209162242387](./images/45.webp)
