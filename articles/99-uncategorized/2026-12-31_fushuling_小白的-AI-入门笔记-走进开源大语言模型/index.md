---
title: 小白的 AI 入门笔记-走进开源大语言模型
author: fushuling
blog_name: fushulingのblog
blog_url: https://fushuling.com/
source_url: https://fushuling.com/index.php/2026/12/31/%E5%B0%8F%E7%99%BD%E7%9A%84-ai-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E8%B5%B0%E8%BF%9B%E5%BC%80%E6%BA%90%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B
published_at: '2026-12-31'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 模型参数量与数值精度 模型参数量（Number of Parameters） 我们在实验六中是这么计算 Min…
license: 版权归原作者所有
content_hash: sha256:08787d5e6b8774774aabc0a186fb785c5381a6f41dfd81b653a24153742dcad5
---

> **原文标题**：小白的 AI 入门笔记-走进开源大语言模型
> **作者 / 博客**：fushuling（[fushulingのblog](https://fushuling.com/)）
> **原文链接**：<https://fushuling.com/index.php/2026/12/31/%E5%B0%8F%E7%99%BD%E7%9A%84-ai-%E5%85%A5%E9%97%A8%E7%AC%94%E8%AE%B0-%E8%B5%B0%E8%BF%9B%E5%BC%80%E6%BA%90%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B>
> **发布日期**：2026-12-31 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 模型参数量与数值精度

### 模型参数量（Number of Parameters）

我们在实验六中是这么计算 MiniGPT 的参数数量的：

```
print(sum(
    p.numel() for p in model.parameters()
))
```

输出：

```
557070
```

这里的 557070 就代表我们的模型一共拥有 557070 个参数，包括 Embedding 矩阵中的每一个元素、各个线性层中的权重和偏置，以及 LayerNorm 中的可学习参数等。同样的道理，当我们看到一个大语言模型的名称中包含 7B 的时候，就代表这个模型大约拥有 70 亿个参数，这里的 B 是 Billion（十亿）的缩写：

| 模型参数量 | 实际参数数量 |
| --- | --- |
| 0.5M | 50 万 |
| 1M | 100 万 |
| 100M | 1 亿 |
| 0.5B | 5 亿 |
| 1B | 10 亿 |
| 7B | 70 亿 |
| 14B | 140 亿 |
| 32B | 320 亿 |
| 72B | 720 亿 |
| 671B | 6710 亿 |
| 1T | 1 万亿 |

如果按照这种命名方式，那么我们之前自己实现的 MiniGPT 甚至也可以拥有一个非常高大上的名字：

```
MiniGPT-0.56M
```

当然，模型名称中的参数数量通常都经过了一定程度的取整，并不是模型实际拥有的精确参数数量。那么现在就产生了一个问题，既然一个 7B 模型拥有大约 70 亿个参数，而每一个参数实际上都是一个数字，那么我们在计算机中存储这 70 亿个数字究竟需要多大的空间呢？

在回答这个问题之前，我们还需要先回顾一下计算机是如何存储数字的。

### 数值精度（Numerical Precision）

在我们之前查看 Embedding 矩阵的时候，经常能够看到类似于下面这样的向量：

```
[1.9269, 1.4873, 0.9007, -2.1055]
```

这些数字既包含正数，也包含负数，同时还拥有小数部分，因此我们通常会使用浮点数（Floating Point Number）来存储它们，在我们过去使用 C 或者 Java 之类的编程语言的时候都接触过以下几种数据类型：

| 数据类型 | 占用空间 |
| --- | --- |
| int32 | 4 Bytes |
| int64 | 8 Bytes |
| float32 | 4 Bytes |
| float64 | 8 Bytes |

虽然同样是存储一个小数，但是使用不同的数据类型，最终所占用的存储空间以及能够表示的精度也有所不同，例如，假设我们现在希望存储圆周率：

π=3.141592653589793…\pi=3.141592653589793\ldots

我们可以使用 PyTorch 创建几个拥有不同数据类型的张量：

```
import torch
import math
​
x = torch.tensor(
    [math.pi],
    dtype=torch.float64
)
​
print(x.item())
print(x.element_size())
```

输出：

```
3.141592653589793
8
```

其中，`element_size()` 代表张量中每一个元素所占用的字节数量，接下来，我们再尝试将其转换成其他几种数据类型：

```
for dtype in [
    torch.float64,
    torch.float32,
    torch.float16,
    torch.bfloat16
]:
​
    x = torch.tensor(
        [math.pi],
        dtype=dtype
    )
​
    print(
        dtype,
        x.item(),
        x.element_size()
    )
```

将结果整理成表格：

| 数据类型 | 存储之后的数值 | 占用空间 |
| --- | --- | --- |
| FP64 | 3.141592653589793 | 8 Bytes |
| FP32 | 3.1415927410125732 | 4 Bytes |
| FP16 | 3.140625 | 2 Bytes |
| BF16 | 3.140625 | 2 Bytes |

可以发现，虽然我们最开始传入的都是完全相同的圆周率，但是由于使用的数据类型不同，最终计算机中实际存储的数值也会存在一定的差异。那么，如果我们能够接受一定程度的精度损失，将之前使用 FP32 存储的模型参数全部转换成 FP16，是不是就可以直接节省一半的存储空间呢？

确实如此，不过，在此之前，我们先来看看这些不同的数据类型之间究竟有什么区别。

### FP32（Float32）

FP32 的全称为 32-bit Floating Point，也就是我们非常熟悉的单精度浮点数，一个 FP32 浮点数一共占用 32 个 bit，也就是 4 个 Byte，根据 IEEE 754 标准，这 32 个 bit 可以划分为三个部分：

| 组成部分 | 英文 | 占用位数 | 作用 |
| --- | --- | --- | --- |
| 符号位 | Sign | 1 | 判断数字的正负 |
| 指数位 | Exponent | 8 | 决定数值能够表示的范围 |
| 尾数部分 | Fraction | 23 | 决定数值能够表示的精细程度 |

我们可以通过一个非常简单的科学计数法来理解，假设现在有一个数字：

−1234500-1234500

我们可以将其表示为：

−1.2345×106-1.2345\times10^6

其中：

- `-` 决定了这个数字是一个负数。
- `6` 决定了这个数字大概处于什么数量级。
- `1.2345` 决定了这个数字具体有多大。

浮点数在计算机中的表示方式与之类似，只不过计算机通常使用的是二进制科学计数法，例如，对于一个规格化的 FP32 浮点数，其数值可以表示为：

(−1)S×(1.F)2×2E−127(-1)^S\times(1.F)_2\times2^{E-127}

这里大家不需要重新学习一遍 IEEE 754 的计算过程，只需要记住两个非常重要的概念：

- **指数位越多，通常能够表示的数值范围就越大。**
- **尾数部分的位数越多，在相同数量级下能够表示的数值就越精确。**

FP32 能够表示的最大有限正数约为：

3.4×10383.4\times10^{38}

并且通常能够提供大约 7 位十进制有效数字的精度，实际上，在之前的实验中，当我们执行以下代码时：

```
model = MiniGPT()

print(next(model.parameters()).dtype)
```

如果我们没有额外修改 PyTorch 的默认浮点数据类型，那么输出默认就是：

```
torch.float32
```

也就是说，我们之前训练的 MiniGPT 默认就是使用 FP32 来存储模型参数的。

### FP16（Float16）

FP16 的全称为 16-bit Floating Point，也叫作半精度浮点数，顾名思义，与 FP32 相比，它只需要使用 16 个 bit 来存储一个浮点数。

| 组成部分 | FP32 | FP16 |
| --- | --- | --- |
| 符号位 | 1 | 1 |
| 指数位 | 8 | 5 |
| 尾数部分 | 23 | 10 |
| 总位数 | 32 | 16 |
| 占用空间 | 4 Bytes | 2 Bytes |

可以发现，为了节省存储空间，FP16 同时减少了指数位以及尾数部分的位数，那么，这样做会产生什么影响呢？

首先，由于指数位从 8 位减少到了 5 位，因此 FP16 能够表示的数值范围大幅缩小：

| 数据类型 | 最大有限正数 | 最小正规格化正数 |
| --- | --- | --- |
| FP32 | 3.40 x 10^38 | 1.18 x 10^-38 |
| FP16 | 65504 | 6.10 x 10^-5 |

我们可以直接进行一个非常简单的测试：

```
x = torch.tensor(
    [100000.0],
    dtype=torch.float32
)

print(x)

print(x.to(torch.float16))
```

```
tensor([100000.])
tensor([inf], dtype=torch.float16)
```

由于 100000 已经超过了 FP16 能够表示的最大有限数值，因此在转换的过程中发生了上溢（Overflow），最终得到了正无穷。

同样的，如果我们尝试存储一个非常小的数字：

```
x = torch.tensor(
    [0.000000001],
    dtype=torch.float32
)

print(x)

print(x.to(torch.float16))
```

```
tensor([1.0000e-09])
tensor([0.], dtype=torch.float16)
```

由于这个数字过小，即使考虑 FP16 的非规格化数，也已经无法足够接近地表示它，因此最终被舍入成了 0，这涉及了下溢（Underflow）问题。

那么，对于深度学习来说，这会产生什么影响呢？对于我们之前学习过的梯度下降公式：

wnew=wold−η∂L∂ww_{\text{new}}
=
w_{\text{old}}
-\eta\frac{\partial L}{\partial w}

假设某个参数对应的梯度为：

∂L∂w=10−9\frac{\partial L}{\partial w}=10^{-9}

如果我们直接使用 FP16 存储这个梯度，它就有可能变成 0，导致原本应该存在的梯度信息丢失。

另一方面，即使梯度本身能够被正常表示，由于 FP16 的精度有限，当参数更新幅度非常小时，更新之后的参数也有可能与更新之前完全相同，例如：

```
x = torch.tensor(
    [1.0],
    dtype=torch.float16
)

print((x - 0.0001).item())
```

```
1.0
```

从数学角度来看：

1−0.0001=0.99991-0.0001=0.9999

但是由于 FP16 在这个数值附近无法精确表示 0.9999，因此经过舍入之后，最终又变回了 1。

很显然，如果这种情况在模型训练过程中频繁发生，会对模型的训练效果产生很显著的影响。

### BF16（BFloat16）

那么，我们能不能在依然只使用 16 个 bit 的情况下，尽可能保留 FP32 能够表示的数值范围呢？这就是 BF16（Brain Floating Point）所采用的设计思路，我们直接对比一下三种浮点数的组成部分：

| 组成部分 | FP32 | FP16 | BF16 |
| --- | --- | --- | --- |
| 符号位 | 1 | 1 | 1 |
| 指数位 | 8 | 5 | 8 |
| 尾数部分 | 23 | 10 | 7 |
| 总位数 | 32 | 16 | 16 |
| 占用空间 | 4 Bytes | 2 Bytes | 2 Bytes |

可以发现，BF16 保留了 FP32 完整的 8 位指数位，同时将尾数部分从原来的 23 位减少到了 7 位，这样一来，BF16 就能够在只占用 2 个字节的情况下，拥有与 FP32 非常接近的数值范围，我们可以继续使用之前的例子：

```
x = torch.tensor(
    [100000.0],
    dtype=torch.float32
)

print(x.item())
print(x.to(torch.float16).item())
print(x.to(torch.bfloat16).item())
```

```
100000.0
inf
99840.0
```

虽然 BF16 最终存储的数字与原来的 100000 存在一定的误差，但是至少它依然能够表示这个数量级的数字。

那么，是不是意味着 BF16 在所有情况下都要优于 FP16 呢？实际上，BF16 虽然拥有更大的数值范围，但是它的尾数部分却只有 7 位，因此在两者都能够正常表示的数值范围内，FP16 通常能够提供更高的精度，例如：

```
x = torch.tensor([1.001])

print(x.to(torch.float16).item())
print(x.to(torch.bfloat16).item())
```

```
1.0009765625
1.0
```

现在大家应该能够理解数值范围与数值精度之间的区别了：

| 数据类型 | 占用空间 | 最大有限正数 | 十进制有效数字 |
| --- | --- | --- | --- |
| FP64 | 8 Bytes | 1.80 x 10^308 | 15～17 位 |
| FP32 | 4 Bytes | 3.40 x 10^38 | 7 位 |
| FP16 | 2 Bytes | 65504 | 3～4 位 |
| BF16 | 2 Bytes | 3.39 x 10^38 | 2～3 位 |

对于深度学习来说，由于模型训练过程中涉及的参数、激活值以及梯度可能处于非常不同的数量级，因此在硬件支持的情况下，BF16 是一种非常常见的训练精度选择。

### 混合精度训练（Mixed Precision Training）

既然 FP32 拥有更高的精度，而 FP16 和 BF16 又能够节省大量的显存，并且在支持低精度计算的硬件上拥有更高的计算效率，那么我们能不能同时使用这几种数据类型呢？例如，对于神经网络中的矩阵乘法，我们使用 BF16 进行计算，而对于一些对数值精度比较敏感的操作，则继续使用 FP32。这种在训练过程中同时使用多种数值精度的方式，就叫作混合精度训练（Mixed Precision Training）。

以我们之前的训练代码为例：

```
optimizer.zero_grad()

logits = model(x)

loss = criterion(
    logits.reshape(-1, vocab_size),
    y.reshape(-1)
)

loss.backward()

optimizer.step()
```

如果我们希望在支持 BF16 的 GPU 上进行自动混合精度训练，那么可以使用 PyTorch 提供的 `autocast`：

```
optimizer.zero_grad()

with torch.autocast(
    device_type="cuda",
    dtype=torch.bfloat16
):

    logits = model(x)

    loss = criterion(
        logits.reshape(-1, vocab_size),
        y.reshape(-1)
    )

loss.backward()

optimizer.step()
```

在这个上下文中，PyTorch 会根据不同运算的特点，自动选择相应的计算精度，例如，在一种常见的混合精度训练方案中：

| 计算内容 | 使用的数据类型 |
| --- | --- |
| 模型主参数 | FP32 |
| 部分矩阵乘法 | BF16 |
| 部分激活值 | BF16 |
| 部分归一化及损失计算 | FP32 |
| 优化器状态 | FP32 |

如果使用 FP16 进行训练，还经常需要配合一种叫作 Loss Scaling（损失缩放）的技术，还记得刚刚提到的梯度下溢问题吗？假设某个参数的梯度为：

g=10−9g=10^{-9}

如果我们在反向传播之前，先将原来的 Loss 乘以一个较大的数字，比如乘上 65536 ：

L′=65536LL’=65536L

那么根据求导法则：

∂L′∂w=65536∂L∂w\frac{\partial L’}{\partial w}
=
65536\frac{\partial L}{\partial w}

此时，原本非常小的梯度就变成了：

g′=65536×10−9=0.000065536g’=65536\times10^{-9}
=0.000065536

这个数字已经可以被 FP16 正常表示了。

接下来，我们在更新模型参数之前，再将梯度按照相同的比例缩小回去，并在足够高的精度下完成参数更新，这就是 Loss Scaling 的基本思想，具体的实现方式等到后面进行模型微调的时候，我们再详细介绍。

## 大语言模型的推理机制

### 模型的内存与显存占用

经过前面的学习，我们已经知道了模型中的参数究竟是如何存储的，那么现在终于可以回答最开始的问题了——**一个拥有 70 亿参数的大语言模型，究竟需要多少显存才能够运行？**

首先，我们暂时不考虑模型运行过程中产生的其他开销，仅仅考虑存储模型参数本身需要消耗多少空间，由于每一个 FP32 参数需要占用 4 个字节，因此如果一个模型拥有 70 亿个参数，那么：

7×109×4=28×109 Bytes7\times10^9\times4
=28\times10^9\ Bytes

也就是大约 28GB。

但如果我们将模型参数全部转换成 FP16 或者 BF16：

7×109×2=14×109 Bytes7\times10^9\times2
=14\times10^9\ Bytes

也就是大约 14GB。

因此，模型权重占用的理论存储空间可以通过以下公式进行估算：

模型权重大小=参数数量×每个参数的位数8模型权重大小
=
参数数量\times\frac{每个参数的位数}{8}

我们可以直接计算一下不同规模模型在不同数值精度下的理论权重大小：

| 参数数量 | FP32 | FP16 / BF16 | INT8 | INT4 |
| --- | --- | --- | --- | --- |
| 0.5B | 2 GB | 1 GB | 0.5 GB | 0.25 GB |
| 1B | 4 GB | 2 GB | 1 GB | 0.5 GB |
| 3B | 12 GB | 6 GB | 3 GB | 1.5 GB |
| 7B | 28 GB | 14 GB | 7 GB | 3.5 GB |
| 14B | 56 GB | 28 GB | 14 GB | 7 GB |
| 32B | 128 GB | 64 GB | 32 GB | 16 GB |
| 72B | 288 GB | 144 GB | 72 GB | 36 GB |
| 671B | 2684 GB | 1342 GB | 671 GB | 335.5 GB |

这里统一按照十进制的 GB 进行计算，并且暂时忽略量化参数、文件元数据以及部分无法量化的网络层等额外开销。

顺便回顾一下我们之前实现的 MiniGPT：

557070×4=2228280 Bytes557070\times4=2228280\ Bytes

换算之后大约为 2.23 MB。

原来一个能够自行生成唐诗的 GPT 模型，其全部 FP32 权重居然只需要占用两 MB 左右的空间，我们也可以直接使用 PyTorch 计算一个模型的参数占用：

```
total_bytes = sum(
    p.numel() * p.element_size()
    for p in model.parameters()
)
​
print(total_bytes / 1024 ** 2, "MiB")
```

- `numel()` 代表当前张量中一共拥有多少个元素。
- `element_size()` 代表每一个元素占用多少个字节。

这里还需要注意一下 GB 和 GiB 的区别：

1GB=10003 Bytes1GiB=10243 Bytes1GB=1000^3\ Bytes\\
1GiB=1024^3\ Bytes

因此，之前计算出来的 14 GB 实际上约等于 13.04 GiB。

但在实际使用中，模型大小与实际显存占用其实会不一致。假设我们现在拥有一张 16GB 显存的 GPU，根据刚刚的计算，一个使用 FP16 存储的 7B 模型仅仅需要 14GB 的空间，那么，我们是不是一定能够在这张显卡上正常运行这个模型呢？

实际上还真不一定，因为除了模型权重本身之外，在模型运行过程中还需要存储大量的其他数据，比如我们之前实现 Self-Attention 时的代码里有：

```
Q = self.query(x)
K = self.key(x)
V = self.value(x)
​
scores = Q @ K.transpose(-2, -1)
​
weights = torch.softmax(scores, dim=-1)
​
out = weights @ V
```

这里涉及了两类完全不同的数据，第一类是模型本身的可训练参数：

```
self.query.weight
self.key.weight
self.value.weight
```

第二类则是在前向传播过程中，根据当前输入动态计算出来的中间结果：

```
Q
K
V
scores
weights
out
```

这些中间结果虽然没有被计入模型参数数量，但是它们同样需要占用内存或者显存，在深度学习中，神经网络各层在计算过程中产生的中间特征通常被称为激活值（Activations），因此，一个大语言模型在进行推理时，其显存占用主要包含以下几个部分：

| 组成部分 | 作用 |
| --- | --- |
| Model Weights | 存储模型参数 |
| Activations | 存储前向传播过程中的中间结果 |
| KV Cache | 缓存历史 Token 对应的 Key 和 Value |
| Temporary Buffers | 存储矩阵运算等操作所需要的临时数据 |
| Framework Overhead | CUDA 上下文、框架及内存分配器等额外开销 |

而其中，KV Cache 又是一个我们之前从来没有介绍过的东西。

### KV Cache（键值缓存）

在实验六中，假设我们希望生成以下内容：

> 春风吹箫起

那么整个生成过程为：

| 生成轮次 | 模型输入 | 生成结果 |
| --- | --- | --- |
| 1 | 春风 | 吹 |
| 2 | 春风吹 | 箫 |
| 3 | 春风吹箫 | 起 |

对应的核心代码为：

```
for _ in range(max_new_tokens):
​
    logits = model(x)
​
    logits = logits[:, -1, :]
​
    probs = torch.softmax(logits, dim=-1)
​
    next_token = torch.multinomial(
        probs, num_samples=1
    )
​
    x = torch.cat(
        [x, next_token],
        dim=1
    )
```

假设经过 Embedding、位置编码以及 LayerNorm 之后，「春」「风」「吹」分别对应以下向量：

| Token | 输入向量 |
| --- | --- |
| 春 | `[1, 2, 3, 4]` |
| 风 | `[2, 3, 4, 5]` |
| 吹 | `[3, 4, 5, 6]` |

假设模型训练完成之后，得到的 Query 权重矩阵为：

WQ=[1001011010100101]W_Q=
\begin{bmatrix}
1&0&0&1\\
0&1&1&0\\
1&0&1&0\\
0&1&0&1
\end{bmatrix}

输入「春风」，预测「吹」，此时我们的输入矩阵为：

X=[12342345]X=
\begin{bmatrix}
1&2&3&4\\
2&3&4&5
\end{bmatrix}

执行 Quey 的本质其实就是进行了一次矩阵乘法：

Q=XWQ=[12342345][1001011010100101]=[46556877]Q=XW_Q
=
\begin{bmatrix}
1&2&3&4\\
2&3&4&5
\end{bmatrix}
\begin{bmatrix}
1&0&0&1\\
0&1&1&0\\
1&0&1&0\\
0&1&0&1
\end{bmatrix}
=
\begin{bmatrix}
4&6&5&5\\
6&8&7&7
\end{bmatrix}

| Token | Query |
| --- | --- |
| 春 | `[4, 6, 5, 5]` |
| 风 | `[6, 8, 7, 7]` |

同样的道理，我们还需要计算对应的 Key 和 Value，此时我们就拥有了：

| Token | Query | Key | Value |
| --- | --- | --- | --- |
| 春 | q_1 | k_1 | v_1 |
| 风 | q_2 | k_2 | v_2 |

接下来才是我们熟悉的注意力计算，计算注意力分数、进行缩放、应用因果掩码、执行 Softmax、对 Value 进行加权求和，这个过程本质上就是在本来的向量信息中增加了对其他 Token 的注意力，假设我们最后预测得到的下一个 Token 是「吹」。

当我们输入「春风吹」，预测「箫」，此时输入矩阵变成了：

X=[123423453456]X=
\begin{bmatrix}
1&2&3&4\\
2&3&4&5\\
3&4&5&6
\end{bmatrix}

由于我们又进行了一次 `logits = model(x)` 计算 Logits，那么内部自然又会进行一次 Q K V 查询：

```
Q = self.query(x)
K = self.key(x)
V = self.value(x)
```

我们再来看一下这一次的 Query 是如何计算的：

Q=[123423453456][1001011010100101]=[4655687781099]Q=
\begin{bmatrix}
1&2&3&4\\
2&3&4&5\\
3&4&5&6
\end{bmatrix}
\begin{bmatrix}
1&0&0&1\\
0&1&1&0\\
1&0&1&0\\
0&1&0&1
\end{bmatrix}=
\begin{bmatrix}
4&6&5&5\\
6&8&7&7\\
8&10&9&9
\end{bmatrix}

我们将两次计算结果放在一起对比一下：

| Token | 第一轮 Query | 第二轮 Query | 是否重复计算 |
| --- | --- | --- | --- |
| 春 | `[4, 6, 5, 5]` | `[4, 6, 5, 5]` | 是 |
| 风 | `[6, 8, 7, 7]` | `[6, 8, 7, 7]` | 是 |
| 吹 | 无 | `[8, 10, 9, 9]` | 否 |

发现问题了吗？虽然我们仅仅增加了一个「吹」字，但是 PyTorch 并不知道之前已经计算过「春」「风」对应的 Query，因此它又老老实实地将整个矩阵乘了一遍，Key 和 Value 同样如此，这就是第一部分的重复计算。

此外，除了 Q、K、V，注意力计算也发生了重复，而且这部分的重复计算会随着上下文长度的增加变得更加严重，回到实验六中一个注意力头内部完整的前向传播过程：

```
def forward(self, x):
​
    B, T, C = x.shape
​
    # ① 计算 Q、K、V
    Q = self.query(x)
    K = self.key(x)
    V = self.value(x)
​
    # ② 计算注意力分数
    scores = Q @ K.transpose(-2, -1)
​
    # ③ 缩放
    scores = scores / math.sqrt(K.size(-1))
​
    # ④ 因果掩码
    mask = torch.ones(
        T, T,
        dtype=torch.bool,
        device=x.device
    ).tril()
​
    scores = scores.masked_fill(
        ~mask,
        float("-inf")
    )
​
    # ⑤ 计算注意力权重
    weights = torch.softmax(scores, dim=-1)
​
    # ⑥ 对 Value 加权求和
    return weights @ V
```

我们刚刚讲的重复计算，仅仅发生在第 1 步，实际上后续的步骤同样存在重复计算，当我们输入「春风」，使用 `scores = Q @ K.transpose(-2, -1)` 计算注意力分数：

QKT=[q1⋅k1q1⋅k2q2⋅k1q2⋅k2]QK^T=
\begin{bmatrix}
q_1\cdot k_1&q_1\cdot k_2\\
q_2\cdot k_1&q_2\cdot k_2
\end{bmatrix}

应用因果掩码之后得到：

| Query \ Key | 春 | 风 |
| --- | --- | --- |
| 春 | q_1 · k_1 | -∞ |
| 风 | q_2 · k_1 | q_2 · k_2 |

经过缩放和 Softmax 之后，我们得到了以下注意力权重：

| Query \ Key | 春 | 风 |
| --- | --- | --- |
| 春 | 1.0 | 0 |
| 风 | 0.3 | 0.7 |

那么两个 Token 对应的注意力输出为：

z1=1.0v1z2=0.3v1+0.7v2z_1=1.0v_1\\
z_2=0.3v_1+0.7v_2

当我们输入「春风吹」，此时注意力分数矩阵变成了：

| Query \ Key | 春 | 风 | 吹 |
| --- | --- | --- | --- |
| 春 | q_1 · k_1 | -∞ | -∞ |
| 风 | q_2 · k_1 | q_2 · k_2 | -∞ |
| 吹 | q_3 · k_1 | q_3· k_2 | q_3 · k_3 |

经过缩放和 Softmax 之后得到：

| Query \ Key | 春 | 风 | 吹 |
| --- | --- | --- | --- |
| 春 | **1.0** | **0** | 0 |
| 风 | **0.3** | **0.7** | 0 |
| 吹 | 0.2 | 0.3 | 0.5 |

那么三个 Token 对应的注意力输出为：

z1=1.0v1z2=0.3v1+0.7v2z3=0.2v1+0.3v2+0.5v3z_1=1.0v_1\\
z_2=0.3v_1+0.7v_2\\
z_3=0.2v_1+0.3v_2+0.5v_3

有没有发现，z_1 和 z_2 的计算结果其实和第一轮完全一样。

为什么会这样呢？还记得我们之前学习的因果掩码（Causal Mask）吗：

| Token | 第一轮能够看到的内容 | 第二轮能够看到的内容 |
| --- | --- | --- |
| 春 | 春 | 春 |
| 风 | 春风 | 春风 |
| 吹 | 无 | 春风吹 |

由于因果掩码的存在，「春」永远看不到后面的「风」和「吹」，「风」同样看不到后面的「吹」，因此，即使我们在序列末尾增加了一个新的 Token，前面两个 Token 能够看到的上下文也没有发生任何变化，**这就意味着，在关闭 Dropout、保持原有位置编号和前文不变的情况下，前面两个 Token 的注意力输出也不会发生变化**。

大家可能还会有一个疑问，第一层 Transformer Block 的输入来自 Embedding，比较容易理解，但是第二层 Transformer Block 的输入已经是第一层 Transformer Block 的输出了，它对应的 Q、K、V 难道也不会发生变化吗？

我们再回到实验六中的模型配置：

```
n_embd = 64
n_head = 4
n_layer = 2
```

我们的 MiniGPT 拥有两个 Transformer Block，每个 Block 拥有四个注意力头，整个模型的前向传播过程如下：

![](https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/2026/12/QQ_2026-12-26_21-47-43-26-2.png)

而每个 Transformer Block 内部的代码为：

```
def forward(self, x):
​
    x = x + self.dropout1(
        self.attn(self.ln1(x))
    )
​
    x = x + self.dropout2(
        self.ffn(self.ln2(x))
    )
​
    return x
```

我们逐层进行分析：

| 网络层 | 增加「吹」之后，「春」「风」的计算结果是否变化 | 原因 |
| --- | --- | --- |
| Token Embedding | 不变 | Token ID 没有变化 |
| Position Embedding | 不变 | 位置没有变化 |
| LayerNorm | 不变 | 每个 Token 独立进行归一化 |
| 第一层 Self-Attention | 不变 | 因果掩码阻止关注未来的 Token |
| 第一层 FFN | 不变 | 每个 Token 独立进行计算 |
| 第二层 Self-Attention | 不变 | 输入不变，且依然存在因果掩码 |
| 第二层 FFN | 不变 | 每个 Token 独立进行计算 |
| LM Head | 不变 | 输入和参数均未发生变化 |

所以，无论我们拥有 2 层、32 层还是 80 层这样的 Transformer Block，这个结论依然成立。

实际上，我们之前编写的生成代码中还有一个非常值得注意的地方：

```
logits = model(x)
​
logits = logits[:, -1, :]
```

假设我们输入的是「春风吹」，那么第一行代码已经计算出了三个位置对应的 Logits：

| 位置 | 根据什么进行预测 | 是否使用此次计算结果 |
| --- | --- | --- |
| 春 | 春 | 否 |
| 风 | 春风 | 否 |
| 吹 | 春风吹 | 是 |

**我们花费了大量的计算资源，将所有 Token 都重新进行了一遍前向传播，最后却仅仅取出了最后一个 Token 对应的预测结果。**

现在我们已经知道，之前的 Q、K、V 都不会发生变化，那么我们直接将之前计算得到的 Q、K、V 全部保存下来不就可以了吗？实际上，我们甚至可以做得更好。

假设现在我们已经生成了「吹」，希望根据「春风吹」预测下一个 Token，由于我们只关心最后一个 Token 的输出，因此我们只需要计算：

z3=Softmax⁡([q3⋅k1, q3⋅k2, q3⋅k3]dk)[v1v2v3]z_3=
\operatorname{Softmax}
\left(
\frac{
[q_3\cdot k_1,\ q_3\cdot k_2,\ q_3\cdot k_3]
}{\sqrt{d_k}}
\right)
\begin{bmatrix}
v_1\\
v_2\\
v_3
\end{bmatrix}

我们来看一下，这个公式中究竟需要哪些数据：

| 数据 | 是否需要 | 原因 |
| --- | --- | --- |
| q_1 | ❌ | 不需要重新计算「春」的输出 |
| q_2 | ❌ | 不需要重新计算「风」的输出 |
| q_3 | ✅ | 需要计算「吹」的输出 |
| k_1 | ✅ | 计算「吹」对「春」的注意力分数 |
| k_2 | ✅ | 计算「吹」对「风」的注意力分数 |
| k_3 | ✅ | 计算「吹」对自己的注意力分数 |
| v_1 | ✅ | 参与加权求和 |
| v_2 | ✅ | 参与加权求和 |
| v_3 | ✅ | 参与加权求和 |

假设我们现在需要计算「吹」这个位置的输出：

z吹=a1v春+a2v风+a3v吹z_{吹}
=
a_1v_{春}
+a_2v_{风}
+a_3v_{吹}

其中注意力权重 a1 a2 a3 的计算需要使用：

q吹⋅k春q吹⋅k风q吹⋅k吹q_{吹}\cdot k_{春} \\
q_{吹}\cdot k_{风} \\
q_{吹}\cdot k_{吹} \\

发现了吗？**每一个新的 Token 都需要使用之前所有 Token 的 Key 和 Value，但是完全不需要使用之前 Token 的 Query。 因为对于「春风吹」，我们只关心「吹」应该对「春」「风」「吹」分别分配多少注意力，而不需要再关心「春」和「风」是如何对其他 Token 分配注意力的，我们想看的，是最后一个 Token 在当前的上下文下会成语接龙出怎样的结果。**

因此，我们只需要将每一层 Transformer Block 中已经计算出来的 Key 和 Value 保存起来，后续生成新的 Token 时直接复用即可，**这也就是为什么我们将其称为 KV Cache，而非 QKV Cache。**

在使用 KV Cache 之前，我们是这样计算的：

| 生成轮次 | 输入 | 需要计算 Q、K、V 的 Token | 注意力分数矩阵形状 | 生成结果 |
| --- | --- | --- | --- | --- |
| 1 | 春风 | 春、风 | `[2, 2]` | 吹 |
| 2 | 春风吹 | 春、风、吹 | `[3, 3]` | 箫 |
| 3 | 春风吹箫 | 春、风、吹、箫 | `[4, 4]` | 起 |
| 4 | 春风吹箫起 | 春、风、吹、箫、起 | `[5, 5]` | ， |

而在使用 KV Cache 之后，我们只需要这么计算：

| 生成轮次 | 新输入 | 需要计算 Q、K、V 的 Token | 注意力分数矩阵形状 | 生成结果 |
| --- | --- | --- | --- | --- |
| 1 | 春风 | 春、风 | `[2, 2]` | 吹 |
| 2 | 吹 | 吹 | `[1, 3]` | 箫 |
| 3 | 箫 | 箫 | `[1, 4]` | 起 |
| 4 | 起 | 起 | `[1, 5]` | ， |

虽然第二轮我们只向模型输入了一个「吹」字，但是模型依然能够利用「春风吹」三个 Token 的信息，因为之前的 Key 和 Value 已经保存在了缓存中，并且新 Token 仍然使用正确的位置编号，假设我们已经拥有了 10000 个 Token，现在需要再生成一个新的 Token，那么对于单个注意力头来说，在处理第 10000 个位置时：

| 计算内容 | 不使用 KV Cache | 使用 KV Cache（前 9999 个位置已缓存） |
| --- | --- | --- |
| 需要计算 Query 的 Token 数量 | 10000 | 1 |
| 需要计算 Key 的 Token 数量 | 10000 | 1 |
| 需要计算 Value 的 Token 数量 | 10000 | 1 |
| 注意力分数矩阵形状 | `[10000, 10000]` | `[1, 10000]` |
| 朴素实现计算的注意力分数数量 | 100,000,000 | 10,000 |
| 需要经过 FFN 的 Token 数量 | 10000 | 1 |

也就是说，相对于最开始的那个例子，我们其实进行了两次优化，第一次优化里我们减少了 Q、K、V 的计算，原本我们需要计算：

Q=XWQ=[123423453456]=[4655687781099]Q=XW_Q=
\begin{bmatrix}
1&2&3&4\\
2&3&4&5\\
3&4&5&6
\end{bmatrix}=
\begin{bmatrix}
4&6&5&5\\
6&8&7&7\\
8&10&9&9
\end{bmatrix}

但是现在由于我们只关注最后一个 Token 的注意力，所以只需要计算最后一行：

q3=[3456]WQ=[81099]q_3=
\begin{bmatrix}
3&4&5&6
\end{bmatrix}
W_Q
=
\begin{bmatrix}
8&10&9&9
\end{bmatrix}

对于 K 和 V 同样只需要计算最后一行，不过原因有所不同：

- **之前的 Q 不需要重新计算，因为根本用不到了。**
- **之前的 K、V 不需要重新计算，因为已经保存下来了。**

第二次优化，我们减少了减少了注意力的计算，原本我们需要计算完整的注意力分数矩阵：

QKT=[q1⋅k1q1⋅k2q1⋅k3q2⋅k1q2⋅k2q2⋅k3q3⋅k1q3⋅k2q3⋅k3]QK^T=
\begin{bmatrix}
q_1\cdot k_1&q_1\cdot k_2&q_1\cdot k_3\\
q_2\cdot k_1&q_2\cdot k_2&q_2\cdot k_3\\
q_3\cdot k_1&q_3\cdot k_2&q_3\cdot k_3
\end{bmatrix}

但是现在由于我们只关心「吹」这个位置的输出，因此同样只需要计算最后一行：

q3KT=[q3⋅k1q3⋅k2q3⋅k3]q_3K^T=
\begin{bmatrix}
q_3\cdot k_1&q_3\cdot k_2&q_3\cdot k_3
\end{bmatrix}

假设经过缩放和 Softmax 之后得到：

[0.2,0.3,0.5][0.2,0.3,0.5]

那么最终也只需要计算：

z3=0.2v1+0.3v2+0.5v3z_3=0.2v_1+0.3v_2+0.5v_3

完全不需要再计算 z_1 和 z_2。

因此 KV Cache 保存的就是历史的 Key 和 Value，这样就不用重复计算了，当然，这种优化也存在一定的代价，我们需要额外的显存来保存每一层历史 Token 对应的 Key 和 Value，这也是为什么我们之前在介绍大语言模型显存占用的时候，会单独将 KV Cache 拿出来进行计算。

当然，这里还有一个小的坑点，假设我们第一次就向模型输入「春风吹」，之前并没有任何缓存，那么是不是也可以只计算「吹」的 Query 呢？**如果只有一层 Self-Attention，并且只关心最后一个位置的输出，那么确实可以。**但是还记得我们实验六中的 MiniGPT 拥有两个 Transformer Block 吗？

第一层 Transformer Block 的输出是第二层 Transformer Block 的输入，假设第一层只计算了「吹」的输出，那么第二层就无法获得「春」「风」经过第一层处理之后的向量，自然也就无法计算它们在第二层中对应的 Key 和 Value，因此，常规的大语言模型推理分为两个阶段。

| 阶段 | Prefill（预填充） | Decode（解码） |
| --- | --- | --- |
| 输入 | 春风吹 | 箫 |
| 是否已经拥有历史 KV Cache | 否 | 是 |
| 计算 Q、K、V | 所有输入 Token | 新增的 Token |
| 注意力计算 | 所有输入位置 | 最后一个位置 |
| KV Cache | 建立缓存 | 追加缓存 |
| 预测结果 | 箫 | 起 |

所以我们上面的分析对于 Decode 阶段完全成立，但对于首次输入的 Prefill 阶段，通常还需要计算所有 Token 的表示，为后续每一层建立完整的 KV Cache。

假设现在我们拥有一个采用标准多头注意力机制的大语言模型，其配置如下：

| 超参数 | 数值 |
| --- | --- |
| Batch Size | 1 |
| Transformer Block 数量 | 32 |
| Embedding 维度 | 4096 |
| 注意力头数量 | 32 |
| 每个注意力头的维度 | 128 |
| 上下文长度 | 4096 |
| 数值精度 | FP16 |

那么，对于其中一个 Transformer Block 来说，每一个 Token 都需要缓存一个 4096 维的 Key 向量和一个 4096 维的 Value 向量，因此，每一个 Token 在这一层所需要的缓存空间为：

2×4096×2=16384 Bytes2\times4096\times2=16384\ Bytes

其中：

- 第一个 2 代表 Key 和 Value。
- 4096 代表每个 Token 的 K、V 投影总维度。
- 最后一个 2 代表 FP16 每个元素占用两个字节。

由于我们的模型一共拥有 32 个 Transformer Block，并且每一层都需要维护自己独立的 KV Cache，因此整个模型每缓存一个 Token 就需要：

16384×32=524288 Bytes16384\times32=524288\ Bytes

也就是 512 KiB。

那么，当上下文长度达到 4096 的时候：

524288×4096=2147483648 Bytes524288\times4096
=2147483648\ Bytes

换算之后刚好为 2 GiB。

更加通用的计算公式为：

MKV=2×B×L×T×HKV×dhead×SM_{KV}
=
2\times B\times L\times T
\times H_{KV}\times d_{head}\times S

| 符号 | 含义 |
| --- | --- |
| B | Batch Size |
| L | Transformer Block 数量 |
| T | 当前缓存的 Token 数量 |
| H_KV} | Key、Value 的注意力头数量 |
| d_head | 每个注意力头的维度 |
| S | 每个元素占用的字节数 |
| 2 | 同时缓存 Key 和 Value |

