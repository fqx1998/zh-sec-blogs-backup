---
title: sekaiCTF-Untitled Encore
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/d65a
published_at: '2025-04-28'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 输入命令行参数–check-chart xx 然后找到输入校验逻辑 函数在这个check函数一开始就有提取输入然后类似于校验位的格式 lane = note & 7; // 0~4kind = (note >> 3) & 3;
  // 0~2flick = (note >> 5) & 1;parity = (n
license: 版权归原作者所有
content_hash: sha256:1d380faf98a69fcc55587640451f42a5180024a104794972b605d096e56d9915
---

> **原文标题**：sekaiCTF-Untitled Encore
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/d65a>
> **发布日期**：2025-04-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

输入命令行参数–check-chart xx

然后找到输入校验逻辑

![](./images/01.webp)

![](./images/02.webp)

函数在这个check函数一开始就有提取输入然后类似于校验位的格式

```python
lane   = note & 7;           // 0~4
kind   = (note >> 3) & 3;   // 0~2
flick  = (note >> 5) & 1;
parity = (note >> 6) & 1;

if (lane > 4) return false;
if (kind > 2) return false;
if (n.row < 3 || n.row > 16) return false;

// note 所在位置和 lane 的奇偶关系也必须匹配
if (parity != ((lane - index) & 1)) return false;
```

以及对输入进行类似hash的加密操作，但是光凭这些不能够解出flag

注意到完成这些有一个类似解析文件结构的逻辑，并且找到ELF的字眼，提取出这个ELF

```python
begin=0x14000E700
wen="D:\\下载\\ctf题目\\sekaiCtf\dump.txt"
with open(wen,"wb") as f:
    for i in range(0xBB8):
        data=get_wide_byte(begin+i)
        f.write(bytes([data]))

```

然后用llvm-objdump进行反编译，这其实是段ebpf程序

![](./images/03.webp)

注意到执行这段ebpf程序前做了两个事情，一个是校验header和函数5AB0（进行了类似了bpf程序的加密构造，返回了一段给bpf程序的输入和一个ouput给后面比较）

ebpf的输入是固定 ”urimenenanak“，12 bytes，用户 chart，40 bytes，函数5AB0生成的结果，32 byte

（验证了header / chart / tail ）之后生成结果

只会在x64上进行了虚拟机的逻辑VM，进行解释这段bpf程序，生成的结果和5AB0生成的结果进行比较

ebpf程序的校验chart的核心逻辑是

```python
case 0x44: {
    note = input[12 + 2 * idx];
    row  = input[13 + 2 * idx];

    // 基础格式检查
    if ((note & 7) > 4) fail();
    if (((note >> 3) & 3) > 2) fail();
    if (row < 3 || row > 16) fail();

    // 当前 note 与当前 state 的关系
    q = (17 * note + 31 * row + state + 73 * idx) & 0xffff;

    if (((q ^ (q >> 8)) & 0xff) != a)
        fail();

    // 用当前 note 推进 state
    state = rol32(
        (state ^ q) + ((note << 8) | row) + a,
        (idx & 7) + 1
    );

    if ((state & 0xff) != b)
        fail();

    break;
}
```

每条 `0x44` 都在约束一个指定下标的 `(note,row)`；它不仅检查该 note，还会用该 note 更新 state，供下一条 `0x44` 使用。

还有一段是和5AB0一样的生成算法进行的校验

这里不是逆 outer hash，也不是逆 flag 密文。

真正的求解点是：

```
20 条 0x44 record。
```

因为每条 `0x44` 给出：

```
已知：
    当前 state
    idx
    a
    b

未知：
    note
    row
```

而一个合法 note 的候选空间很小：

```
lane   5 种
kind   3 种
flick  2 种
bit7   2 种
row   14 种

总计约 840 个候选
```

对当前 state 枚举所有合法 `(note,row)`，套入两层约束：

```
q = (17 * note + 31 * row + state + 73 * idx) & 0xffff;

((q ^ (q >> 8)) & 0xff) == a

low_byte(
    rol32(
        (state ^ q) + ((note << 8) | row) + a,
        (idx & 7) + 1
    )
) == b
```

能留下来的候选极少。

