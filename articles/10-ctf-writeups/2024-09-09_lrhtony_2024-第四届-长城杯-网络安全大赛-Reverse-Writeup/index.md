---
title: 2024 第四届“长城杯”网络安全大赛 Reverse Writeup
author: lrhtony
blog_name: lrhtony 的小站
blog_url: https://lrhtony.cn/
source_url: https://lrhtony.cn/2024/09/09/2024ccb
published_at: '2024-09-09'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
summary: lrhtony的小站，记录一些技术和生活
license: 版权归原作者所有
content_hash: sha256:6cc57d41da61eb61f39e1f18e95d2a58d28dff924d7ebf1bd965bdba8360609c
---

> **原文标题**：2024 第四届“长城杯”网络安全大赛 Reverse Writeup
> **作者 / 博客**：lrhtony（[lrhtony 的小站](https://lrhtony.cn/)）
> **原文链接**：<https://lrhtony.cn/2024/09/09/2024ccb>
> **发布日期**：2024-09-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![2024 第四届“长城杯”网络安全大赛 Reverse Writeup](./images/01.webp)

2024年09月09日
403 字
大概 2 分钟

> 封面：[X@篤見唯子](https://x.com/1093yuiko)

虽然比赛时间短，但至少不用像羊城杯一样熬夜

## Reverse

### easyre

根据反编译代码结合动调后发现只是简单的异或，但只能得到部分flag，后来发现在比较的数据下面有更全的加密后数据，提取出来解密可得

```python
data = '0d774a04070301575303555405574F4B5100564C4E540102191B00570549140A04030D5F05051D1C060D0A54'

last = 50
for i in range(43, -1, -1):
    char = int(data[i * 2:i * 2 + 2], 16) ^ last
    print(chr(char), end='')
    last = char
# flag{fcf94739-da66-467c-a77f-b50d12a67437}
```

### tmaze

动态调试发现迷宫存在内存中，利用地址跳转来走迷宫。经分析后发现和之前[数字中国创新大赛半决赛的 HardTree](https://lrhtony.cn/2024/05/21/2024DigitalChina/) 大同小异，直接把之前的脚本改改就能用了。

首先开启动调后将迷宫所在的内存使用脚本dump出来

```c
auto i,fp;
fp = fopen("E:\\a\\ctf\\ccb\\re\\tmaze_16A051A0000_16A051B3000.dmp","wb");
for (i = 0x16A051A0000; i <= 0x16A051B3000; i++)
     fputc(Byte(i),fp);
```

然后走迷宫

```python
base_addr = 0x16A051A0000
start_addr = 0x16A051B1480 - base_addr
end_addr = 0x16A051B1840 - base_addr

dump_file = open('tmaze_16A051A0000_16A051B3000.dmp', 'rb')
file = dump_file.read()

def bytes_to_addr(byte_str):
    num = 0
    for ch in byte_str[::-1]:
        num *= 256
        num += ch
    return num

have_node = []
node_path = []

def read_node(node):
    if node not in have_node:
        if node == end_addr:
            print(''.join(node_path))
            exit()
        have_node.append(node)
        # print(node)
        x_node = bytes_to_addr(file[node:node + 8]) - base_addr
        y_node = bytes_to_addr(file[node + 8:node + 16]) - base_addr
        z_node = bytes_to_addr(file[node + 16:node + 24]) - base_addr
        if x_node > 0 and file[node+24] == 0:
            node_path.append('x')
            read_node(x_node)
            node_path.pop()
        if y_node > 0 and file[node+25] == 0:
            node_path.append('y')
            read_node(y_node)
            node_path.pop()
        if z_node > 0 and file[node+26] == 0:
            node_path.append('z')
            read_node(z_node)
            node_path.pop()
        have_node.pop()

read_node(start_addr)
# yzyzyzyzyyzxzyyyzxzyzxxxzxzyyyyyyyyzxzxzyy
```

![屏幕截图 2024-09-08 132524](./images/02.webp)

得到`flag{4bb5dac3-c578-66a2-d97a-664be7965820}`

脚本真的就只加了个节点而已（
