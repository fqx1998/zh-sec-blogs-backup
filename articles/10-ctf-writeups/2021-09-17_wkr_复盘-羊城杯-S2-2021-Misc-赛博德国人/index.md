---
title: 复盘 羊城杯 S2 2021 Misc 赛博德国人
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/581.html
published_at: '2021-09-17'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- ftp流量
- 恩格尼密码机
- 流量分析
summary: 题目评价 这题比赛的时候，一直卡在解密码机的那步，各种参数试来试去都不对。 如果不是很了解恩格尼密码机的话，根本没有做出来的可能。 一是密码机的变种版本太多，二是各个参数的用途并不清楚，这两个原因直接导致了出不来的时候无法怀疑是版本问题还是参…
license: 版权归原作者所有
content_hash: sha256:6cea3941ea60fe3e4b6ea06e43e6c24c08aa444118cc0ab5abdebc3cfe43e7cb
---

> **原文标题**：复盘 羊城杯 S2 2021 Misc 赛博德国人
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/581.html>
> **发布日期**：2021-09-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 题目评价

> 这题比赛的时候，一直卡在解密码机的那步，各种参数试来试去都不对。
> 如果不是很了解恩格尼密码机的话，根本没有做出来的可能。
> 一是密码机的变种版本太多，二是各个参数的用途并不清楚，这两个原因直接导致了出不来的时候无法怀疑是版本问题还是参数问题；另一方面，解出来的明文是没有空格的德文，但是德文和英文在书写方式上（基于`a-z`的书写）并没有区别，如果本身不会德语的话，基本上解出来了也不知道解对了。
> 所以出题人过来挨打。

## WriteUp

打开题目压缩包，注意一下压缩包注释。

![file](./images/01.webp)

解压后，wireshark打开，过一眼后感觉ftp的相关数据很多，应该是ftp流量，所以配一个`ftp || ftp-data`过滤器。

![file](./images/02.webp)

直接看出ftp的账号和密码：`root`、`d279186428a75016b17e4df5ea43d080`。

接着发现只有两个文件传输，都是上传。

![file](./images/03.webp)

![file](./images/04.webp)

第一个pdf追一下tcp流，改成`原始数据`，然后另存为`GWHT_codebook.pdf`。

![file](./images/05.webp)

第二个txt直接复制明文就完事。

```
0911 = 1tle = 1tl = 350 = RZS NAJ =
nkfgp roqad boprv yrdhy zwamf qsrhb owqvt jzotr ffcjq snpqh kpwzm fprru gufez xsuws aohyw xbreu pifbz kagxj blbha jzixj zrasn zxkay lpaza ejwou itcip dfdgp rbjnv xuqzq qhtya xwwik wyybx kdgrc slrkj pgjay aidwa jeszp pbqat njojg jrplb kkhot joqpg vwecj soabm aupsr fenug ybxmr jloch kmjgc tznxl tnrqx pbeph fwymn gpoor pjkkb plkwb kxzeq quorp ipuvs utyae qyzgp mqnai iysse gzsht tsrmv crrkr opuxj tqshv ypdrw rvnzt cstlj
```

![file](./images/06.webp)

打开pdf发现要密码，用刚才的ftp密码`d279186428a75016b17e4df5ea43d080`成功打开。

![file](./images/07.webp)

关键词`Tag Walzenlage Ringstellung Steckerverbindungen Kenngruppen`搜索发现前两个结果都是wiki，且和恩格尼密码机有关，那大概这个文件就是密码机的密码本了。

![file](./images/08.webp)

然后就是找工具进行解密了，我用的是`py-enigma`库，因为找了半天就它给的例子和题目最像。

