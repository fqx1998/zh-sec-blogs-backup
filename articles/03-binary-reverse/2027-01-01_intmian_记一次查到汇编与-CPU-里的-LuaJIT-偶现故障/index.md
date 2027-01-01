---
title: 记一次查到汇编与 CPU 里的 LuaJIT 偶现故障
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/BuYCe15A
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: 背景 前阵子在一台 Windows x64 机器上遇到一个奇怪的 LuaJIT 报错： attempt to call local 'tb' (a table value) 把 table 当函数调，本来是写 Lua 很常见的低级错误。但翻开报错那一行，写的明明是
  for k, v in pair
license: 版权归原作者所有
content_hash: sha256:71029f0ba9c8a7907c72d0ca12aad1b9f327d592a19d26faf914165f37e815bd
---

> **原文标题**：记一次查到汇编与 CPU 里的 LuaJIT 偶现故障
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/BuYCe15A>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted
*9 days ago*

Updated
*9 days ago*

By
*mian*

*14~18 min*
read

## 背景

前阵子在一台 Windows x64 机器上遇到一个奇怪的 LuaJIT 报错：

```
attempt to call local 'tb' (a table value)
```

把 table 当函数调，本来是写 Lua 很常见的低级错误。但翻开报错那一行，写的明明是 `for k, v in pairs(tb) do`；换一次复现，报错行又可能落到 `type(v)` 或者旁边的普通函数调用上，有时还会变成 `attempt to call field '...' (a table value)`。`tb` 从头到尾都只是传进来的参数，代码里没有任何地方调用过 `tb()`。

而且它偶发得没什么规律。代码和数据都不动，进程启动时偶尔报这个错挂掉，重启一次又正常了；正常跑上一阵，过段时间可能还会再出一次。

## 先排除超时 Hook

最先怀疑的是后台的超时检测机制。这台机器上的服务会在脚本执行超时时挂一个 Lua Hook 打印调用栈。按设计它只打栈、不中断执行，但几轮启动失败的日志里刚好都有几十次超时提示，很难不怀疑是挂 Hook 或取栈时把虚拟机状态碰坏了。

不过对比历史日志时发现，有一次成功启动也触发了 45 次超时提示，比好几次失败的轮次还多。为了确认，把启动阶段的超时阈值调大到 10 秒重跑了一轮：整轮 0 次超时提示、0 次 Hook 触发，照样有两个进程报出了 `attempt to call local 'tb'`。

超时 Hook 与这次故障无关。

## 为什么会去调用 `tb`

代码里调用 `pairs`，报错却说在调用参数 `tb`，这两件事在虚拟机层面其实离得很近。

LuaJIT 是基于寄存器的虚拟机，每个函数的栈帧是一排槽位，第一个参数 `tb` 就在 0 号槽。执行函数调用时，VM 会先把目标函数加载到某个槽位（比如 1 号槽或 6 号槽），调用指令再通过其中的 `A` 操作数指定从几号槽取函数。

如果执行调用指令时，解码出来的 `A` 操作数变成了 `0`，VM 就会去 0 号槽取函数——而 0 号槽里放的正好是 `tb`。

我们用同一份 `lua.dll` 做了个离线实验：把递归遍历函数的字节码复制出来，只手动将几条调用指令的 `A` 字段改成 `0`，观察运行结果：

| 修改的调用指令 | 正常 A 值 | 改为 0 后的报错 |
| --- | --- | --- |
| 调用 `pairs` | 1 | `attempt to call local 'tb' (a table value)` |
| 调用 `type` | 6 | `attempt to call local 'tb' (a table value)` |
| 调用普通包装函数 | 1 | `attempt to call local 'tb' (a table value)` |
| 从表字段取函数调用 | 1 | `attempt to call field '...' (a table value)` |

之前看到的几种报错，用一个“A 变成 0”全都对上了。后来抓到的一次失败调用栈也印证了这一点：临时槽里明明已经放好了 C 函数 `pairs`，报错却仍在尝试调用 0 号槽的 `tb`。

只是实验里的 `0` 是手工改进去的，线上到底是谁把 `A` 变成了 `0`，还得继续往下找。

