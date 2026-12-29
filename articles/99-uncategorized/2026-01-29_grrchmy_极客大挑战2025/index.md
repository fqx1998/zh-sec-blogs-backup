---
title: 极客大挑战2025
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/01/29/ji-ke-da-tiao-zhan-2025
published_at: '2026-01-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 极客大挑战2025 Echo 回声隐写 / echo hiding”，用两种不同…
license: 版权归原作者所有
content_hash: sha256:0a2b5ce46cbfb3d21c57bd9979d920c2f4e005c87c91783cd32cb9f7070400ee
---

> **原文标题**：极客大挑战2025
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/01/29/ji-ke-da-tiao-zhan-2025>
> **发布日期**：2026-01-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年1月29日2026年12月11日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# 极客大挑战2025

# Echo

回声隐写 / echo hiding”，用两种不同的回声延迟来编码 0/1

```python
import wave
import numpy as np

# ===============================
# Echo Hiding 固定参数（已验证）
# ===============================
WAV_FILE = "challenge.wav"

BIT_DURATION = 0.10      # 100ms per bit
FS_EXPECTED = 44100

# 两个回声延迟（样本点）
D0 = 661    # ≈15ms
D1 = 1102   # ≈25ms

MSB_FIRST = True
INVERT_BITS = False
OFFSET = 0

# ===============================
# WAV 读取
# ===============================
def read_wav(path):
    with wave.open(path, "rb") as wf:
        fs = wf.getframerate()
        n = wf.getnframes()
        x = np.frombuffer(wf.readframes(n), dtype=np.int16).astype(np.float32)

    # 归一化
    x -= x.mean()
    x /= (np.max(np.abs(x)) + 1e-12)

    return fs, x

# ===============================
# 倒谱计算（用于检测回声峰）
# ===============================
def cepstrum(block):
    w = np.hamming(len(block))
    block = block * w

    spec = np.fft.rfft(block)
    logmag = np.log(np.abs(spec) + 1e-8)

    ceps = np.fft.irfft(logmag)
    return ceps

# ===============================
# bit 解码（比较两个延迟峰）
# ===============================
def extract_bits(x, fs):
    block_size = int(BIT_DURATION * fs)
    nblocks = len(x) // block_size

    bits = []

    for i in range(nblocks):
        block = x[i * block_size:(i + 1) * block_size]
        ceps = cepstrum(block)

        # 峰值比较
        s0 = np.max(ceps[D0 - 5:D0 + 6])
        s1 = np.max(ceps[D1 - 5:D1 + 6])

        bit = 1 if s1 > s0 else 0
        bits.append(bit)

    return np.array(bits, dtype=np.uint8)

# ===============================
# bits → bytes → text
# ===============================
def bits_to_text(bits):
    if INVERT_BITS:
        bits = 1 - bits

    bits = bits[OFFSET:]

    n = (len(bits) // 8) * 8
    bits = bits[:n]

    out = []

    for i in range(0, n, 8):
        chunk = bits[i:i + 8]

        if not MSB_FIRST:
            chunk = chunk[::-1]

        value = 0
        for b in chunk:
            value = (value << 1) | int(b)

        out.append(value)

    data = bytes(out)

    # 截断到 }
    if b"}" in data:
        data = data[:data.index(b"}") + 1]

    return data.decode(errors="ignore")

# ===============================
# 主函数
# ===============================
def main():
    fs, x = read_wav(WAV_FILE)

    print("[*] Sample rate:", fs)
    print("[*] Extracting bits...")

    bits = extract_bits(x, fs)

    print("[*] Decoding text...")
    text = bits_to_text(bits)

    print("\n========== RESULT ==========")
    print(text)
    print("============================")

if __name__ == "__main__":
    main()
```

# HTTP

认真分析了一下，最后在http的后缀找到base64编码的字符：

![image-20260128180210691](./images/02.webp)

```bash
GET /pixel.gif?d=U11De1JfVV9BXw%3D%3D&s=00&r=...
GET /pixel.gif?d=RjBSM05TMU1I&s=01&r=...
GET /pixel.gif?d=X01BU1RFUj99&s=02&r=...
```

整理一下：

```bash
U11De1JfVV9BXw==
RjBSM05TMU1I
X01BU1RFUj99
```

最后SYC{R_U_A_F0R3NS1MH_MASTER?}

# ExpressionParser

是**协同编辑/CRDT 的操作日志**，还原出来即可，把每次插入当成一个“节点”

