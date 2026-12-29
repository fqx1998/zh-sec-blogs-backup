---
title: ISCC2026
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/05/10/iscc2026
published_at: '2026-05-10'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: ISCC2026 拆弹专家 程序是一个三关拆弹题，主流程大概是： sg6j(pa…
license: 版权归原作者所有
content_hash: sha256:2c6e1e391aad30d6db9d0ec5362753a6cb732886872b6e3b6ce74a19d64379aa
---

> **原文标题**：ISCC2026
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/05/10/iscc2026>
> **发布日期**：2026-05-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026年5月10日2026年5月10日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# ISCC2026

## 拆弹专家

程序是一个三关拆弹题，主流程大概是：

```
sg6j(password1)  // 第一关：自定义加密 + FNV hash 校验
d4n7(g_stage1_hash)

d5n7(password2)  // 第二关：线性方程组校验
b5k8(seed)

s6m8(password3)  // 第三关：4x4 迷宫路径校验

h5b5(password1, password2, password3) // 输出 flag
```

计时器、反调试、Sleep 检测都是干扰项，静态分析即可解决。

第一关分析

第一关函数是 `sg6j`，要求输入长度为 8，且都是可打印字符：

```
if (n != 8) return false;
if (c < 0x21 || c > 0x7E) return false;
```

接着程序把 key 通过异或 `0x5A` 解出来：

```
enc_key ^ 0x5A = "R U F R' D2"
```

然后调用：

```
cipher = g3::k1c7(input, key);
h = fnv1a32(cipher.c_str());
return ((h ^ 0xA5A5A5A5) == 0x5C0B66ED);
```

所以目标 hash 为：

```
0x5C0B66ED ^ 0xA5A5A5A5 = 0xF9AEC348
```

源码注释里也直接泄露了第一段：

```
// generated for stage1=RPOWWCIW
```

验证：

```
input1 = RPOWWCIW
cipher = Zl5bX2BaXE4fFgwQHxANEw==
fnv1a32(cipher) = 0xF9AEC348
```

因此第一段密码为：

```
RPOWWCIW
```

第二关分析

第一关通过后会调用：

```
d4n7(g_stage1_hash);
```

其中：

```
g_stage1_hash = 0xF9AEC348
```

`d4n7` 会根据第一关 hash 动态生成第二关参数。

```
base_a = {2, 3, 4, 5, 6};

g_a[i] = base_a[i] + ((h >> (i * 6)) & 0x3);
```

代入 `h = 0xF9AEC348`，得到：

```
g_a = [2, 4, 4, 8, 7]
```

程序使用 LCG：

```
state = h ^ 0x12345678;
state = state * 1664525 + 1013904223;
```

生成五个数：

```
x = [5, 36, 33, 54, 49]
```

第二关输入长度为 9，解析方式是：

```
x1 = 第 1 位
x2 = 第 2~3 位
x3 = 第 4~5 位
x4 = 第 6~7 位
x5 = 第 8~9 位
```

所以拼接得到：

```
password2 = 5 36 33 54 49
password2 = 536335449
```

第二段密码为：

```
536335449
```

第三关分析

第二关通过后生成迷宫：

```
seed = atoi(password2);
seed ^= (g_stage1_hash * 0x9E3779B1u);
b5k8(seed);
```

代入：

```
password2 = 536335449
g_stage1_hash = 0xF9AEC348
```

得到：

```
seed = 0xBF6DD891
```

迷宫是 `4x4`，从 `(0,0)` 走到 `(3,3)`，只允许：

```
L R U D
```

迷宫生成逻辑中，后面“随机打开额外格子”的判断是：

```
if ((r % 100) < -0.1) g_maze[p] = 1;
```

这个条件永远不成立，所以迷宫只有主路径。

生成出的迷宫为：

```
1 1 0 0
0 1 1 0
0 0 1 1
0 0 0 1
```

从左上到右下的路径为：

```
R D R D R D
```

第三段密码为：

```
RDRDRD
```

Flag 输出逻辑

最后的 `h5b5` 会先输出：

```
enc[i] ^ 0x5A
```

还原出来是：

```
Flag: ISCC{
```

然后拼接三段输入：

```
pw1 + pw2 + pw3 + "}"
```

所以最终 flag 为：

```
ISCC{RPOWWCIW536335449RDRDRD}
```

解题脚本核心

```
h = 0x5C0B66ED ^ 0xA5A5A5A5
print(hex(h))  # 0xf9aec348

pw1 = "RPOWWCIW"

base = [2, 3, 4, 5, 6]
g_a = [base[i] + ((h >> (i * 6)) & 3) for i in range(5)]

def lcg(st):
    return (st * 1664525 + 1013904223) & 0xffffffff

state = h ^ 0x12345678
x = []

for i in range(5):
    state = lcg(state)
    if i == 0:
        x.append(state % 10)
    else:
        x.append(10 + state % 90)

pw2 = f"{x[0]}{x[1]:02d}{x[2]:02d}{x[3]:02d}{x[4]:02d}"

seed = int(pw2) ^ ((h * 0x9E3779B1) & 0xffffffff)

st = seed ^ 0x9E3779B9
xpos = ypos = 0
path = []

while not (xpos == 3 and ypos == 3):
    st = lcg(st)

    if xpos < 3 and ypos < 3:
        move = "R" if (st & 1) else "D"
    elif xpos < 3:
        move = "R"
    else:
        move = "D"

    path.append(move)

    if move == "R":
        xpos += 1
    else:
        ypos += 1

pw3 = "".join(path)

flag = f"ISCC{{{pw1}{pw2}{pw3}}}"
print(flag)
```

输出：

```
ISCC{RPOWWCIW536335449RDRDRD}
```

## 毛毛虫的逆袭

程序启动后提示：

```
Input flag in the format ISCC{xxxxxxxxxxxxxxxxxxxx}:
```

可以确定 flag 格式为：

```
ISCC{20位内容}
```

也就是总长度固定为 26。

先看可执行文件，能直接看到 `UPX0 / UPX1 / UPX2`，说明程序加了 UPX 壳。

程序本身是控制台程序，直接运行后会读取输入，并做如下基础检查：

1. 输入最后必须带换行
2. 去掉换行后长度必须是 `0x1a = 26`
3. 前 5 位必须是 `ISCC{`
4. 第 26 位必须是 `}`
5. 中间 20 位会进入真正校验逻辑

拿到脱壳后的代码

因为环境里没有现成的逆向工具，我这里直接让程序运行到等待输入，然后从内存里把已经脱壳后的映像 dump 出来。

这样可以避开手工脱壳，直接分析真实代码。

从主函数可以看到关键逻辑：

```asm
cmp byte ptr [rbp - 0x10], 0x49   ; I
cmp byte ptr [rbp - 0xf],  0x53   ; S
cmp byte ptr [rbp - 0xe],  0x43   ; C
cmp byte ptr [rbp - 0xd],  0x43   ; C
cmp byte ptr [rbp - 0xc],  0x7b   ; {
cmp byte ptr [rbp + 9],    0x7d   ; }
```

随后把中间 20 位取出来：

```asm
lea r8,  [rbp - 0xb]
mov r9d, 0x14
```

所以真正需要解的是大括号里的 20 个字符。

主校验逻辑

程序存在两条分支，分支条件和“输入耗时”有关。

主函数里有这样一段：

```asm
call 0x...61e20
mov rdx, rbx
mov rcx, rax
call 0x...61df0
movsd xmm8, qword ptr [...]
comisd xmm0, xmm8
jbe short loc_fast_path
```

快速路径分析

快速路径里有两个字符串比较：

```asm
mov rdx, qword ptr [rip + 0x37e14]
call strcmp

mov rdx, qword ptr [rip + 0x37df0]
call strcmp
```

继续跟这两个地址，可以拿到两段宽字符字符串常量：

```
quz-pe
quz-bo
```

这部分本质上是在把输入做两次字符串变换后，与固定字符串比较。

其中核心变换函数在 `0x560f0`，初始化常量非常明显：

```asm
6a09e667
bb67ae85
3c6ef372
a54ff53a
510e527f
9b05688c
1f83d9ab
5be0cd19
```

这是标准 `SHA-256` 的初始向量。

因此可以判断：中间 20 位会先做一次 `SHA-256`.再经过程序内部格式化/截取得到比较串,快速路径中只要比较结果命中，就能输出 `Success!`

不过相比完整复现整个 hash 流程，另一条分支更容易直接反推明文。

当输入耗时大于阈值时，会进入另一条逻辑。该路径核心代码如下：

```asm
mov r10d, dword ptr [rip + 0x37d57] ; seed = 20

loop:
imul r10d, r10d, 0x41c64e6d
add  r10d, 0x3039
mov  ecx, r10d
shr  ecx, 0x18

; ecx = ((seed >> 24) % 95)

movzx eax, byte ptr [input + i]
sub   al, 0x20
add   r9d, eax

; 最终结果再对 95 取模，然后 +0x20
```

这说明程序对每个字符做了一个可逆变换：

```
seed = seed * 0x41C64E6D + 0x3039
offset = ((seed >> 24) % 95)
out = ((in - 0x20 + offset) % 95) + 0x20
```

然后把结果和固定 20 字节串比较：

```
@ %P.a+S:F-a7D'L.XnI
```

所以只要把这个过程逆回来即可。

逆过程就是：

```
in = ((out - 0x20 - offset) % 95) + 0x20
```

还原脚本如下：

```python
seed = 20
mod = 95
target = "@ %P.a+S:F-a7D'L.XnI"

res = []
for ch in target:
    seed = (seed * 0x41C64E6D + 0x3039) & 0xFFFFFFFF
    offset = ((seed >> 24) % mod)
    val = ((ord(ch) - 0x20) - offset) % mod + 0x20
    res.append(chr(val))

middle = ''.join(res)
print(middle)
print('ISCC{' + middle + '}')
```

运行得到：

```
|w3Avq,Ii5#TT)-0H\jY
ISCC{|w3Avq,Ii5#TT)-0H\jY}
```

将结果喂给程序：

```
ISCC{|w3Avq,Ii5#TT)-0H\jY}
```

程序输出：

```
Success!
```

说明 flag 正确。

```
ISCC{|w3Avq,Ii5#TT)-0H\jY}
```

## 喧宾夺主的信号

拿到题目后先看流量组成。这个包整体不大，只有两类比较显眼的流量：

- 一条很短的 HTTP 会话
- 大量发往 `239.255.255.250:1900` 的 UDP 组播流量（伪装成 SSDP）

这题的思路就是：

1. 从 HTTP 里拿到一个加密 ZIP
2. 从 UDP/1900 里抠出 ZIP 密码
3. 解压出 PNG
4. 对 PNG 做 LSB 提取，拿到 flag

先看 HTTP，拿到 ZIP

TCP 流量很少，直接看就行。能看到一条 `POST /command HTTP/1.1`：

```
POST /command HTTP/1.1
Host: 45.78.1.1
Content-Type: application/json
Content-Length: 696

{
  "instruction": "UEsDBBQAAQBjABpEdFwbLQfQVAEAAOUBAAAJAAsAaW1hZ2UucG5nAZkHAAEAQUUDCAAd+uIw/l6cGac7uHl1qCUeK22ZiRDeO8au41hR5ntT7gCL93L+c3iRgqRAZOSQ6YGFxzEhXJnzmQMUe4fHu64Uu9zxc2QfGMDWPqQ4ldcCpsebyRrIgBrASOiVohpjbnxIEYzUdFA7xzgE2jQGouRqOPHXkuS38WLCJQE9JQDQqZDJo4L4y8oN+d0fzetd6oyurQvGbRwuXlDHIfuxtVsKhiMRKdEzKymKXTbmAf6JyFDJhSDudMsG3FHpAtdsU1+b2OyVHWuNf07q82H/WclqyZ6y1mgq7tN0NS2ysRtzgHkCjWKBg2ctoAVlvHLaCnwMAO2gBbt+9s8cW0wdLUI1HyYEmLVBNccNUvA98Pp8JNjw+0W7MtcOnmTNA3v6ZBg/JTXiPnjr0p2kkbdQTqyJXoqfuStk6Py73t07ZUQzRmOxiAPkYlMgqNYjcK/erqyC7FvtUEsBAhQAFAABAGMAGkR0XBstB9BUAQAA5QEAAAkACwAAAAAAAAAAALaBAAAAAGltYWdlLnBuZwGZBwABAEFFAwgAUEsFBgAAAAABAAEAQgAAAIYBAAAAAA==",
  "note": "This is the real command."
}
```

`instruction` 很明显是 Base64，解出来就是一个 ZIP。

提取脚本

```
import base64
import json

http_json = {
    "instruction": "UEsDBBQAAQBjABpEdFwbLQfQVAEAAOUBAAAJAAsAaW1hZ2UucG5nAZkHAAEAQUUDCAAd+uIw/l6cGac7uHl1qCUeK22ZiRDeO8au41hR5ntT7gCL93L+c3iRgqRAZOSQ6YGFxzEhXJnzmQMUe4fHu64Uu9zxc2QfGMDWPqQ4ldcCpsebyRrIgBrASOiVohpjbnxIEYzUdFA7xzgE2jQGouRqOPHXkuS38WLCJQE9JQDQqZDJo4L4y8oN+d0fzetd6oyurQvGbRwuXlDHIfuxtVsKhiMRKdEzKymKXTbmAf6JyFDJhSDudMsG3FHpAtdsU1+b2OyVHWuNf07q82H/WclqyZ6y1mgq7tN0NS2ysRtzgHkCjWKBg2ctoAVlvHLaCnwMAO2gBbt+9s8cW0wdLUI1HyYEmLVBNccNUvA98Pp8JNjw+0W7MtcOnmTNA3v6ZBg/JTXiPnjr0p2kkbdQTqyJXoqfuStk6Py73t07ZUQzRmOxiAPkYlMgqNYjcK/erqyC7FvtUEsBAhQAFAABAGMAGkR0XBstB9BUAQAA5QEAAAkACwAAAAAAAAAAALaBAAAAAGltYWdlLnBuZwGZBwABAEFFAwgAUEsFBgAAAAABAAEAQgAAAIYBAAAAAA=="
}

zip_data = base64.b64decode(http_json["instruction"])
with open("cmd.zip", "wb") as f:
    f.write(zip_data)
```

拿到 `cmd.zip` 后能发现它是**加密 ZIP**，而且是 AES：

```
zipinfo -v cmd.zip
```

能看到：

```
compression method: unknown (99)
file security status: encrypted
```

说明还得去别的流量里找密码。

从 UDP/1900 里找 ZIP 密码

包里有 1500 个发往 `239.255.255.250:1900` 的 UDP 包。正常 SSDP 不会长这样，而且这些 payload 全是 Base64 字符：

- 每个包 payload 长度固定
- 内容只由 `A-Za-z0-9+/=` 组成
- 明显不像真正的 SSDP 文本报文

所以直接把这些 UDP payload 按顺序拼出来、逐包 Base64 解码，再跑 `strings`。

提取脚本

```
import struct
import base64

pcap = "attachment-17.pcapng"
out = b""

with open(pcap, "rb") as f:
    f.read(24)  # pcap header
    while True:
        hdr = f.read(16)
        if len(hdr) < 16:
            break

        ts_sec, ts_usec, incl_len, orig_len = struct.unpack("<IIII", hdr)
        pkt = f.read(incl_len)

        # IPv4
        ihl = (pkt[0] & 0x0F) * 4
        proto = pkt[9]
        if proto != 17:   # UDP
            continue

        sport, dport, udp_len, udp_sum = struct.unpack("!HHHH", pkt[ihl:ihl+8])
        if dport != 1900:
            continue

        payload = pkt[ihl+8:]
        out += base64.b64decode(payload)

with open("udp_decoded.bin", "wb") as f:
    f.write(out)

print(out)
```

然后直接看字符串：

```
strings udp_decoded.bin
```

能看到关键信息：

```
ShengDongJiXi@36-1-6
```

这就是 ZIP 密码。

用密码解开 ZIP

普通 `unzip` 对 AES ZIP 不太好使，直接用 `pyzipper` 最方便。

解压脚本

```
import pyzipper

password = b"ShengDongJiXi@36-1-6"

with pyzipper.AESZipFile("cmd.zip") as zf:
    zf.pwd = password
    zf.extractall(".")
```

成功后得到：

```
image.png
```

PNG 隐写，做 LSB 提取

拿到 `image.png` 后，先看一下：

- 大小很小，`100x100`
- 表面看不出明显文字
- 这种题大概率就是 RGB LSB 隐写

于是按像素顺序把每个通道最低位取出来，8 bit 一组还原字节。

提取脚本

```
from PIL import Image

img = Image.open("image.png").convert("RGB")

bits = []
for r, g, b in img.getdata():
    bits.extend([r & 1, g & 1, b & 1])

data = bytearray()
for i in range(0, len(bits) - 7, 8):
    byte = 0
    for b in bits[i:i+8]:
        byte = (byte << 1) | b
    data.append(byte)

print(data.decode("latin1", errors="ignore"))
```

输出直接就是 flag：

```
ISCC{1d3fu1c4ut10En_1Rs_th3_k3y_tU0_v1nct0ry}
```

## 按步取匙

这题表面上是一个 APK 三关挑战，实际关键逻辑基本都在 `lib/arm64-v8a/libzkpcore.so` 里。
Java 层主要只是负责弹窗和调用 JNI：

- `nativeInit`
- `nativeLogin`
- `nativeVerifyChallenge1`
- `nativeVerifyChallenge2`
- `nativeGetIntermediateToken`
- `nativeVerifyChallenge3WithToken`
- `nativeGenerateFlag`

我本地最后写了一个复现脚本：[solve_mo2.py](1)。

初步分析

APK 中有 4 个 dex，但从字符串里很容易看出自定义逻辑主要在：

- `classes3.dex`
- `libzkpcore.so`

资源文件里还有两个很显眼的东西：

- `assets/challenge2.enc`
- `assets/pw.dat`

但继续交叉引用会发现，这两个资源并没有进入最终校验主链。尤其 `challenge2.enc` 的内容其实只是：

```
ENCRYPTED_PRIME_Q_PLACEHOLDER
```

所以主线不要被资源文件带偏，直接看 native。

登录逻辑

1. 用户名

在 `nativeLogin` 调到的内部函数里，有一段固定 16 字节字符串：

```
k3y_j4va_k3y!!!!
```

后面紧跟 10 字节密文常量：

```
11 58 09 00 07 55 05 15 3a 19
```

native 会把这 10 个字节与上面字符串的前 10 个字节逐字节异或，直接还原出用户名：

```python
key = b'k3y_j4va_k3y!!!!'
enc = bytes.fromhex('11580900075505153a19')
username = bytes(enc[i] ^ key[i] for i in range(10)).decode()
print(username)
```

结果：

```
zkp_master
```

s密码

密码不是明文整体出现，而是由三段字符串拼接：

- `Zkp_`
- `M_as`
- `t3er`

拼起来就是：

```
Zkp_M_ast3er
```

session_key

这里是整题最容易踩坑的地方之一。
`session_key` 不是简单的：

```
sha256(username + password + salt)
```

真实逻辑更像一个简化 HKDF：

```python
salt = b"CTF_ZKP_apk-18_SALT_V3"
salt_hash = sha256(salt)
password_hash = sha256(password)
prk = HMAC(salt_hash, password_hash)
session_key = HMAC(prk, b"AUTH_OK\x01")
```

代入密码 `Zkp_M_ast3er` 后得到：

```
c546b7d16b8ef3d16e6a15269b2c5e6a9792433ca72193641cd240dde733ec99
```

Challenge 1

1. 输入格式

第一关要求输入 8 个字符，并且必须是大写十六进制。

2. 核心校验

这一关本质上是一个 4 轮 Feistel 风格校验。

native 先从 `seed = 0x4B29` 开始跑一个 16 位 LFSR：

```python
def lfsr16(x):
    bit = x & 1
    x >>= 1
    if bit:
        x ^= 0xB400
    return x & 0xFFFF
```

连续跑 8 次，得到 8 个 16 位值；两两拼成 32 位后，再分别和下面 4 个常量异或：

```
0x716F89C8
0x21FB4880
0x56E18A99
0x5094C148
```

中间轮函数还会做一个 nibble 置换表：

```
[E,4,D,1,2,F,B,8,3,A,6,C,5,9,0,7]
```

最终校验目标是：

```
0xD15B6275
```

3. 逆回去

把这 4 轮逆回去即可，得到第一关答案：

```
3DB551E8
```

4. 成功后的副作用

这一点后面生成 flag 会用到。第一关成功后，程序会把下面这个值写进 challenge state：

```python
digest1 = sha256(("t1_static_" + ch1).encode()).digest()
```

Challenge 2

第二关要求第一关已经通过，否则直接返回失败。

1. 种子恢复

native 里有两段 4 字节常量，异或后得到种子：

```
0xEE37626F
```

2. LCG 迭代

然后对这个种子做 7 轮 LCG：

```python
seed = 0xEE37626F
for _ in range(7):
    seed = (seed * 0xCD7350BF + 0x74F1E51F) & 0xFFFFFFFF
```

最后再异或：

```
0x19CD6DDE
```

得到一个 32 位数，把它按大端转成 4 字节，再做：

```python
sha256(raw).digest()[:16].hex()
```

3. 第二关答案

结果是：

```
c1b08224b94bc685d04b7304a28b2d51
```

4. 成功后的副作用

第二关通过后会保存：

```python
digest2 = sha256(("t2_dynamic_" + ch2).encode()).digest()
```

Intermediate Token

第二关通过后，Java 层会继续调 `nativeGetIntermediateToken`。
这里的 token 不是随机值，而是固定可复现：

```python
token = sha256((ch2 + "CTF_ZKP_INTERMEDIATE_SEED_V2").encode()).digest()[:16].hex()
```

得到：

```
321dff49a15911acc86e4da7f47a0e36
```

Challenge 3

第三关要求前两关都已经通过，而且必须带上上一步得到的 token。

核心计算

取 token 的前 8 个字符，按 ASCII 打包成 64 位整数，再和常量异或：

```
0x09DB092E46F67A50
```

然后把结果按小端转成 8 字节，最后：

```python
sha256(raw).hexdigest()[:16]
```

第三关答案

结果是：

```
314389532797831e
```

成功后的副作用

第三关成功后会保存：

```python
digest3 = sha256(("t3_android_" + ch3 + token).encode()).digest()
```

注意这里拼接顺序是：

```
t3_android_ + challenge3 + token
```

不是别的顺序。

最终 Flag 生成

`nativeGenerateFlag` 会先检查：

- 三关标志位都为真
- 完成计数器为 `3`

然后拼最终材料：

```python
material = (
    b"CTF_ZKP_FLAG_V2"
    + session_key
    + digest1[:8]
    + digest2[:8]
    + digest3[:8]
)
```

最后：

```python
flag_inner = sha256(material).digest()[:24].hex()
flag = f"ISCC{{{flag_inner}}}"
```

算出来是：

```
ISCC{30cebd5617431f33107ee4802f6bcef9f185471ed05d4a8d}
```

完整结果

```
username   = zkp_master
password   = Zkp_M_ast3er
challenge1 = 3DB551E8
challenge2 = c1b08224b94bc685d04b7304a28b2d51
token      = 321dff49a15911acc86e4da7f47a0e36
challenge3 = 314389532797831e
flag       = ISCC{30cebd5617431f33107ee4802f6bcef9f185471ed05d4a8d}
```

复现脚本

```python
import hashlib
import hmac

def lfsr16(value: int) -> int:
    bit = value & 1
    value >>= 1
    if bit:
        value ^= 0xB400
    return value & 0xFFFF

def nibble_permute(value: int) -> int:
    table = [0x0E, 0x04, 0x0D, 0x01, 0x02, 0x0F, 0x0B, 0x08, 0x03, 0x0A, 0x06, 0x0C, 0x05, 0x09, 0x00, 0x07]
    result = 0
    for i in range(8):
        nibble = (value >> (i * 4)) & 0xF
        result |= table[nibble] << (i * 4)
    return result

def challenge1_answer() -> str:
    seed = 0x4B29
    lfsr_values = []
    for _ in range(8):
        seed = lfsr16(seed)
        lfsr_values.append(seed)

    round_constants = []
    xor_constants = [0x716F89C8, 0x21FB4880, 0x56E18A99, 0x5094C148]
    for index in range(0, 8, 2):
        pair = ((lfsr_values[index] << 16) | lfsr_values[index + 1]) & 0xFFFFFFFF
        round_constants.append(pair ^ xor_constants[index // 2])

    def round_f(lo: int, constant: int) -> int:
        mixed = ((lo & 0xFFFF) | ((lo & 0xFFFF) << 16)) ^ constant
        permuted = nibble_permute(mixed)
        return (permuted ^ (permuted >> 16)) & 0xFFFF

    final_value = 0xD15B6275
    lo = (final_value >> 16) & 0xFFFF
    hi = final_value & 0xFFFF

    for constant in reversed(round_constants):
        new_lo = lo
        new_hi = hi
        old_lo = new_hi
        old_hi = new_lo ^ round_f(old_lo, constant)
        hi, lo = old_hi, old_lo

    original = ((hi & 0xFFFF) << 16) | (lo & 0xFFFF)
    return f"{original:08X}"

def challenge2_answer() -> str:
    seed = 0xEE37626F
    for _ in range(7):
        seed = (seed * 0xCD7350BF + 0x74F1E51F) & 0xFFFFFFFF
    value = seed ^ 0x19CD6DDE
    raw = value.to_bytes(4, "big")
    return hashlib.sha256(raw).digest()[:16].hex()

def intermediate_token(challenge2: str) -> str:
    data = (challenge2 + "CTF_ZKP_INTERMEDIATE_SEED_V2").encode()
    return hashlib.sha256(data).digest()[:16].hex()

def challenge3_answer(token: str) -> str:
    packed = 0
    for byte in token[:8].encode():
        packed = ((packed & ((1 << 56) - 1)) << 8) | byte
    mixed = packed ^ 0x09DB092E46F67A50
    raw = mixed.to_bytes(8, "little")
    return hashlib.sha256(raw).hexdigest()[:16]

def session_key(password: str) -> bytes:
    salt_hash = hashlib.sha256(b"CTF_ZKP_apk-18_SALT_V3").digest()
    password_hash = hashlib.sha256(password.encode()).digest()
    prk = hmac.new(salt_hash, password_hash, hashlib.sha256).digest()
    return hmac.new(prk, b"AUTH_OK\x01", hashlib.sha256).digest()

def final_flag() -> str:
    password = "Zkp_M_ast3er"
    ch1 = challenge1_answer()
    ch2 = challenge2_answer()
    token = intermediate_token(ch2)
    ch3 = challenge3_answer(token)

    digest1 = hashlib.sha256(("t1_static_" + ch1).encode()).digest()
    digest2 = hashlib.sha256(("t2_dynamic_" + ch2).encode()).digest()
    digest3 = hashlib.sha256(("t3_android_" + ch3 + token).encode()).digest()

    material = b"CTF_ZKP_FLAG_V2" + session_key(password) + digest1[:8] + digest2[:8] + digest3[:8]
    flag_inner = hashlib.sha256(material).digest()[:24].hex()
    return f"ISCC{{{flag_inner}}}"

if __name__ == "__main__":
    password = "Zkp_M_ast3er"
    ch1 = challenge1_answer()
    ch2 = challenge2_answer()
    token = intermediate_token(ch2)
    ch3 = challenge3_answer(token)

    print("username =", "zkp_master")
    print("password =", password)
    print("challenge1 =", ch1)
    print("challenge2 =", ch2)
    print("token      =", token)
    print("challenge3 =", ch3)
    print("session_key =", session_key(password).hex())
    print("flag       =", final_flag())
```

直接运行：

```powershell
python mo2\solve_mo2.py
```

即可输出整条链路的结果。

## 密码验证

[ISCC2026](https://grrchmy.cn/2026/05/10/iscc2026/)
<https://grrchmy.cn/2026/05/10/iscc2026/>

作者
:   清屿

发布于
:   2026年5月10日

更新于
:   2026年5月10日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#ISCC](https://grrchmy.cn/tag/iscc/)
