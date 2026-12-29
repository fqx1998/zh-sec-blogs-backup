---
title: 2024 长城杯 初赛/半决赛 Writeup
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/2024-ccb-qual-wp
published_at: '2024-04-24'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- 技术
- 题解
summary: 天津三日游！
license: 版权归原作者所有
content_hash: sha256:ada1e805953478c30fe5437f1b553d39eb126acf39c68d4328fc3bbf7d10ed63
---

> **原文标题**：2024 长城杯 初赛/半决赛 Writeup
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/2024-ccb-qual-wp>
> **发布日期**：2024-04-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Update.5.17

### 初赛

#### simple_pcap

题面提示了DES加密。

流量包里找到zip文件伪加密。得到1.txt和key`66666666`

1.txt中每行有base64，联想到base64末尾隐写，最后得到`nHOxX0AYo+76stY4WDD0WijoqCL8jQX2BgwpgI45yow=` 。

des解密后有`flag{2_Hell0_ctf_world_2}`。

#### crypto

忘记名字的一个题。

```python
ciphertext = ''
for each in flag:
for i in range(0,len(key)/2):
temp = (ord(key[i*2]) * ord(each) + ord(key[i*2+1])) % 251
ciphertext += '%02x' % temp
```

看着复杂实际上只用了最后两位。由于`fl` 已知可以爆破出key。

```python
for x in range(256):
	for y in range(256):
		if (ord("f")*x + y) % 251 == int("cb",16) and (ord("l") * x + y) % 251 == int("20",16):
		print(x, y)
```

复原flag

```python
x = 97
y = 98
for i in range(0,len(c),2):
print(chr((int(c[i:i+2],16) - y) % 251 * pow(x, -1, 251) % 251), end='')
```

`flag{4ffin3_ciph3r_1s_easy!}`

### 半决赛

半决赛去天津玩了一趟。~~看了天津之眼，海河大桥、津湾广场~~好像没啥关系（小声

比赛是上午AWD下午渗透的模式。

#### AWD

也是我第一次打AWD类型的比赛。总结一下操作就是

1. 找洞，找利用方法，然后写利用脚本。
2. 修复，上log，记录可能出现的下一层洞，及时准备修复。
3. 每轮跑一遍利用脚本。

突然发现半决赛没什么可以写的，那就不写了吧（误

~~才不是因为找不到赛后Writeup呢~~
