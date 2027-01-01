---
title: Backdoor CTF 2013 电子取证 150
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/03/Backdoor-CTF-2013-forensics150
published_at: '2016-08-03'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- backdoor ctf 2013
- ctf
- forensics
- misc
- 电子取证
summary: '#0X00-题目0X00 题目 H4x0r决定给他的城堡添加一个额外的先进安全身份检验层。他的访问密钥是一个二维码且是唯一的，并一直放在他的钱包里。然而不幸，当他离开他的城堡护城河时一不小心把二维码弄到了河里，二维码被弄湿损毁了。现在他不能回到自己的城堡，迫切需要一个黑客帮助，他在
  craigslist [http:/...'
license: 版权归原作者所有
content_hash: sha256:5c5ec99e52da63805fdbfc9db3b1ca3e9facae5ed2b01af34104a5856c4182e5
---

> **原文标题**：Backdoor CTF 2013 电子取证 150
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/03/Backdoor-CTF-2013-forensics150>
> **发布日期**：2016-08-03 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

> H4x0r决定给他的城堡添加一个额外的先进安全身份检验层。他的访问密钥是一个二维码且是唯一的，并一直放在他的钱包里。然而不幸，当他离开他的城堡护城河时一不小心把二维码弄到了河里，二维码被弄湿损毁了。现在他不能回到自己的城堡，迫切需要一个黑客帮助，他在[craigslist](http://singapore.craigslist.com.sg/)网站发布了求助，描述了情况，这是你露一手的绝佳机会。
>
> 这是损毁的二维码

![Backdoor-CTF-2013-Forensics-150-wet_QR.png](https://www.hackfun.org/usr/uploads/2016/08/2128424996.png)

> flag是隐藏在二维码里密码的最后13个字符的MD5值。

## 0x01 解题

使用PS打开二维码，调整图片色阶，使图片大致恢复原样，从图中大致可以推出图片做了蒙版处理。

![二维码调整色阶.jpg](https://www.hackfun.org/usr/uploads/2016/08/3486161462.jpg)

所以我们调整图像的阈值，使蒙版处理效果失效，让图像恢复正常。

![二位码调整阈值.jpg](https://www.hackfun.org/usr/uploads/2016/08/1543716028.jpg)

根据上图和二维码一般格式中可推出二维码中间以下部分可能做了反相处理，所以我们将图像中间一下部分再做一次反相让图像恢复原样。

![二维码调整反相.jpg](https://www.hackfun.org/usr/uploads/2016/08/3807017392.jpg)

使用PS修复二维码的文章可以参考：[如何用PS修复一张模糊的二维码？](http://www.zhihu.com/question/22387101)

尝试着[解码](http://jiema.wwei.cn/)，解码结果：

![二维码解码结果.jpg](https://www.hackfun.org/usr/uploads/2016/08/2807078705.jpg)

计算出MD5值

```shell
root@kali:~# echo sdslabs.co.in | md5sumb149a901f5ca408a81fe8f36f7c717f6  -root@kali:~# echo -n sdslabs.co.in | md5sum5d75674e66e0b3d57c31efe75099408e  -
```