使用刚刚假设的模型配置，我们可以计算一下不同上下文长度对应的 KV Cache 理论占用：

| 上下文长度 | KV Cache 占用 |
| --- | --- |
| 1024 | 0.5 GiB |
| 2048 | 1 GiB |
| 4096 | 2 GiB |
| 8192 | 4 GiB |
| 16384 | 8 GiB |
| 32768 | 16 GiB |
| 65536 | 32 GiB |
| 131072 | 64 GiB |

现在大家应该能够理解，为什么有些模型刚刚加载的时候明明显存还非常充足，但是随着对话内容越来越多，最终却出现了显存不足的问题。

### Prefill 与 Decode

上面提到过，LLM 的推理分为 Prefill（预填充）和 Decode（解码）两个阶段，当我们直接向模型发送一句：

> 你好。

模型可能很快就开始回答了，但是如果我们上传了一篇几万字的论文，然后让模型对其进行总结，那么在模型正式开始输出第一个字之前，往往需要等待一段时间，而一旦开始输出内容之后，生成速度又可能与之前相差不大，这就是因为这两个阶段导致的。

**在正式生成第一个 Token 之前，模型首先需要对用户输入的整个 Prompt 进行一次前向传播，并且构建对应的 KV Cache，这个过程就被称作 Prefill（预填充）**，假设我们输入：

```
请帮我总结下面这篇论文：……
```

经过 Tokenization 之后，一共拥有 10000 个 Token，那么在 Prefill 阶段，模型就需要处理这 10000 个 Token，并且计算出每一层对应的 Key 和 Value，将其保存到 KV Cache 中，由于这些输入 Token 都是已经知道的，因此模型可以并行处理多个位置，Prefill 完成之后，我们就可以利用最后一个位置对应的 Logits 采样得到第一个输出 Token。

在生成第一个 Token 之后，模型就进入了之前学习过的自回归生成阶段，这个过程就被称作 Decode（解码）。此时，模型每次只需要处理新生成的 Token，并且结合之前保存的 KV Cache，继续预测下一个 Token，整个过程如下：

![](https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/2026/12/QQ_2026-12-27_15-38-29-27-1.png)

我们可以简单对比一下两个阶段：

| 对比项 | Prefill | Decode |
| --- | --- | --- |
| 主要任务 | 处理已有输入 | 自回归生成后续内容 |
| 每次新增处理的 Token | 整个 Prompt 或其中一段 | 单条序列通常为 1 个 |
| 并行程度 | 较高 | 存在前后生成依赖 |
| KV Cache | 构建初始缓存 | 读取并更新缓存 |
| 常见性能瓶颈 | 计算能力 | 显存带宽，尤其在小批量场景下 |

这也就引出了大语言模型推理性能测试中经常出现的几个指标：

| 指标 | 全称 | 含义 |
| --- | --- | --- |
| TTFT | Time To First Token | 从发送请求到收到第一个 Token 的时间 |
| TPOT | Time Per Output Token | 后续每生成一个 Token 的平均耗时 |
| TPS | Tokens Per Second | 每秒生成的 Token 数量 |
| Throughput | 吞吐量 | 整个系统单位时间内能够处理的请求或 Token 数量 |

例如，一个模型在收到用户请求之后等待了 2 秒才开始输出内容，随后每秒生成 50 个 Token，那么：

```
TTFT = 2s
​
TPOT ≈ 20ms
​
生成速度 = 50 Tokens/s
```

## 大语言模型的训练开销

### 模型训练为什么更加消耗显存

到目前为止，我们已经知道了一个大语言模型在进行推理的时候，为什么需要占用比模型权重本身更多的显存，那么，为什么有些模型明明可以在一张消费级显卡上正常运行，但是一旦尝试进行训练，就会直接报出：

```
CUDA out of memory
```

也就是我们常说的 OOM（Out of Memory）。

还记得我们之前学习过的训练流程吗：

```
optimizer.zero_grad()
​
logits = model(x)
​
loss = criterion(logits, y)
​
loss.backward()
​
optimizer.step()
```

与模型推理相比，模型训练多出了两个非常重要的过程：

- 反向传播（Backward Propagation）。
- 参数更新（Parameter Update）。

而这两个过程恰好都需要额外保存大量的数据。

首先就是梯度（Gradients），假设我们的模型拥有 70 亿个可训练参数，在执行：

```
loss.backward()
```

之后，我们需要为每一个参与训练的参数计算并保存对应的梯度。

假设某一个线性层的权重矩阵形状为：

```
torch.Size([4096, 4096])
```

那么它对应的梯度矩阵形状同样为：

```
torch.Size([4096, 4096])
```

因此，如果我们采用 FP32 保存全部参数的梯度，那么仅仅是梯度这一部分就需要额外占用：

7×109×4=28GB7\times10^9\times4=28GB

其次是优化器状态（Optimizer States），对于上一章中我们刚刚学习过的 AdamW ，除了模型参数本身之外，AdamW 还需要为每一个可训练参数额外维护两组历史信息：

mt=β1mt−1+(1−β1)gtvt=β2vt−1+(1−β2)gt2m_t=\beta_1m_{t-1}+(1-\beta_1)g_t\\
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2

假设这两组数据都使用 FP32 进行存储，那么：

7×109×4×2=56GB7\times10^9\times4\times2=56GB

也就是说，一个 7B 模型，仅仅是 AdamW 优化器维护的两组状态，就需要占用 56GB 的显存。

还有一个问题就是激活值（Activations），假设我们现在拥有一个非常简单的神经网络：

```
x1 = layer1(x)
x2 = layer2(x1)
x3 = layer3(x2)
```

在进行普通推理的时候，一旦 `x1` 已经完成了它的使命，并且后续计算不再需要它，那么对应的中间结果就可以被释放或者复用。但是，在训练过程中，由于我们后面还需要进行反向传播，因此许多前向传播过程中产生的中间结果就需要被保留下来，对于矩阵乘法：

Y=XWY=XW

当我们需要计算 Loss 对权重矩阵 W 的梯度时：

∂L∂W=XT∂L∂Y\frac{\partial L}{\partial W}
=
X^T\frac{\partial L}{\partial Y}

可以发现，即使我们已经完成了前向传播，在后续计算梯度的时候依然需要使用当时的输入 X，这就是为什么训练过程中需要额外保存大量激活值，而激活值占用的显存又会受到以下因素的影响：

- Batch Size。
- 上下文长度。
- 模型特征维度。
- Transformer Block 数量。
- 使用的数据精度。
- Attention 的具体实现方式。

这也是为什么我们在训练模型时遇到了 OOM，通常会首先尝试降低 Batch Size 或者缩短上下文长度。

最后我们来估算一下训练显存，现在假设我们希望对一个 7B 模型进行全参数训练，并且采用 FP32 参数、FP32 梯度以及 FP32 AdamW 优化器状态，那么：

| 组成部分 | 每个参数占用 | 7B 模型占用 |
| --- | --- | --- |
| 模型参数 | 4 Bytes | 28 GB |
| 梯度 | 4 Bytes | 28 GB |
| Adam 一阶矩 | 4 Bytes | 28 GB |
| Adam 二阶矩 | 4 Bytes | 28 GB |
| 合计 | 16 Bytes | 112 GB |

如果采用一种常见的混合精度训练方案，同时维护一份低精度计算权重和一份 FP32 主权重，那么还可能出现以下情况：

| 组成部分 | 每个参数占用 | 7B 模型占用 |
| --- | --- | --- |
| FP16 计算权重 | 2 Bytes | 14 GB |
| FP32 主权重 | 4 Bytes | 28 GB |
| FP32 梯度 | 4 Bytes | 28 GB |
| Adam 一阶矩 | 4 Bytes | 28 GB |
| Adam 二阶矩 | 4 Bytes | 28 GB |
| 合计 | 18 Bytes | 126 GB |

并且，上面的计算甚至还没有考虑激活值、临时缓冲区等额外开销。

现在大家应该能够理解，为什么一张 24GB 显存的显卡可以相对轻松地运行某些 7B 模型，却很难直接对其进行普通的全参数 AdamW 训练了。那么，如果我们只有一张 24GB 甚至 8GB 显存的消费级显卡，又希望对一个 7B 模型进行微调，应该怎么办呢？这也就引出了我们后面需要学习的一系列优化技术：

| 技术 | 主要解决的问题 |
| --- | --- |
| Mixed Precision | 减少部分计算及中间结果的精度开销 |
| Quantization | 减少模型权重等张量的存储空间 |
| Gradient Accumulation | 使用多个小批次累积梯度，降低单次前向传播的显存需求 |
| Gradient Checkpointing | 通过重新计算部分中间结果节省激活值显存 |
| LoRA | 减少需要训练的参数及对应的梯度、优化器状态 |
| QLoRA | 结合模型量化与 LoRA 降低微调显存需求 |
| ZeRO / FSDP | 将训练状态分散到多个设备上 |

其中，我们现在先来学习一个非常常见的技术——模型量化。

## 模型量化（Quantization）

在之前学习 FP32、FP16 以及 BF16 的时候，我们已经知道，通过降低模型参数的存储精度，可以有效减少模型所占用的存储空间，那么，我们能不能进一步降低模型参数的精度呢？例如，将原本需要使用 32 个 bit 存储的浮点数，转换成仅仅需要 8 个 bit，甚至 4 个 bit 的整数进行存储，这就是模型量化（Quantization）的一种基本思路。

对于我们之前学习的有符号整数：

| 数据类型 | 占用位数 | 可以表示的整数范围 | 数值数量 |
| --- | --- | --- | --- |
| INT32 | 32 | -2^31～2^31-1 | 2^32 |
| INT16 | 16 | -32768～32767 | 65536 |
| INT8 | 8 | -128～127 | 256 |
| INT4 | 4 | -8～7 | 16 |

我们模型中的参数都是这样的小数：

```
[1.9269, 1.4873, 0.9007, -2.1055]
```

如果直接将它们转换成整数：

```
x = torch.tensor([
    1.9269,
    1.4873,
    0.9007,
    -2.1055
])
​
print(x.to(torch.int8))
```

```
tensor([1, 1, 0, -2], dtype=torch.int8)
```

在这种情况下大量的小数信息直接丢失了，模型量化究竟是如何将这些浮点数存储到整数中的呢？

首先介绍一种叫做线性量化（Linear Quantization）的方法，假设我们现在拥有以下权重向量：

```
[-1.0, -0.5, 0.0, 0.5, 1.0]
```

同时，我们希望使用 INT8 来存储这些参数，为了方便计算，这里采用一种简单的对称量化方式，将整数范围设置为 -127～127，我们首先计算出原始向量中绝对值最大的元素：

max⁡(|x|)=1.0\max(|x|)=1.0

然后计算一个缩放系数（Scale）：

Scale=1.0127≈0.007874Scale=\frac{1.0}{127}\approx0.007874

接下来，将原始的每一个浮点数除以这个缩放系数，然后进行四舍五入或最近整数舍入：

q=round⁡(xScale)q=\operatorname{round}\left(\frac{x}{Scale}\right)

| 原始浮点数 | 除以 Scale | 量化后的整数 |
| --- | --- | --- |
| -1.0 | -127 | -127 |
| -0.5 | -63.5 | -64 |
| 0.0 | 0 | 0 |
| 0.5 | 63.5 | 64 |
| 1.0 | 127 | 127 |

这样，我们就成功地将原本的浮点数向量转换成了一个整数向量：

```
[-127, -64, 0, 64, 127]
```

同时，我们还需要额外保存之前计算出来的 Scale。

那么，当我们需要使用这些参数进行计算的时候，只需要再乘以之前的 Scale 即可：

x^=q×Scale\hat{x}=q\times Scale

这个过程就叫作反量化（Dequantization）：

| 原始浮点数 | 量化后的整数 | 反量化结果 |
| --- | --- | --- |
| -1.0 | -127 | -1.000000 |
| -0.5 | -64 | -0.503937 |
| 0.0 | 0 | 0.000000 |
| 0.5 | 64 | 0.503937 |
| 1.0 | 127 | 1.000000 |

可以发现，虽然部分数值存在一定程度的误差，但是我们依然能够近似地恢复出原来的浮点数，这就是一种最基础的对称线性量化方法，对应的代码也非常简单：

```
import torch
​
weights = torch.tensor([
    -1.0, -0.5, 0.0, 0.5, 1.0
])
​
# 计算缩放系数
scale = weights.abs().max() / 127
​
# 量化
quantized = torch.round(
    weights / scale
).clamp(-127, 127).to(torch.int8)
​
# 反量化
dequantized = quantized.float() * scale
​
print("原始权重：", weights)
print("缩放系数：", scale)
print("量化结果：", quantized)
print("反量化结果：", dequantized)
```