## 排除编译优化与内存踩踏

接下来的两个常见方向是编译器优化和内存越界。

原版 `lua.dll` 是 MSVC 开 `/O2` 编译的。我们用同系列 MSVC 重新编了两份无插桩版本，一份保持 `/O2`，一份将 C 源文件的编译选项改为 `/Od`（比对了生成物里的解释器汇编段，屏蔽掉重定位偏移后，17,032 字节完全一致）。两份拿上去跑都照常复现，`/Od` 甚至还多出了一次 `attempt to index a number value`。看来和编译优化无关。

至于字节码是否被野指针改写，我们直接绕开复杂的启动流程，在运行中的进程里执行了一段十几行的纯 Lua 递归遍历，不读外部配置，也不调用 C++ 扩展。很快复现了同样的报错。出错前后分别用 `string.dump` 导出该函数字节码逐字节比对，完全一致——内存里的字节码并没有被改坏。

## 报错集中在特定 CPU 核

十几行纯 Lua 就能复现后，我们在每次执行前后顺手调了一次 `GetCurrentProcessorNumber()`，记下当前线程落在哪个逻辑 CPU 上。

一共跑了 180 次请求：169 次正常，10 次报 Lua 错，还有 1 次超时（查进程列表发现那个进程已经直接崩掉了）。

把这 10 次报错的记录摊开看，虽然它们来自不同进程，但执行前后采样到的逻辑 CPU 编号全部落在 4 和 5 上。查了一下 Windows 处理器拓扑，逻辑 CPU 4 和 5 正好共享同一颗物理核。

为了彻底排除宿主进程的影响，我们写了独立的 Python 脚本，通过 `ctypes` 直接加载原版 `lua.dll`，显式执行 `jit.off()` 关闭 JIT（只跑 LuaJIT 解释器），再用 `SetThreadAffinityMask` 把每个测试子进程固定到单个逻辑 CPU 上，把机器上的 28 个逻辑核逐个测了一遍：

| Windows 逻辑 CPU | 完成批次 | Lua 报错 | 子进程异常退出 |
| --- | --- | --- | --- |
| 4 | 5,508 | 31 | 3 |
| 5 | 5,933 | 40 | 0 |
| 8 | 10,800 | 6 | 0 |
| 9 | 8,550 | 2 | 1 |
| 其余 24 个合计 | 240,300 | 0 | 0 |

除了 4 和 5，共享另一颗物理核的 8 和 9 也测出了错误。其余 24 个逻辑核跑了 24 万批，没有一次出错。拿同一份 `lua.dll` 和测试脚本放到另一台同型号 CPU 的机器上跑 55,800 批，同样是 0 报错。

到这里，重启有时能好、跑一阵又挂的现象就很好解释了：线程调度到哪颗核上是随机的，避开那两颗物理核就正常，调度上去就可能撞上。

## 去掉 Lua，直接测汇编

既然解释器里就能稳定复现，干脆把 LuaJIT 也拿掉，看看它解码 `A` 操作数到底执行了哪几条汇编。

翻开 `vm_x64.dasc`，Windows x64 下 `ins_NEXT` 宏展开后的核心指令如下：

```asm
mov   eax, [rsi]             ; 读取 4 字节指令
movzx ecx, ah                ; 取第 8~15 位 (AH)，作为 A 操作数
movzx ebp, al                ; 取最低字节 (AL)，作为操作码
add   rsi, 4
shr   eax, 16
jmp   qword ptr [rbx+rbp*8]
```

我们按这段序列写了独立的 C++ + MASM 测试程序，不加载 Lua 库，绑核后循环取值校验。为了连内存或 Cache 读取异常也一起排除，还补了一版把常量直接写死为立即数的写法：

```asm
mov   eax, 00ba0409h         ; ah 为 0x04
movzx ecx, ah                ; 零扩展到 ecx，预期值为 4
movzx ebp, al
add   rsi, 4
shr   eax, 16
jmp   CheckValue
CheckValue:
mov   r11d, 4
cmp   ecx, r11d
jne   Wrong
```

