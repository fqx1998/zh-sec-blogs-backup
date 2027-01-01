---
title: 一个 bit 出卖你的 CPU：NaN 符号位侧信道
author: 南溟NaN
blog_name: 南溟NaN
blog_url: https://southsea.st/
source_url: https://southsea.st/fingerprint-nan-sign-bit
published_at: '2026-12-13'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Fingerprint
- JavaScript
- Side-Channel
- WebAssembly
summary: 最近在学 JavaScript 补环境，遇到了一个匪夷所思的事情：在 Mac 本地补好的环境，端到端测试一切正常，丢到服务器上运行却直接寄了。 好在有 AI，拿两端结果做枯燥的 A/B 对比排查，大肥鱼属实拿手。
license: 版权归原作者所有
content_hash: sha256:f244494f498096c0b8372e7730722976f6dbd2a30fc443b3fdfb6997f3b5b8d0
---

> **原文标题**：一个 bit 出卖你的 CPU：NaN 符号位侧信道
> **作者 / 博客**：南溟NaN（[南溟NaN](https://southsea.st/)）
> **原文链接**：<https://southsea.st/fingerprint-nan-sign-bit>
> **发布日期**：2026-12-13 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在学 JavaScript 补环境，遇到了一个匪夷所思的事情：在 Mac 本地补好的环境，端到端测试一切正常，丢到服务器上运行却直接寄了。

好在有 AI，拿两端结果做枯燥的 A/B 对比排查，大肥鱼属实拿手。

## 环境

| 项 | 值 |
| --- | --- |
| bundle URL | `https://ct.captcha-delivery.com/efcf4396324aecb3.js` |
| bundle 自报版本 | `1.36.0` |
| bundle sha256 | `17e2b37c60a972a5993479197041b21c4984c732b1f939032048c1331a84beac` |

## 简要过程

略过中间的对比过程，直接定位到 POST plv3 payload 中两处不同的字段：后面确认 `lY5Yzy` 只是耗时波动，真正的关键在 `MXUqOt`。这里的 key 都经过了混淆，字段的真实含义应该由服务端还原并校验。

```
idx 15 = "MXUqOt"         // key
idx 16 = 0 / 1            // macOS / Linux 的值
idx 17 = "lY5Yzy"         // key
idx 18 = 2 或 3 / 3       // macOS / Linux 的值
idx 19 = "pfGEZ6"         // key
idx 20 = "bgra8unorm"     // 值
```

取值只有 0 和 1，大概率来自某个布尔探针，于是继续顺着它往下查。

### 字符串表解码

bundle 的 module 639 用 `C(n)` 解字符串。把 `C(n)` 的返回值打出来后，序号对应的名称就清楚了：

```
C(745)=MXUqOt     C(749)=onLzsi     C(780)=lY5Yzy
C(783)=YcnKxc     C(782)=kFG2NS
C(693)=WebAssembly  C(698)=Module   C(778)=Instance
C(768)=performance  g(31)=exports   g(71)=now
C(781)=br_ow
```

回到原始 bundle 对应的字节偏移处可以看到，这三个字段的写入调用（`A(key, val)`）都在同一个 `try` 块里：

```js
// 443232 -> onLzsi（C(84) = 0）
A(C(749),U[g(31)][C(782)](v)>>>C(84))

// 443369 -> MXUqOt
try{var p=U[g(31)][C(783)]();A(C(745),p)}catch(Q){...}

// 443497 -> lY5Yzy
var h=Y[C(768)][g(71)]();return void A(C(780),h-F)
```

还原后的逻辑等价于：

```js
var F = performance.now();
var I = "AGFzbQEAAAAB...";                     // 32,004 字符，内嵌 base64
var P = CQ(BB(I), C(57)), G = P[0];            // base64 -> [wasm 字节, fallback]
var b = new WebAssembly.Module(G);
var U = new WebAssembly.Instance(b, L);        // L 是 import object

A("onLzsi", U.exports.kFG2NS(v) >>> 0);        // func[39]
A("MXUqOt", U.exports.YcnKxc());               // func[52]
A("lY5Yzy", performance.now() - F);            // 毫秒计时
```

本地把内嵌 base64 单独落盘，就得到 `build/dd.wasm`（24,001 B，sha256 `72d51f08126733e5e750ea187576c52cd9f0aaab820ec886609214cfdaf3b9e8`）：

```js
fs.writeFileSync("build/dd.wasm", Buffer.from(I, "base64"));
```

到这里，payload 里有差异的两个字段就都找到了来源：`MXUqOt` 来自 wasm 导出函数 `YcnKxc()` 的返回值，`lY5Yzy` 只是前后夹住这段 wasm 加载与调用的执行耗时（同块里的 `onLzsi` 则来自另一个导出函数 `kFG2NS(v)`）。

### WASM 也有信息泄漏

从 bundle 里抽出的 wasm 如下：

```
build/dd.wasm
sha256 72d51f08126733e5e750ea187576c52cd9f0aaab820ec886609214cfdaf3b9e8
size   24001
```

导出表：

```
YcnKxc                 func[52]
kFG2NS                 func[39]
__wbindgen_export_0
__wbindgen_start
```

数据段里保留了构建时的源码路径，文件名直接说明这块 wasm 的用途：

```
/home/runner/work/interstitial-js-challenge/interstitial-js-challenge/node_modules/@datadome/detection-wasm/target/wasm32-unknown-unknown/release/build/challenges/f7a80c12c16e2cd1/out/math-dynamic-signal.gen.rs
```

构建工具链信息（`producers` 段）也留在了 wasm 里：`rustc 1.100.1 (20ddd0171 2026-11-25)`、`wasm-bindgen 0.2.100 (2405ec2b4)`、`walrus 0.23.3`。对照后续分析再看 `math-dynamic-signal` 这个文件名，就能明白它的分工：这块 wasm 既产出浮点动态信号（NaN 符号位），也负责计算环境输入哈希（`onLzsi`）。

### `YcnKxc` 函数的具体内容

`wasm-objdump -d build/dd.wasm` 里 `func[52]` 的完整函数体：

```
00565b func[52] <YcnKxc>:
    00565c: i32.const 1049276
    005661: f32.load 2 0
    005664: i32.const 1049276
    005669: f32.load 2 0
    00566c: f32.sub
    00566d: i32.reinterpret_f32
    00566e: i32.const 31
    005670: i32.shr_u
    005671: end
```

地址 `1049276` 的常量是 `0x7f800000`，即 `+Infinity`。所以它做的不是什么“布尔探针”，而是：

```
(+Inf) - (+Inf) -> canonical NaN -> 取符号位
```

同一份 wasm、同一个输入，在不同架构上的直接调用结果：

| 环境 | arch | `input_bits` | `YcnKxc` |
| --- | --- | --- | --- |
| macOS / Node 24.21.0 | arm64 | `0x7f800000` | `0` |
| Linux / Node 22.21.1 | x64 | `0x7f800000` | `1` |

到这里，结论就很明显了：

- 如果伪装成 macOS + Apple Silicon，`MXUqOt` 为 `0` 才与 UA、WebGL renderer 等平台信号一致；
- 如果伪装成 Windows / Intel（x86-64），`MXUqOt` 则应为 `1`。

### 罪魁祸首

```js
// wasm：f32.sub(inf, inf) → i32.reinterpret_f32（返回原始 32 位位模式）
const INF = new Float32Array(new Uint32Array([0x7f800000]).buffer)[0];
const sign = subFn(INF, INF) >>> 31; // x86-64: 1   arm64: 0
```

右移前完整的 NaN 位模式为：

| 家族 | f32 | f64 | 符号位 |
| --- | --- | --- | --- |
| x86 / x86-64 | `0xFFC00000` | `0xFFF8000000000000` | **1** |
| ARMv8 / RISC-V | `0x7FC00000` | `0x7FF8000000000000` | **0** |

两者的指数与 payload **完全一样**，做 `XOR` 后只有最高位为 `1`（仅差 1 bit）：

```
0x7FC00000 XOR 0xFFC00000 = 0x80000000    popcount = 1
```

单靠这一位，就足以区分 x86 和 ARM。

## 原理与标准溯源

### 前尘往事

我一直不喜欢 JavaScript 的原因之一，就是各种反直觉的等与不等，比如 `NaN !== NaN`。而这次踩到的 NaN 符号位差异，根子还要一路追回 IEEE 754。

当 k→+∞k \to +\inftyk→+∞ 时，两个无穷相减没有唯一解：k−k→0k - k \to 0k−k→0、2k−k→+∞2k - k \to +\infty2k−k→+∞、k−2k→−∞k - 2k \to -\inftyk−2k→−∞，极限取决于趋近方式。返回 `+∞` 或 `−∞` 都会把“不定”伪装成“确定”，所以 IEEE 754 把它归入 **invalid operation**，唯一合法结果是 *quiet* NaN（静默 NaN，不陷入，只把标志位记进 `MXCSR` / `FPSR`）。

| 名称 | 架构 | 作用 |
| --- | --- | --- |
| `MXCSR` | x86 / x86-64 的 SSE/AVX | 32 位控制 + 状态寄存器 |
| `FPSR` | ARM AArch64 | 浮点状态寄存器，保存累积异常标志位（cumulative flags，可读可写以便软件清零） |
| `FPCR` | ARM AArch64 | 浮点控制寄存器，和 `FPSR` 配对 |

同属 invalid operation 的运算还有：`0 × ∞`、`0 / 0`、`∞ / ∞`、`sqrt(−1)`。它们在硬件上都会产出同一个默认 quiet NaN，实测符号位也完全一致。

#### IEEE 754 的妥协

IEEE 754 制定于 1977–1985，期间 x87 等 FPU 已陆续落地，各家对 NaN 的约定并不一致。标准能强制统一的只有“必须返回 quiet NaN”这个不可协商的部分；“具体返回哪一个 NaN”只能留给实现。至今 IEEE 754 的立场仍是：**生成的 NaN，payload 与符号位由实现自定义**，且 NaN 的符号位在算术上**不被解释**（只有 `copySign` / `signBit` 一类操作才看它）。

逻辑上确实也没必要规定：NaN 参与任何运算结果还是 NaN，大小与相等比较永远为 `false`，排序由实现自定义。符号位对计算语义不携带任何信息，标准便放心地把这个自由度丢给硬件。

Wikipedia 的 [NaN §Canonical NaN](https://en.wikipedia.org/wiki/NaN#Canonical_NaN) 把各家做法收得很清楚：

> A number of systems have the concept of a "canonical NaN", where one specific NaN value is chosen to be the only possible qNaN generated by floating-point operations not having a NaN input. The value is usually chosen to be a quiet NaN with an all-zero payload and **an arbitrarily defined sign bit**.
> ... **ARM can enable a "default NaN" mode** for this behavior. **WebAssembly has the same behavior, though it allows two canonical values.**

### WebAssembly 的取舍

WebAssembly 3.0 规范（[*Numerics → NaN Propagation*](https://webassembly.github.io/spec/core/exec/numerics.html#nan-propagation)）：

> When the result of a floating-point operator other than `fneg`, `fabs`, or `fcopysign` is a NaN, then **its sign is non-deterministic** and the payload is computed as follows:
>
> - If the payload of all NaN inputs to the operator is canonical (**including the case that there are no NaN inputs**), then the payload of the output is canonical as well.
> - Otherwise the payload is picked non-deterministically among all arithmetic NaNs...
> - **In the deterministic profile, only positive canonical NaN outputs are produced.**

而 `fsub` 的规则里，这条运算被单列出来：

```
fsub_N(±∞, ±∞) = nans_N{}    // 同号无穷相减：(+∞) - (+∞) 与 (-∞) - (-∞)
```

`nans{}` 表示“没有 NaN 输入”时的合法结果集合，在默认 profile 下就是**正、负两个 canonical NaN**。

1. payload 固定为 canonical，**只剩符号位**自由；
2. 规则明确覆盖“没有 NaN 输入”的情形，正是 `inf − inf`；
3. **deterministic profile 下只产出正号 canonical NaN**：如果引擎哪天启用它，x86 上算出的结果也会变成 `0`。

同一页还有两句旁证：

> Following the recommendation that operators propagate NaN payloads from their operands is **permitted but not required**.
> All operators use "non-stop" mode, and floating-point exceptions are not otherwise observable... There is **no observable difference between quiet and signalling NaNs**.

这两句连同前面的 deterministic profile 一起看，说明规范作者确实考虑过 NaN 的“可观测性”：他们知道 `reinterpret` 能看见底层位模式，但在默认 profile 下仍选择不去约束符号位。

### ECMAScript 的沉默

[sec-ecmascript-language-types-number-type](https://tc39.es/ecma262/multipage/ecmascript-data-types-and-values.html#sec-ecmascript-language-types-number-type)：

> In some implementations, external code might be able to detect a difference between various NaN values, but such behaviour is implementation-defined; to ECMAScript code, all NaN values are indistinguishable from each other.

规范一方面承认“外部代码能看出差别”，另一方面声明在 JS 语言层“所有 NaN 不可区分”，于是把底层位模式留给了具体实现。而这段探针更干脆：它直接在 Wasm 内部用 `i32.reinterpret_f32` 把硬件 NaN 位转成整数再返回，整条链路是 `FPU → Wasm 引擎 → i32 → JS`，硬件符号位就这样原封不动地传了出来，也顺带避开了部分 JS 引擎对 `Number` 做 NaN-boxing 时抹平位模式的处理。

### 硬件分成了三派

表面上看符号位只分了两派，但如果把 NaN 传播策略一起算进来，主流硬件其实是三派：

```
x86 :  1 11111111 10000000000000000000000   = 0xFFC00000
ARM :  0 11111111 10000000000000000000000   = 0x7FC00000
       ^    ^     ^
     符号 指数全1 quiet 位（尾数最高位）
```

#### x86

这个值在 Intel 文档里称 *QNaN Floating-Point Indefinite*（8087 时代叫 *Real Indefinite*），它不只用于非法运算，也用作 x87 寄存器“空/栈下溢”的哨兵，充当一个可识别的“无有效值”标记。

Intel 公开文档（从 1980 年的 8087 手册到如今的 Intel SDM）只写死了编码本身，并没有明说为什么符号位选了 `1` 而不是 `0`。但把 **8087 全家族三类数据类型的 Indefinite 哨兵**并排放在一起，旁证非常明显（见 Intel SDM Vol. 1）：

| 8087 数据类型 | 宽度 | Intel 定义的 Indefinite 编码 | 符号位 |
| --- | --- | --- | --- |
| 有符号整数（Integer Indefinite） | 16 / 32 / 64 位 | `8000H` / `80000000H` / `8000000000000000H`（即 −2n−1-2^{n-1}−2n−1） | **1** |
| 压缩十进制（Packed BCD Indefinite） | 80 位 | `FFFF C000 0000 0000 0000H` | **1** |
| 扩展精度浮点（Real Indefinite） | 80 位 | `FFFF C000 0000 0000 0000H` | **1** |
| 双精度 / 单精度浮点 | 64 / 32 位 | `FFF8 0000 0000 0000H` / `FFC0 0000H` | **1** |

1. **80-bit Real Indefinite 与 80-bit Packed BCD Indefinite 共用完全同一串 80 位比特**（`FFFF C000 0000 0000 0000H`）：在 10 字节压缩 BCD 里，`F`/`C` 都是非法十进制数字、最高位是负号 `1`；它恰好与 80 位扩展精度浮点“符号位 `1` + 15 位全 `1` 指数 + 显式整数位 `1` + quiet 位 `1` + 其余全 `0`”完全重合。
2. **整个 8087 体系的“无效哨兵”统一取符号位 `1`**：二进制补码整数中只有最小负数 −2n−1-2^{n-1}−2n−1（`0x8000...`）没有对称正数，拿它做 Integer Indefinite 最合理；Packed BCD 与浮点 Real Indefinite 也统一采用负号（早期微软 MSVC 运行库还专门把 `0xFFC00000` / `0xFFF8000000000000` 打印成 `-1.#IND`，以区分普通 NaN）。
3. **芯片微码实证**：Ken Shirriff 逆向 8087 硅片微码确认，8087 产出 Real Indefinite 走的是一条硬编码常量路径，直接把符号与指数域置全 `1`，并向尾数最高两位喂入固定 `11`（其余为 `0`）。

SSE（1999）为二进制兼容 x87 的浮点语义，将这套负号 Indefinite 规则延续到了 32 位与 64 位格式（`subss` → `0xFFC00000`、`subsd` → `0xFFF8000000000000`），后来的 AVX / AVX-512 也一路沿用至今。

> 注：Intel 公开手册并未直接解释“选符号 `1`”的原始动机，上面只是从 8087 体系编码一致性归纳的旁证。**值本身**是实测与手册明文规定的，不依赖这段解释。

#### ARM

ARM 明确定义 `FPDefaultNaN`（符号 0、指数全 1、尾数 `100…0`），它有两个用途：

1. `FPCR.DN = 1` 时把所有 NaN 结果强制成这一个值，供“需要结果确定/不区分 NaN payload”的场景使用（如 Java 这类语言层不区分 NaN payload 的规范，早期 ARM VFP 文档也常以它为例），代价是丢 payload；
2. 无 NaN 输入的非法运算直接返回它。

在 DN 模式下统一固定为正号，可以让结果与输入完全无关（不泄漏“这是传播来的还是生成的”），统一落到一个干净的 canonical 值上。

#### RISC-V

RISC-V 走得更远，规范**强制**所有产生 NaN 结果的浮点运算（包括输入本身就是 NaN 的传播场景）统一返回 canonical NaN（`0x7FC00000`），不传播 payload，比 ARM 默认模式更确定。MIPS、PPC 则各有各的一套。

归根结底，各家硬件在“默认 NaN 哨兵选正号还是负号”上的分歧，最终就在这 1 个 bit 上出卖了 CPU 架构。

## 总结

回到开头那个“Mac 本地跑得通、丢到服务器上就寄了”的谜团，答案其实很直白：并不是某条 JS API 漏补了，而是反爬脚本借由 WASM 埋了一个 CPU 架构探针，靠 NaN 符号位侧信道识破了跨架构伪装。

在 Apple Silicon（arm64）的 Mac 上，本地补出的指纹环境（UA、WebGL renderer 等）指向 macOS + Apple Silicon，硬件算出的 `(+Inf) - (+Inf)` 默认 NaN 经 WASM 抽出符号位正好是 `0`，各项平台信号互相吻合，本地测试自然顺利通过。可一旦把这套 Mac 指纹环境原样迁到生产环境的 x86-64 服务器上运行，JS 层伪装的一切都没变，但底层 x86 CPU 产出的默认 NaN 抽出符号位后就变成了 `1`。表面自报是 Apple Silicon，硬件侧信道暴露的却是 x86，服务端一眼就能看穿。

## 参考

- WebAssembly 3.0, *Numerics → NaN Propagation*
  <https://webassembly.github.io/spec/core/exec/numerics.html#nan-propagation>
- ECMAScript, *The Number Type*
  <https://tc39.es/ecma262/multipage/ecmascript-data-types-and-values.html#sec-ecmascript-language-types-number-type>
- Wikipedia, *NaN §Canonical NaN*
  <https://en.wikipedia.org/wiki/NaN#Canonical_NaN>
- QEMU softfloat `default_nan_pattern` / `float_flag_invalid_isi`
  <https://gitlab.com/qemu-project/qemu/-/raw/master/include/fpu/softfloat-types.h>
- Agner Fog, *NaN payload propagation – unresolved issues*
  <https://www.agner.org/optimize/nan_propagation.pdf>
- WebAssembly/design #1463 *What is the motivation for NaN canonicalization?*
  <https://github.com/WebAssembly/design/issues/1463>
- Ken Shirriff, *Microcode inside the Intel 8087 floating-point chip: register exchange*
  <https://www.righto.com/2026/05/microcode-inside-intel-8087-floating.html>
- Intel 64 and IA-32 Architectures Software Developer's Manual, Vol. 1, *Chapter 4: Data Types*（Sections 4.2.1 / 4.7 / 4.8.3.7，Integer / Packed BCD / QNaN Floating-Point Indefinite 编码定义）
  <https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html>