那么，如果我们继续降低存储精度，将 INT8 修改成 INT4 呢？我们依然使用刚刚的例子，为了方便进行对称量化，这一次将整数范围设置为 -7～7：

Scale=1.07≈0.142857Scale=\frac{1.0}{7}
\approx0.142857

| 原始浮点数 | 量化后的整数 | 反量化结果 |
| --- | --- | --- |
| -1.0 | -7 | -1.000000 |
| -0.5 | -4 | -0.571429 |
| 0 | 0 | 0.000000 |
| 0.5 | 4 | 0.571429 |
| 1.0 | 7 | 1.000000 |

将两次量化结果进行对比：

| 原始参数 | INT8 反量化 | INT4 反量化 |
| --- | --- | --- |
| -1.0 | -1.000000 | -1.000000 |
| -0.5 | -0.503937 | -0.571429 |
| 0 | 0 | 0 |
| 0.5 | 0.503937 | 0.571429 |
| 1.0 | 1.000000 | 1.000000 |

可以发现，随着量化位数的减少，能够表示的不同数值数量也会减少，因此量化误差可能会进一步增大，这也是为什么我们平时下载一个模型的量化版本时，经常能够看到不同量化精度的版本。

这里我们就能明白，量化本质是把连续浮点映射到离散整数网格：

x≈round(x/S)⋅Sx \approx \text{round}(x/S) \cdot S

- **INT8**：在相同数值区间内有 2^8 = 256 级刻度，相邻刻度间隔小；以 -1~1 对称量化为例，Scale≈1/127≈0.007874，0.5 对应整数 64，反量化 64×0.007874≈0.503937。
- **INT4**：只有 2^4 = 16 级刻度，Scale≈1/7≈0.142857；0.5 只能落到最接近的整数 4，反量化 4×0.142857≈0.571429，绝对误差约 0.0714。

也就是说，位宽越低，网格越粗，**四舍五入造成的舍入偏差**就越大；落在两个刻度中间的值，误差甚至可达半个步长：

|e|max⁡≈S/2|e|_{\max} \approx S/2

假设我们现在拥有以下权重向量：

```
[0.1, 0.2, 0.3, 0.4, 100, 200, 300, 400]
```

按照刚刚学习过的 INT8 量化方式：

Scale=400127≈3.1496Scale=\frac{400}{127}\approx3.1496

那么量化之后的结果为：

```
[0, 0, 0, 0, 32, 64, 95, 127]
```

大家应该已经发现问题所在了，由于后面几个参数的数值过大，导致整个向量使用的 Scale 也变得非常大，前面四个原本完全不同的参数，在量化之后居然全部变成了 0。那么，我们能不能将这个向量划分为多个不同的组，让每一组拥有自己独立的缩放系数呢？例如：

```
Group 1：[0.1, 0.2, 0.3, 0.4]
​
Group 2：[100, 200, 300, 400]
```

分别计算 Scale：

Scale1=0.4127Scale2=400127Scale_1=\frac{0.4}{127}\\
Scale_2=\frac{400}{127}

最终两个组量化后的结果都为：

```
Group 1：[32, 64, 95, 127]
​
Group 2：[32, 64, 95, 127]
```

虽然两个组量化之后拥有完全相同的整数，但是由于它们分别保存了不同的 Scale，因此在反量化之后依然能够恢复出不同数量级的数值，这种方式就叫作分组量化（Group-wise Quantization），在实际量化过程中，我们可以根据需求选择不同的量化粒度：

| 量化方式 | 基本思想 |
| --- | --- |
| Per-Tensor | 整个张量共用一组量化参数 |
| Per-Channel | 每个通道使用独立的量化参数 |
| Per-Group | 每一组元素使用独立的量化参数 |

量化粒度越细，通常越有机会降低量化误差，但是同时也需要保存更多的缩放系数等额外信息，这也是为什么我们之前通过公式计算出来的 7B 模型 INT4 权重理论大小为 3.5GB，但是实际下载的量化权重文件却经常会大于这个数字。

这里我们来思考另外一个事，量化之后的模型还是原来的模型吗？假设我们现在将一个 7B 的 FP16 模型量化成了 INT4 模型，那么它的参数数量是不是就变成了原来的四分之一呢？当然不会，因为模型量化主要改变的是参数的存储表示方式：

| 对比项 | FP16 模型 | INT4 量化模型 |
| --- | --- | --- |
| 参数数量 | 70 亿 | 70 亿 |
| 每个量化权重占用 | 16 bit | 4 bit |
| 理论权重数据大小 | 14 GB | 3.5 GB |
| 原始网络架构 | 保持 | 通常保持 |
| 参数精度 | 较高 | 较低 |

并且，即使我们将一个模型的权重量化成了 INT4，也不意味着整个模型中的所有运算都会使用 INT4 来完成，例如，我们可以使用 INT4 存储模型权重，在执行某些矩阵乘法时，将相应的权重块反量化成 BF16 参与计算，因此，大家还需要区分两个概念：

- **存储精度（Storage Precision）**：模型参数以什么样的数据类型进行存储。
- **计算精度（Compute Precision）**：模型实际执行运算时使用的数据类型。

除了我们刚刚学习过的最基础的量化方式之外，在实际使用开源大语言模型的过程中，我们还经常能够看到以下名词：

| 名称 | 基本介绍 |
| --- | --- |
| PTQ | Post-Training Quantization，模型训练完成之后再进行量化 |
| QAT | Quantization-Aware Training，在训练过程中模拟量化带来的影响 |
| GPTQ | 利用近似二阶信息降低权重量化误差 |
| AWQ | 根据激活值信息识别并保护重要的权重通道 |
| NF4 | 针对近似正态分布的权重设计的 4 bit 数值表示方式 |
| GGUF | 常用于本地模型推理的文件格式，能够存储多种量化类型的模型 |

这里需要注意，GGUF 属于模型文件格式，而 GPTQ、AWQ 属于量化方法，它们并不处于同一个概念层次，现阶段我们暂时不需要深入研究这些量化算法的具体实现，只需要理解模型量化的目的以及基本原理即可，在后续学习 QLoRA 的时候，我们还会再次涉及这些知识。

## Hugging Face 与开源模型

### Hugging Face 生态