[User’s guide — Py-Enigma 0.1 documentation](https://py-enigma.readthedocs.io/en/latest/guide.html)

![file](./images/09.webp)

跟着`py-enigma`库的例子，首先，`RZS`是初始位置，`NAJ`是密钥，或者可以理解为公钥，用于解密。

![file](./images/10.webp)

接着密文中的前五位`nkfgp`，取三位作为特征码，`nkf`、`kfg`、`fgp`，在密码本中搜索，发现10号的码表存在`fgp`这个特征码。（比赛的时候这一步就开始错了，因为密码本右上角写着`SEPTEMBER 2021`，然后`TAG`是德文里`日`的意思，所以想当然地以为应该用11号的码表，然后又没仔细看这个库的例子，以为前五位也是需要解密的密文）

![file](./images/11.webp)

![file](./images/12.webp)

![file](./images/13.webp)

然后看一下上面的初始位置和公钥咋用。

![file](./images/14.webp)

大致就是设置一下初始位置，然后加密（实际上恩格尼密码机的加密和解码算法是一样的，就像RC4一样）一下公钥得到私钥，接着将初始位置设置成私钥，就可以用来解密密文得到明文了。

所以这个时候就可以编写脚本进行解密了。

```python
from enigma.machine import EnigmaMachine
# 初始化密码机
machine = EnigmaMachine.from_key_sheet(
    rotors='II III I',
    reflector='B',
    ring_settings='5 21 25',
    plugboard_settings='AT BV CF EN GY HO IW LU MZ QX'
)
# 解密
initPosition = 'RZS'
publicKey = 'NAJ'
ciphertext = 'roqad boprv yrdhy zwamf qsrhb owqvt jzotr ffcjq snpqh kpwzm fprru gufez xsuws aohyw xbreu pifbz kagxj blbha jzixj zrasn zxkay lpaza ejwou itcip dfdgp rbjnv xuqzq qhtya xwwik wyybx kdgrc slrkj pgjay aidwa jeszp pbqat njojg jrplb kkhot joqpg vwecj soabm aupsr fenug ybxmr jloch kmjgc tznxl tnrqx pbeph fwymn gpoor pjkkb plkwb kxzeq quorp ipuvs utyae qyzgp mqnai iysse gzsht tsrmv crrkr opuxj tqshv ypdrw rvnzt cstlj'
ciphertext = ciphertext.replace(' ', '')  # py-enigma库不支持带空格的明文和密文
machine.set_display(initPosition)  # 设置初始位置 RZS
privateKey = machine.process_text(publicKey)  # 解密公钥 NAJ，获得私钥 PKS
print(privateKey)
machine.set_display(privateKey)  # 使用私钥 PKS 作为正式解密的初始值
plaintext = machine.process_text(ciphertext)
import textwrap
print(textwrap.fill(plaintext.lower(), 5).replace('\n', ' '))  # 解密后和格式处理
```

得到明文`viers ieben fuenf siebe nvier achtf uenfv iersi ebenb ertad reise chsse chszw eidre ineun dreis echsd reisi ebend reizw eidre inull dreif uenfs echss echss echsf uenfd reisi ebend reifu enfdr eisie bendr eineu ndrei fuenf sechs sechs dreie insdr einul ldrei vierd reiac htdre ifuen fdrei siebe ndrei einss echsd reise chsse chsdr eivie rsech sdrei sechs sechs sechs zweid reisi ebend reinu lldre idrei siebe ndora`。

> 但是讲真，如果不会德语的话，这时候真的会觉得自己解对了吗？

然后根据德语中的`0-9a-f`的单词进行替换，即可得到十六进制文本`475748547b36623936373230356665373537393566313034383537316366346366623730337d`，解一下得到flag。

```python
plaintext = plaintext.lower().replace('null', '0')\
    .replace('eins', '1')\
    .replace('zwei', '2')\
    .replace('drei', '3')\
    .replace('vier', '4')\
    .replace('fuenf', '5')\
    .replace('sechs', '6')\
    .replace('sieben', '7')\
    .replace('acht', '8')\
    .replace('neun', '9')\
    .replace('anton', 'a')\
    .replace('berta', 'b')\
    .replace('caesar', 'c')\
    .replace('dora', 'd')\
    .replace('emil', 'e')\
    .replace('friedrich', 'f')
print(plaintext)
print(bytes.fromhex(plaintext).decode())
```

> `GWHT{6b967205fe75795f1048571cf4cfb703}`

## 题外话

在研究官方wp的时候，顺带写了个加密的脚本，可以加深理解。

```python
from enigma.machine import EnigmaMachine
import textwrap
# 初始化密码机
machine = EnigmaMachine.from_key_sheet(
    rotors='II III I',
    reflector='B',
    ring_settings='5 21 25',
    plugboard_settings='AT BV CF EN GY HO IW LU MZ QX'
)
# 加密
initPosition = 'RZS'
privateKey = 'PKS'
plaintext = 'vier sieben fuenf sieben vier acht fuenf vier sieben berta drei sechs sechs zwei drei neun drei sechs drei sieben drei zwei drei null drei fuenf sechs sechs sechs fuenf drei sieben drei fuenf drei sieben drei neun drei fuenf sechs sechs drei eins drei null drei vier drei acht drei fuenf drei sieben drei eins sechs drei sechs sechs drei vier sechs drei sechs sechs sechs zwei drei sieben drei null drei drei sieben dora'
plaintext = plaintext.replace(' ', '')  # py-enigma库不支持带空格的明文和密文
machine.set_display(initPosition)  # 设置初始位置 RZS
publicKey = machine.process_text(privateKey)  # 加密私钥 PKS，获得公钥 NAJ
print(publicKey)
machine.set_display(privateKey)  # 使用私钥 PKS 作为正式加密的初始值
ciphertext = machine.process_text(plaintext)
print(textwrap.fill(ciphertext.lower(), 5).replace('\n', ' '))  # 加密后和格式处理
# 解密
initPosition = 'RZS'
publicKey = 'NAJ'
ciphertext = 'roqad boprv yrdhy zwamf qsrhb owqvt jzotr ffcjq snpqh kpwzm fprru gufez xsuws aohyw xbreu pifbz kagxj blbha jzixj zrasn zxkay lpaza ejwou itcip dfdgp rbjnv xuqzq qhtya xwwik wyybx kdgrc slrkj pgjay aidwa jeszp pbqat njojg jrplb kkhot joqpg vwecj soabm aupsr fenug ybxmr jloch kmjgc tznxl tnrqx pbeph fwymn gpoor pjkkb plkwb kxzeq quorp ipuvs utyae qyzgp mqnai iysse gzsht tsrmv crrkr opuxj tqshv ypdrw rvnzt cstlj'
ciphertext = ciphertext.replace(' ', '')  # py-enigma库不支持带空格的明文和密文
machine.set_display(initPosition)  # 设置初始位置 RZS
privateKey = machine.process_text(publicKey)  # 解密公钥 NAJ，获得私钥 PKS
print(privateKey)
machine.set_display(privateKey)  # 使用私钥 PKS 作为正式解密的初始值
plaintext = machine.process_text(ciphertext)
print(textwrap.fill(plaintext.lower(), 5).replace('\n', ' '))  # 解密后和格式处理
# 本题后续步骤
plaintext = plaintext.lower().replace('null', '0')\
    .replace('eins', '1')\
    .replace('zwei', '2')\
    .replace('drei', '3')\
    .replace('vier', '4')\
    .replace('fuenf', '5')\
    .replace('sechs', '6')\
    .replace('sieben', '7')\
    .replace('acht', '8')\
    .replace('neun', '9')\
    .replace('anton', 'a')\
    .replace('berta', 'b')\
    .replace('caesar', 'c')\
    .replace('dora', 'd')\
    .replace('emil', 'e')\
    .replace('friedrich', 'f')
print(plaintext)
print(bytes.fromhex(plaintext).decode())
```

---

The End
