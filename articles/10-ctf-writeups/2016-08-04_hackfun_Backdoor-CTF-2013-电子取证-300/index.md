---
title: Backdoor CTF 2013 电子取证 300
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/04/Backdoor-CTF-2013-forensics-300
published_at: '2016-08-04'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- backdoor ctf 2013
- ctf
- forensics
- misc
- 电子取证
summary: '#0X00-题目0X00 题目 H4x0r知道现在简单的文本认证在现今时代被破解根本不是事儿，如今语音认证可谓是风靡一时。因此，他决定也让他的城堡来个语音认证，可惜他不太懂这方面，现在有一个音频文件，他自己似乎无法破译，现在他需要你的帮助，你可以在
  这里 [https://github.com/ctfs/write-u...'
license: 版权归原作者所有
content_hash: sha256:14d6cd85ca9a3bccce8589e62f3fb1340049691b92897b25d7a83c99867214b1
---

> **原文标题**：Backdoor CTF 2013 电子取证 300
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/04/Backdoor-CTF-2013-forensics-300>
> **发布日期**：2016-08-04 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

> H4x0r知道现在简单的文本认证在现今时代被破解根本不是事儿，如今语音认证可谓是风靡一时。因此，他决定也让他的城堡来个语音认证，可惜他不太懂这方面，现在有一个音频文件，他自己似乎无法破译，现在他需要你的帮助，你可以在[这里](https://github.com/ctfs/write-ups-2013/blob/master/backdoorctf-2013/forensic/300/siri_audio.zip)下载这份音频文件。
>
> 找到隐藏的密码，flag就是密码的MD5值。

## 0x01 解题

下载压缩文件之后，解压，使用[Audacity](https://audacity.en.softonic.com/download)打开wav格式的音频文件。

![Backdoor-CTF-2013-Forensics-300_siri_audio.jpg](https://www.hackfun.org/usr/uploads/2016/08/2383784936.jpg)

打开之后播放几次没有听出什么异常，然后分析一波，既然是基于提示是语音认证，那么解题方向应该不是数字隐藏，然后试着改变音频轨道和效果，分析音频频谱，也没有发现什么，之后观察音频波形，发现波形很有规律。

![Backdoor-CTF-2013-Forensics-300_siri_audio_2.jpg](https://www.hackfun.org/usr/uploads/2016/08/1890767856.jpg)

整个音频波形只有两种，且每8个波形为一个周期，突然想起二进制0，1，最后发现当

![Backdoor-CTF-2013-Forensics_1.jpg](https://www.hackfun.org/usr/uploads/2016/08/3554317349.jpg)

波形先下后上为0

![Backdoor-CTF-2013-Forensics_2.jpg](https://www.hackfun.org/usr/uploads/2016/08/2210796757.jpg)

波形先上后下为1时解出的二进制串为`011000100110000101101011011001000110111101110010`，将二进制串转ACSII在线[在线转换](http://www.binaryhexconverter.com/binary-to-ascii-text-converter)之后为：`bakdor`

计算出MD5值

```shell
root@kali:~# echo -n bakdor | md5sum /* 选项-n表示输出文字后不换行*/e1b64df17443b51e3007fd3d5370dca1  -
```

所以flag为`e1b64df17443b51e3007fd3d5370dca1`。
