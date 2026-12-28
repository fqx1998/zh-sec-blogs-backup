---
title: '# Asm_re'
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/CTF/Reverse/ciscn2024re
published_at: '2024-09-10'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 汇编
- Re
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:3987a2555b314fdd173864a5de91f34aed35a34975115ecc83030ce82a368f42
---

> **原文标题**：# Asm_re
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/CTF/Reverse/ciscn2024re>
> **发布日期**：2024-09-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

第一次国赛。

# Asm_re

题目给了一个文本文件包含 arm 汇编 (是 ida 的片段)，大部分 re 手都只会 x86 汇编，arm 汇编很少接触。
下面给出两种办法获得伪 c 片段

### 方法一 CHATGPT

```c
#include <stdio.h>
```

用 gpt4o 可以得到比较完善的代码 (gpt3.5 的话就有点烂了)

### 方法二 提取十六进制数据

```
__text:0000000100003BBC FC 6F BE A9                   STP             X28, X27, [SP,#-0x10+var_10]!
```

可以看出字节数据都是整齐偏移的
用 vscode 打开文本文件，shif+alt 键进行矩形选择
得到这样的数据

```hex
FC 6F BE A9
FD 7B 01 A9
FD 43 00 91
FF 03 04 D1
08 00 00 B0
```

打开 010 编辑器
新建文件 -> 编辑 -> 粘贴自 16 进制文本 -> 保存到桌面
用 ida 打开文件，选择汇编语言类型，小端序 ARM。
可以看到汇编代码，按 p 键创建函数，F5 即可看到 c 语言代码。

### 解密

有了伪 c 代码解密就和洒洒水一样

```c
#include <stdio.h>
```

# Rust_baby

像这种用那些奇葩语言写的二进制文件靠静态分析是很难做出来的
动态调试寻找函数
一直 `f8` 步过，多窗口观察终端有没有输出什么信息
发现在 `sub_7FF7D72B298A` 的地方程序输出 `where is your flag?:`
我们由此确定主逻辑在这里。
函数有里有发现明显的长 base64 字符串
拿去解密得到

```json
{
```

这很明显是和加密有关的重要数据。
动调找到输出函数输入函数
从这一段到函数开头有很长一串代码，我们就不用去管它了，这种题只需要关注代码对数据的加密，不然很容易就被绕昏了。
输入函数后面下好断点，在终端输入数据 *flagggggggggggg* 然后再在输入函数周围寻找对这段字符串的引用，找到引用后观察对输入字符处理

```c
do
```

前段是把 flag 每 8 组复制一次，剩下的补 'E'
中间是个加密函数，先跳过
后面是一个异或
flagm1 存储最后的数据，可是对它的调用在 `+=8` 后就没有了。我们不能得知它在哪又被处理了。
这个时候需要妙用硬件断点分析，对加密后的前几个字节下断点，硬件断点可以下在 stack，监听数据的读写，读写时提示触发代码

```asm
Stack[000008D8]:000000DC9FCFEA50                 db  56h ; V  <-breakpoint
Stack[000008D8]:000000DC9FCFEA51                 db  58h ; X
Stack[000008D8]:000000DC9FCFEA52                 db  52h ; R
Stack[000008D8]:000000DC9FCFEA53                 db  54h ; T
Stack[000008D8]:000000DC9FCFEA54                 db  5Bh ; [
Stack[000008D8]:000000DC9FCFEA55                 db  5Bh ; [
```

当触发断点的时候，我们已经从伪 c 代码的 369 行跳转到 634 行，这几百行看起来都极难分析，我们略过，直接观察对加密数据的处理

```c
do
```

可以看出，v91 是 flag 加密后的数据，只是个简单的对表异或，这个异或表，可以经过多次调试推断，是个固定的表

```asm
debug027:0000025E67C42FA0                 db 0DCh
debug027:0000025E67C42FA1                 db  5Fh ; _
debug027:0000025E67C42FA2                 db  20h
debug027:0000025E67C42FA3                 db  22h ; "
debug027:0000025E67C42FA4                 db 0C2h
debug027:0000025E67C42FA5                 db  79h ; y
debug027:0000025E67C42FA6                 db  19h
debug027:0000025E67C42FA7                 db  56h ; V
debug027:0000025E67C42FA8                 db  35h ; 5
debug027:0000025E67C42FA9                 db 0DAh
debug027:0000025E67C42FAA                 db  8Bh
debug027:0000025E67C42FAB                 db  47h ; G
debug027:0000025E67C42FAC                 db 0D3h
debug027:0000025E67C42FAD                 db  19h
debug027:0000025E67C42FAE                 db 0FCh
debug027:0000025E67C42FAF                 db  55h ; U
debug027:0000025E67C42FB0                 db 0ABh
debug027:0000025E67C42FB1                 db 0ABh
debug027:0000025E67C42FB2                 db 0ABh
debug027:0000025E67C42FB3                 db 0ABh
```

再次对异或后的数据下硬件断点

```c
do
```

触发断点的是一个数据复制操作
继续对复制后的数据位置下断点

```c
v112 = _byteswap_uint64(*(_QWORD *)&v101[v109]);
```

这次触发的是一大堆取表操作，数据被转化到 v106
我们对 v106 硬件断点，继续探索逻辑

```c
    v86 = v135[*((_QWORD *)&Src[0] + 1)] == v135[v106];
    ++v135;
    if ( !v86 )
    {
      v136 = sub_7FF7D72C426C("nonono", 6ui64, (__int64)v174);
```

我们这次直接定位到一个循环的判断代码片段里，这里应该是判断密文的地方了，左边的 src 也确实藏着一个开头得到的密文数据，同时我们点击 v106，发现里面的数据全是可见字符，并且最后一个字符是 '=’, 结合代码特征可知是 base64 加密。
整体分析到此结束，我们来梳理一下:
`flag分组补'E'->每组到sub_7FF7D72B28C3加密->异或0x33->异或一个固定的表->base64`
现在逻辑再清晰不过了，我们只差 sub_7FF7D72B28C3 这个加密就可得出 flag
这里我引用别人的解法：调试找规律

```c
Stack[000011E8]:000000A8A00FE5A8 offset          db  66h ; f
```

```python
delta = -1
```

简单的一个加减运算，可是看起来却非常难懂，
可知我们解 ctf 题有时也需要一些取巧的技巧，
唉，感觉自己修为还不够，学长调几次就看出了这个伪加密，道阻且长。
`tips: 这个函数也可以利用硬件断点来分析，可以分析出flag只在最后的循环语句中被读取，并且只执行了简单的加减操作，以前没发现硬件断点有如此妙用，如今是领教到了`
以下是解密脚本

```c
#include <stdio.h>
```

[汇编](/tags/%E6%B1%87%E7%BC%96/)
 [Re](/tags/Re/)