没有虚拟机，不读数组内存，也没有多线程，就是把常量 `0x00BA0409` 装进 `eax`，再把 `ah` 取出来放进 `ecx`，检查它是不是 `4`。

故障机上的实测结果：

| 测试变体 | 不一致次数 |
| --- | --- |
| 从内存读取，`movzx ecx, ah`（间接跳转） | 0 |
| 从内存读取，`movzx ecx, ah`（直接跳转） | 158 |
| 从内存读取，短循环 + 直接跳转 | 72 |
| 直接写立即数，再 `movzx ecx, ah` | 36 |
| 按字节读内存（两版合计） | 0 |
| 移位后按位与（两版合计） | 0 |
| 合计 | 266 |

266 次不一致里，CPU 4 占了 207 次，CPU 5 占了 59 次。所有错误样本记录到的 `ecx` 实际值全是 `0`。对照机上跑同一套程序，0 次出错。

这就和前面的 Lua 报错完全对上了：这颗 CPU 的 4、5 号逻辑核在执行 `movzx ecx, ah` 时偶尔会把 `0x04` 算成 `0x00`。落到 LuaJIT 解释器里，调用指令的 `A` 操作数就变成了 `0`，于是虚拟机顺着 0 号槽去调用了 `tb`。

## 临时规避与后续

临时规避的做法很直接：给服务进程设置 CPU 亲和性，把原本 28 核的掩码 `0x0FFFFFFF` 去掉 4、5、8、9 四位，改成 `0x0FFFFCCF`。改完后在同一台机器上连续跑了 360 次纯 Lua 压测，0 报错，0 崩溃。

最后核对了两台机器的硬件信息，都是 Intel Core i7-14700，区别在于故障机的微码版本是 `0x12B`，正常的对照机是 `0x12F`。对应到 [Intel 关于第 13、14 代桌面处理器稳定性问题的说明](https://www.intel.com/content/www/us/en/support/articles/000102331/processors.html)，官方建议更新至包含 `0x12F` 或更新微码的 BIOS 并使用默认设置。接下来打算先给这台机器升级 BIOS，放开全核再跑一遍逐核测试——如果它还是坚持把 `4` 算成 `0`，就直接拿着逐核数据走售后换件。

从一条看不太懂的 Lua 报错一路往下查，最后停在 CPU 把立即数里的 `4` 算成 `0`，也算是难得撞见一回的排障经历。

[从一开始的编程之路](/categories/从一开始的编程之路)

[lua](/tags/lua)[cpu](/tags/cpu)

License:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Share

### Further Reading

[Dec 27, 2026

#### 用 GPT-Live、IM 与卡片单片机，打造专属于你的 AI Agnet助手

这篇文章记录我搭建个人本地 AI 助手 Christina 的工程实践：以本地 Codex 订阅为底座，拆出轻量主控与独立上下文专项；用微信 / 飞书长连接解决无公网 IP 的远程接入；最后用一台 M5Stack Cardputer Adv 搭配 GPT-Live，做成放在桌边的全双工语音与键盘终端](/archives/cWc1aGVQ)

[Dec 23, 2026

#### 记一次查到汇编与 CPU 里的 LuaJIT 偶现故障

背景 前阵子在一台 Windows x64 机器上遇到一个奇怪的 LuaJIT 报错： attempt to call local 'tb' (a table value)
把 table 当函数调，本来是写 Lua 很常见的低级错误。但翻开报错那一行，写的明明是 for k, v in pair](/archives/BuYCe15A)

[Nov 25, 2026

#### 香港服务器调用 OpenAI API 也许最佳实践

在香港服务器上接入 OpenAI API，会遇到 403 unsupported_country_region_territory 的错误。为了绕过地区限制，我先后试了 Cloudflare Workers 和 Vercel Serverless Functions 做转发。结果 Cloudflar](/archives/vKI8j3h0)

[OLDER

用Apple Watch 睡眠数据建一套可解释的健康分析模型](/archives/mhCQUiwJ)
[NEWER

火星救援：拯救我的微软商店](/archives/iAiG24tV)
