---
title: '[实验室日题][20201202][Misc]pyc WriteUp'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/dayattack/412.html
published_at: '2020-12-02'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- pyc反编译
- WriteUp
- 日题
summary: WriteUp 打开题目附件，解压得到一张图片，右键发现Bandizip直接显示有个压缩包在文件尾，于是打开，发现压缩包有密码，注释为WU9VU0hPVUpJVVhJTkc=，Base64解码后得到压缩包密码YOUSHOUJIUXING，解压得到1.jpg和2.png。
  2.png的图像内容有提示key在图像下面…
license: 版权归原作者所有
content_hash: sha256:47b0769cb1ea7d7cbc8e39544c2840a279ba9b325fdcbdc1eae8837e7cc82aa0
---

> **原文标题**：[实验室日题][20201202][Misc]pyc WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/dayattack/412.html>
> **发布日期**：2020-12-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## WriteUp

打开题目附件，解压得到一张图片，右键发现`Bandizip`直接显示有个压缩包在文件尾，于是打开，发现压缩包有密码，注释为`WU9VU0hPVUpJVVhJTkc=`，`Base64`解码后得到压缩包密码`YOUSHOUJIUXING`，解压得到`1.jpg`和`2.png`。

`2.png`的图像内容有提示key在图像下面，那么改一下高度得到key为`150678`。

`1.jpg`拖到`010`，发现`jpg`模板文件尾后还有数据，直接提到另一个新建文件里，发现开头16字节都是`0x00`，猜测应该是无用数据，直接删掉，然后开头四字节为`61 0D 0D 0A`，感觉比较像`pyc`的文件头魔数，并且后续内容页出现了`py`字样，应该是`pyc`没错。

直接`uncompyle6`反编译，失败了，猜测可能是`py3.9`版本的，因为`uncompyle6`还不支持`3.9`版本反编译。

计算魔数`0Dh*100h+61h=0D61h=3425d`，查表发现`3425`确实是`3.9.0beta5`之后的`3.9`分支版本的魔数，那么`uncompyle6`确实没法反编译。

使用在线反编译工具[python反编译 - 在线工具](https://tool.lu/pyc/ "python反编译 - 在线工具")反编译，得到如下代码：

```python
inn = input('key please\n')
c = 'flag'
b = 56021
a = 94657
d = a * b
if int(inn) == a + b:
    print('Xr4Sb0X5HKDjlM@tyTBrYchiDHD3gIIjUyc3XGCrticD7kjPoWXXm^ZaQU1BBC!u87xXo07T4JKvV^ZRTrOQRunj$4M02av@rmd\n          F*L*A*G\n******************************\n*ZmxhZ3tueW51X2', '', **('end',))
    print('NjY3R0dGZmZn0=*\n******************************\n\n6TEBx*PUAT@jiPdH9W$Kn2mSdRK8Q0UIT1uJNT9w8dR7#sepzoRNtxr0q#dfX3$qr$uN^nqQBq7D9X^rtT8hFaIk#rcXk&xntVS')
```

尝试运行发现`print`语句报错，所以应当是在线反编译工具对`3.9`版本的兼容性也还不太行。

于是观察代码猜测出题者意图，发现`ZmxhZ3tueW51X2`和`NjY3R0dGZmZn0=`应当是最后输出的有用数据，尝试`Base64`解码得到flag。

实际上这题出题者意图是直接运行`pyc`文件，输入正确的`key`以得到flag，但是奈何版本问题不好跑成功...

## flag

> `flag{nynu_ccctttfff}`