到目前为止，我们已经知道了一个大语言模型究竟需要占用多少存储空间，以及如何通过模型量化来降低显存的占用。那么，接下来我们应该到哪里去获取这些已经训练好的大语言模型呢？假设我们希望寻找某一个开源项目，那么我们通常会直接在 GitHub 上搜索对应的代码仓库，然后将其克隆到本地进行使用。而在机器学习领域，同样存在一个非常类似的平台——[Hugging Face](https://huggingface.co/)，它就是这样一个类似于 Github 的专门用于托管和分享机器学习模型、数据集以及相关应用的平台。

除了托管模型之外，Hugging Face 还提供了一系列与模型训练、推理以及数据处理相关的开源工具：

| 项目 | 主要作用 |
| --- | --- |
| Hugging Face Hub | 托管模型、数据集以及相关资源 |
| Transformers | 提供大量预训练模型的架构实现、加载以及推理功能 |
| Tokenizers | 实现高性能的文本编码和解码 |
| Datasets | 加载及处理训练数据集 |
| Safetensors | 存储和加载模型权重 |
| Accelerate | 简化不同计算设备及分布式训练环境的管理 |
| PEFT | 提供 LoRA 等参数高效微调方法 |
| TRL | 提供 SFT、DPO、GRPO 等后训练工具 |

那么，这些东西与我们之前一直使用的 PyTorch 又是什么关系呢？之前我们是这么定义 MiniGPT 的：

```
class MiniGPT(nn.Module):
​
    def __init__(self):
        super().__init__()
​
        self.token_embedding = nn.Embedding(...)
​
        self.blocks = nn.Sequential(...)
​
        self.lm_head = nn.Linear(...)
​
    def forward(self, ids):
​
        ...
```

假设现在我们希望运行一个已经训练好的 Qwen 模型，理论上来说，我们完全可以自己阅读 Qwen 的技术报告，使用 PyTorch 重新实现它的网络结构，然后将官方发布的模型权重加载进去。但是，如果每次运行一个不同的大语言模型，都需要我们自己重新实现一遍对应的神经网络，似乎有些过于麻烦了。实际上，Transformers 库已经帮助我们完成了其中的大量工作。

以我们之前学习过的概念来理解：

| 之前自己实现的内容 | Hugging Face 中对应的内容 |
| --- | --- |
| `class MiniGPT(nn.Module)` | 对应的模型架构实现 |
| `encode()`、`decode()` | Tokenizer |
| `n_embd`、`n_head`、`n_layer` | 模型配置 Config |
| `model.load_state_dict()` | 预训练权重加载流程 |
| `generate()` | 模型自带的文本生成接口 |
| `best_model.pt` | 模型配置、权重及 Tokenizer 等文件 |

这也是为什么很多人在使用 Hugging Face 加载一个拥有几十亿参数的大语言模型时，仅仅需要编写几行代码，复杂的网络结构依然存在，只不过已经由对应的框架提前实现了。

### 开源大语言模型的文件结构

之前在实验六中，我们使用以下代码将训练完成的 MiniGPT 保存了下来：

```
torch.save(
    {
        "model_state_dict": model.state_dict(),
        "vocab": vocab,
        "vocab_size": vocab_size,
        "block_size": block_size,
        "n_embd": n_embd,
        "n_head": n_head,
        "n_layer": n_layer,
        "dropout": dropout,
        "epoch": epoch + 1,
        "val_loss": val_loss
    },
    "best_model.pt"
)
```

整个模型最终只对应一个 `best_model.pt` 文件。

一个真正的开源大语言模型在发布的时候又是如何存储这些信息的呢？接下来我们就以一个非常适合入门学习的小参数模型 [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/main) 为例，打开它的模型仓库，可以看到以下文件：

| 文件名称 | 文件大小 | 作用 |
| --- | --- | --- |
| LICENSE | 11.3 KB | 模型许可证 |
| README.md | 4.92 KB | 模型介绍 |
| config.json | 659 Bytes | 模型架构及超参数配置 |
| generation_config.json | 242 Bytes | 文本生成相关配置 |
| merges.txt | 1.67 MB | BPE 合并规则 |
| model.safetensors | 988 MB | 模型权重 |
| tokenizer.json | 7.03 MB | Tokenizer 的完整编码配置 |
| tokenizer_config.json | 7.31 KB | Tokenizer 相关配置 |
| vocab.json | 2.78 MB | 词表及 Token ID 映射 |

相信大家在经过之前几个章节的学习之后，对于其中很多文件的作用都已经能够猜个大概了。

我们首先来看一下 `config.json`，这个文件中保存了模型的核心架构以及超参数信息，以下为该模型实际配置中的部分内容：

```
{
    "architectures": [
        "Qwen2ForCausalLM"
    ],
    "model_type": "qwen2",
    "hidden_size": 896,
    "intermediate_size": 4864,
    "num_attention_heads": 14,
    "num_hidden_layers": 24,
    "num_key_value_heads": 2,
    "max_position_embeddings": 32768,
    "vocab_size": 151936,
    "hidden_act": "silu",
    "rms_norm_eps": 1e-06,
    "rope_theta": 1000000.0,
    "tie_word_embeddings": true,
    "torch_dtype": "bfloat16",
    "use_cache": true
}
```

我们直接将其与之前自己实现的 MiniGPT 进行对比。

| 配置 | MiniGPT | Qwen2.5-0.5B | 含义 |
| --- | --- | --- | --- |
| vocab_size | 3534 | 151936 | 模型词表维度 |
| hidden_size | 64 | 896 | 每个 Token 的特征维度 |
| intermediate_size | 256 | 4864 | FFN 中间层维度 |
| num_attention_heads | 4 | 14 | Query 注意力头数量 |
| num_key_value_heads | 4 | 2 | KV 注意力头数量 |
| num_hidden_layers | 2 | 24 | Transformer Block 数量 |
| max_position_embeddings | 25 | 32768 | 最大配置位置长度 |
| hidden_act | ReLU | SiLU | 激活函数 |
| tie_word_embeddings | False | True | 是否共享输入与输出权重 |
| torch_dtype | FP32 | BF16 | 权重数据类型配置 |
| use_cache | 未实现 | True | 是否默认使用 KV Cache |

可以发现，虽然两个模型的参数数量相差了接近 900 倍，但是其中大量的配置都能够与我们之前学习过的知识一一对应起来。不过，这里似乎也出现了一些我们之前没有见过的东西：

- 为什么注意力头数量为 14，而 Key 和 Value 的注意力头数量却只有 2？
- 为什么 FFN 的中间层维度是 4864，并不是 896 的 4 倍？
- `rms_norm_eps` 是什么？之前的 LayerNorm 去哪里了？
- `rope_theta` 又是什么？
- 为什么要将 Token Embedding 和 LM Head 的权重共享起来？

这些实际上就涉及了现代大语言模型在原始 Transformer 架构基础上所进行的一系列改进，我们后面再分别进行介绍。

接着我们看到 `model.safetensors`，这是整个模型仓库中体积最大的一个文件，也是我们平时所说的模型权重文件，我们之前保存 MiniGPT 模型时使用了：

```
model.state_dict()
```

实际上，`model.safetensors` 存储的核心内容与之非常类似，主要就是各个网络层所对应的张量及其名称，Safetensors 是一种专门用于存储张量的文件格式，采用结构化的张量描述及二进制数据进行存储，那么，为什么一个 0.5B 模型的权重文件大小恰好为 988 MB 呢？

根据模型配置：

```
"torch_dtype": "bfloat16"
```

我们已经知道，一个 BF16 参数需要占用两个字节，而这个模型实际拥有的独立参数数量为 494032768 个，具体的计算过程我们在后面介绍完模型架构之后再进行验证，因此：

494032768×2=988065536 Bytes≈988.07 MB494032768\times2=988065536\ Bytes\approx988.07\ MB

对于一些参数量更加庞大的模型，由于单个权重文件过大，通常还会将其拆分成多个文件，例如：

```
model-00001-of-00004.safetensors
model-00002-of-00004.safetensors
model-00003-of-00004.safetensors
model-00004-of-00004.safetensors
model.safetensors.index.json
```

这种方式通常被称为权重分片（Weight Sharding），其中，`model.safetensors.index.json` 负责记录每一个参数具体存储在哪个权重文件中，这些分片共同组成一个完整的模型。

接下来我们看到 `vocab.json` 与 `merges.txt`，在上一章学习 BPE 的时候我们提到，一个 BPE Tokenizer 训练完成之后，会得到两个非常重要的东西：

- 词表（Vocabulary）。
- 合并规则（Merge Rules）。

这两个文件恰好就对应了我们之前学习过的这两部分内容，例如，一个简化的 `vocab.json` 可能如下：

```
{
    "l": 0,
    "o": 1,
    "w": 2,
    "e": 3,
    "s": 4,
    "t": 5,
    "n": 6,
    "lo": 7,
    "low": 8
}
```

而 `merges.txt` 则可能为：

```
l o
lo w
```

在对新的文本进行 Tokenization 时，就可以根据这些已经学习到的规则完成编码。

除了词表以及合并规则之外，一个完整的 Tokenizer 还可能涉及以下内容：

- 如何对原始文本进行规范化处理。
- 如何对文本进行预切分。
- 使用哪一种分词算法。
- 如何处理特殊 Token。
- 如何将 Token ID 解码回原始文本。

`tokenizer.json` 通常包含了这些核心的 Tokenizer 实现所需要的数据，而 `tokenizer_config.json` 则主要负责保存 Tokenizer 在模型中的相关配置，例如特殊 Token、Tokenizer 类型以及后面将要学习的 Chat Template 等。

另一个重要的东西是 `generation_config.json`，在之前我们是这样实现的文本生成函数：

```
result = generate(
    model,
    prompt="春风",
    temperature=0.9,
    top_k=20,
    top_p=1.0,
    seed=42
)
```

其中的 Temperature、Top-K、Top-P 等参数，决定了模型应该如何根据计算出来的 Logits 选择下一个 Token，那么，对于开源大语言模型来说，同样可以提前保存一组默认的文本生成参数，这些信息就可以存储在 `generation_config.json` 中。

例如，一个简化的生成配置可能如下：

```
{
    "do_sample": true,
    "temperature": 0.7,
    "top_k": 20,
    "top_p": 0.9,
    "eos_token_id": 151645
}
```

现在，我们就可以将之前自己实现的 MiniGPT 保存方式与真正的开源大语言模型进行一次完整的对比。

| MiniGPT 中的内容 | 开源模型中对应的文件或组件 |
| --- | --- |
| `model.state_dict()` | model.safetensors |
| `n_embd` | config.json 中的 hidden_size |
| `n_head` | config.json 中的 num_attention_heads |
| `n_layer` | config.json 中的 num_hidden_layers |
| `block_size` | config.json 中的 max_position_embeddings |
| `vocab`、`stoi`、`itos` | vocab.json、tokenizer.json 等 |
| Tokenizer 编码规则 | tokenizer.json、merges.txt 等 |
| `temperature`、`top_k`、`top_p` | generation_config.json |
| `class MiniGPT` | Transformers 中对应的模型架构代码 |

可以发现，一个看起来非常复杂的大语言模型仓库，其中存储的大部分内容实际上都是我们之前已经接触过的东西。

## 现代大语言模型的架构

在上一节中，我们通过对比 MiniGPT 和 Qwen2.5-0.5B-Instruct 的模型配置，发现虽然两者的参数数量相差了接近 900 倍，但是它们在模型架构上依然存在着大量的相似之处。

不过，在阅读 `config.json` 的时候，我们也发现了许多之前从来没有接触过的配置，例如：

```
{
    "hidden_act": "silu",
    "hidden_size": 896,
    "intermediate_size": 4864,
    "num_attention_heads": 14,
    "num_hidden_layers": 24,
    "num_key_value_heads": 2,
    "rms_norm_eps": 0.000001,
    "rope_theta": 1000000.0,
    "tie_word_embeddings": true,
    "vocab_size": 151936
}
```

其中，为什么注意力头的数量为 14，但是 Key 和 Value 的注意力头数量却只有 2？为什么我们之前使用的 ReLU 激活函数变成了 SiLU？为什么我们找不到之前定义的位置 Embedding 层了？

实际上，自从 2017 年 Transformer 架构被提出以来，研究人员一直在尝试对其进行各种各样的改进，而如今我们使用的大语言模型，大多已经在原始 Transformer 架构的基础上进行了许多优化，不过大家也不用担心，这些改进并没有改变我们之前学习过的 Transformer 的基本工作原理。

### 从 MiniGPT 到 Qwen

在实验六中我们是这么实现的 Transformer Block ：

```
class TransformerBlock(nn.Module):
​
    def __init__(self, dim, num_heads, dropout=0.1):
        super().__init__()
​
        self.attn = MultiHeadAttention(
            dim, num_heads
        )
​
        self.ffn = FeedForward(dim)
​
        self.ln1 = nn.LayerNorm(dim)
        self.ln2 = nn.LayerNorm(dim)
​
        self.dropout1 = nn.Dropout(dropout)
        self.dropout2 = nn.Dropout(dropout)
​
    def forward(self, x):
​
        x = x + self.dropout1(
            self.attn(self.ln1(x))
        )
​
        x = x + self.dropout2(
            self.ffn(self.ln2(x))
        )
​
        return x
```

而 Qwen2.5 中的 Transformer Block，如果我们暂时忽略 KV Cache、位置编码以及一些工程实现上的细节，将其简化之后，大致就是：

```
class QwenBlock(nn.Module):
​
    def __init__(self, config):
        super().__init__()
​
        self.attn = GroupedQueryAttention(config)
​
        self.ffn = SwiGLU(config)
​
        self.norm1 = RMSNorm(config.hidden_size)
        self.norm2 = RMSNorm(config.hidden_size)
​
    def forward(self, x):
​
        x = x + self.attn(self.norm1(x))
​
        x = x + self.ffn(self.norm2(x))
​
        return x
```

可以发现，整个 Transformer Block 的主体结构依然是我们非常熟悉的注意力机制、前馈神经网络、归一化以及残差连接，我们可以将两个模型进行一次更加详细的对比：

| 组件 | MiniGPT | Qwen2.5-0.5B |
| --- | --- | --- |
| 模型架构 | Decoder-only Transformer | Decoder-only Transformer |
| Token Embedding | 可学习的 Embedding | 可学习的 Embedding |
| 位置编码 | 可学习的绝对位置编码 | RoPE |
| 归一化 | LayerNorm | RMSNorm |
| 注意力机制 | MHA | GQA |
| FFN | 普通前馈神经网络 | SwiGLU |
| 激活函数 | ReLU | SiLU |
| 残差连接 | 有 | 有 |
| 归一化位置 | Pre-Norm | Pre-Norm |
| 权重共享 | 否 | 是 |
| 特征维度 | 64 | 896 |
| FFN 中间维度 | 256 | 4864 |
| Transformer Block 数量 | 2 | 24 |
| Query Head 数量 | 4 | 14 |
| Key、Value Head 数量 | 4 | 2 |
| 最大上下文长度 | 25 | 32768 |
| 模型参数数量 | 557,070 | 494,032,768 |

接下来，我们就逐个了解一下这些新的组件究竟解决了什么问题。

### RMSNorm 与 LayerNorm

还记得我们之前为什么需要进行归一化吗？随着神经网络层数的不断增加，中间计算结果的数值尺度可能会发生较大的变化，从而影响模型训练的稳定性。因此，我们希望通过某种方式对这些数值进行调整，使其保持在一个相对稳定的范围内，在实验六中，我们使用的是 LayerNorm：

```
self.ln1 = nn.LayerNorm(dim)
self.ln2 = nn.LayerNorm(dim)
```

假设现在某一个 Token 对应的特征向量为：

x=[1,2,3,4]x=[1,2,3,4]

我们回顾一下 LayerNorm 的计算过程，首先计算所有特征的平均值：

μ=1+2+3+44=2.5\mu=\frac{1+2+3+4}{4}=2.5

然后计算方差：

σ2=14∑i=14(xi−μ)2=(−1.5)2+(−0.5)2+0.52+1.524=1.25\sigma^2=\frac{1}{4}\sum_{i=1}^{4}(x_i-\mu)^2
=\frac{(-1.5)^2+(-0.5)^2+0.5^2+1.5^2}{4}
=1.25

接下来，将每个特征减去平均值，再除以标准差：

x^i=xi−μσ2+ϵ\hat{x}_i=\frac{x_i-\mu}{\sqrt{\sigma^2+\epsilon}}

暂时忽略用于防止分母为零的 ε，我们可以得到：

x^≈[−1.342,−0.447,0.447,1.342]\hat{x}\approx[-1.342,-0.447,0.447,1.342]

此时，这个向量的平均值为 0，方差为 1。

最后，我们还需要使用两个可训练参数向量 γ 和 β 对归一化之后的结果进行缩放和平移，这里的 ⊙ 代表逐元素相乘：

y=γ⊙x^+βy=\gamma\odot\hat{x}+\beta

因此，完整的 LayerNorm 公式为：

LayerNorm⁡(x)=γ⊙x−μσ2+ϵ+β\operatorname{LayerNorm}(x)=
\gamma\odot\frac{x-\mu}{\sqrt{\sigma^2+\epsilon}}+\beta

不过，我们仔细观察一下整个计算过程，就会发现 LayerNorm 实际上主要做了两件事情：

- 减去平均值，使数据以 0 为中心。
- 除以标准差，调整数据的整体数值尺度。

那么，我们真的有必要同时进行这两项操作吗？

2019 年，研究人员在论文 [Root Mean Square Layer Normalization](https://arxiv.org/abs/1910.07467) 中提出，在许多场景下，我们可以省略减去平均值的操作，仅仅对数据的整体数值尺度进行归一化，依然能够取得相近的效果，同时减少部分计算开销，这就是 RMSNorm 的基本思想，RMS 的全称为 Root Mean Square，即均方根，而 RMSNorm 的意思就是均方根归一化。

我们依然使用刚才的向量：

x=[1,2,3,4]x=[1,2,3,4]

首先，将每一个特征进行平方：

[1,4,9,16][1,4,9,16]

然后计算平均值：

1+4+9+164=7.5\frac{1+4+9+16}{4}=7.5

最后进行开方：

RMS⁡(x)=7.5≈2.739\operatorname{RMS}(x)=\sqrt{7.5}\approx2.739

接下来，我们只需要将原始向量中的每一个特征除以这个均方根即可：

x^=[1,2,3,4]2.739≈[0.365,0.730,1.095,1.461]\hat{x}=\frac{[1,2,3,4]}{2.739}\approx[0.365,0.730,1.095,1.461]

最后再使用一个可训练的参数向量 γ 进行缩放，因此，RMSNorm 的计算公式为：

RMSNorm⁡(x)=γ⊙x1C∑i=1Cxi2+ϵ\operatorname{RMSNorm}(x)=
\gamma\odot
\frac{x}{
\sqrt{\frac{1}{C}\sum_{i=1}^{C}x_i^2+\epsilon}
}

其中，C 代表每一个 Token 的特征维度。

如果我们使用 PyTorch 从零实现一个简单的 RMSNorm，代码也非常简单：

```
class RMSNorm(nn.Module):
​
    def __init__(self, dim, eps=1e-6):
        super().__init__()
​
        self.weight = nn.Parameter(
            torch.ones(dim)
        )
​
        self.eps = eps
​
    def forward(self, x):
​
        rms = torch.sqrt(
            x.pow(2).mean(
                dim=-1,
                keepdim=True
            ) + self.eps
        )
​
        x = x / rms
​
        return self.weight * x
```

在 Qwen 的实际实现中，还会将输入临时转换为 FP32 来完成部分归一化计算，从而提高数值稳定性。

我们可以比较一下这两种归一化方式：

| 对比项目 | LayerNorm | RMSNorm |
| --- | --- | --- |
| 是否计算输入均值 | 是 | 否 |
| 是否减去输入均值 | 是 | 否 |
| 是否计算方差 | 是 | 否 |
| 是否计算均方根 | 否 | 是 |
| 可训练缩放参数 | γ | γ |
| 可训练平移参数 | β | 无 |
| 参数数量 | 2C | C |
| 归一化之后的均值（仿射变换前） | 0 | 不一定为 0 |

假设我们的特征维度为 896，那么一个标准 LayerNorm 拥有 896 x 2 = 1792 个可训练参数，而 Qwen 中的一个 RMSNorm 仅仅拥有 896 个可训练参数，核心原因就是我们省略了减去平均值的操作，所以需要训练的参数只有 LayerNorm 的一半。

这也是为什么我们在 Qwen 的配置文件中能够看到：

```
"rms_norm_eps": 0.000001
```

这里的 `rms_norm_eps` 就是刚才公式中的 ε。

### SiLU 与 SwiGLU

在实验六中我们实现的前馈神经网络里：

```
class FeedForward(nn.Module):
​
    def __init__(self, dim):
        super().__init__()
​
        self.net = nn.Sequential(
            nn.Linear(dim, 4 * dim),
            nn.ReLU(),
            nn.Linear(4 * dim, dim)
        )
​
    def forward(self, x):
​
        return self.net(x)
```

假设输入向量的特征维度为 64，那么整个计算过程就是：

| 网络层 | 输入维度 | 输出维度 |
| --- | --- | --- |
| Linear | 64 | 256 |
| ReLU | 256 | 256 |
| Linear | 256 | 64 |

不过，在 Qwen 的配置文件中，我们却看到了：

```
"hidden_act": "silu",
"hidden_size": 896,
"intermediate_size": 4864
```

这里首先涉及一个新的激活函数——SiLU。

我们先来回顾一下之前学习过的 ReLU 激活函数：

ReLU⁡(x)=max⁡(0,x)\operatorname{ReLU}(x)=\max(0,x)

当输入小于 0 的时候，直接输出 0，当输入大于 0 的时候，直接输出原来的数值，例如：

x=[−3,−2,−1,0,1,2,3]x=[-3,-2,-1,0,1,2,3]

经过 ReLU 之后：

ReLU⁡(x)=[0,0,0,0,1,2,3]\operatorname{ReLU}(x)=[0,0,0,0,1,2,3]

可以发现，所有负数对应的信息都被直接丢弃了，并且在负数区域内，ReLU 的梯度始终为 0。那么，我们能不能让这个变化过程更加平滑一些呢？这里就需要引入一个叫作 Sigmoid 的函数：

Sigmoid⁡(x)=11+e−x\operatorname{Sigmoid}(x)=\frac{1}{1+e^{-x}}

这个函数有一个非常有趣的特点，无论我们输入多大或者多小的实数，最终得到的结果都处于 0 到 1 之间：

| 输入 | Sigmoid |
| --- | --- |
| -5 | 0.0067 |
| -3 | 0.0474 |
| -2 | 0.1192 |
| -1 | 0.2689 |
| 0 | 0.5000 |
| 1 | 0.7311 |
| 2 | 0.8808 |
| 3 | 0.9526 |
| 5 | 0.9933 |

如果我们将输入的数值与它经过 Sigmoid 之后的结果相乘就得到：

SiLU⁡(x)=x1+e−x\operatorname{SiLU}(x)=\frac{x}{1+e^{-x}}

我们可以比较一下 ReLU 和 SiLU 的计算结果：

| 输入 | ReLU | SiLU |
| --- | --- | --- |
| -5 | 0 | -0.0335 |
| -3 | 0 | -0.1423 |
| -2 | 0 | -0.2384 |
| -1 | 0 | -0.2689 |
| 0 | 0 | 0 |
| 1 | 1 | 0.7311 |
| 2 | 2 | 1.7616 |
| 3 | 3 | 2.8577 |
| 5 | 5 | 4.9665 |

可以发现，当输入为较大的正数时，SiLU 的输出非常接近输入本身，而当输入为负数时，SiLU 依然能够保留部分负数信息，在 PyTorch 中，我们可以直接通过以下方式使用 SiLU：

```
activation = nn.SiLU()
​
x = torch.tensor([
    -3.0, -2.0, -1.0,
    0.0, 1.0, 2.0, 3.0
])
​
print(activation(x))
```

那么，对于我们之前实现的 FFN 来说，是不是只需要将 `nn.ReLU()`修改为 `nn.SiLU()`就可以得到 Qwen 中的 FFN 了呢？实际上，Qwen 还对整个 FFN 的结构进行了修改，这就涉及另一个概念——**门控机制（Gating Mechanism）**。

假设我们现在拥有一个四维特征向量：

x=[2,4,6,8]x=[2,4,6,8]

同时，我们还拥有另外一个向量：

g=[1,0,0.5,0.25]g=[1,0,0.5,0.25]

我们将这两个向量进行逐元素相乘：

x⊙g=[2×1,4×0,6×0.5,8×0.25]=[2,0,3,2]x\odot g=
[2\times1,4\times0,6\times0.5,8\times0.25]=
[2,0,3,2]

可以发现：

- 第一个特征被完整保留。
- 第二个特征被完全过滤。
- 第三个特征被保留了 50%。
- 第四个特征被保留了 25%。

此时，向量 g 就起到了一个类似于开关的作用，它能够控制每个特征究竟应该传递多少信息，这就是门控机制最直观的理解。

不过在真正的神经网络中，我们显然不可能手动指定每一个特征应该保留多少信息。那么，能不能让模型自己学习如何控制这些特征呢？一种非常自然的方式就是再增加一个线性层，让模型根据当前的输入向量，自己计算出对应的门控向量。

在 2020 年提出的论文 [GLU Variants Improve Transformer](https://arxiv.org/abs/2002.05202) 中，研究人员尝试将不同形式的门控机制引入 Transformer 的 FFN，其中就包括目前许多大语言模型使用的 SwiGLU，对于我们之前实现的普通 FFN，在忽略偏置项的情况下，其计算过程为：

FFN⁡(X)=ReLU⁡(XW1)W2\operatorname{FFN}(X)=\operatorname{ReLU}(XW_1)W_2

而 SwiGLU 的计算过程为：

FFN⁡(X)=(SiLU⁡(XWg)⊙XWu)Wd\operatorname{FFN}(X)=
\left(
\operatorname{SiLU}(XW_g)\odot XW_u
\right)W_d

这里一下子出现了三个权重矩阵：

| 权重矩阵 | 对应名称 | 作用 |
| --- | --- | --- |
| W_g | Gate Projection | 计算门控向量 |
| W_u | Up Projection | 将输入映射到高维特征空间 |
| W_d | Down Projection | 将特征映射回原来的维度 |

我们可以使用一张图来理解整个计算过程：

![](https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/2026/12/QQ_2026-12-27_16-49-26-27-2.png)

假设经过两个线性层之后，我们得到了：

XWg=[−1,0,1,2]XWu=[2,4,6,8]XW_g=[-1,0,1,2]\\
XW_u=[2,4,6,8]

首先计算门控向量：

SiLU⁡(XWg)≈[−0.269,0,0.731,1.762]\operatorname{SiLU}(XW_g)
\approx[-0.269,0,0.731,1.762]

然后进行逐元素相乘：

[−0.269,0,0.731,1.762]⊙[2,4,6,8]=[−0.538,0,4.386,14.096][-0.269,0,0.731,1.762]\odot[2,4,6,8]=[-0.538,0,4.386,14.096]

最后再经过 Down Projection，恢复到原来的特征维度。

这里需要注意，SiLU 的输出并没有被限制在 0 到 1 之间，因此 SwiGLU 中的门控机制除了能够削弱某些特征之外，还能够放大某些特征，甚至改变它们的正负符号，我们可以直接使用 PyTorch 实现 Qwen 中使用的 SwiGLU：

```
class SwiGLU(nn.Module):
​
    def __init__(self, dim, hidden_dim):
        super().__init__()
​
        self.gate_proj = nn.Linear(
            dim, hidden_dim, bias=False
        )
​
        self.up_proj = nn.Linear(
            dim, hidden_dim, bias=False
        )
​
        self.down_proj = nn.Linear(
            hidden_dim, dim, bias=False
        )
​
        self.act_fn = nn.SiLU()
​
    def forward(self, x):
​
        gate = self.act_fn(
            self.gate_proj(x)
        )
​
        up = self.up_proj(x)
​
        x = gate * up
​
        return self.down_proj(x)
```

这也是 Qwen 实际采用的 FFN 计算方式。

假设现在我们使用 Qwen2.5-0.5B 中的配置：

```
dim = 896
hidden_dim = 4864
```

那么整个计算过程中的张量形状变化为：

| 计算过程 | 输入形状 | 输出形状 |
| --- | --- | --- |
| Gate Projection | `[B, T, 896]` | `[B, T, 4864]` |
| SiLU | `[B, T, 4864]` | `[B, T, 4864]` |
| Up Projection | `[B, T, 896]` | `[B, T, 4864]` |
| 逐元素相乘 | 两个 `[B, T, 4864]` | `[B, T, 4864]` |
| Down Projection | `[B, T, 4864]` | `[B, T, 896]` |

由于这里拥有三个不包含偏置项的线性层，因此一个 SwiGLU 对应的参数数量为 896 x 4864 x 3 = 13,074,432，仅仅一个 Transformer Block 中的 FFN，就已经拥有了超过 1300 万个可训练参数。

### RoPE（Rotary Position Embedding）

接下来，我们来看一下在现代的大语言模型里，大家是怎么使用位置编码的。

在之前提到，假设我们拥有两句话：

```
我爱猫
猫爱我
```

虽然这两句话包含的 Token 完全相同，但是由于 Token 所处的位置不同，它们表达的含义也存在着明显的区别，因此，在实验六中，我们专门定义了一个位置 Embedding 层。

```
self.position_embedding = nn.Embedding(
    block_size, n_embd
)
```

然后在前向传播的时候，将 Token Embedding 和 Position Embedding 直接相加：

```
token_emb = self.token_embedding(ids)

positions = torch.arange(
    T, device=ids.device
)

pos_emb = self.position_embedding(positions)

x = token_emb + pos_emb
```

假设 Token Embedding 的维度为 4，那么：

| Token | Token Embedding | Position Embedding | 最终输入向量 |
| --- | --- | --- | --- |
| 我 | `[1,2,3,4]` | `[1,0,0,0]` | `[2,2,3,4]` |
| 爱 | `[2,3,4,5]` | `[0,1,0,0]` | `[2,4,4,5]` |
| 猫 | `[3,4,5,6]` | `[0,0,1,0]` | `[3,4,6,6]` |

这种方式被称为**可学习的绝对位置编码（Learned Absolute Positional Embedding）**。

为什么叫绝对位置编码呢？因为它直接告诉模型，每一个 Token 出现在了整个序列的第几个位置，不过，在阅读一段文本的时候，我们真的那么关心某一个 Token 出现在整篇文章的第几个位置吗？

假设我们拥有以下两句话：

```
我爱猫
其实我一直都很爱猫
```

虽然「爱」和「猫」在两句话中所处的绝对位置不同，但是它们之间的相对距离始终为 1，对于注意力机制来说，两个 Token 之间的相对位置也具有非常重要的意义，那么，我们能不能设计一种位置编码方式，使得模型在计算两个 Token 之间的注意力分数时，就能够直接利用它们之间的相对位置信息呢？这就要引出目前许多大语言模型使用的 **RoPE（Rotary Position Embedding，旋转位置编码）**。

我们首先了解一下一个二维向量是如何进行旋转的，假设我们现在拥有一个二维向量：

x=[1,0]x=[1,0]

如果我们将其绕原点逆时针旋转 90°，就可以得到：

x′=[0,1]x’=[0,1]

如果继续旋转 90°，就可以得到：

x′′=[−1,0]x”=[-1,0]

| 旋转角度 | 向量 |
| --- | --- |
| 0° | `[1,0]` |
| 90° | `[0,1]` |
| 180° | `[-1,0]` |
| 270° | `[0,-1]` |
| 360° | `[1,0]` |

假设现在我们希望将任意一个二维向量：

x=[x1,x2]x=[x_1,x_2]

逆时针旋转 θ 角度，就需要用到一个旋转矩阵：

R(θ)=[cos⁡θ−sin⁡θsin⁡θcos⁡θ]R(\theta)=
\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix}

使用列向量表示，旋转之后的结果为：

[x1′x2′]=[cos⁡θ−sin⁡θsin⁡θcos⁡θ][x1x2]\begin{bmatrix}
x’_1\\
x’_2
\end{bmatrix}
=
\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix}
\begin{bmatrix}
x_1\\
x_2
\end{bmatrix}

展开之后就是：

x1′=x1cos⁡θ−x2sin⁡θx2′=x1sin⁡θ+x2cos⁡θx’_1=x_1\cos\theta-x_2\sin\theta\\
x’_2=x_1\sin\theta+x_2\cos\theta

我们使用 PyTorch 进行实现：

```
import torch
import math
​
def rotate(x, angle):
​
    theta = math.radians(angle)
​
    R = torch.tensor([
        [math.cos(theta), -math.sin(theta)],
        [math.sin(theta), math.cos(theta)]
    ], dtype=torch.float32)
​
    return R @ x
​
​
x = torch.tensor([1.0, 0.0])
​
print(rotate(x, 0))
print(rotate(x, 90))
print(rotate(x, 180))
print(rotate(x, 270))
```

那么，向量旋转和位置编码又有什么关系呢？

假设现在我们拥有三个 Token：

```
我 爱 猫
```

为了方便理解，我们假设它们都拥有相同的二维向量：

[1,0][1,0]

现在，我们规定每向后移动一个位置，就将对应的向量旋转 30°：

| Token | 位置编号 | 旋转角度 | 旋转后的向量 |
| --- | --- | --- | --- |
| 我 | 0 | 0° | `[1, 0]` |
| 爱 | 1 | 30° | `[0.866, 0.5]` |
| 猫 | 2 | 60° | `[0.5, 0.866]` |

可以发现，虽然三个 Token 原来的向量完全相同，但是经过旋转之后，它们已经拥有了不同的方向。

那么，我们再来回顾一下之前学习的点积运算，对于两个向量 a 和 b，θ 表示两个向量之间的夹角，它们的点积可以表示为：

a⋅b=‖a‖‖b‖cos⁡θa\cdot b=\lVert a\rVert\lVert b\rVert\cos\theta

由于旋转并不会改变向量的长度，因此，我们可以通过改变两个向量之间的夹角来影响它们的点积结果，而我们之前在哪里使用过点积运算呢？没错，注意力机制！

sij=qi⋅kjs_{ij}=q_i\cdot k_j

RoPE 的核心思想就是在计算注意力分数之前，根据每一个 Token 的位置，对其对应的 Query 和 Key 进行旋转，假设我们依然使用刚才的例子，并且为了单独观察位置产生的影响，假设所有原始 Query 和 Key 都为 `[1,0]`，那么，经过旋转之后：

| Token | Query | Key |
| --- | --- | --- |
| 我 | `[1,0]` | `[1,0]` |
| 爱 | `[0.866,0.5]` | `[0.866,0.5]` |
| 猫 | `[0.5,0.866]` | `[0.5,0.866]` |

现在，我们希望计算「猫」对其他 Token 的原始注意力分数，「猫」对「我」：

s31=0.5×1+0.866×0=0.5s_{31}=0.5\times1+0.866\times0=0.5

「猫」对「爱」：

s32=0.5×0.866+0.866×0.5≈0.866s_{32}=0.5\times0.866+0.866\times0.5\approx0.866

「猫」对「猫」：

s33=0.52+0.8662≈1s_{33}=0.5^2+0.866^2\approx1

最终得到：

| 注意力关系 | 相对距离 | 原始注意力分数 |
| --- | --- | --- |
| 猫 → 我 | 2 | 0.500 |
| 猫 → 爱 | 1 | 0.866 |
| 猫 → 猫 | 0 | 1.000 |

接下来，神奇的地方出现了，假设我们在这句话前面增加了两个 Token：

```
其实我爱猫
```

此时，「我」「爱」「猫」的位置全部发生了变化：

| Token | 原来的位置 | 现在的位置 | 现在的旋转角度 |
| --- | --- | --- | --- |
| 我 | 0 | 2 | 60° |
| 爱 | 1 | 3 | 90° |
| 猫 | 2 | 4 | 120° |

但是「猫」和「我」之间的夹角依然为 60°，「猫」和「爱」之间的夹角依然为 30°，因此，在原始 Q、K 向量保持不变的假设下，重新计算得到的注意力分数依然为：

[0.5,0.866,1][0.5,0.866,1]

这就是 RoPE 非常巧妙的地方，**我们根据每个 Token 的绝对位置对向量进行旋转，但是在进行点积运算之后，旋转所引入的位置信息却只与两个 Token 之间的相对位置有关。**

从数学上来说，假设两个 Token 的位置分别为 m 和 n，那么：

qm′=R(mθ)qmkn′=R(nθ)knq’_m=R(m\theta)q_m\\
k’_n=R(n\theta)k_n

它们的点积为：

(qm′)Tkn′=qmTR(mθ)TR(nθ)kn(q’_m)^Tk’_n
=
q_m^TR(m\theta)^TR(n\theta)k_n

由于旋转矩阵具有以下性质：

R(mθ)T=R(−mθ)R(m\theta)^T=R(-m\theta)

因此：

(qm′)Tkn′=qmTR((n−m)θ)kn(q’_m)^Tk’_n
=
q_m^TR((n-m)\theta)k_n

可以看到，最终公式中与位置有关的部分只剩下了 n-m，也就是两个 Token 的相对位置。

不过，我们刚才一直使用的是二维向量，而 Qwen2.5-0.5B 中每一个注意力头的特征维度为：

dhead=89614=64d_{\text{head}}=\frac{896}{14}=64

那么，一个 64 维的向量应该如何进行旋转呢？解决方式非常简单，我们可以将 64 个特征两两分为一组，从而得到 32 组二维向量，分别进行旋转。

假设现在我们拥有一个八维向量：

x=[x1,x2,x3,x4,x5,x6,x7,x8]x=[x_1,x_2,x_3,x_4,x_5,x_6,x_7,x_8]

以 Hugging Face 中 Qwen 的实现方式为例，可以将其划分为：

| 分组 | 二维向量 |
| --- | --- |
| 第一组 | [x_1,x_5] |
| 第二组 | [x_2,x_6] |
| 第三组 | [x_3,x_7] |
| 第四组 | [x_4,x_8] |

每一组使用不同的旋转频率，有些组旋转得比较快，有些组旋转得比较慢，从而让模型能够利用不同尺度的相对位置信息，对于标准 RoPE，第 i 组的旋转频率为：

θi=1base2i/d\theta_i=\frac{1}{\text{base}^{2i/d}}

其中：

- d 代表每一个注意力头的特征维度。
- i 代表二维向量的分组编号，从 0 开始。
- base 控制不同分组的旋转频率。

Qwen 配置文件中的：

```
"rope_theta": 1000000.0
```

就是这里使用的 base。

最终，对于位置为 m 的 Token，使用弧度表示，第 i 组向量需要旋转的角度为：

mθim\theta_i

如果我们使用 PyTorch 实现一个简化版本的 RoPE：

```
def apply_rope(x, positions, base=1000000.0):
​
    # x: [B, H, T, D]
    D = x.shape[-1]
​
    # 计算旋转频率
    freq = 1.0 / (
        base ** (
            torch.arange(
                0, D, 2,
                device=x.device
            ).float() / D
        )
    )
​
    # 计算每个位置的旋转角度
    angles = positions.float()[:, None] * freq[None, :]
​
    cos = angles.cos()[None, None, :, :]
    sin = angles.sin()[None, None, :, :]
​
    # 将向量分成两半
    x1, x2 = x.float().chunk(2, dim=-1)
​
    # 执行旋转
    y1 = x1 * cos - x2 * sin
    y2 = x1 * sin + x2 * cos
​
    return torch.cat(
        [y1, y2], dim=-1
    ).to(x.dtype)
```

那么之前的注意力计算过程就会变成：

```
Q = self.query(x)
K = self.key(x)
V = self.value(x)
​
# 此处省略多头拆分过程
​
Q = apply_rope(Q, positions)
K = apply_rope(K, positions)
​
scores = Q @ K.transpose(-2, -1)
```

这里我们还可以发现一个细节，RoPE 只需要作用于 Query 和 Key，并不需要直接作用于 Value，因为这里的位置编码主要是为了影响 Token 之间注意力分数的计算。这也与 Qwen 的实际实现一致。

最后，我们对两种位置编码进行一下比较：

| 对比项目 | 可学习的绝对位置编码 | RoPE |
| --- | --- | --- |
| 作用位置 | Token Embedding 之后 | 每一层注意力机制中的 Q、K |
| 实现方式 | 向量相加 | 向量旋转 |
| 位置信息 | 绝对位置 | 点积中引入相对位置 |
| 是否需要可训练的位置参数 | 是 | 标准 RoPE 不需要 |
| 是否支持直接计算新位置的编码 | 受 Embedding 表大小限制 | 可以通过公式计算 |

### MHA、MQA 与 GQA

接下来，我们再回到之前学习的 KV Cache，在实验六中，我们实现了一个多头注意力机制，其中每一个注意力头都拥有自己独立的 Query、Key 和 Value 投影矩阵：

```
self.heads = nn.ModuleList([
    Head(dim, head_size)
    for _ in range(num_heads)
])
```

假设我们拥有 8 个注意力头，那么就拥有：

- 8 组 Query 投影矩阵。
- 8 组 Key 投影矩阵。
- 8 组 Value 投影矩阵。

这种结构就是我们之前学习过的 **MHA（Multi-Head Attention，多头注意力机制）**。

假设我们的模型特征维度为 512，注意力头数量为 8，那么每个注意力头的特征维度为：

dhead=5128=64d_{\text{head}}=\frac{512}{8}=64

每个注意力头之间的对应关系如下：

| 注意力头 | Query | Key | Value |
| --- | --- | --- | --- |
| Head 1 | Q1 | K1 | V1 |
| Head 2 | Q2 | K2 | V2 |
| Head 3 | Q3 | K3 | V3 |
| Head 4 | Q4 | K4 | V4 |
| Head 5 | Q5 | K5 | V5 |
| Head 6 | Q6 | K6 | V6 |
| Head 7 | Q7 | K7 | V7 |
| Head 8 | Q8 | K8 | V8 |

那么，当我们使用 KV Cache 的时候，对于每一个 Token，每一层 Transformer Block 都需要保存 8 x 64 x 2=1024 个数值，假设使用 BF16 进行存储，每一个数值占用两个字节，那么就需要 1024 x 2 = 2048 Bytes，也就是 2 KiB。如果我们拥有几十层 Transformer Block，同时上下文长度又达到了几十万，那么 KV Cache 的显存占用就会变得非常巨大，那么，每一个 Query Head 真的都需要拥有自己独立的 Key 和 Value 吗？

一种非常直接的优化方式就是保留原来的 8 个 Query Head，但是让它们共同使用同一组 Key 和 Value：

| 注意力头 | Query | Key | Value |
| --- | --- | --- | --- |
| Head 1 | Q1 | K1 | V1 |
| Head 2 | Q2 | K1 | V1 |
| Head 3 | Q3 | K1 | V1 |
| Head 4 | Q4 | K1 | V1 |
| Head 5 | Q5 | K1 | V1 |
| Head 6 | Q6 | K1 | V1 |
| Head 7 | Q7 | K1 | V1 |
| Head 8 | Q8 | K1 | V1 |

这就是 **MQA（Multi-Query Attention，多查询注意力机制）**。

大家可能会产生一个疑问，既然所有注意力头使用的 Key 和 Value 都是一样的，那么它们最终计算出来的结果难道不会完全相同吗？还记得我们的注意力计算公式吗？

Attention⁡(Q,K,V)=Softmax⁡(QKTdk)V\operatorname{Attention}(Q,K,V)=
\operatorname{Softmax}
\left(\frac{QK^T}{\sqrt{d_k}}\right)V

虽然不同注意力头使用的 K 和 V 完全相同，但是它们各自拥有不同的 Query，因此最终计算出来的注意力权重依然可以完全不同，例如，假设我们拥有三个 Token：

```
我 爱 猫
```

对于「猫」这个位置，不同注意力头可能计算出以下注意力权重：

| 注意力头 | 我 | 爱 | 猫 |
| --- | --- | --- | --- |
| Head 1 | 0.7 | 0.2 | 0.1 |
| Head 2 | 0.1 | 0.8 | 0.1 |
| Head 3 | 0.2 | 0.3 | 0.5 |

虽然三个注意力头使用的是同一组 Value，但是最终得到的输出分别为：

z1=0.7v1+0.2v2+0.1v3z2=0.1v1+0.8v2+0.1v3z3=0.2v1+0.3v2+0.5v3z_1=0.7v_1+0.2v_2+0.1v_3\\
z_2=0.1v_1+0.8v_2+0.1v_3\\
z_3=0.2v_1+0.3v_2+0.5v_3

因此，它们依然能够提取不同的信息。

而此时，每一个 Token 在每一层中需要保存的 KV Cache 仅仅为 1 x 64 x 2 x 2=256 Bytes，相比之前的 MHA，直接减少到了原来的八分之一，不过很显然，让所有注意力头共享同一组 Key 和 Value 也会限制模型表达不同信息的能力，那么，我们能不能在两者之间找到一个折中的方案呢？

假设我们现在依然拥有 8 个 Query Head，但是将其划分为 2 组，每组中的 4 个 Query Head 共享一组 Key 和 Value：

| 注意力头 | Query | Key | Value |
| --- | --- | --- | --- |
| Head 1 | Q1 | K1 | V1 |
| Head 2 | Q2 | K1 | V1 |
| Head 3 | Q3 | K1 | V1 |
| Head 4 | Q4 | K1 | V1 |
| Head 5 | Q5 | K2 | V2 |
| Head 6 | Q6 | K2 | V2 |
| Head 7 | Q7 | K2 | V2 |
| Head 8 | Q8 | K2 | V2 |

这就是 **GQA（Grouped-Query Attention，分组查询注意力机制）**。

GQA 在 MHA 和 MQA 之间进行折中，能够在降低 KV Cache 存储开销和读取开销的同时，为不同的注意力头保留更多独立的 Key 和 Value 表示，我们可以将这三种注意力机制放在一起进行比较：

| 对比项目 | MHA | GQA | MQA |
| --- | --- | --- | --- |
| Query Head 数量 | 8 | 8 | 8 |
| Key Head 数量 | 8 | 2 | 1 |
| Value Head 数量 | 8 | 2 | 1 |
| 每组共享的 Query Head 数量 | 1 | 4 | 8 |
| 每层每 Token 的 KV Cache（BF16） | 2048 B | 512 B | 256 B |
| 相对于 MHA 的缓存占用 | 100% | 25% | 12.5% |

从这个角度来看，当 GQA 中的 KV Head 数量等于 Query Head 数量时，就退化成了 MHA，而当 KV Head 数量为 1 的时候，就变成了 MQA。

现在我们再回到 Qwen2.5-0.5B 的配置文件，此时大家应该能够理解这三个配置分别代表什么了：

```
"hidden_size": 896,
"num_attention_heads": 14,
"num_key_value_heads": 2
```

首先，每一个注意力头的特征维度为：

dhead=89614=64d_{\text{head}}=\frac{896}{14}=64

其次，每一组 Key 和 Value 需要被 2 个 Query Head 共享：

142=7\frac{14}{2}=7

| Query Head | 使用的 Key Head | 使用的 Value Head |
| --- | --- | --- |
| Q1～Q7 | K1 | V1 |
| Q8～Q14 | K2 | V2 |

在之前的实验中，为了方便理解，我们为每一个注意力头分别创建了三个线性层。而在实际的大语言模型中，可以将多个头的投影合并到更大的线性层中进行计算，例如，对于 Qwen2.5-0.5B 来说，其注意力机制中的四个线性层可以表示为：

```
self.q_proj = nn.Linear(
    896, 896, bias=True
)

self.k_proj = nn.Linear(
    896, 128, bias=True
)

self.v_proj = nn.Linear(
    896, 128, bias=True
)

self.o_proj = nn.Linear(
    896, 896, bias=False
)
```

这里的 128 就是通过 2 x 64 计算得到的，由于我们仅仅拥有两个 Key Head 和两个 Value Head，因此只需要将原来的 896 维输入向量分别映射到 128 维即可。

这也是 Qwen 源码实际采用的投影方式，其中 Q、K、V 线性层均包含偏置项，而输出投影层不包含偏置项，假设当前输入序列为「春风吹」，Batch Size 为 1，暂时假设这三个汉字分别对应三个 Token，那么输入张量的形状为：

```
x.shape = [1, 3, 896]
```

经过三个线性层之后：

```
Q = self.q_proj(x)
K = self.k_proj(x)
V = self.v_proj(x)
```

| 张量 | 形状 |
| --- | --- |
| X | `[1, 3, 896]` |
| Q | `[1, 3, 896]` |
| K | `[1, 3, 128]` |
| V | `[1, 3, 128]` |

然后我们将多个注意力头拆分出来：

```
B, T, C = x.shape

Q = Q.reshape(B, T, 14, 64).transpose(1, 2)

K = K.reshape(B, T, 2, 64).transpose(1, 2)

V = V.reshape(B, T, 2, 64).transpose(1, 2)
```

| 张量 | 形状 |
| --- | --- |
| Q | `[1, 14, 3, 64]` |
| K | `[1, 2, 3, 64]` |
| V | `[1, 2, 3, 64]` |

接下来应用 RoPE：

```
Q = apply_rope(Q, positions)
K = apply_rope(K, positions)
```

此时又产生了一个新的问题，Q 拥有 14 个注意力头，但是 K 和 V 只有 2 个注意力头，它们应该如何进行矩阵乘法呢？一种非常直接的实现方式就是将每一组 K 和 V 在注意力头维度上重复 7 次：

```
K = K.repeat_interleave(7, dim=1)
V = V.repeat_interleave(7, dim=1)
```

此时三个张量的形状就完全一致了：

| 张量 | 形状 |
| --- | --- |
| Q | `[1, 14, 3, 64]` |
| K | `[1, 14, 3, 64]` |
| V | `[1, 14, 3, 64]` |

接下来就可以执行我们之前已经非常熟悉的注意力计算了：

```
scores = Q @ K.transpose(-2, -1)

scores = scores / math.sqrt(64)

mask = torch.ones(
    T, T,
    dtype=torch.bool,
    device=x.device
).tril()

scores = scores.masked_fill(
    ~mask,
    float("-inf")
)

weights = torch.softmax(scores, dim=-1)

out = weights @ V
```

最后，将 14 个注意力头的输出重新拼接到一起：

```
out = out.transpose(1, 2)

out = out.reshape(B, T, 896)

out = self.o_proj(out)
```

这里为了方便理解，演示的是没有历史缓存的完整序列计算。在实际推理过程中，我们只需要缓存原始的 2 组 K 和 V，高效的注意力实现还可以直接利用分组关系，避免真的将数据复制 7 份。

这里我们可以重新一下计算 Qwen 的 KV Cache 占用，对于我们之前学习过的 KV Cache 显存计算公式：

KV Cache⁡=2BLTHKVdheadS\operatorname{KV\ Cache}
=
2BLTH_{KV}d_{\text{head}}S

| 变量 | 含义 | Qwen2.5-0.5B |
| --- | --- | --- |
| B | Batch Size | 1 |
| L | Transformer Block 数量 | 24 |
| T | 上下文长度 | 32768 |
| H_KV | KV Head 数量 | 2 |
| d_head | 每个注意力头的维度 | 64 |
| S | 每个数值占用的字节数 | 2（BF16） |

代入之后：

2×1×24×32768×2×64×2=402,653,184 Bytes=384 MiB2\times1\times24\times32768\times2\times64\times2=402,653,184\text{ Bytes}=384\text{ MiB}

但如果 Qwen 没有使用 GQA，依然使用传统的 MHA ：

384×142=2688 MiB384\times\frac{14}{2}=2688\text{ MiB}

我们可以比较一下不同上下文长度下的理论 KV Cache 占用：

| 上下文长度 | MHA（14 个 KV Head） | GQA（2 个 KV Head） |
| --- | --- | --- |
| 1024 | 84 MiB | 12 MiB |
| 2048 | 168 MiB | 24 MiB |
| 4096 | 336 MiB | 48 MiB |
| 8192 | 672 MiB | 96 MiB |
| 16384 | 1344 MiB | 192 MiB |
| 32768 | 2688 MiB | 384 MiB |

可以发现，仅仅通过修改 Key 和 Value 的注意力头数量，就可以将 KV Cache 的理论存储开销降低到原来的七分之一。

### Weight Tying（权重共享）

接下来，我们再来看一下配置文件中最后一个比较陌生的配置：

```
"tie_word_embeddings": true
```

对于我们在实验六中定义的 Token Embedding 和 LM Head ：

```
self.token_embedding = nn.Embedding(
    vocab_size, n_embd
)
​
self.lm_head = nn.Linear(
    n_embd, vocab_size
)
```

其中，Token Embedding 负责将 Token ID 转换成对应的特征向量，而 LM Head 负责将 Transformer 最终输出的特征向量转换成词表中每一个 Token 对应的 Logits，假设我们的词表中仅仅拥有五个 Token，每个 Token 的特征维度为 4：

| Token | Token ID | Embedding |
| --- | --- | --- |
| 我 | 0 | `[1,2,3,4]` |
| 爱 | 1 | `[2,3,4,5]` |
| 猫 | 2 | `[3,4,5,6]` |
| 狗 | 3 | `[4,5,6,7]` |
| 鱼 | 4 | `[5,6,7,8]` |

那么整个 Token Embedding 的权重矩阵为：

E=[12342345345645675678]E=
\begin{bmatrix}
1&2&3&4\\
2&3&4&5\\
3&4&5&6\\
4&5&6&7\\
5&6&7&8
\end{bmatrix}

其形状为：

[5,4][5,4]

当我们输入 Token ID 为 2 的「猫」时，Embedding 层就会直接取出矩阵中的第三行：

[3,4,5,6][3,4,5,6]

那么，LM Head 的权重矩阵形状又是多少呢？由于 PyTorch 中 `nn.Linear` 的权重矩阵存储形状为：

[out_features,in_features][\text{out\_features},\text{in\_features}]

因此，LM Head 的权重矩阵形状同样为：

[5,4][5,4]

| 网络层 | 权重矩阵形状 | 参数数量 |
| --- | --- | --- |
| Token Embedding | `[5, 4]` | 20 |
| LM Head | `[5, 4]` | 20 |
| 合计 |  | 40 |

这两个矩阵不仅拥有完全相同的形状，而且它们都与词表中的 Token 存在着一一对应的关系，那么，我们能不能让它们直接使用同一个权重矩阵呢？这就是 **Weight Tying（权重共享）**。

在 PyTorch 中，实现权重共享甚至只需要一行代码：

```
self.lm_head.weight = self.token_embedding.weight
```

此时，两个网络层共同引用同一个可训练参数矩阵。

当我们需要进行 Embedding 的时候，通过 Token ID 从矩阵中取出对应的向量，而当我们需要计算 Logits 的时候，则使用 Transformer 输出的向量与矩阵中的每一个 Token 向量进行点积运算。

假设 Transformer 最终输出的向量为：

h=[1,0,1,0]h=[1,0,1,0]

那么：

Logits=hET=[1,0,1,0][12345234563456745678]=[4,6,8,10,12]\text{Logits}=hE^T
=
[1,0,1,0]
\begin{bmatrix}
1&2&3&4&5\\
2&3&4&5&6\\
3&4&5&6&7\\
4&5&6&7&8
\end{bmatrix}=
[4,6,8,10,12]

再经过 Softmax，就可以得到下一个 Token 的概率分布。

我们可以比较一下权重共享前后的参数数量：

| 网络层 | 不使用权重共享 | 使用权重共享 |
| --- | --- | --- |
| Token Embedding | 20 | 20 |
| LM Head 新增参数 | 20 | 0 |
| 合计 | 40 | 20 |

对于 Qwen2.5-0.5B 来说，情况就更加明显了：

```
"vocab_size": 151936,
"hidden_size": 896
```

仅仅一个 Embedding 矩阵就拥有 151936 x 896=136,134,656 个可训练参数，如果 LM Head 再单独拥有一个同样大小的权重矩阵，就需要额外增加约 1.36 亿个参数，而通过权重共享，我们就可以直接节省掉这部分参数。如果使用 BF16 存储，相当于减少了约 272 MB 的权重存储空间，Qwen2.5-0.5B 的配置确实开启了权重共享，LM Head 也没有额外的偏置项。

### Qwen2.5 的整体模型架构

至此，我们就已经学习完了理解 Qwen2.5-0.5B 主体架构所需要的各个组件，现在，如果我们重新绘制一下整个模型的结构，就可以得到：

![](https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/2026/12/QQ_2026-12-28_15-02-52-28-1.png)

假设现在我们输入了一个形状为 `[1, 3]` 的 Token ID 张量，那么整个前向传播过程中的主要张量形状变化如下：

| 网络层 | 输出形状 |
| --- | --- |
| Input IDs | `[1, 3]` |
| Token Embedding | `[1, 3, 896]` |
| RMSNorm | `[1, 3, 896]` |
| Query Projection | `[1, 3, 896]` |
| Key Projection | `[1, 3, 128]` |
| Value Projection | `[1, 3, 128]` |
| Query Head 拆分 | `[1, 14, 3, 64]` |
| Key、Value Head 拆分 | `[1, 2, 3, 64]` |
| RoPE | 保持原有形状 |
| Attention Scores | `[1, 14, 3, 3]` |
| Attention Output | `[1, 14, 3, 64]` |
| 多头拼接 | `[1, 3, 896]` |
| Output Projection | `[1, 3, 896]` |
| 第一次残差连接 | `[1, 3, 896]` |
| RMSNorm | `[1, 3, 896]` |
| Gate、Up Projection | 各为 `[1, 3, 4864]` |
| SiLU 与逐元素相乘 | `[1, 3, 4864]` |
| Down Projection | `[1, 3, 896]` |
| 第二次残差连接 | `[1, 3, 896]` |
| 完成全部 24 个 Block | `[1, 3, 896]` |
| 最终 RMSNorm | `[1, 3, 896]` |
| LM Head | `[1, 3, 151936]` |

可以发现，虽然整个模型内部进行了大量复杂的计算，但是它最终完成的任务和我们在实验三中实现的 Bigram Language Model 依然是一样的，即根据已经输入的 Token，预测下一个 Token 的概率分布。

### 手动计算 Qwen2.5-0.5B 的参数数量

在上一节介绍 `model.safetensors` 的时候，我们曾经提到，Qwen2.5-0.5B 实际拥有 494,032,768 个参数，那么，这个数字究竟是如何计算出来的呢？现在，我们已经可以完全根据模型的配置文件手动推导出来了。

首先，整理一下我们需要使用的配置：

| 配置 | 数值 |
| --- | --- |
| vocab_size | 151936 |
| hidden_size | 896 |
| intermediate_size | 4864 |
| num_hidden_layers | 24 |
| num_attention_heads | 14 |
| num_key_value_heads | 2 |
| head_dim | 64 |
| tie_word_embeddings | True |

计算 Token Embedding 的参数数量，由：

```
nn.Embedding(151936, 896)
```

得到 151936 x 896 = 136,134,656，由于使用了 RoPE，因此不需要额外定义一个可训练的位置 Embedding 矩阵。

下一步计算注意力机制的参数数量，在不考虑偏置项的情况下，标准 MHA 的参数数量为：

4C24C^2

但是现在我们使用的是 GQA，因此需要分别进行计算。

| 网络层 | 计算方式 | 参数数量 |
| --- | --- | --- |
| Q Projection | 896 x 896 + 896 | 803,712 |
| K Projection | 896 x 128 + 128 | 114,816 |
| V Projection | 896 x 128 + 128 | 114,816 |
| Output Projection | 896 x 896 | 802,816 |
| 合计 |  | **1,836,160** |

注意，在这里 Q、K、V 三个线性层都拥有偏置项。

接下来计算 FFN 的参数数量：

| 网络层 | 计算方式 | 参数数量 |
| --- | --- | --- |
| Gate Projection | 896 x 4864 | 4,358,144 |
| Up Projection | 896 x 4864 | 4,358,144 |
| Down Projection | 4864 x 896 | 4,358,144 |
| 合计 |  | **13,074,432** |

这里大家应该可以理解， SiLU 本身是不包含任何可训练参数的。

然后我们来计算 RMSNorm 的参数数量，每一个 Transformer Block 中拥有两个 RMSNorm：

896×2=1792896\times2=1792

然后再计算所有 Transformer Block 的参数数量：

| 组件 | 参数数量 |
| --- | --- |
| GQA | 1,836,160 |
| SwiGLU | 13,074,432 |
| RMSNorm × 2 | 1,792 |
| 单个 Transformer Block | **14,912,384** |

由于模型一共拥有 24 个 Transformer Block，因此 14,912,384 x 24 = 357,897,216 。

最后，计算最终的 RMSNorm 和 LM Head，最终的 RMSNorm 拥有 896 个可训练参数，由于 LM Head 与 Token Embedding 进行了权重共享，并且没有偏置项，因此不会增加额外的独立参数：

| 网络层 | 参数数量 |
| --- | --- |
| Token Embedding | 136,134,656 |
| RoPE | 0 |
| GQA × 24 | 44,067,840 |
| SwiGLU × 24 | 313,786,368 |
| Block 内的 RMSNorm × 48 | 43,008 |
| 最终 RMSNorm | 896 |
| LM Head（权重共享） | 0 |
| **合计** | **494,032,768** |

我们也可以通过 Python 进行验证：

```
vocab_size = 151936
hidden_size = 896
intermediate_size = 4864

num_hidden_layers = 24
num_attention_heads = 14
num_key_value_heads = 2

head_dim = hidden_size // num_attention_heads

kv_dim = num_key_value_heads * head_dim

# Token Embedding
embedding = vocab_size * hidden_size

# Attention
q_proj = hidden_size * hidden_size + hidden_size

k_proj = hidden_size * kv_dim + kv_dim

v_proj = hidden_size * kv_dim + kv_dim

o_proj = hidden_size * hidden_size

attention = q_proj + k_proj + v_proj + o_proj

# SwiGLU
ffn = 3 * hidden_size * intermediate_size

# RMSNorm
norm = 2 * hidden_size

# Transformer Block
block = attention + ffn + norm

# 最终 RMSNorm
final_norm = hidden_size

# 总参数数量
total = (
    embedding
    + block * num_hidden_layers
    + final_norm
)

print(f"Total Parameters: {total:,}")
```

```
Total Parameters: 494,032,768
```

这也是为什么这个模型被称为 Qwen2.5-0.5B：

494,032,768109≈0.494B\frac{494,032,768}{10^9}\approx0.494B

除此之外，我们还可以发现一个非常有意思的现象：

| 模型组件 | 参数数量 | 占比 |
| --- | --- | --- |
| Token Embedding | 136,134,656 | 27.56% |
| Attention | 44,067,840 | 8.92% |
| FFN | 313,786,368 | 63.52% |
| RMSNorm | 43,904 | 0.01% |

虽然我们在学习 Transformer 的过程中，花费了大量的时间去理解注意力机制，但是对于这个模型来说，真正占据绝大部分参数的却是我们之前相对较少关注的前馈神经网络。当然，参数数量的占比并不直接等于计算开销的占比，尤其是在上下文非常长的时候，注意力计算依然可能消耗大量的计算资源。

最后，如果我们使用 BF16 存储所有的模型参数，那么：

494,032,768×2=988,065,536 Bytes≈988.07 MB494,032,768\times2
=988,065,536\text{ Bytes}
\approx988.07\text{ MB}

这就与我们之前在 Hugging Face 中看到的 `model.safetensors` 文件大小对应起来了。

至此，一个拥有接近五亿个参数的大语言模型，对于我们来说已经没有那么神秘了

## 大语言模型的对话机制

到目前为止，我们已经知道了一个大语言模型内部究竟是如何进行计算的，也知道了如何通过不断地预测下一个 Token 来生成一段完整的文本，不过这里依然存在一个非常值得思考的问题。

对于我们在实验六中训练出来的 MiniGPT，当我们希望让它写一首诗的时候，我们是这样做的：

```
result = generate(
    model,
    prompt="春风",
    temperature=0.9,
    top_k=20,
    seed=42
)
```

假设模型生成了：

```
春风吹箫起，山路独自然。
若入一年古，何极莫相欢。
```

整个过程中，我们只需要告诉模型一段文本的开头，模型就能够根据前面的内容继续向后进行续写。

但是，当我们平时使用 ChatGPT 或者 DeepSeek 的时候，我们是这样输入的：

```
请你以春风为开头，写一首五言绝句。
```

然后模型就会按照我们的要求生成一首诗。

那么问题来了，既然大语言模型本质上是在不断地预测下一个 Token，它究竟是如何知道我们正在向它提问的？它又是如何知道接下来应该回答我们的问题，而非继续补全我们的问题呢？

### Base Model 与 Instruct Model

#### Base Model（基础模型）

我们先回到 Hugging Face 上，可以发现 Qwen2.5 系列中存在两个名称非常相似的模型：

- [Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

这两个模型拥有相同的主体网络架构以及参数数量，但是它们所经历的训练阶段存在区别：

| 模型 | 类型 | 训练阶段 |
| --- | --- | --- |
| Qwen2.5-0.5B | Base Model | 预训练 |
| Qwen2.5-0.5B-Instruct | Instruct Model | 预训练与后训练 |

在预训练过程中，我们会收集大量的书籍、网页、代码、论文等文本数据，让模型通过预测下一个 Token 的方式学习语言规律和各种知识。

假设我们拥有这样一段训练数据：

```
中国的首都是北京。
日本的首都是东京。
法国的首都是巴黎。
```

经过大量类似的数据训练之后，当我们输入：

```
中国的首都是
```

模型就有可能继续生成：

```
北京。
```

但是，如果我们输入：

```
中国的首都是哪里？
```

那么模型可能生成：

```
中国的首都是北京。
```

也有可能继续生成：

```
日本的首都是哪里？
法国的首都是哪里？
美国的首都是哪里？
```

因为在预训练数据中，问题的后面既可能是对应的答案，也可能是另外一个问题，甚至可能是一段关于这个问题的讨论，对于一个基础模型来说，这些都是可能出现在原始文本中的合理续写方式。

我们在实验六中训练出来的 MiniGPT，同样可以看作一个专门在唐诗数据上进行预训练的微型基础模型，它能够根据「春风」继续写诗，但是如果我们直接向它输入：

```
请你以春风为开头，写一首五言绝句。
```

它很显然无法按照我们的要求进行回答，因为在之前的训练过程中，我们从来没有专门教过它应该如何理解和遵循用户的指令。

#### Instruct Model（指令模型）

那么，我们应该如何让一个模型学会回答问题呢？这里就要用到我们在第四章中学习过的监督微调（SFT），假设我们准备了大量类似下面这样的训练数据：

```
{
    "messages": [
        {
            "role": "user",
            "content": "中国的首都是哪里？"
        },
        {
            "role": "assistant",
            "content": "中国的首都是北京。"
        }
    ]
}
```

以及：

```
{
    "messages": [
        {
            "role": "user",
            "content": "请计算 1+1 的结果。"
        },
        {
            "role": "assistant",
            "content": "1+1=2。"
        }
    ]
}
```

通过监督微调以及其他后训练方法，模型就能够逐渐学习如何理解用户的指令，并生成符合用户要求的回答，经过指令微调的模型通常被称为 **Instruct Model（指令模型）**。

我们可以简单比较一下两者之间的区别：

| 对比项目 | Base Model | Instruct Model |
| --- | --- | --- |
| 中文名称 | 基础模型 | 指令模型 |
| 主要训练数据 | 大规模原始语料 | 在预训练基础上增加指令、对话等数据 |
| 主要能力 | 文本续写 | 理解并遵循指令 |
| 是否适合直接进行对话 | 通常不太适合 | 适合 |
| 是否能够继续进行微调 | 可以 | 可以 |
| 是否依然预测下一个 Token | 是 | 是 |

值得注意的是，**即使经过了监督微调、偏好优化乃至强化学习，一个 Instruct Model 在进行文本生成的时候，依然是在不断地预测下一个 Token。**

那么，模型究竟是如何知道哪些内容是用户提出的问题，哪些内容是自己应该生成的回答呢？这就涉及大语言模型中的对话模板。

### Chat Template（对话模板）

当我们平时调用一个大语言模型的 API 时，通常能够看到类似于这样的代码：

```
messages = [
    {
        "role": "system",
        "content": "你是一名擅长写诗的助手。"
    },
    {
        "role": "user",
        "content": "请以春风为开头写一首五言绝句。"
    }
]
```

这里出现了两个比较陌生的字段：

- `role`：当前这条消息属于什么角色。
- `content`：当前这条消息的具体内容。

还记得我们之前实现的 MiniGPT 接收的输入是什么吗：

```
def forward(self, ids):
​
    B, T = ids.shape
​
    token_emb = self.token_embedding(ids)
```

之前模型接收的是一个由 Token ID 组成的整数张量，难道现在的大语言模型已经可以直接接收一个 Python 字典或者 JSON 对象了吗？

实际上，对于我们这里学习的文本语言模型来说，在进入 Embedding 层之前，这些对话消息依然需要被转换成 Token ID，整个过程中还缺少一个非常重要的步骤，即将具有一定结构的对话消息转换成模型在训练过程中使用的文本格式，这个转换规则就叫作 **Chat Template（对话模板）**。

以 Qwen2.5-0.5B-Instruct 为例，我们可以通过以下代码应用模型自带的对话模板：

```
text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)
​
print(text)
```

根据该模型实际的 `tokenizer_config.json` 中定义的模板，上面的两条消息会被转换成：

```
<|im_start|>system
你是一名擅长写诗的助手。<|im_end|>
<|im_start|>user
请以春风为开头写一首五言绝句。<|im_end|>
<|im_start|>assistant
```

这类对话格式通常被称为 ChatML 风格的对话格式，接下来，Tokenizer 才会将这段文本转换成对应的 Token ID，并输入到模型中：

![](https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/2026/12/QQ_2026-12-28_15-02-52-28-2.png)

现在，我们再仔细观察一下这段经过格式化之后的文本：

```
<|im_start|>system
你是一名擅长写诗的助手。<|im_end|>
<|im_start|>user
请以春风为开头写一首五言绝句。<|im_end|>
<|im_start|>assistant
```

有没有发现最后一行非常有意思？虽然我们还没有生成任何回答，但是在输入模型之前，程序就已经提前帮我们写好了：

```
<|im_start|>assistant
```

那么，对于一个已经学习过大量类似对话格式的语言模型来说，接下来最合理的续写内容是什么呢？当然就是 Assistant 应该给出的回答，假设模型继续生成了以下内容：

```
春风吹绿柳，细雨润花田。
燕子归来早，轻舟过水边。<|im_end|>
```

此时，我们就完成了一次非常普通的人机对话，从语言模型的角度来看，它依然只是在续写一段尚未完成的文本。

### System、User 与 Assistant

在刚才的例子中，我们一共遇到了三个不同的角色：

| 角色 | 中文含义 | 主要作用 |
| --- | --- | --- |
| System | 系统 | 设置模型身份、行为规范以及任务要求 |
| User | 用户 | 提供问题、指令或者需要处理的数据 |
| Assistant | 助手 | 提供模型生成的回答 |

#### System Prompt（系统提示词）

假设我们现在希望让模型扮演一个擅长编程的助手：

```
{
    "role": "system",
    "content": "你是一名 Python 编程助手，回答时请提供完整代码。"
}
```

那么，当用户输入：

```
如何读取一个文件？
```

模型就更有可能从 Python 编程的角度进行回答。

如果我们将 System Prompt 修改为：

```
{
    "role": "system",
    "content": "你是一名英语老师，请将用户输入的所有中文翻译成英文。"
}
```

那么，即使用户输入完全相同的内容：

```
如何读取一个文件？
```

模型也可能生成：

```
How do I read a file?
```

可以发现，在整个过程中，我们并没有对模型进行任何形式的重新训练，也没有修改任何模型参数，仅仅通过修改输入的上下文就可以影响模型接下来生成的内容，System Prompt 通常用于设置模型在整个对话过程中应该遵循的行为要求。不过，纯文本角色标记其实并不能从数学上保证模型一定会遵循这些要求，模型的指令遵循能力还与其训练方式有关。

#### User Prompt（用户提示词）

User Prompt 就是我们平时直接向模型输入的具体问题或者任务，例如：

```
{
    "role": "user",
    "content": "请解释一下什么是 Transformer。"
}
```

#### Assistant（助手）

Assistant 则代表模型已经生成的回答，或者我们提前提供给模型的示例回答，例如：

```
{
    "role": "assistant",
    "content": "Transformer 是一种基于注意力机制的神经网络架构。"
}
```

而在构造对话数据的时候，我们完全可以手动编写 Assistant 的内容，例如，在监督微调过程中，我们就需要提前准备大量高质量的 Assistant 回答，作为模型需要学习的目标。

### 特殊 Token（Special Tokens）与对话边界

在我们训练 MiniGPT 的时候，曾经手动向词表中增加了三个特殊 Token ：

```
special_tokens = [
    "<BOS>",
    "<EOS>",
    "<UNK>"
]
```

| 特殊 Token | 含义 |
| --- | --- |
| `<BOS>` | 序列开始 |
| `<EOS>` | 序列结束 |
| `<UNK>` | 未知 Token |

那么，对于一个真正的大语言模型来说，除了需要表示文本的开始和结束之外，我们还需要告诉模型一条消息从哪里开始、在哪里结束，这就是为什么刚才经过 Chat Template 转换之后的文本中出现了大量类似于下面这样的内容：

```
<|im_start|>
<|im_end|>
```

我们可以直接在 Qwen2.5-0.5B-Instruct 的 `tokenizer_config.json` 中找到这些特殊 Token 对应的编号：

| 特殊 Token | Token ID | 含义 |
| --- | --- | --- |
| `<|endoftext|>` | 151643 | 文本结束标记 |
| `<|im_start|>` | 151644 | 一条消息的开始 |
| `<|im_end|>` | 151645 | 一条消息的结束 |

虽然 `<|im_start|>` 看起来是由很多个字符组成的字符串，但是对于这个 Tokenizer 来说，它整体对应一个特殊 Token，例如：

```
tokenizer.convert_tokens_to_ids(
    "<|im_start|>"
)
```

对应的结果为：

```
151644
```

因此，下面这段文本：

```
<|im_start|>user
你好<|im_end|>
```

在经过 Tokenizer 编码之后，其结构大致为：

| 文本内容 | Token ID |
| --- | --- |
| `<|im_start|>` | 151644 |
| `user` | 对应的 Token ID |
| 换行符 | 对应的 Token ID |
| `你好` | 对应的一个或多个 Token ID |
| `<|im_end|>` | 151645 |

这里的 `system`、`user`、`assistant` 等角色名称，在 Qwen 的这种模板中也会被正常编码成 Token，而消息边界由特殊 Token 标记，对于 Transformer 来说，这些特殊 Token 同样需要经过 Embedding 层，被转换成对应的特征向量，并参与后续的注意力计算。

那么，模型又是如何知道自己的回答应该在哪里结束的呢？很显然就是通过一个特殊的结束 Token，比如对于我们在实验六中实现的生成函数：

```
if next_token.item() == stoi["<EOS>"]:
    break
```

当模型预测到 `<EOS>` 的时候，我们就会停止生成。

同样的道理，在 Qwen2.5-0.5B-Instruct 的 `generation_config.json` 中，我们可以找到：

```
"eos_token_id": [
    151645,
    151643
]
```

这意味着默认生成配置将这两个 Token ID 都作为结束标记。

如果我们自己实现生成循环，也可以写成：

```
eos_token_ids = [151645, 151643]
​
if next_token.item() in eos_token_ids:
    break
```

因此，当模型生成：

```
中国的首都是北京。<|im_end|>
```

生成程序就可以根据最后一个 Token 的编号停止后续生成。

而当我们使用：

```
tokenizer.decode(
    output_ids,
    skip_special_tokens=True
)
```

进行解码的时候，这些特殊 Token 又会被自动忽略，最终用户看到的就只有：

```
中国的首都是北京。
```

现在我们再回到刚才应用 Chat Template 的代码：

```
text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)
```

其中，`tokenize=False` 代表暂时只应用对话模板，返回格式化之后的字符串，那么，`add_generation_prompt=True` 又是什么意思呢？

假设我们拥有以下消息：

```
messages = [
    {
        "role": "system",
        "content": "你是一名AI助手。"
    },
    {
        "role": "user",
        "content": "你好"
    }
]
```

当我们设置：

```
add_generation_prompt=False
```

对于 Qwen2.5-Instruct，得到的文本为：

```
<|im_start|>system
你是一名AI助手。<|im_end|>
<|im_start|>user
你好<|im_end|>
```

而当我们设置：

```
add_generation_prompt=True
```

得到的文本为：

```
<|im_start|>system
你是一名AI助手。<|im_end|>
<|im_start|>user
你好<|im_end|>
<|im_start|>assistant
```

可以发现，后者额外增加了一个 Assistant 消息的开头，用来提示模型接下来应该生成助手的回答，不同模型使用的 Chat Template 可能存在区别，有些模型甚至不需要额外的生成提示，因此通常应该使用模型自带的模板，一般来说：

| 使用场景 | add_generation_prompt |
| --- | --- |
| 输入用户问题，等待模型回答 | True |
| 构造已经包含完整回答的 SFT 训练数据 | False |
| 查看完整历史对话的格式 | False |

### 多轮对话与上下文

到目前为止，我们已经知道了一次普通的人机对话究竟是如何实现的，那么，模型又是如何记住我们之前说过的话的呢？假设我们现在与模型进行以下对话：

```
用户：我叫小明。
​
助手：你好，小明！很高兴认识你。
​
用户：我叫什么名字？
​
助手：你叫小明。
```

大家有没有想过，模型究竟是如何记住「小明」这个名字的？难道我们每说一句话，模型都会进行一次反向传播，将这部分信息保存到模型参数中吗？显然，我们在之前学习推理过程的时候，从来没有执行过：

```
loss.backward()
​
optimizer.step()
```

所以整个推理过程中，模型的参数自然是始终没有发生变化的。

那么，这部分记忆究竟存储在了哪里呢？

在第一轮对话的时候，我们向模型输入：

```
messages = [
    {
        "role": "system",
        "content": "你是一名AI助手。"
    },
    {
        "role": "user",
        "content": "我叫小明。"
    }
]
```

经过 Chat Template 转换之后：

```
<|im_start|>system
你是一名AI助手。<|im_end|>
<|im_start|>user
我叫小明。<|im_end|>
<|im_start|>assistant
```

假设模型生成了：

```
你好，小明！很高兴认识你。
```

接下来，应用程序会将模型刚刚生成的回答追加到历史消息列表中：

```
messages.append({
    "role": "assistant",
    "content": "你好，小明！很高兴认识你。"
})
```

当第二轮对话我们继续提问：

```
messages.append({
    "role": "user",
    "content": "我叫什么名字？"
})
```

此时，完整的消息列表就变成了：

```
messages = [
    {
        "role": "system",
        "content": "你是一名AI助手。"
    },
    {
        "role": "user",
        "content": "我叫小明。"
    },
    {
        "role": "assistant",
        "content": "你好，小明！很高兴认识你。"
    },
    {
        "role": "user",
        "content": "我叫什么名字？"
    }
]
```

重新应用 Chat Template 之后：

```
<|im_start|>system
你是一名AI助手。<|im_end|>
<|im_start|>user
我叫小明。<|im_end|>
<|im_start|>assistant
你好，小明！很高兴认识你。<|im_end|>
<|im_start|>user
我叫什么名字？<|im_end|>
<|im_start|>assistant
```

现在，模型完全可以通过之前学习过的注意力机制，从前文中获取「我叫小明」这一信息，从而继续生成：

```
你叫小明。
```

这就是最基础的多轮对话实现方式。

**我们之所以感觉模型拥有了记忆，是因为在生成下一轮回答的时候，模型依然能够访问之前的对话内容。**当然，在具体的工程实现中，如果服务端保留了之前的 KV Cache，那么对于完全相同的历史前缀，也可以直接复用缓存，无需每次都将所有历史消息重新计算一遍。

看到这里，大家可能又会产生一个疑问，既然 KV Cache 中已经保存了之前的信息，那么我们为什么还需要保存历史对话消息呢？我们可以将两者放在一起进行比较：

| 对比项目 | 对话历史 | KV Cache |
| --- | --- | --- |
| 保存的内容 | 文本、角色等消息数据 | 各层历史 Token 的 Key 和 Value |
| 数据形式 | 字符串、JSON 等 | 数值张量 |
| 主要目的 | 保存对话内容 | 避免重复计算 |
| 是否方便直接阅读 | 是 | 否 |
| 是否与具体模型参数相关 | 通常可以跨模型使用 | 是 |
| 是否可以重新构建 | 需要原始消息记录 | 可以根据对应的输入重新计算 |
| 是否通常长期保存 | 取决于应用程序 | 通常临时保存 |

如果我们关闭了模型服务，清空了所有 KV Cache，但是依然保存着之前的对话消息，那么下次运行模型的时候，我们完全可以重新将这些消息输入模型，从而恢复相应的上下文。

不过，随着我们与模型不断地进行对话，历史消息的数量也会越来越多，这里就涉及到了上下文窗口（Context Window）这个概念，假设我们的模型支持 32768 个 Token 的上下文长度：

| 消息内容 | Token 数量（假设） |
| --- | --- |
| System Prompt | 500 |
| 第一轮用户输入 | 1000 |
| 第一轮模型回答 | 2000 |
| 第二轮用户输入 | 3000 |
| 第二轮模型回答 | 5000 |
| 第三轮用户输入 | 8000 |
| 合计 | 19500 |

在暂时忽略额外模板开销和其他生成限制的情况下，模型还可以继续生成 32768 – 19500 = 13268 个 Token，这也是为什么我们平时所说的模型上下文长度需要同时考虑输入和输出：

输入 Token 数量+生成 Token 数量≤上下文窗口大小\text{输入 Token 数量}+
\text{生成 Token 数量}
\leq
\text{上下文窗口大小}

那么，如果历史对话越来越多，最终超过了模型能够处理的最大上下文长度怎么办呢？常见的解决方式包括：

| 方法 | 基本思想 |
| --- | --- |
| 上下文截断（Truncation） | 删除一部分较早的历史消息 |
| 上下文摘要（Summarization） | 将大量历史对话压缩为一段较短的摘要 |
| 外部记忆（External Memory） | 将重要信息保存到数据库或者文件中 |
| 检索增强生成（RAG） | 根据当前问题检索相关内容并放入上下文 |

这也解释了为什么某些大语言模型应用即使在开启一个全新的对话之后，依然能够记住用户之前提供的部分个人信息，应用程序可以提前将这些信息保存到外部存储中，并在后续对话时重新加入模型的输入

### Function Calling 与 Tool Calling

到目前为止，我们学习的大语言模型似乎依然只能做一件事情，那就是根据输入的文本生成新的文本，但是，当我们平时使用 ChatGPT、Claude Code、Codex 等产品的时候，却会发现它们不仅可以回答问题，还可以搜索网页、读取文件、执行代码，甚至直接修改整个项目，那么，一个只会预测下一个 Token 的神经网络，究竟是如何调用这些外部工具的呢？

假设我们现在向模型提出一个问题：

```
请帮我查询一下上海现在的天气。
```

由于模型的参数是在之前的训练过程中学习到的，因此仅仅依靠这些参数，模型自然无法知道上海此时此刻的天气情况，但是，假设我们现在拥有一个 Python 函数：

```
def get_weather(city):
​
    # 调用外部天气 API
    ...
​
    return result
```

模型只需要在遇到需要查询天气的问题时自动调用这个函数，就可以知道此时准确的天气情况，这就是 **Function Calling（函数调用）** 的基本思想。

首先，我们需要告诉模型当前系统中有哪些工具可以使用，以及这些工具分别具有什么功能、需要传入哪些参数，一种常见的方式就是使用 JSON Schema 描述工具：

```
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询指定城市的实时天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "需要查询的城市名称"
                    }
                },
                "required": ["city"]
            }
        }
    }
]
```

| 字段 | 含义 |
| --- | --- |
| name | 函数名称 |
| description | 函数的功能描述 |
| parameters | 函数接收的参数定义 |
| properties | 每一个参数的具体定义 |
| type | 参数的数据类型 |
| required | 必须提供的参数 |

接下来，我们就可以将工具定义与用户消息一起交给 Chat Template：

```
messages = [
    {
        "role": "user",
        "content": "请帮我查询一下上海现在的天气。"
    }
]
​
text = tokenizer.apply_chat_template(
    messages,
    tools=tools,
    tokenize=False,
    add_generation_prompt=True
)
```

那么，这些工具又是如何传递给模型的呢？实际上，对于 Qwen2.5-Instruct 的对话模板来说，工具的名称、功能描述、参数定义等信息会被序列化后加入模型的输入上下文中，为了方便理解，我们可以将格式化之后的文本简化为：

```
<|im_start|>system
你是一名AI助手。
​
你可以使用以下工具：
​
<tools>
{
    "name": "get_weather",
    "description": "查询指定城市的实时天气",
    "parameters": {
        "city": "城市名称"
    }
}
</tools>
​
当需要调用工具时，请按照规定的JSON格式输出。
<|im_end|>
​
<|im_start|>user
请帮我查询一下上海现在的天气。<|im_end|>
​
<|im_start|>assistant
```

接下来，对于一个经过工具调用相关数据训练的模型来说，当它发现用户希望查询上海的实时天气，同时又发现系统中恰好存在一个名为 `get_weather` 的工具时，就有可能生成以下内容：

```
<tool_call>
{"name": "get_weather", "arguments": {"city": "上海"}}
</tool_call>
```

当然，截至目前为止，模型依然只是在生成文本，它既没有执行任何 Python 代码，也没有向天气服务器发送任何网络请求，它仅仅是根据之前的上下文，生成了一段符合规定格式的工具调用请求罢了。在 Qwen2.5-Instruct 的实际对话模板中就包含了类似的 `<tools>`、`<tool_call>` 和 `<tool_response>` 格式定义。

接下来，外部应用程序会对模型生成的工具调用请求进行解析，例如：

```
tool_call = {
    "name": "get_weather",
    "arguments": {
        "city": "上海"
    }
}
```

此时，我们就可以根据模型提供的函数名称和参数，调用对应的 Python 函数：

```
available_tools = {
    "get_weather": get_weather
}
​
name = tool_call["name"]
​
arguments = tool_call["arguments"]
​
if name in available_tools:
​
    result = available_tools[name](
        **arguments
    )
```

假设我们从天气 API 中得到了这样一个结果：

```
{
    "city": "上海",
    "temperature": 25,
    "weather": "晴",
    "humidity": "60%"
}
```

此时，工具已经执行完成了，但是对于用户来说，我们希望得到的是一句自然语言回答，因此，我们还需要将工具的执行结果重新交给模型。

首先，将模型之前生成的工具调用请求加入历史消息：

```
messages.append({
    "role": "assistant",
    "tool_calls": [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "arguments": {
                    "city": "上海"
                }
            }
        }
    ]
})
```

然后加入工具执行结果：

```
import json
​
messages.append({
    "role": "tool",
    "content": json.dumps(
        result,
        ensure_ascii=False
    )
})
```

这里又出现了一个新的角色——Tool：

| 角色 | 含义 |
| --- | --- |
| System | 系统指令 |
| User | 用户输入 |
| Assistant | 模型回答或工具调用请求 |
| Tool | 外部工具的执行结果 |

不同模型和 API 对 Tool 消息的具体格式要求有所不同，例如 Qwen2.5 的模板会使用专门的 `<tool_response>` 标记将执行结果放入对话上下文。

接下来，我们再次将更新后的消息列表输入模型：

```
text = tokenizer.apply_chat_template(
    messages,
    tools=tools,
    tokenize=False,
    add_generation_prompt=True
)
```

此时，模型的上下文中就额外拥有了：

```
<tool_response>
{
    "city": "上海",
    "temperature": 25,
    "weather": "晴",
    "humidity": "60%"
}
</tool_response>
```

模型就可以根据这些信息继续生成：

```
上海目前天气晴朗，气温为25℃，
相对湿度为60%。
```

至此，我们就完成了一次完整的工具调用，整体流程如下：

![](https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/2026/12/QQ_2026-12-28_15-45-09-28-3.png)

如果模型发现仅仅调用一次工具依然无法完成任务，那么它还可以继续生成新的工具调用请求，外部程序再继续执行，直到模型生成最终回答或者达到程序设置的停止条件，这种由模型根据当前上下文决定下一步操作，由外部程序执行操作，再将执行结果反馈给模型的循环，也是许多 AI Agent 最基础的工作方式。

在实际使用过程中，我们还经常能够看到另外一个名词——Tool Calling（工具调用），通常来说，Function Calling 更加强调模型生成结构化的函数调用请求，而 Tool Calling 则是一个更加广泛的概念，工具可以是普通函数，也可以是搜索引擎、代码执行环境、文件系统接口等，不过在很多框架和文档中，这两个名词也经常被混用，并没有严格统一的技术边界：

| 工具类型 | 示例 |
| --- | --- |
| 普通函数 | 计算器、天气查询 |
| 网络工具 | 搜索网页、访问 API |
| 文件工具 | 读取文件、修改文件 |
| 代码执行工具 | 执行 Python 程序 |
| 数据库工具 | 查询数据库 |
| MCP 工具 | 通过 MCP 协议提供的外部工具 |

### 大语言模型究竟在做些什么

现在，我们可以将之前学习过的各种大语言模型应用放在一起进行比较：

| 应用场景 | 模型接收到的内容 | 模型生成的内容 |
| --- | --- | --- |
| 唐诗生成 | 一首诗的开头 | 后续诗句 |
| 文本续写 | 一段尚未完成的文本 | 后续文本 |
| 单轮对话 | 系统指令与用户问题 | Assistant 的回答 |
| 多轮对话 | 历史消息与当前问题 | 新的 Assistant 回答 |
| 文档问答 | 文档内容与用户问题 | 根据文档生成的回答 |
| 工具调用 | 工具定义与用户需求 | 结构化的工具调用请求 |
| AI Agent | 任务目标、历史操作与环境反馈 | 下一步操作或者最终回答 |

可以发现，虽然这些应用在外部表现出来的能力存在着非常大的区别，但是对于我们这里学习的自回归语言模型来说，其内部最核心的计算过程始终没有发生变化：

P(xt+1|x1,x2,…,xt)P(x_{t+1}\mid x_1,x_2,\ldots,x_t)

也就是根据已经拥有的上下文，预测下一个 Token 的概率分布。

从最开始的 Bigram Language Model，到我们自己实现的 MiniGPT，再到如今拥有数亿甚至数千亿个参数的大语言模型，我们始终都在围绕这个最基础的问题展开学习，只不过，随着模型架构、训练数据、训练方法以及外部应用程序的不断发展，这个看起来非常简单的任务，最终支撑起了我们今天所使用的各种各样的人工智能应用。

## 实验七：在本地运行一个真正的开源大语言模型

经过前面几个章节的学习，我们已经从最开始只有两个可训练参数的线性回归模型，一步一步实现了一个拥有 55 万个可训练参数的 MiniGPT，并且学习了现代大语言模型的训练过程、内部架构以及推理机制，不过到目前为止，我们所运行的所有模型都是由我们自己定义、自己准备数据集并且自己进行训练的。

那么，如果我们现在希望运行一个由其他人花费大量计算资源训练好的大语言模型，整个过程又会是什么样子的呢？在本次实验中，我们将使用 Hugging Face 提供的 Transformers 库，在本地运行一个真正的开源大语言模型，并且通过实际的代码验证前面学习过的各种理论知识。

在本次实验中，我们主要希望完成以下任务：

- 从 Hugging Face 下载并加载一个开源大语言模型。
- 查看模型内部的网络结构以及参数数量。
- 使用真正的 Tokenizer 对文本进行编码和解码。
- 手动执行一次完整的前向传播。
- 查看模型预测下一个 Token 的概率分布。
- 从零实现自回归文本生成。
- 使用 KV Cache 对推理过程进行优化。
- 对比使用和不使用 KV Cache 的推理性能。
- 学习使用 Transformers 提供的 `generate()` 方法。
- 对比 Base Model 与 Instruct Model。
- 使用 Chat Template 实现多轮对话。

在之前介绍模型参数量的时候，我们已经知道了一个 7B 模型即使仅仅使用 BF16 存储模型权重，也需要占用约 14GB 的空间，对于我们目前的学习任务来说，显然没有必要一开始就使用如此庞大的模型，因此，本次实验依然选择我们之前一直在研究的两个模型：

| 模型 | 参数数量 | 权重文件大小 |
| --- | --- | --- |
| [Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B) | 494,032,768 | 约 988 MB |
| [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruc) | 494,032,768 | 约 988 MB |

这两个模型拥有相同的主体网络架构，其中前者主要经过预训练，后者在预训练的基础上进一步进行了后训练，模型虽然比较小，但是我们之前学习过的 RMSNorm、RoPE、GQA、SwiGLU、Weight Tying 等现代大语言模型中的组件，在这两个模型中都能够找到，同时，即使我们的计算机没有独立显卡，也可以直接使用 CPU 完成本次实验。

如果之前已经完成了 PyTorch 的安装，那么我们只需要额外安装 Transformers：

```
pip install transformers==4.57.3
```

如果拥有 NVIDIA 显卡，也可以根据 [PyTorch 官网](https://pytorch.org/get-started/locally/) 提供的安装命令选择适合自己的 CUDA 版本，这里固定 Transformers 的版本，主要是为了避免不同版本之间的 KV Cache 接口差异影响实验。

### 加载第一个开源大语言模型

首先，我们导入本次实验需要使用的库：

```
import torch
import transformers
​
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    GenerationConfig
)
```

然后，和之前一样，根据当前计算机的硬件环境选择模型的运行设备：

```
device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)
​
if device.type == "cuda":
​
    dtype = (
        torch.bfloat16
        if torch.cuda.is_bf16_supported()
        else torch.float16
    )
​
else:
​
    dtype = torch.float32
​
print("Device:", device)
print("Dtype:", dtype)
```

我自己电脑上的输出是：

```
Device: cuda
Dtype: torch.bfloat16
```

由于我们首先希望观察一个基础模型的行为，因此选择 Qwen2.5-0.5B：

```
model_name = "Qwen/Qwen2.5-0.5B"
```

接下来，我们只需要通过以下代码就可以加载整个 Tokenizer 和模型：

```
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)
​
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=dtype
)
​
model = model.to(device)
​
model.eval()
```

第一次执行上述代码的时候，Transformers 会自动从 Hugging Face 下载所需的模型文件，并将其保存在本地缓存中，后续再次运行时，就可以直接复用已经下载的文件，为了防止它直接塞 C 盘里，我们可以将这个模型保存到当前目录：

```
cache_dir = "./models"
```

完整代码如下：

```
import torch
import transformers

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    GenerationConfig
)

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

if device.type == "cuda":

    dtype = (
        torch.bfloat16
        if torch.cuda.is_bf16_supported()
        else torch.float16
    )

else:

    dtype = torch.float32

model_name = "Qwen/Qwen2.5-0.5B"
cache_dir = "./models"

tokenizer = AutoTokenizer.from_pretrained(
    model_name,
    cache_dir=cache_dir          # 注意 tokenizer 和 model 要用同一个目录
)

model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=dtype,
    cache_dir=cache_dir
)

model = model.to(device)

model.eval()
```

![](https://fushuling-1309926051.cos.ap-shanghai.myqcloud.com/2026/12/QQ_2026-12-28_16-49-10-28-4.png)

至此，我们就已经成功加载了一个拥有接近五亿个参数的大语言模型。

有没有发现，我们之前在实验六中重新加载自己训练好的 MiniGPT 时，需要编写非常多的代码，甚至还需要提前定义好 Head、MultiHeadAttention、FeedForward、TransformerBlock 以及 MiniGPT 等各种各样的类，为什么现在仅仅通过两行 `from_pretrained()` 就可以完成这些操作了呢？

首先来看：

```
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)
```

还记得我们之前学习过的模型文件结构吗：

```
tokenizer.json
tokenizer_config.json
vocab.json
merges.txt
```

`AutoTokenizer` 会根据模型仓库中的相关配置，自动选择合适的 Tokenizer 实现，并加载对应的词表、分词规则、特殊 Token 以及 Chat Template 等内容，我们可以直接查看它最终创建了一个什么对象：

```
print(type(tokenizer))
```

对于这个模型，输出为：

```
<class 'transformers.models.qwen2.tokenization_qwen2_fast.Qwen2TokenizerFast'>
```

也就是说，我们之前手动实现的：

```
stoi
itos
encode()
decode()
```

现在都已经被封装到了 Tokenizer 中。

接下来，我们看看：

```
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=dtype
)
```

这里的 CausalLM 全称为 Causal Language Model，即因果语言模型，还记得我们之前学习过的因果掩码吗？在预测下一个 Token 的时候，每个位置只能看到当前位置以及之前的 Token，无法看到未来的 Token，我们之前实现的 MiniGPT 就属于这种因果语言模型。

那么，这里的 Auto 又是什么意思呢？在 Qwen 模型的 `config.json` 中存在以下配置：

```
{
    "architectures": [
        "Qwen2ForCausalLM"
    ],
    "model_type": "qwen2"
}
```

Transformers 可以根据这些配置信息，从已经实现好的模型架构中选择对应的模型类，创建模型并加载相应的权重，我们可以将整个过程大致理解为：

```
config = load_config("config.json")
​
model_class = find_model_class(
    config.model_type
)
​
model = model_class(config)
​
weights = load_weights(
    "model.safetensors"
)
​
model.load_state_dict(weights)
```

我们实际运行：

```
print(type(model).__name__)
```

输出：

```
Qwen2ForCausalLM
```

因此，之前我们自己编写的 `class MiniGPT`，现在就对应了 Transformers 中已经实现好的 `Qwen2ForCausalLM`。

既然我们已经成功加载了整个模型，那么接下来，我们就可以像查看之前自己编写的神经网络一样，直接将模型打印出来，由于整个模型拥有 24 个 Transformer Block，为了方便观察，我们首先只打印第一个 Block：

```
print(model.model.layers[0])
```

```
Qwen2DecoderLayer(
  (self_attn): Qwen2Attention(
    (q_proj): Linear(in_features=896, out_features=896, bias=True)
    (k_proj): Linear(in_features=896, out_features=128, bias=True)
    (v_proj): Linear(in_features=896, out_features=128, bias=True)
    (o_proj): Linear(in_features=896, out_features=896, bias=False)
  )
  (mlp): Qwen2MLP(
    (gate_proj): Linear(in_features=896, out_features=4864, bias=False)
    (up_proj): Linear(in_features=896, out_features=4864, bias=False)
    (down_proj): Linear(in_features=4864, out_features=896, bias=False)
    (act_fn): SiLUActivation()
  )
  (input_layernorm): Qwen2RMSNorm((896,), eps=1e-06)
  (post_attention_layernorm): Qwen2RMSNorm((896,), eps=1e-06)
)
```

是不是非常眼熟？我们在上一节中学习的所有组件，现在都已经真实地出现在了这个模型中：

| 实际网络层 | 对应的理论知识 |
| --- | --- |
| `q_proj` | Query 投影矩阵 |
| `k_proj` | Key 投影矩阵 |
| `v_proj` | Value 投影矩阵 |
| `o_proj` | 多头注意力输出投影 |
| `gate_proj` | SwiGLU 门控分支 |
| `up_proj` | SwiGLU 特征升维 |
| `down_proj` | SwiGLU 特征降维 |
| `SiLUActivation` | SiLU 激活函数 |
| `input_layernorm` | Attention 之前的 RMSNorm |
| `post_attention_layernorm` | FFN 之前的 RMSNorm |

在上一节中，我们花费了大量的时间手动计算 Qwen2.5-0.5B 的参数数量，现在，我们终于可以通过实际代码验证之前的计算结果了：

```
total_params = sum(
    p.numel()
    for p in model.parameters()
)
​
print(f"Total Parameters: {total_params:,}")
```

```
Total Parameters: 494,032,768
```

与我们之前手动计算出来的结果完全一致。

除此之外，我们还可以直接查看模型的 Embedding 层与 LM Head 是否真的进行了权重共享：

```
embedding_weight = (
    model.get_input_embeddings().weight
)
​
lm_head_weight = (
    model.get_output_embeddings().weight
)
​
print(embedding_weight.shape)
print(lm_head_weight.shape)
​
print(
    embedding_weight is lm_head_weight
)
```

```
torch.Size([151936, 896])
torch.Size([151936, 896])
True
```

这里的 `is` 是 Python 中用于判断两个变量是否引用同一个对象的运算符，这意味着，Token Embedding 和 LM Head 确实共同引用了同一个参数矩阵。

还记得我们之前学习的模型权重存储空间计算公式吗：

模型权重大小=参数数量×每个参数占用的字节数\text{模型权重大小}=
\text{参数数量}\times\text{每个参数占用的字节数}

在 PyTorch 中，我们可以通过 `element_size()` 获取一个张量中每个元素占用的字节数量。

```
model_size = sum(
    p.numel() * p.element_size()
    for p in model.parameters()
)

print(f"Model Size: {model_size / 1e9:.3f} GB")
```

```
Model Size: 1.976 GB
```

这里大家可能又会产生一个疑问，之前我们明明已经计算过，这个模型的权重大小应该只有 988 MB，为什么现在突然变成了接近 2GB 呢？还记得我们在加载模型的时候指定的参数吗？

```
dtype = torch.float32
```

虽然原始 `model.safetensors` 中的模型参数主要使用 BF16 进行存储，但是在本次 CPU 实验中，我们将其转换成了 FP32 进行计算，因此：

494,032,768×4=1,976,131,072 Bytes=1.976 GB494,032,768\times4
=1,976,131,072\text{ Bytes}=1.976\text{ GB}

### 使用真正的 Tokenizer

现在我们已经成功加载了整个模型，那么接下来就可以尝试向模型输入一段文本了，为了方便与之前的实验进行对比，我们依然使用之前生成唐诗时使用的输入：

```
prompt = "春风"
```

在实验六中，由于我们使用的是字符级 Tokenizer，因此「春风」一定会被划分为两个 Token，那么，对于真正的大语言模型来说，情况又会是怎么样的呢？

```
ids = tokenizer.encode(
    prompt,
    add_special_tokens=False
)
​
print(ids)
```

```
[110067]
```

等等，为什么只有一个 Token？还记得我们之前在第四章中学习过的 BPE 吗？对于一个经过大量语料训练的 Tokenizer 来说，频繁同时出现的多个字符完全可以被合并为一个 Token，我们可以再尝试一些其他的文本：

```
texts = [
    "春风",
    "春风吹",
    "春风吹箫起",
    "我爱猫",
    "中国的首都是"
]
​
for text in texts:
​
    ids = tokenizer.encode(
        text,
        add_special_tokens=False
    )
​
    tokens = [
        tokenizer.decode([i])
        for i in ids
    ]
​
    print(text)
    print(ids)
    print(tokens)
```

| 原始文本 | Token ID | 分词结果 |
| --- | --- | --- |
| 春风 | `[110067]` | `["春风"]` |
| 春风吹 | `[99528, 109520]` | `["春", "风吹"]` |
| 春风吹箫起 | `[99528, 109520, 117921, 71618]` | `["春", "风吹", "箫", "起"]` |
| 我爱猫 | `[35946, 99242, 100472]` | `["我", "爱", "猫"]` |
| 中国的首都是 | `[105538, 59975, 100132]` | `["中国的", "首", "都是"]` |

这里还有一个非常有意思的现象，当我们输入「春风」的时候，它被划分成了一个 Token，而当我们在后面增加一个「吹」字的时候，原来的「春风」却被拆开了，变成了「春」和「风吹」，那么，这是不是意味着我们之前学习的 KV Cache 存在问题呢？毕竟我们之前提到，当在序列末尾增加一个新的 Token 时，原来 Token 所对应的 Key 和 Value 不会发生变化，但是现在连原来的 Token 都发生变化了。

我们来进行一个非常简单的实验，首先分别对「春风」和「吹」进行编码：

```
a = tokenizer.encode(
    "春风",
    add_special_tokens=False
)
​
b = tokenizer.encode(
    "吹",
    add_special_tokens=False
)
​
print(a + b)
```

然后，直接对「春风吹」进行编码：

```
c = tokenizer.encode(
    "春风吹",
    add_special_tokens=False
)
​
print(c)
```

实际结果如下：

| 操作方式 | Token ID | 分词结果 |
| --- | --- | --- |
| 分别编码后拼接 | `[110067, 102203]` | `["春风", "吹"]` |
| 拼接文本后编码 | `[99528, 109520]` | `["春", "风吹"]` |

我们分别对这两组 Token ID 进行解码：

```
print(tokenizer.decode(a + b))
print(tokenizer.decode(c))
```

```
春风吹
春风吹
```

可以发现，完全相同的一段文本，居然可以由两组不同的 Token ID 表示。

还记得我们之前实现自回归生成的时候使用的代码吗？

```
x = torch.cat(
    [x, next_token],
    dim=1
)
```

当模型预测出一个新的 Token ID 时，我们直接将这个 ID 追加到原来的 Token ID 序列末尾，整个过程中，并没有将原来的 Token ID 解码成文本，再将新文本拼接进去重新进行 Tokenization，因此，假设模型在输入「春风」之后恰好生成了「吹」这个 Token，那么下一轮模型所处理的 Token 序列就是：

```
[110067, 102203]
```

原来的 `110067` 并没有发生任何变化，因此之前计算得到的 KV Cache 依然可以正常使用，不过，如果应用程序重新拼接并编码了一段文本，就需要检查新旧 Token ID 序列的公共前缀，只有保持一致的部分才能直接复用原来的缓存，**这也是为什么我们在讨论大语言模型的上下文长度、位置编码以及 KV Cache 时，始终使用 Token 作为单位。**

### 手动执行一次前向传播

现在，我们正式尝试让 Qwen 预测「春风」之后应该出现什么内容，首先，将输入文本转换为 PyTorch 张量：

```
prompt = "春风"
​
inputs = tokenizer(
    prompt,
    return_tensors="pt",
    add_special_tokens=False
)
​
print(inputs)
```

其中，`return_tensors="pt"` 代表希望 Tokenizer 返回 PyTorch 类型的张量，得到的内容为：

```
{
    "input_ids": tensor([[110067]]),
    "attention_mask": tensor([[1]])
}
```

| 字段 | 含义 |
| --- | --- |
| input_ids | 输入文本对应的 Token ID |
| attention_mask | 标记当前输入中哪些位置是有效 Token |

什么叫标记当前输入中哪些位置是有效 Token？假设我们现在希望同时向模型输入三段文本：

```
春风
我爱猫
春风吹箫起
```

经过 Tokenizer 编码之后：

| 文本 | Token 数量 |
| --- | --- |
| 春风 | 1 |
| 我爱猫 | 3 |
| 春风吹箫起 | 4 |

还记得我们之前学习 Batch Size 的时候，每一个 Batch 中的样本都需要组合成一个形状规则的张量吗？但是现在三个样本的长度完全不同，我们应该如何将它们放到同一个张量中呢？

一种非常简单的解决方式就是为较短的序列补充一些特殊 Token，使所有序列拥有相同的长度，这种操作就叫作 **Padding（填充）**，假设我们使用左侧填充：

| 样本 | 位置 1 | 位置 2 | 位置 3 | 位置 4 |
| --- | --- | --- | --- | --- |
| 春风 | PAD | PAD | PAD | 春风 |
| 我爱猫 | PAD | 我 | 爱 | 猫 |
| 春风吹箫起 | 春 | 风吹 | 箫 | 起 |

但是，这些为了补齐长度而增加的 PAD 显然不应该作为有效的上下文参与注意力计算，因此，我们还需要额外提供一个 Attention Mask：

```
attention_mask = [
    [0, 0, 0, 1],
    [0, 1, 1, 1],
    [1, 1, 1, 1]
]
```

- 1 代表有效的 Token。
- 0 代表填充位置。

这里 Attention Mask 与之前学习的 Causal Mask 所解决的问题有所区别：

| 掩码 | 主要作用 |
| --- | --- |
| Causal Mask | 防止当前位置关注未来的 Token |
| Padding Mask | 防止模型关注用于补齐长度的 Token |

在本次实验中，由于我们暂时只输入一条没有填充的文本，因此 `attention_mask` 中的所有元素均为 1。

接下来，我们将 Token ID 移动到模型所在的设备：

```
x = inputs["input_ids"].to(device)
​
print(x.shape)
```

```
torch.Size([1, 1])
```

- 第一个 1 代表 Batch Size 为 1。
- 第二个 1 代表输入序列只包含一个 Token。

现在，我们就可以直接执行一次前向传播了：

```
with torch.inference_mode():
​
    outputs = model(
        input_ids=x,
        use_cache=False
    )
```

这里的 `torch.inference_mode()` 与之前使用过的 `torch.no_grad()` 类似，都可以避免在推理过程中构建用于反向传播的计算图，同时前者还会关闭部分额外的自动微分相关操作。

不过，大家可能会发现，之前我们自己实现的 MiniGPT 是直接返回 Logits 的，而现在的 Qwen 却返回了一个 `outputs` 对象，这是因为 Transformers 中的模型除了能够返回 Logits 之外，还可以根据配置返回许多其他内容：

| 字段 | 含义 |
| --- | --- |
| `outputs.logits` | 每个位置对应的预测分数 |
| `outputs.loss` | 提供训练标签时计算的损失 |
| `outputs.past_key_values` | KV Cache |
| `outputs.hidden_states` | 各层的隐藏状态 |
| `outputs.attentions` | 在支持的实现中返回各层注意力权重 |

其中部分字段需要显式开启相应的配置才会返回。

我们首先取出 Logits：

```
logits = outputs.logits
​
print(logits.shape)
```

```
torch.Size([1, 1, 151936])
```

对于我们之前在实验六中学习过的输出张量形状：

[B,T,V][B,T,V]

| 维度 | 数值 | 含义 |
| --- | --- | --- |
| B | 1 | Batch Size |
| T | 1 | 输入 Token 数量 |
| V | 151936 | LM Head 输出维度 |

此时，模型已经根据「春风」这个 Token，计算出了所有输出位置对应的原始分数，这里还有一个值得注意的细节：

```
print(len(tokenizer))
print(model.config.vocab_size)
```

```
151665
151936
```

可以发现，Tokenizer 中实际收录的 Token 数量与模型 Embedding 矩阵的行数并不完全一致。模型可以为词表预留额外的行，因此在计算张量形状和模型参数数量时，应当使用模型配置中的 `vocab_size`。

接下来，我们依然只取出最后一个位置对应的 Logits：

```
last_logits = logits[:, -1, :]

print(last_logits.shape)
```

```
torch.Size([1, 151936])
```

然后执行 Softmax：

```
probs = torch.softmax(
    last_logits.float(),
    dim=-1
)
```

由于这里总共有超过 15 万个输出分数，我们显然没有必要将所有概率全部打印出来，因此，我们使用之前学习过的 `torch.topk()` 取出概率最大的五个 Token，完整代码如下：

```
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# 设置运行设备
device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

# 加载模型与 Tokenizer
model_name = "Qwen/Qwen2.5-0.5B"
cache_dir = "./models"

tokenizer = AutoTokenizer.from_pretrained(
    model_name,
    cache_dir=cache_dir
)

model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=torch.float32,
    cache_dir=cache_dir
).to(device)

model.eval()

# 输入文本
prompt = "春风"

# Tokenization
inputs = tokenizer(
    prompt,
    return_tensors="pt",
    add_special_tokens=False
)

x = inputs["input_ids"].to(device)

# 前向传播
with torch.inference_mode():

    outputs = model(
        input_ids=x,
        use_cache=False
    )

    # 获取 Logits
    logits = outputs.logits

    # 取出最后一个位置的 Logits
    last_logits = logits[:, -1, :]

    # 计算概率分布
    probs = torch.softmax(
        last_logits.float(),
        dim=-1
    )

    # 取出概率最大的五个 Token
    values, indices = torch.topk(
        probs[0],
        k=5
    )

    # 打印预测结果
    for token_id, probability in zip(
        indices.tolist(),
        values.tolist()
    ):

        token = tokenizer.decode([token_id])

        print(
            f"ID: {token_id:6d} | "
            f"Token: {token!r} | "
            f"Probability: {probability:.3%}"
        )
```

```
ID:   3837 | Token: '，' | Probability: 2.190%
ID:  20412 | Token: '是' | Probability: 1.898%
ID: 116510 | Token: '十里' | Probability: 1.877%
ID:   9370 | Token: '的' | Probability: 1.467%
ID:  99208 | Token: '风' | Probability: 1.168%
```

这里有两个非常有意思的现象，首先，模型认为「春风」之后最有可能出现的内容是中文逗号，其次是「是」和「十里」，因此，以下几种续写方式对于模型来说，都具有一定的合理性。

```
春风，……
春风是……
春风十里……
春风的……
```

其次，概率最高的 Token 也仅仅只有 2.19%。

还记得我们在实验六中训练的唐诗生成模型吗？由于它的训练数据全部都是五言绝句，因此模型需要学习的文本分布相对单一，而 Qwen 在预训练过程中接触过大量不同形式的文本，「春风」既可能出现在一首诗中，也可能出现在一篇散文、一部小说或者一段普通的对话中，因此，仅仅提供「春风」两个字，模型可以选择的合理续写方向非常多。

### 从零实现自回归生成

既然我们已经成功获得了下一个 Token 的概率分布，那么接下来的生成过程就非常熟悉了，为了方便后面验证使用 KV Cache 前后的结果是否一致，我们首先使用之前学习过的贪心解码（Greedy Decoding），也就是每一次都选择 Logits 最大的 Token：

```
next_token = torch.argmax(
    last_logits,
    dim=-1,
    keepdim=True
)
```

这里甚至不需要执行 Softmax，因为 Softmax 并不会改变各个元素之间的大小顺序。

接下来，我们将刚刚得到的 Token 追加到原来的输入序列末尾：

```
x = torch.cat(
    [x, next_token],
    dim=1
)
```

然后继续执行下一轮前向传播即可。

完整代码如下，接在之前模型加载完成的代码之后运行：

```
@torch.inference_mode()
def generate_without_cache(
    model,
    tokenizer,
    prompt,
    max_new_tokens=12
):

    x = tokenizer(
        prompt,
        return_tensors="pt",
        add_special_tokens=False
    ).input_ids.to(device)

    eos_ids = model.generation_config.eos_token_id

    if isinstance(eos_ids, int):
        eos_ids = [eos_ids]

    for step in range(max_new_tokens):

        outputs = model(
            input_ids=x,
            use_cache=False
        )

        logits = outputs.logits[:, -1, :]

        next_token = torch.argmax(
            logits,
            dim=-1,
            keepdim=True
        )

        print(
            f"Step {step + 1:2d} | "
            f"Input length: {x.shape[1]:2d} | "
            f"Token: {tokenizer.decode(next_token[0])!r}"
        )

        x = torch.cat(
            [x, next_token],
            dim=1
        )

        if next_token.item() in eos_ids:
            break

    return tokenizer.decode(
        x[0],
        skip_special_tokens=True
    )

result = generate_without_cache(
    model,
    tokenizer,
    prompt="春风",
    max_new_tokens=12
)

print(result)
```

```
Step  1 | Input length:  1 | Token: '，'
Step  2 | Input length:  2 | Token: '是'
Step  3 | Input length:  3 | Token: '春天'
Step  4 | Input length:  4 | Token: '的'
Step  5 | Input length:  5 | Token: '使者'
Step  6 | Input length:  6 | Token: '，'
Step  7 | Input length:  7 | Token: '是'
Step  8 | Input length:  8 | Token: '春天'
Step  9 | Input length:  9 | Token: '的'
Step 10 | Input length: 10 | Token: '精灵'
Step 11 | Input length: 11 | Token: '，'
Step 12 | Input length: 12 | Token: '是'
春风，是春天的使者，是春天的精灵，是
```

由于我们将 `max_new_tokens` 设置为了 12，因此模型在尚未完成整句话的时候就停止了生成，可以发现，虽然我们现在使用的是一个拥有接近五亿个参数的开源大语言模型，但是整个文本生成过程与之前我们自己实现的 MiniGPT 几乎完全相同。

### 使用 KV Cache 优化生成过程

不过，在刚才的实验中，我们依然存在之前学习过的重复计算问题，第一轮前向传播时，我们向模型输入了 1 个 Token，第二轮前向传播时，我们向模型输入了 2 个 Token，到了第十二轮前向传播的时候，我们已经需要向模型输入完整的 12 个 Token，因此，在生成 12 个新 Token 的过程中，所有前向传播累计处理的输入位置数量为：

1+2+3+⋯+12=12×132=781+2+3+\cdots+12
=\frac{12\times13}{2}=78

那么，我们现在就来实际使用一下之前学习过的 KV Cache，为了方便与之前的理论知识进行对比，这一次我们换成一个恰好能够被划分为三个 Token 的输入：

```
prompt = "我爱猫"
​
x = tokenizer(
    prompt,
    return_tensors="pt",
    add_special_tokens=False
).input_ids.to(device)
​
print(x)
```

```
tensor([[35946, 99242, 100472]])
```

然后执行一次前向传播，并将 `use_cache` 设置为 `True`：

```
with torch.inference_mode():
​
    outputs = model(
        input_ids=x,
        use_cache=True
    )
```

取出模型返回的 KV Cache：

```
past_key_values = outputs.past_key_values
​
print(type(past_key_values))
​
print(len(past_key_values.layers))
```

实际缓存层数为：

```
24
```

为什么是 24 呢？因为 Qwen2.5-0.5B 拥有 24 个 Transformer Block，每一层 Transformer Block 都需要独立保存自己计算得到的 Key 和 Value。

接下来，我们尝试直接取出第一个 Transformer Block 中保存的 Key 和 Value：

```
layer = past_key_values.layers[0]
​
K = layer.keys
V = layer.values
​
print(K.shape)
print(V.shape)
```

```
torch.Size([1, 2, 3, 64])
torch.Size([1, 2, 3, 64])
```

还记得我们之前学习过的 KV Cache 形状吗？

[B,HKV,T,dhead][B,H_{KV},T,d_{\text{head}}]

| 维度 | 数值 | 含义 |
| --- | --- | --- |
| B | 1 | Batch Size |
| H_KV | 2 | KV Head 数量 |
| T | 3 | 已经处理的 Token 数量 |
| d_head | 64 | 每个注意力头的特征维度 |

与之前理论推导出来的结果完全一致。

在上一节中，我们已经学习过计算 KV Cache 占用的公式：

2BLTHKVdheadS2BLTH_{KV}d_{\text{head}}S

假设当前我们使用 FP32，并且只计算一个 Token 在整个模型中需要保存的缓存大小，那么：

2×1×24×1×2×64×4=24576 Bytes=24 KiB2\times1\times24\times1\times2\times64\times4
=24576\text{ Bytes}=24\text{ KiB}

现在，我们可以使用实际代码进行验证：

```
cache_size = 0
​
for layer in past_key_values.layers:
​
    K = layer.keys
    V = layer.values
​
    cache_size += K.numel() * K.element_size()
    cache_size += V.numel() * V.element_size()
​
print(
    "Total KV Cache:",
    cache_size / 1024,
    "KiB"
)
​
print(
    "Per Token:",
    cache_size / x.shape[1] / 1024,
    "KiB"
)
```

```
Total KV Cache: 72.0 KiB
Per Token: 24.0 KiB
```

如果将运行精度切换为 BF16，那么每个 Token 对应的理论 KV Cache 就会减少到 12 KiB。

现在，我们拥有了「我爱猫」三个 Token 在全部 24 个 Transformer Block 中对应的 Key 和 Value，假设我们从刚才的 Logits 中取出下一个 Token：

```
next_token = outputs.logits[:, -1, :].argmax(
    dim=-1,
    keepdim=True
)
​
print(next_token)
​
print(
    tokenizer.decode(next_token[0])
)
```

```
tensor([[3837]])
```

此时模型已经预测出了「我爱猫」之后应该出现一个逗号，那么，在下一次进行前向传播的时候，我们就可以直接将这个逗号以及之前保存的 KV Cache 一起输入到模型中：

```
with torch.inference_mode():
​
    new_outputs = model(
        input_ids=next_token,
        past_key_values=past_key_values,
        use_cache=True
    )
```

注意这里的区别，之前我们输入的是：

```
input_ids = [
    [35946, 99242, 100472, 3837]
]
```

而现在我们输入的仅仅是：

```
input_ids = [
    [3837]
]
```

之前的三个 Token 所对应的信息，已经被保存在了 `past_key_values` 中，我们再来看一下新的 KV Cache 形状：

```
new_cache = new_outputs.past_key_values
​
print(new_cache.layers[0].keys.shape)
print(new_cache.layers[0].values.shape)
```

```
torch.Size([1, 2, 4, 64])
torch.Size([1, 2, 4, 64])
```

| 计算阶段 | 当前输入 | KV Cache 形状 |
| --- | --- | --- |
| Prefill | 我爱猫 | `[1, 2, 3, 64]` |
| Decode | ， | `[1, 2, 4, 64]` |

虽然我们在第二次前向传播的时候只输入了一个 Token，但是 KV Cache 中已经拥有了四个 Token 对应的 Key 和 Value。并且，**当模型刚刚预测出「，」这个 Token 的时候，KV Cache 中依然只有「我爱猫」三个 Token。只有当我们将「，」重新输入模型进行下一次前向传播时，它对应的 Key 和 Value 才会被计算并加入缓存**。

### 从零实现支持 KV Cache 的生成函数

现在，我们就可以对之前的生成函数进行修改了：

```
@torch.inference_mode()
def generate_with_cache(
    model,
    tokenizer,
    prompt,
    max_new_tokens=12
):
​
    x = tokenizer(
        prompt,
        return_tensors="pt",
        add_special_tokens=False
    ).input_ids.to(device)
​
    generated_ids = x
​
    past_key_values = None
​
    eos_ids = model.generation_config.eos_token_id
​
    if isinstance(eos_ids, int):
        eos_ids = [eos_ids]
​
    for step in range(max_new_tokens):
​
        # 第一次输入完整 Prompt
        # 后续只输入上一次生成的 Token
​
        if past_key_values is None:
​
            current_input = generated_ids
​
        else:
​
            current_input = generated_ids[:, -1:]
​
        # 前向传播
​
        outputs = model(
            input_ids=current_input,
            past_key_values=past_key_values,
            use_cache=True
        )
​
        # 保存更新后的 KV Cache
​
        past_key_values = outputs.past_key_values
​
        # 获取最后一个位置的 Logits
​
        logits = outputs.logits[:, -1, :]
​
        # 贪心解码
​
        next_token = torch.argmax(
            logits,
            dim=-1,
            keepdim=True
        )
​
        print(
            f"Step {step + 1:2d} | "
            f"Input: {current_input.shape[1]:2d} | "
            f"Cache: {past_key_values.get_seq_length():2d} | "
            f"Token: {tokenizer.decode(next_token[0])!r}"
        )
​
        # 保存完整生成序列
​
        generated_ids = torch.cat(
            [generated_ids, next_token],
            dim=1
        )
​
        # 判断是否结束生成
​
        if next_token.item() in eos_ids:
            break
​
    return tokenizer.decode(
        generated_ids[0],
        skip_special_tokens=True
    )
​
​
result = generate_with_cache(
    model,
    tokenizer,
    prompt="春风",
    max_new_tokens=12
)
​
print(result)
```

```
Step  1 | Input:  1 | Cache:  1 | Token: '，'
Step  2 | Input:  1 | Cache:  2 | Token: '是'
Step  3 | Input:  1 | Cache:  3 | Token: '春天'
Step  4 | Input:  1 | Cache:  4 | Token: '的'
Step  5 | Input:  1 | Cache:  5 | Token: '使者'
Step  6 | Input:  1 | Cache:  6 | Token: '，'
Step  7 | Input:  1 | Cache:  7 | Token: '是'
Step  8 | Input:  1 | Cache:  8 | Token: '春天'
Step  9 | Input:  1 | Cache:  9 | Token: '的'
Step 10 | Input:  1 | Cache: 10 | Token: '精灵'
Step 11 | Input:  1 | Cache: 11 | Token: '，'
Step 12 | Input:  1 | Cache: 12 | Token: '是'
春风，是春天的使者，是春天的精灵，是
```

与之前不使用 KV Cache 时生成的结果完全一致。

我们可以进一步比较两种方式的计算过程：

| 对比项目 | 不使用 KV Cache | 使用 KV Cache |
| --- | --- | --- |
| 生成 Token 数量 | 12 | 12 |
| 前向传播次数 | 12 | 12 |
| 累计处理输入位置数量 | 78 | 12 |
| 最后一轮输入长度 | 12 | 1 |
| 是否额外保存 KV Cache | 否 | 是 |
| 本次生成结果是否一致 | 是 | 是 |

注意，这里的前向传播次数依然为 12 次，因为即使使用了 KV Cache，我们依然需要等待上一个 Token 生成完成之后，才能够知道下一个 Token 的输入是什么，KV Cache 优化的是每一次前向传播所需要执行的计算量。

### 使用 Transformers 提供的 generate 方法

实际上，Transformers 已经为我们实现了非常完整的文本生成函数，我们之前手动实现的自回归生成、贪心解码、随机采样、Temperature、Top-K、Top-P、KV Cache 等功能，都可以直接通过 `model.generate()` 进行使用，例如：

```
prompt = "春风"
​
inputs = tokenizer(
    prompt,
    return_tensors="pt"
).to(device)
​
with torch.inference_mode():
​
    output_ids = model.generate(
        **inputs,
        max_new_tokens=12,
        do_sample=False,
        use_cache=True,
        repetition_penalty=1.0,
        pad_token_id=tokenizer.eos_token_id
    )
​
result = tokenizer.decode(
    output_ids[0],
    skip_special_tokens=True
)
​
print(result)
```

```
春风，是春天的使者，是春天的精灵，是
```

我们可以回顾一下目前已经学习过的各种生成参数：

| 参数 | 含义 |
| --- | --- |
| `max_new_tokens` | 最多生成多少个新的 Token |
| `max_length` | 限制包含原始输入在内的序列总长度 |
| `do_sample` | 是否启用随机采样 |
| `temperature` | 调整概率分布的平滑程度 |
| `top_k` | 仅保留概率最高的 K 个候选 Token |
| `top_p` | 保留累计概率达到指定阈值的候选 Token |
| `repetition_penalty` | 对已经出现过的 Token 进行重复惩罚 |
| `use_cache` | 是否使用 KV Cache |
| `eos_token_id` | 用于停止生成的 Token ID |
| `pad_token_id` | 用于补齐序列长度的 Token ID |

如果我们希望像实验六中一样使用随机采样，则可以写成：

```
torch.manual_seed(42)
​
with torch.inference_mode():
​
    output_ids = model.generate(
        **inputs,
        max_new_tokens=100,
        do_sample=True,
        temperature=0.9,
        top_k=20,
        top_p=0.95,
        repetition_penalty=1.1,
        use_cache=True,
        pad_token_id=tokenizer.eos_token_id
    )
​
print(
    tokenizer.decode(
        output_ids[0],
        skip_special_tokens=True
    )
)
```

这里需要注意，当 `do_sample=False` 并且只使用一个 Beam 时，采用的是贪心解码，此时调整 Temperature、Top-K 和 Top-P 并不会产生我们之前学习过的随机采样效果。

在调用 `model.generate()` 的时候，还有一个非常容易被忽略的细节，对于我们使用的 Decoder-only 模型，默认返回的序列中包含了原始输入以及新生成的 Token，例如：

```
print(inputs["input_ids"].shape)
print(output_ids.shape)
```

假设输入包含 5 个 Token，并且模型生成了 20 个新的 Token，那么：

| 张量 | 形状 |
| --- | --- |
| `inputs["input_ids"]` | `[1, 5]` |
| `output_ids` | `[1, 25]` |

如果我们只希望获得模型新生成的内容，就需要将原来的输入部分截取掉：

```
input_length = inputs["input_ids"].shape[1]
​
new_tokens = output_ids[:, input_length:]
​
result = tokenizer.decode(
    new_tokens[0],
    skip_special_tokens=True
)
```

这个操作在后面实现真正的对话功能时非常重要，否则我们很可能会将 System Prompt、用户输入以及历史对话也一起打印出来。

### 对比 KV Cache 的推理性能

之前我们已经从理论上分析过 KV Cache 能够减少大量的重复计算。那么，实际运行的时候，它究竟能够给模型带来多大的性能提升呢？为了避免输入过短导致性能差异不明显，我们这一次使用一段稍微长一些的输入文本：

```
prompt = "春风吹过湖面，树上的小鸟唱起了歌。" * 6
​
inputs = tokenizer(
    prompt,
    return_tensors="pt",
    add_special_tokens=False
).to(device)
​
print(inputs.input_ids.shape)
```

实际输入长度为 78 个 Token，然后分别在使用 KV Cache 和不使用 KV Cache 的情况下生成 8 个新的 Token：

```
import time
import statistics
​
​
def sync():
​
    if device.type == "cuda":
        torch.cuda.synchronize()
​
​
@torch.inference_mode()
def benchmark(model, inputs, use_cache):
​
    times = []
​
    for i in range(4):
​
        sync()
​
        start = time.perf_counter()
​
        outputs = model.generate(
            **inputs,
            min_new_tokens=8,
            max_new_tokens=8,
            do_sample=False,
            use_cache=use_cache,
            repetition_penalty=1.0,
            pad_token_id=tokenizer.eos_token_id
        )
​
        sync()
​
        end = time.perf_counter()
​
        # 第一轮作为预热
        if i > 0:
            times.append(end - start)
​
    elapsed = statistics.median(times)
​
    speed = 8 / elapsed
​
    return elapsed, speed
​
​
for use_cache in [False, True]:
​
    elapsed, speed = benchmark(
        model,
        inputs,
        use_cache
    )
​
    print(
        f"use_cache={use_cache} | "
        f"Time={elapsed:.3f}s | "
        f"Speed={speed:.2f} Tokens/s"
    )
```

| 测试项目 | 不使用 KV Cache | 使用 KV Cache |
| --- | --- | --- |
| 输入 Token 数量 | 78 | 78 |
| 生成 Token 数量 | 8 | 8 |
| 推理耗时 | 6.801 秒 | 2.466 秒 |
| 平均生成速度 | 1.18 Token/s | 3.24 Token/s |
| 生成结果是否一致 | 是 | 是 |

本次实验中的耗时比为：

6.8012.466≈2.76\frac{6.801}{2.466}\approx2.76

也就是说，在当前实验环境和输入长度下，使用 KV Cache 之后，整个生成过程的速度提升到了原来的约 2.76 倍。

### Base Model 与 Instruct Model 的实际对比

到目前为止，我们一直使用的都是 Qwen2.5-0.5B 基础模型，接下来，我们尝试提出一个非常简单的问题：

```
中国的首都是哪里？请只回答城市名。
```

为了方便后续进行比较，我们首先定义一个通用的生成函数：

```
@torch.inference_mode()
def generate_text(
    model,
    tokenizer,
    text,
    max_new_tokens=24
):
​
    inputs = tokenizer(
        text,
        return_tensors="pt",
        add_special_tokens=False
    ).to(device)
​
    input_length = inputs.input_ids.shape[1]
​
    generation_config = GenerationConfig(
        do_sample=False,
        num_beams=1,
        repetition_penalty=1.0,
        max_new_tokens=max_new_tokens,
        use_cache=True,
        eos_token_id=model.generation_config.eos_token_id,
        pad_token_id=tokenizer.eos_token_id
    )
​
    output_ids = model.generate(
        **inputs,
        generation_config=generation_config
    )
​
    new_tokens = output_ids[:, input_length:]
​
    return tokenizer.decode(
        new_tokens[0],
        skip_special_tokens=True
    )
```

这里为了避免每次都设置 `cache_dir` 的麻烦，我们可以在代码最开头加一句 `os.environ["HF_HUB_CACHE"] = "./models"`，这样就不用每次都传`cache_dir` 参数了，注意必须在 `import transformers` / `import huggingface_hub` 之前，否则可能不生效：

```
import os
os.environ["HF_HUB_CACHE"] = "./models"
​
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
```

首先使用 Base Model 进行测试：

```
import os
os.environ["HF_HUB_CACHE"] = "./models"
​
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    GenerationConfig
)
​
model_name = "Qwen/Qwen2.5-0.5B"
​
device = "cuda" if torch.cuda.is_available() else "cpu"
​
# 加载 Tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)
​
# 加载模型
model = AutoModelForCausalLM.from_pretrained(
    model_name
).to(device)
​
model.eval()
​
​
# 定义通用的生成函数
@torch.inference_mode()
def generate_text(
    model,
    tokenizer,
    text,
    max_new_tokens=24
):
​
    inputs = tokenizer(
        text,
        return_tensors="pt",
        add_special_tokens=False
    ).to(device)
​
    input_length = inputs.input_ids.shape[1]
​
    generation_config = GenerationConfig(
        do_sample=False,
        num_beams=1,
        repetition_penalty=1.0,
        max_new_tokens=max_new_tokens,
        use_cache=True,
        eos_token_id=model.generation_config.eos_token_id,
        pad_token_id=tokenizer.eos_token_id
    )
​
    output_ids = model.generate(
        **inputs,
        generation_config=generation_config
    )
​
    new_tokens = output_ids[:, input_length:]
​
    return tokenizer.decode(
        new_tokens[0],
        skip_special_tokens=True
    )
​
​
# 使用 Base Model 进行测试
question = "中国的首都是哪里？请只回答城市名。"
​
result = generate_text(
    model,
    tokenizer,
    question
)
​
print(result)
```

```
____
A. 北京
B. 上海
C. 广州
D. 深
```

由于我们限制了最大生成长度，因此最后一个选项尚未生成完成就被截断了，这个结果非常有意思，虽然我们明确告诉模型只需要回答城市名，但是模型依然将这段文本续写成了一道选择题，这也与我们之前学习 Base Model 时的理论分析相吻合。

那么，如果我们将基础模型切换为经过指令微调的模型呢？为了避免两个模型同时占用大量内存或者显存，我们可以先释放之前的模型：

```
import gc
​
del model
del tokenizer
​
gc.collect()
​
if torch.cuda.is_available():
    torch.cuda.empty_cache()
```

如果在 Notebook 中还保留了之前取出的权重张量或其他引用，也需要一并释放，相关内存才能真正被回收，然后加载 Instruct Model：

```
model_name = "Qwen/Qwen2.5-0.5B-Instruct"
​
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)
​
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=dtype
).to(device)
​
model.eval()
```

我们再次使用完全相同的输入：

```
import os
os.environ["HF_HUB_CACHE"] = "./models"
​
import gc
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    GenerationConfig
)
​
device = "cuda" if torch.cuda.is_available() else "cpu"
​
# 释放之前的模型和 Tokenizer
if "model" in globals():
    del model
​
if "tokenizer" in globals():
    del tokenizer
​
gc.collect()
​
if torch.cuda.is_available():
    torch.cuda.empty_cache()
​
​
model_name = "Qwen/Qwen2.5-0.5B-Instruct"
​
# 加载 Tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)
​
# 加载模型
model = AutoModelForCausalLM.from_pretrained(
    model_name
).to(device)
​
model.eval()
​
​
# 定义通用的生成函数
@torch.inference_mode()
def generate_text(
    model,
    tokenizer,
    text,
    max_new_tokens=24
):
​
    inputs = tokenizer(
        text,
        return_tensors="pt",
        add_special_tokens=False
    ).to(device)
​
    input_length = inputs.input_ids.shape[1]
​
    generation_config = GenerationConfig(
        do_sample=False,
        num_beams=1,
        repetition_penalty=1.0,
        max_new_tokens=max_new_tokens,
        use_cache=True,
        eos_token_id=model.generation_config.eos_token_id,
        pad_token_id=tokenizer.eos_token_id
    )
​
    output_ids = model.generate(
        **inputs,
        generation_config=generation_config
    )
​
    new_tokens = output_ids[:, input_length:]
​
    return tokenizer.decode(
        new_tokens[0],
        skip_special_tokens=True
    )
​
​
# 使用 Instruct Model 进行测试（不使用 Chat Template）
question = "中国的首都是哪里？请只回答城市名。"
​
result = generate_text(
    model,
    tokenizer,
    question
)
​
print(result)
```

```
____
A. 北京
B. 上海
C. 广州
D. 深
```

为什么换成了 Instruct Model，却依然生成了完全相同的选择题？还记得我们上一节学习的 Chat Template 吗？虽然我们已经切换到了经过指令微调的模型，但是在整个过程中，我们依然仅仅向模型输入了一段普通文本，我们还没有按照这个模型在指令微调过程中所使用的对话格式来构造输入。

### 使用 Chat Template

首先，我们构造一个包含 System 和 User 两条消息的列表：

```
messages = [
    {
        "role": "system",
        "content": "你是一名中文助手。"
    },
    {
        "role": "user",
        "content": "中国的首都是哪里？请只回答城市名。"
    }
]
```

然后使用模型自带的 Chat Template：

```
text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)
​
print(text)
```

```
<|im_start|>system
你是一名中文助手。<|im_end|>
<|im_start|>user
中国的首都是哪里？请只回答城市名。<|im_end|>
<|im_start|>assistant
```

现在，我们将经过对话模板转换之后的文本重新输入模型：

```
result = generate_text(
    model,
    tokenizer,
    text
)
​
print(result)
```

```
北京
```

这一次，模型终于按照我们的要求进行了回答。

为了进一步观察模型究竟生成了哪些 Token，我们可以暂时取消对特殊 Token 的过滤：

```
inputs = tokenizer.apply_chat_template(
    messages,
    tokenize=True,
    add_generation_prompt=True,
    return_tensors="pt"
).to(device)
​
print(inputs.shape)
```

```
torch.Size([1, 29])
```

然后执行生成：

```
with torch.inference_mode():
​
    output_ids = model.generate(
        input_ids=inputs,
        attention_mask=torch.ones_like(inputs),
        max_new_tokens=24,
        do_sample=False,
        repetition_penalty=1.0
    )
​
new_tokens = output_ids[:, inputs.shape[1]:]
​
print(new_tokens[0].tolist())
​
print(
    tokenizer.decode(
        new_tokens[0],
        skip_special_tokens=False
    )
)
```

本次实际生成的 Token ID 为：

```
[68990, 151645]
```

直接解码之后：

```
北京<|im_end|>
```

| Token ID | 对应内容 |
| --- | --- |
| 68990 | 北京 |
| 151645 | `<|im_end|>` |

整个回答依然经历了两次自回归预测：

| 生成轮次 | 新生成的 Token | 作用 |
| --- | --- | --- |
| 1 | 北京 | 回答用户问题 |
| 2 | `<|im_end|>` | 结束当前消息 |

当生成程序发现模型预测到了 `151645` 时，就会停止继续生成，这也就验证了我们之前在学习特殊 Token 时提到的对话停止机制。

看到这里，大家可能会产生另外一个疑问，既然对话模板能够产生如此明显的影响，那么如果我们直接给 Base Model 也套用一个 Instruct Model 的 Chat Template，它是不是也能够成为一个指令模型呢？

为了验证这个问题，这里我们使用完全相同的对话模板文本输入 Base Model，四组实验均使用贪心解码，并将最大新增 Token 数量设置为 24：

| 模型 | 输入方式 | 实际生成结果 |
| --- | --- | --- |
| Base | 普通文本 | 续写成一道选择题 |
| Base | Instruct 对话模板 | 首先生成北京，随后继续生成混乱的角色和文本内容 |
| Instruct | 普通文本 | 续写成一道选择题 |
| Instruct | Instruct 对话模板 | 北京，随后生成消息结束标记 |

其中，Base Model 使用对话模板之后的实际输出为：

```
北京
horesystem
你是一名中文助手。硙
硙
中国的首都是哪里？请只回答城市名
```

可以发现，虽然基础模型也成功生成了「北京」，但是随后并没有按照我们预期的方式结束对话，这也帮助我们进一步理解了 Chat Template 与指令微调之间的关系：

- **Chat Template** 负责将用户消息转换成一种约定好的输入格式。
- **指令微调** 让模型通过训练学习如何理解这种格式，以及应该如何生成相应的回答。

### 实现多轮对话

现在我们已经拥有了一个能够正常回答问题的大语言模型，接下来，我们尝试实现一个最简单的多轮对话程序。

首先，我们定义一个用于保存历史消息的列表：

```
messages = [
    {
        "role": "system",
        "content": "你是一名中文助手。请简短回答，不知道就说不知道。"
    }
]
```

定义好对话函数后尝试进行第一轮对话：

```
import os
os.environ["HF_HUB_CACHE"] = "./models"
​
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
​
model_name = "Qwen/Qwen2.5-0.5B-Instruct"
​
device = "cuda" if torch.cuda.is_available() else "cpu"
​
# 加载 Tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)
​
# 加载模型
model = AutoModelForCausalLM.from_pretrained(
    model_name
).to(device)
​
model.eval()
​
​
# 初始化历史消息
messages = [
    {
        "role": "system",
        "content": "你是一名中文助手。请简短回答，不知道就说不知道。"
    }
]
​
​
# 定义对话函数
@torch.inference_mode()
def chat(
    model,
    tokenizer,
    messages,
    question,
    max_new_tokens=32
):
​
    # 加入用户消息
    messages.append({
        "role": "user",
        "content": question
    })
​
    # 应用 Chat Template
    input_ids = tokenizer.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_tensors="pt",
        return_dict=False
    ).to(device)
​
    input_length = input_ids.shape[1]
​
    # 生成回答
    output_ids = model.generate(
        input_ids=input_ids,
        attention_mask=torch.ones_like(input_ids),
        max_new_tokens=max_new_tokens,
        do_sample=False,
        repetition_penalty=1.0,
        use_cache=True,
        pad_token_id=tokenizer.pad_token_id
    )
​
    # 仅取出新增 Token
    new_tokens = output_ids[:, input_length:]
​
    # 解码模型回答
    response = tokenizer.decode(
        new_tokens[0],
        skip_special_tokens=True
    )
​
    # 将助手回答加入历史消息
    messages.append({
        "role": "assistant",
        "content": response
    })
​
    print("Input Tokens:", input_length)
​
    return response
​
​
# 第一轮对话
response = chat(
    model,
    tokenizer,
    messages,
    "我叫小明。请记住我的名字。"
)
​
print(response)
```

```
Input Tokens: 37
小明
```

接下来，我们继续提问：

```
response = chat(
    model,
    tokenizer,
    messages,
    "我叫什么名字？"
)
​
print(response)
```

```
Input Tokens: 37
小明
Input Tokens: 54
你叫小明。
```

可以发现，虽然我们在第二轮对话中完全没有提到「小明」这个名字，但是模型依然能够正确回答问题，同时，第二轮输入的 Token 数量也从 37 增加到了 54。

我们可以直接打印一下当前的历史消息：

```
for message in messages:
​
    print(
        message["role"],
        message["content"]
    )
```

```
system 你是一名中文助手。请简短回答，不知道就说不知道。
user 我叫小明。请记住我的名字。
assistant 小明
user 我叫什么名字？
assistant 你叫小明。
```

那么，如果我们现在清空之前的历史消息，仅仅保留原来的 System Prompt，再次提出完全相同的问题呢：

```
new_messages = [
    {
        "role": "system",
        "content": "你是一名中文助手。请简短回答，不知道就说不知道。"
    }
]
​
response = chat(
    model,
    tokenizer,
    new_messages,
    "我叫什么名字？"
)
​
print(response)
```

```
Input Tokens: 32
你好！我叫通义千问。
```

这一次模型甚至将用户询问的名字理解成了自己的名字。

整个过程中，我们始终使用的是同一个模型，没有重新加载模型，也没有进行任何参数更新，仅仅通过改变模型输入的上下文，就得到了完全不同的回答，这也验证了我们之前学习过的多轮对话机制。

### 实现一个简单的本地 ChatGPT

既然我们已经实现了单次对话函数，那么接下来只需要在外面增加一个循环，就可以实现一个能够在终端中持续对话的本地大语言模型，完整代码如下：

```
import os
os.environ["HF_HUB_CACHE"] = "./models"
​
import torch
​
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM
)
​
​
# ============================
# 1. 设置运行设备
# ============================
​
device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)
​
if device.type == "cuda":
​
    dtype = (
        torch.bfloat16
        if torch.cuda.is_bf16_supported()
        else torch.float16
    )
​
else:
​
    dtype = torch.float32
​
​
# ============================
# 2. 加载模型
# ============================
​
model_name = "Qwen/Qwen2.5-0.5B-Instruct"
​
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)
​
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=dtype
).to(device)
​
model.eval()
​
​
# ============================
# 3. 初始化历史消息
# ============================
​
system_prompt = {
    "role": "system",
    "content": "你是一名乐于助人的中文AI助手。"
}
​
messages = [system_prompt]
​
max_new_tokens = 256
​
​
# ============================
# 4. 开始对话
# ============================
​
print("模型加载完成！")
print("输入 /exit 退出")
print("输入 /reset 清空历史消息")
​
​
while True:
​
    question = input("\nUser: ").strip()
​
    if question == "/exit":
        break
​
    if question == "/reset":
​
        messages = [system_prompt]
​
        print("历史消息已清空")
​
        continue
​
    if not question:
        continue
​
    messages.append({
        "role": "user",
        "content": question
    })
​
    input_ids = tokenizer.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_tensors="pt"
    ).to(device)
​
    input_length = input_ids.shape[1]
​
    # 检查上下文长度
​
    if (
        input_length + max_new_tokens
        > model.config.max_position_embeddings
    ):
​
        messages.pop()
​
        print("上下文过长，请输入 /reset 清空历史消息")
​
        continue
​
    # 生成回答
​
    with torch.inference_mode():
​
        output_ids = model.generate(
            input_ids=input_ids,
            attention_mask=torch.ones_like(input_ids),
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=0.8,
            top_k=20,
            top_p=0.9,
            repetition_penalty=1.1,
            use_cache=True,
            pad_token_id=tokenizer.pad_token_id
        )
​
    # 截取新生成的 Token
​
    new_tokens = output_ids[:, input_length:]
​
    # 解码
​
    response = tokenizer.decode(
        new_tokens[0],
        skip_special_tokens=True
    )
​
    print("\nAssistant:", response)
​
    # 保存历史消息
​
    messages.append({
        "role": "assistant",
        "content": response
    })
```

此时，我们就拥有了一个能够完全在本地运行、支持多轮对话、支持上下文清空以及随机采样的聊天程序，在完成模型文件下载之后，整个推理过程也无需再调用任何远程大语言模型 API。

在结束本次实验之前，我们最后再来做一件非常有意思的事情，还记得我们在实验六中花费了大量时间训练的 MiniGPT 吗，当时，我们使用了 3322 首训练集中的唐诗，希望让模型能够根据「春风」两个字继续生成一首五言绝句。

现在，我们尝试使用刚刚加载的 Qwen2.5-0.5B-Instruct 完成相同的任务，启动刚刚的程序后，输入

```
请写一首以“春风”开头的五言绝句
```

```
模型加载完成！
输入 /exit 退出
输入 /reset 清空历史消息
​
User: 请写一首以“春风”开头的五言绝句
​
Assistant: 柳絮飘轻扬，春风暖意生。
​
桃花映日丽，绿树满园明。
​
User:
```

我们可以将三个模型的实际输出放在一起进行比较：

| 模型 | 参数数量 | 输入方式 | 生成结果 |
| --- | --- | --- | --- |
| MiniGPT | 557,070 | 春风 | 春风吹箫起，山路独自然。若入一年古，何极莫相欢。 |
| Qwen2.5-0.5B | 494,032,768 | 春风 | 春风，是春天的使者，是春天的精灵，是 |
| Qwen2.5-0.5B-Instruct | 494,032,768 | 请写一首以“春风”开头的五言绝句 | 柳絮飘轻扬，春风暖意生。桃花映日丽，绿树满园明。 |

这里我们可以观察到一个非常重要的现象，虽然 Qwen2.5-0.5B 的参数数量接近 MiniGPT 的 900 倍，但是当我们仅仅输入「春风」的时候，它并没有像 MiniGPT 一样直接生成一首唐诗。因为 MiniGPT 在训练过程中接触到的几乎全部都是五言绝句，而 Qwen 的基础模型则可以生成各种各样的文本。

当我们进一步使用经过指令微调的 Qwen2.5-0.5B-Instruct，并且明确告诉它希望生成一首什么样的诗时，它才按照我们的具体要求完成了任务，虽然完成的不是很好，因为我们想要的是春风开头的诗，他只是某一句里以春风开头。

### 实验总结

至此，我们已经成功在本地运行了一个真正的开源大语言模型，如果我们现在重新回顾一下从实验一到实验七的整个学习过程，就会发现，我们其实已经完成了相当长的一段旅程：

| 实验 | 实验内容 | 核心知识 |
| --- | --- | --- |
| 实验一 | 拟合一个线性函数 | 参数、Loss、梯度下降 |
| 实验二 | 训练一个多层神经网络 | 隐藏层、激活函数、非线性 |
| 实验三 | 训练 Bigram Language Model | Token、语言模型、概率分布 |
| 实验四 | 训练基于 MLP 的语言模型 | Embedding、多 Token 上下文 |
| 实验五 | 从零实现 Self-Attention | Q、K、V、注意力机制 |
| 实验六 | 从零实现 MiniGPT | Transformer、预训练、自回归生成 |
| 实验七 | 在本地运行开源大语言模型 | Hugging Face、KV Cache、指令模型、多轮对话 |

同时，本次实验还验证了我们之前学习过的大量理论知识：

| 验证项目 | 理论结果 | 实际结果 |
| --- | --- | --- |
| Qwen 参数数量 | 494,032,768 | 494,032,768 |
| FP32 权重占用 | 1.976 GB | 1.976 GB |
| Transformer Block 数量 | 24 | 24 |
| Query 输出维度 | 896 | 896 |
| Key、Value 输出维度 | 128 | 128 |
| Embedding 与 LM Head 权重共享 | 是 | 是 |
| 三个 Token 的单层 K 形状 | `[1,2,3,64]` | `[1,2,3,64]` |
| FP32 每 Token 的 KV Cache | 24 KiB | 24 KiB |
| 使用 KV Cache 后历史 K、V 是否保持不变 | 是 | 是 |
| 三种贪心生成方式结果是否一致 | 理论上一致 | 一致 |
| 历史对话能否影响模型回答 | 可以 | 可以 |

不过，到目前为止，我们在本次实验中依然没有对这个拥有接近五亿个参数的模型进行任何形式的训练，我们仅仅加载了其他人已经训练好的模型，通过修改输入文本、对话模板以及生成参数，来影响模型最终生成的内容。

那么，如果我们希望让这个模型真正学习一些新的行为呢？例如，假设我们希望它拥有一个新的身份，希望它按照某种特定的格式回答问题，或者希望它能够更加擅长某一个专业领域的任务，我们应该如何准备训练数据，又应该如何修改这个已经拥有接近五亿个参数的模型？进一步来说，如果我们的显卡甚至无法容纳整个模型训练时所需要的梯度和优化器状态，我们是否依然有办法完成模型的训练呢？这就要正式进入我们接下来需要学习的内容了。