一条插入长这样：ops

- `id`: `"A:41"` 这种（站点 A 的第 41 个插入），**全局唯一**
- `ch`: 插入的字符
- `parent`: 插入位置的锚点（插在 parent “后面”）
- `site/ctr`: 用来确定并发插入的稳定排序（同一个 parent 下谁先谁后）

所以我们要维护：

- `nodes[id] = ch`：节点字符表
- `children[parent] = [id1, id2, ...]`：某个 parent 后面插入了哪些孩子（注意：是“后继列表”）

一千多行，手动是不可能的，知道了大致思想，用脚本即可：

```python
import json
from collections import defaultdict

ops = json.load(open("ops.json", "r", encoding="utf-8"))

nodes = {}                    # id -> ch
children = defaultdict(list)  # parent -> [child ids]
deleted = set()

pending_children = defaultdict(list)
pending_del = set()

def id_key(cid: str):
    site, ctr = cid.split(":")
    return (int(ctr), site)   # 同 parent 下稳定排序

def attach(parent, child):
    children[parent].append(child)

for op in ops:
    if op["op"] == "ins":
        cid, parent, ch = op["id"], op["parent"], op["ch"]

        if cid in nodes:
            continue  # 去重：重复 ins 忽略

        nodes[cid] = ch

        # parent 可能还没出现：先挂起
        if parent == "HEAD" or parent in nodes:
            attach(parent, cid)
        else:
            pending_children[parent].append(cid)

        # 如果有人在等我当 parent，现在把它们接上
        if cid in pending_children:
            for kid in pending_children.pop(cid):
                attach(cid, kid)

        # 如果我之前被删过（del 先到），现在补上删除标记
        if cid in pending_del:
            deleted.add(cid)
            pending_del.remove(cid)

    elif op["op"] == "del":
        cid = op["id"]
        if cid in nodes:
            deleted.add(cid)
        else:
            pending_del.add(cid)

# 排序 children
for p in list(children.keys()):
    children[p].sort(key=id_key)

# DFS 输出
out = []
def dfs(parent):
    for cid in children.get(parent, []):
        if cid not in deleted:
            out.append(nodes[cid])
        dfs(cid)

dfs("HEAD")
print("".join(out))
```

SYC{CRDT_RGA_CHALLENGE_IS_SO_EASY}

# osint

**北京市东城区天坛东里**

*[图片缺失: Screenshot_2026-01-28-21-32-27-85_99c04817c0de565]*

# describe_the_world

data.txt很大，而且还配备的一个Ttf字体文件，查询了一下，这是unicode字体，直接打开data.txt 也是一堆乱码，在kali里面用终端查看了一下`flie data.txt`得到Unicode text, UTF-8 text, with very long lines

想着直接安装字体，然后看看能嫩滑不能看到图像，但是无果，最后是利用了统计字符出现的频率来绘制图像，字符频率映射成灰度图

核心思想：

- 出现次数最多的字符 → 背景（白）
- 出现次数最少的字符 → 前景（黑）

用频率构造灰度映射。

解题exp:

```python
from PIL import Image
from collections import Counter

WIDTH = 800

data = open("data.txt", encoding="utf-8").read().strip()
lines = [data[i:i+WIDTH] for i in range(0, len(data), WIDTH)]
H = len(lines)

# 统计字符频率
freq = Counter(data)

# 按频率排序：最常见=白，最少见=黑
chars_sorted = sorted(freq.items(), key=lambda x: x[1], reverse=True)

mapping = {}
n = len(chars_sorted)

for i, (ch, count) in enumerate(chars_sorted):
    gray = int(i / (n-1) * 255)
    mapping[ch] = gray

print("Unique chars:", n)

# 渲染灰度图
img = Image.new("L", (WIDTH, H))

for y in range(H):
    for x in range(WIDTH):
        img.putpixel((x, y), mapping[lines[y][x]])

img.save("freq.png")
print("Saved freq.png")
```

*[图片缺失: freq]*

[极客大挑战2025](https://grrchmy.cn/2026/01/29/ji-ke-da-tiao-zhan-2025/)
<https://grrchmy.cn/2026/01/29/ji-ke-da-tiao-zhan-2025/>

作者
:   清屿

发布于
:   2026年1月29日

更新于
:   2026年12月11日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#极客大挑战](https://grrchmy.cn/tag/%e6%9e%81%e5%ae%a2%e5%a4%a7%e6%8c%91%e6%88%98/)
