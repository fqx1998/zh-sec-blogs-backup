---
title: IDA Tracing
author: yring
blog_name: yring
blog_url: https://yring-me.com/
source_url: https://yring-me.com/2024/01/16/ida_tracing
published_at: '2024-01-16'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- reverse
- idapython
summary: 利用IDA的Tracing功能跟踪函数调用流程
license: 版权归原作者所有
content_hash: sha256:e829062ff48b7c4f7f79b095df9f42d3135ba8c8bb20abccb5de3434a8f01dc3
---

> **原文标题**：IDA Tracing
> **作者 / 博客**：yring（[yring](https://yring-me.com/)）
> **原文链接**：<https://yring-me.com/2024/01/16/ida_tracing>
> **发布日期**：2024-01-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

利用IDA的Tracing功能跟踪函数调用流程

题源AIS3，一道OLLVM控制流平坦化的题目

主逻辑很简单

![](./images/01.webp)

带一个43的参数运行，然后进入`state_machine`进行运算，最后与`k_target`数组逐字符比较，进入`state_machine`函数。

![截屏2024-01-16 21.36.09](./images/02.webp)

很明显的控制流平坦化，调用了大量的`state_xxx`函数，每个`state_xxx`函数操作也很简单，就是普通加减法。

![截屏2024-01-16 21.38.08](./images/03.webp)

现在就需要确定这些`state_xxx`函数的调用流程，这里就可以采取IDA自带的`tracing`功能，需要在调试的时候才能使用

![截屏2024-01-16 21.41.03](./images/04.webp)

如下就得到了所有的调用函数流程，为了更直观清晰，可以应用一点过滤器什么的，以便只得到`call`而不用`ret`

![截屏2024-01-16 21.42.58](./images/05.webp)

过滤后，导出文件

![截屏2024-01-16 21.44.24](./images/06.webp)

同时可以使用`ctrl+F5`得到整个程序的伪代码

![截屏2024-01-16 21.45.32](./images/07.webp)

然后就可以使用python进行处理，这里选择先手动将伪代码多余部分删除，只留下`state_xxx`函数

![截屏2024-01-16 21.46.31](./images/08.webp)

现在就可以更方便使用python进行处理，完整脚本如下

```python
call_file = open('trace.txt', 'r')

lines = call_file.readlines()

func_arr = []
for i in lines:
    info = i.split('\t')
    info_call_func = info[2]
    func = info_call_func.split('    ')[1]
    func_arr.append(func)

# print(func_arr)

code_file = open('stateful.c', 'r')
lines = code_file.readlines()

opcode = []
for i in func_arr:
    index = lines.index("_BYTE *__fastcall " + i + "(_BYTE *a1)\n")
    opcode.append(lines[index + 5].strip().replace("*a1", "a1[0]").replace(";",""))

# 以下是逆操作
opcode = opcode[::-1]
for i in opcode:
    index = i.index("=")
    if i[index - 1] == '+':
        print(i[:index - 1] + "-" + i[index:])
        continue
    if i[index - 1] == '-':
        print(i[:index - 1] + "+" + i[index:])
        continue
```

解密脚本如下

```python
a1 = [15, 119, 236, 51, 68, 22, 19, 89, 29, 66, 132, 117, 95, 228, 131, 192, 59, 193, 149, 207, 219, 51, 108, 210, 237,
      114, 95, 13, 116, 65, 91, 115, 160, 51, 83, 36, 2, 89, 116, 96, 51, 204, 125]

a1[5] -= a1[37] + a1[20]
a1[8] -= a1[14] + a1[16]
a1[17] -= a1[38] + a1[24]
a1[15] -= a1[40] + a1[8]
a1[37] -= a1[12] + a1[16]
a1[4] -= a1[6] + a1[22]
a1[10] += a1[12] + a1[22]
a1[18] -= a1[26] + a1[31]
a1[23] -= a1[30] + a1[39]
a1[4] -= a1[27] + a1[25]
a1[37] -= a1[27] + a1[18]
a1[41] += a1[3] + a1[34]
a1[13] -= a1[26] + a1[8]
a1[2] -= a1[34] + a1[25]
a1[0] -= a1[28] + a1[31]
a1[4] -= a1[7] + a1[25]
a1[18] -= a1[29] + a1[15]
a1[21] += a1[13] + a1[42]
a1[21] -= a1[34] + a1[15]
a1[7] -= a1[10] + a1[0]
a1[13] -= a1[25] + a1[28]
a1[32] -= a1[5] + a1[25]
a1[31] -= a1[1] + a1[16]
a1[1] -= a1[16] + a1[40]
a1[30] += a1[13] + a1[2]
a1[1] -= a1[15] + a1[6]
a1[7] -= a1[21] + a1[0]
a1[24] -= a1[20] + a1[5]
a1[36] -= a1[11] + a1[15]
a1[0] -= a1[33] + a1[16]
a1[19] -= a1[10] + a1[16]
a1[1] += a1[29] + a1[13]
a1[30] += a1[33] + a1[8]
a1[15] -= a1[22] + a1[10]
a1[20] -= a1[19] + a1[24]
a1[27] -= a1[18] + a1[20]
a1[39] += a1[25] + a1[38]
a1[23] -= a1[7] + a1[34]
a1[37] += a1[29] + a1[3]
a1[5] -= a1[40] + a1[4]
a1[17] -= a1[0] + a1[7]
a1[9] -= a1[11] + a1[3]
a1[31] -= a1[34] + a1[16]
a1[16] -= a1[25] + a1[11]
a1[14] += a1[32] + a1[6]
a1[6] -= a1[10] + a1[41]
a1[2] -= a1[11] + a1[8]
a1[0] += a1[18] + a1[31]
a1[9] += a1[2] + a1[22]
a1[14] -= a1[35] + a1[8]

for i in a1:
    print(chr(i & 0xff), end='')
#AIS3{4re_YOu_@_sTATEfUl_0r_StAT3L3S$_ctF3R}
```

最后要记得`&0xff`，因为源程序是字节型。

总结

1. 可以利用IDA的`tracing`功能得到函数调用流程并download下来
2. 可以利用`ctrl+F5`得到完整伪代码
3. 结合1，2并利用python，提取里面的规律得到完整加密流程
4. 搓！