第一条 note 的实际例子

header 处理完：

```
state = BA8D938A
```

第一条 `0x44` record：

```
idx = 16
a   = 04
b   = 49
```

枚举合法 `(note,row)` 后唯一候选：

```
note = 10
row  = 0C
new_state = 751A3249
```

因此：

```
第 16 个 note = 10 0C
```

然后用：

```
751A3249
```

去解下一条 `0x44`。

有些步骤可能出现多个候选，所以我用 DFS 保存分支：

```
dfs(k, state) {
    if (k == 20)
        check_outer_hash(chart);

    for (candidate in candidates(state, record[k])) {
        chart[2 * idx] = candidate.note;
        chart[2 * idx + 1] = candidate.row;
        dfs(k + 1, candidate.next_state);
    }
}
```

最后唯一 chart：

```
000c01070a072305140d0b062a06010b1008640408090105320a03050c0f6203100c740649070309
```

外层 hash 也正好通过，说明恢复无误。

给出完整脚本

```python
from pathlib import Path

MASK = 0xffffffff

def u32(x):
    return x & MASK

def rol32(x, n):
    x &= MASK
    n &= 31
    return ((x << n) | (x >> (32 - n))) & MASK if n else x

exe = Path("rev_untitled-encore/rev_untitled-encore/untitled-encore.exe").read_bytes()

# 找到嵌入的 ELF
elf_off = exe.find(b"\x7fELF")
assert elf_off >= 0
elf = exe[elf_off:]

# readelf 可确认 .rodata 位于 ELF+0x8f0，长度 0x1ac
rodata = elf[0x8f0 : 0x8f0 + 0x1ac]
records = rodata[0x28:]

# 解码字节码程序
prog = []
for off in range(0, len(records), 4):
    raw = records[off : off + 4]
    if len(raw) != 4:
        break
    op  = raw[0] ^ ((off * 17 + 0xa3) & 0xff)
    idx = raw[1] ^ ((off * 29 + 0x11) & 0xff)
    a   = raw[2] ^ ((off * 31 + 0x7b) & 0xff)
    b   = raw[3] ^ ((off * 37 + 0xc5) & 0xff)
    prog.append((op, idx, a, b))
    if op == 0xf0:
        break

buf   = [None] * 84
state = 0x31c3f00d
pos   = 0

# 0x21：恢复 header
while prog[pos][0] == 0x21:
    _, idx, a, b = prog[pos]
    buf[idx] = a
    state = u32((u32(state + a) ^ b) * 33 + idx)
    pos += 1

def note_candidates(state, idx, a, b):
    """0x44 指令的状态分支搜索"""
    result = []
    for x in range(256):
        if (x & 7) > 4:
            continue
        if ((x >> 3) & 3) > 2:
            continue
        for y in range(3, 17):
            q = (17 * x + 31 * y + state + 73 * idx) & 0xffff
            if ((q ^ (q >> 8)) & 0xff) != a:
                continue
            s = u32((state ^ q) + ((x << 8) | y) + a)
            s = rol32(s, (idx & 7) + 1)
            if (s & 0xff) != b:
                continue
            result.append((x, y, s))
    return result

# 0x44：状态分支搜索 20 个 note
states = [(state, buf)]
while prog[pos][0] == 0x44:
    _, idx, a, b = prog[pos]
    new_states = []
    for st, current in states:
        for x, y, new_st in note_candidates(st, idx, a, b):
            copied = current.copy()
            copied[12 + 2 * idx]     = x
            copied[12 + 2 * idx + 1] = y
            new_states.append((new_st, copied))
    states = new_states
    pos += 1

assert len(states) == 1
state, buf = states[0]

# 0x62：恢复尾部 32 bytes
while prog[pos][0] == 0x62:
    _, idx, a, b = prog[pos]
    table = buf[12 + ((7 * idx + 3) & 31)]
    value = (table * b + a + (state >> (8 * (idx & 3))) + idx) & 0xff
    buf[52 + idx] = value
    state = rol32(u32(state + value * (b | 1) + a), (idx & 7) + 1)
    pos += 1

chart = bytes(buf[12:52])
print("chart =", chart.hex())
```
