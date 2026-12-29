---
title: POCSAG 协议考古 - SX1276 Packet Mode 实现
author: virusdefender
blog_name: virusdefender's blog
blog_url: https://strcpy.me/
source_url: https://strcpy.me/index.php/archives/809
published_at: '2026-05-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 2026-05-26 上一篇文章讨论了硬件选型，最终选择了基于 Ebyte E32 开发板（SX1276 + STM32F103C8T6）的方案。这一篇来聊聊软件实现——如何用最简单的方式接收 POCSAG 信号。 GitHub
  上能找到的几个 POCSAG/LBJ 接收项目，不约而同地选择了同一条路：SX1276 的...
license: 版权归原作者所有
content_hash: sha256:6046281bc4e535a4607cacbde6ae533ed61f83345224ecbfaa449613395a67fc
---

> **原文标题**：POCSAG 协议考古 - SX1276 Packet Mode 实现
> **作者 / 博客**：virusdefender（[virusdefender's blog](https://strcpy.me/)）
> **原文链接**：<https://strcpy.me/index.php/archives/809>
> **发布日期**：2026-05-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*2026-05-26*

上一篇文章讨论了硬件选型，最终选择了基于 Ebyte E32 开发板（SX1276 + STM32F103C8T6）的方案。这一篇来聊聊软件实现——如何用最简单的方式接收 POCSAG 信号。

## 现有开源实现：Direct Mode 的"全手动挡"路线

GitHub 上能找到的几个 POCSAG/LBJ 接收项目，不约而同地选择了同一条路：SX1276 的 **Direct Mode**（直接模式，也叫 Continuous Mode）。要理解 Packet Mode 为什么更好，首先得看清楚 Direct Mode 到底在做什么。

### SX1276 的 Continuous Mode 硬件配置

以 [SX1276_Receive_LBJ](https://github.com/livequr/SX1276_Receive_LBJ) 为例，它的底层是 RadioLib 的 SX127x 驱动。首先看 `SX127x::directMode()` 如何配置芯片：

```cpp
int16_t SX127x::directMode() {
    setMode(RADIOLIB_SX127X_STANDBY);

    // DIO1 → DCLK (连续数据时钟输出), DIO2 → DATA (连续解调数据输出)
    SPIsetRegValue(REG_DIO_MAPPING_1,
        RADIOLIB_SX127X_DIO1_CONT_DCLK | RADIOLIB_SX127X_DIO2_CONT_DATA, 5, 2);

    // 不需要等 preamble 或 RSSI 触发，直接开始接收
    setAFCAGCTrigger(RADIOLIB_SX127X_RX_TRIGGER_NONE);

    // 切换到 Continuous Mode（PACKET_CONFIG_2 bit 6 = 1）
    return SPIsetRegValue(REG_PACKET_CONFIG_2,
        RADIOLIB_SX127X_DATA_MODE_CONTINUOUS, 6, 6);
}
```

三个关键操作：

1. DIO 重映射：DIO1 由"FifoLevel 中断"变成"DCLK 时钟输出"，DIO2 变成"DATA 数据输出"。此时 SX1276 不再是一个"收包"的芯片，而退化成一个纯 FSK 解调器——它解调出比特流，但不对数据做任何结构化处理。
2. RX Trigger 设为 NONE：不需要 preamble 也不等 RSSI，芯片持续输出解调比特。
3. Packet Mode → Continuous Mode：关闭了 Packet Engine，FIFO 不再自动管理。

### RadioLib 的比特级状态机

硬件输出 DCLK+DATA 后，MCU 端需要逐 bit 处理。RadioLib 的做法是：把 DIO1（DCLK）接到 MCU 的 GPIO 中断引脚，每个 DCLK 上升沿触发一次 ISR。调用链如下：

```
DCLK 上升沿 (DIO1)
  → EXTI ISR
    → PagerClientReadBit()              // 全局静态回调
      → SX127x::readBit(pin)
        → digitalRead(DIO2)             // 读 DATA 引脚，得到 1 bit
        → PhysicalLayer::updateDirectBuffer(bit)  // 核心状态机
```

`updateDirectBuffer()` 是 RadioLib Direct Mode 的核心——一个用纯软件实现的**比特流解析状态机**：

```cpp
void PhysicalLayer::updateDirectBuffer(uint8_t bit) {
    // 阶段 1: 载波检测 —— 连续 64 个全 0 或全 1 说明频道有信号
    if (!gotCarrier && !gotPreamble && !gotSync) {
        carrierBuffer = (carrierBuffer << 1) | bit;
        if (carrierBuffer == 0x0000000000000000 ||
            carrierBuffer == 0xFFFFFFFFFFFFFFFF) {
            gotCarrier = true;
        }
    }

    // 阶段 2: Preamble 检测 —— 64 个交替 1/0
    if (!gotPreamble && !gotSync) {
        preambleBuffer = (preambleBuffer << 1) | bit;
        if (preambleBuffer == 0xAAAAAAAAAAAAAAAA ||
            preambleBuffer == 0x5555555555555555) {
            gotPreamble = true;
        }
    }

    // 阶段 3: 同步字匹配 —— 逐 bit 移位比对 FSC (0x7CD215D8)
    if (!gotSync) {
        syncBuffer = (syncBuffer << 1) | bit;
        if ((syncBuffer & syncWordMask) == syncWord) {
            gotSync = true;
            bufferWritePos = 0;  // 复位缓冲指针，准备收数据
            bufferBitPos  = 0;
        }
    }
    // 阶段 4: 数据收集 —— 同步后逐 bit 拼成字节
    else {
        if (bit)  buffer[bufferWritePos] |=  (0x01 << bufferBitPos);
        else      buffer[bufferWritePos] &= ~(0x01 << bufferBitPos);
        bufferBitPos++;
        if (bufferBitPos == 8) {   // 凑满 1 字节
            buffer[bufferWritePos] = reflect(buffer[bufferWritePos], 8);
            bufferWritePos++;
            bufferBitPos = 0;
        }
    }
}
```

四个阶段依次流转，每个 ISR 都要跑一遍：

| 阶段 | 实现 | 触发条件 |
| --- | --- | --- |
| 载波检测 | 软件 64-bit 移位寄存器 | 连续 64 个 0 或 64 个 1 |
| Preamble 检测 | 软件 64-bit 移位寄存器 | 交替 1/0 序列（0xAAAA 或 0x5555） |
| 同步字匹配 | 软件 32-bit 移位寄存器 | 与 FSC（0x7CD215D8 取反）匹配 |
| 逐 bit 收数据 | 软件每 8 bit 位反转，写入缓冲区 | 同步后自动进入 |

这套状态机每个 ISR（也就是每个 bit）都要跑一遍——移位寄存器、掩码比对、条件分支。对 1200 bps 的 POCSAG 来说，每秒触发 1200 次 ISR；对 2400 bps 就是 2400 次。在 72 MHz 的 STM32F103 上当然跑得动，但代价是 CPU 被持续打断，ISR 里做了一堆本该由硬件完成的工作。

`updateDirectBuffer` 收完字节后，上层 PagerClient 再按 POCSAG 协议做 BCH 纠错、地址匹配、BCD/ASCII 解码——这部分无论是 Direct Mode 还是 Packet Mode 都绕不开，属于应用层逻辑，不展开。

### RP2040 方案：用 PIO 卸掉 bit 采样

[RP2040-Based-LBJ-Receiver](https://github.com/MisakaXing/RP2040-Based-LBJ-Receiver) 的 SX1276 配置和 RadioLib 完全一样——Continuous Mode，DIO1=DCLK，DIO2=DATA。区别在于 bit 采样不再用 GPIO 中断，而是用 RP2040 的 PIO 硬件状态机：

```python
@rp2.asm_pio(in_shiftdir=rp2.PIO.SHIFT_LEFT, autopush=True, push_thresh=32)
def pocsag_rx():
    label("wait_low")
    jmp(pin, "wait_low")   # DCLK 高电平时等待
    label("wait_high")
    jmp(pin, "read_data")  # DCLK 上升沿 → 读数据
    jmp("wait_high")       # 否则继续等
    label("read_data")
    in_(pins, 1)           # 从 DATA 引脚读 1 bit，移入 ISR
```

`autopush=True, push_thresh=32` 意味着 PIO 每收满 32 个 bit 就自动推送到 RX FIFO。主循环用 `sm.get()` 读出下一个 32-bit 块——注意 PIO 不知道 codeword 边界，这个 32-bit 窗口可能横跨两个 codeword。具体对齐靠后续软件的同步字匹配解决：

```python
while self.sm.rx_fifo() > 0:
    word = (self.sm.get() ^ 0xFFFFFFFF) & 0xFFFFFFFF  # 极性取反
    for i in range(31, -1, -1):
        bit = (word >> i) & 1
        if not self.synced:
            # 逐 bit 移入 32 位窗口，匹配 FSC = 0x7CD215D8
            self.sync_window = ((self.sync_window << 1) | bit) & 0xFFFFFFFF
            if self.sync_window == self.POCSAG_SYNC:
                self.synced = True
        else:
            # 同步后逐 bit 拼 codeword，做 BCH 纠错，解 BCD 数字
            ...
```

PIO 把最底层的 bit 采样从 ISR 中解放出来，但同步字匹配仍然靠 MicroPython 逐 bit 移位比对 FSC——这部分在 Packet Mode 里是 SX1276 硬件自动完成的。至于 BCH 纠错和 BCD 解码，属于应用层协议处理，两种方案都绕不开。

### 两套方案共同的问题

两种方案的差异只在最底层的 bit 采样方式不同（ISR vs PIO），但再往上看，同步字匹配这一步都是软件逐 bit 做的。SX1276 的硬件链路本是：

```
天线 → 解调 → Packet Engine（preamble 检测 + 同步字匹配 + FIFO）→ MCU
```

Direct Mode 把 Packet Engine 旁路了，用软件重做了一遍它本来就能干的事。而 Packet Engine 本身就能做 preamble 检测、同步字匹配和 FIFO 管理——只要把 POCSAG 的数据格式映射到它的工作模型上。

## 为什么 Packet Mode 完全可行

回到第一篇中的 POCSAG 协议格式。一次完整的 POCSAG 传输的结构是：

```
Preamble (576 bit) | Batch 1 | Batch 2 | ...
```

每个 Batch：

```
FSC (32 bit) | Frame 0 (64 bit) | ... | Frame 7 (64 bit)
```

一个 Batch 去掉 FSC 之后，正好是 `8 × 64 = 512 bit = 64 字节`。

关键在于：POCSAG 的 Batch 结构是定长的。每一帧固定 2 个 codeword（64 bit），每个 Batch 固定 8 帧 + 1 个同步码（544 bit）。虽然不同消息的 codeword 数量不同，但这不影响我们按 Batch 为单位接收——就好比一个固定大小的卡车，无论里面装了多少件货，车身尺寸是不变的。

所以策略很简单：

1. 把 SX1276 的同步字寄存器设为 FSC（`0x7CD215D8`）
2. Payload 长度设为 64 字节（一个 Batch 去掉 FSC 的部分）
3. 让硬件自动检测 preamble、匹配 FSC，然后收满 64 字节扔进 FIFO
4. DIO0 触发 PayloadReady 中断后，一次性把 FIFO 读出来

这就把问题从"逐 bit 采样、拼装"简化成了"收到中断，读一块 buffer"。

## 代码实现

完整代码已开源在 [pocsag_receiver](https://github.com/virusdefender/pocsag_receiver)，下面挑关键部分讲。

### 初始化

SX1276 的 FSK Packet Mode 初始化基于 Semtech 官方 SDK 的 `SX1276FskInit`，在此基础上覆盖 POCSAG 相关的寄存器：

```c
void SX1276_FSK_Init(uint32_t freq, uint32_t bitrate, uint32_t fdev,
    uint32_t rx_bw)
{
    // 接入 Semtech SDK
    SX1276InitIo();
    SX1276Reset();

    // 基本 FSK 参数
    FskSettings.RFFrequency = freq;
    FskSettings.Bitrate     = bitrate;   // 1200 bps
    FskSettings.Fdev        = fdev;      // 4500 Hz
    FskSettings.RxBw        = rx_bw;     // 12.5 kHz
    FskSettings.RxBwAfc     = rx_bw;
    FskSettings.CrcOn       = false;     // POCSAG 自带 BCH，不需要 CRC
    FskSettings.AfcOn       = true;      // 开启自动频率校正
    FskSettings.PayloadLength = 64;      // 一个 Batch 去掉 FSC

    SX1276FskInit();

    // POCSAG 覆盖寄存器
    SX1276Write(REG_PACKETCONFIG1, 0x00);  // 定长包，关闭 CRC/地址过滤
    SX1276Write(REG_SYNCVALUE1, 0x83);     // FSC (0x7CD215D8) 取反
    SX1276Write(REG_SYNCVALUE2, 0x2D);
    SX1276Write(REG_SYNCVALUE3, 0xEA);
    SX1276Write(REG_SYNCVALUE4, 0x27);
    SX1276Write(REG_PREAMBLELSB, 0x20);    // Preamble 检测长度
    SX1276Write(REG_RXTIMEOUT2, 4);        // 约 53ms 超时
}
```

几个值得注意的点：

同步字取反。POCSAG 协议规定高频代表 `0`、低频代表 `1`，而 SX1276 的 FSK 默认是高频 = `1`。二者极性相反，所以写入 SX1276 同步字寄存器时需要整体按位取反。FSC `0x7CD215D8` 取反后为 `0x832DEA27`，拆成四个字节就是 `0x83, 0x2D, 0xEA, 0x27`。

Payload 长度设为 64 字节。这是整个方案的核心——收满一个 Batch 的数据。Packet Mode 下 SX1276 的硬件会先检测 preamble，匹配到 FSC 后开始往 FIFO 填数据，填满 64 字节后触发 PayloadReady。

### DIO 映射与中断

SX1276 有 6 个 DIO 引脚，通过 `REG_DIOMAPPING1` 和 `REG_DIOMAPPING2` 可以灵活映射：

```c
// DIO0 → PayloadReady (00)  收满 PayloadLength 字节时触发
// DIO1 → FifoLevel   (00)   FIFO 达到阈值时触发
SX1276Write(REG_DIOMAPPING1, 0x00);
```

DIO0 和 DIO1 各自服务于不同目的：

- DIO0 (PayloadReady)：64 字节收满，通知 MCU 来读
- DIO1 (FifoLevel)：FIFO 到半满（32 字节）时触发，用来提前采样 RSSI 和 AFC

DIO1 的提前采样是实践中的一个优化。等 PayloadReady 触发时，射频信号可能已经结束或变弱，此时读到的 RSSI 不准确。而在 FIFO 半满时，信号还在持续接收中，读到的信号质量参数比 PayloadReady 时刻更可靠。所以 DIO1 中断里只做一件事——记录当前的 RSSI/AFC/FEI 值：

```c
void EXTI3_IRQHandler(void)  // DIO1
{
    dio1_fifo_level = 1;
    // 标记需要在主循环中采样（不在 ISR 里做 SPI 操作）
}
```

### 主循环

主循环的逻辑极其简单：

```c
while (1) {
    if (SX1276_FSK_ReadPacketIfReady(rx_buf, sizeof(rx_buf), &rx_total)) {
        // FIFO 数据的极性也需要取反
        for (int i = 0; i < rx_total; i++)
            rx_buf[i] ^= 0xFF;

        uart_hex_dump(rx_buf, rx_total, ...);
        rx_count++;
    }
}
```

`SX1276_FSK_ReadPacketIfReady` 内部检查 DIO0 是否触发，触发后从 FIFO 读出 64 字节，并采样 PayloadReady 时刻的 RSSI/AFC。

同样地，FIFO 中读出的数据字节也需要整体按位取反——和同步字的原因一样，SX1276 的 FSK 极性与 POCSAG 相反。

Packet Mode 方案把 RF 层的脏活（preamble 检测、同步字匹配、FIFO 管理）全部交给了 SX1276 硬件，MCU 上只需要等中断、读 buffer、通过串口发出去。协议解析（BCH 纠错、消息解码）目前放在 PC 端完成，后续可以挪回 MCU 上。

## 效果

在目标频点实测，配合 12.5 kHz 带宽和 SX1276 的硬件 AFC，接收效果稳定。UART 输出的 hex dump 通过 PC 端工具做 BCH 纠错和消息解码后，能准确还原出寻呼内容。

---

[#技术](https://strcpy.me/tags/%E6%8A%80%E6%9C%AF/)
[#POCSAG](https://strcpy.me/tags/pocsag/)
|
微信打赏 |
转载必须注明原文链接

![微信打赏二维码](./images/01.webp)

## 欢迎评论

昵称

邮箱

评论内容

提交
