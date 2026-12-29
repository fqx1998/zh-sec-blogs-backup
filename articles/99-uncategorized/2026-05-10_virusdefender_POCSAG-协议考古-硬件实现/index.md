---
title: POCSAG 协议考古 - 硬件实现
author: virusdefender
blog_name: virusdefender's blog
blog_url: https://strcpy.me/
source_url: https://strcpy.me/index.php/archives/808
published_at: '2026-05-10'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 2026-05-10 上一篇文章梳理了 POCSAG 的协议格式，这一篇来看看硬件的实际选型。POCSAG 是运行在 2-FSK 调制之上的应用层协议，硬件层面只需要两个核心能力：一个支持 FSK 调制解调的射频前端，一个能跑协议解析的
  MCU。看上去选择很多，但真要做的时候，射频芯片的寄存器配置、FSK 极性的匹配、...
license: 版权归原作者所有
content_hash: sha256:af7d7212830a10a96a040710e96aab824fe06603964bb3f07953bb9e998e7f23
---

> **原文标题**：POCSAG 协议考古 - 硬件实现
> **作者 / 博客**：virusdefender（[virusdefender's blog](https://strcpy.me/)）
> **原文链接**：<https://strcpy.me/index.php/archives/808>
> **发布日期**：2026-05-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*2026-05-10*

上一篇文章梳理了 POCSAG 的协议格式，这一篇来看看硬件的实际选型。POCSAG 是运行在 2-FSK 调制之上的应用层协议，硬件层面只需要两个核心能力：一个支持 FSK 调制解调的射频前端，一个能跑协议解析的 MCU。看上去选择很多，但真要做的时候，射频芯片的寄存器配置、FSK 极性的匹配、频率稳定度、开发门槛都是坑。

好在 GitHub 上有几个开源项目，各走了一条路，拿来当硬件选型的参考很合适。

## 硬件选型

Warning

无线电设备的研发必须严格遵守相关法律法规：禁止在非民用频段进行信号发射；严禁违规接收非授权频段信号；严禁将非公开的信号与数据上传至互联网。

|  | MCU | 射频前端 | 板卡方案 | 简介 |
| --- | --- | --- | --- | --- |
| [GoRail_Pager](https://github.com/killeder/GoRail_Pager) | STM32F103C8T6 | TI CC1101 | 自己画 PCB | 纯 FSK 芯片；外挂 ESP8266 走 MQTT。 |
| [SX1276_Receive_LBJ](https://github.com/livequr/SX1276_Receive_LBJ) | ESP32 | SX1276 | 现成开发板 | TTGO LoRa 32 v1.6.1，约 18 美元到手即用。SX1276 支持 LoRa/FSK 双模。 |
| [RP2040-Based](https://github.com/MisakaXing/RP2040-Based-LBJ-Receiver) | RP2040 | SX1276 | 自己画 PCB | 同样基于 SX1276，MCU 换成树莓派 RP2040，有完整的 PCB 和外壳文件。 |

TTGO LoRa 32 价格不算低，但完全不用 DIY——一块板子到手即用，代码现成，不需要画 PCB。缺点是板子形态固定，体积、功耗、接口都没法自己调整。

自己画板的灵活度最高：通过嘉立创免费打板和淘宝采购芯片，成本应该会低于现成开发板，而且可以根据需求自由调整 PCB 尺寸、外设取舍等。代价是需要一定的 PCB 设计知识，尤其是射频走线部分——阻抗匹配、接地设计这些还是有一定的难度。如果要提高灵敏度再加入温度补偿晶振或者放大器等，就会更加复杂。对于我这种小白不太友好。

## E32-900MBH-SC

在淘宝搜索的过程中，我发现了另外几个很适合拿来跑 POCSAG 的硬件，均为亿佰特（Ebyte）厂商的。

- [E32-900MBL-SC](https://www.ebyte.com/product/2268.html) 单价 39 元，射频模块为 [E32-900M20S](https://www.ebyte.com/product/1612.html)
- [E32-900MBH-SC](https://www.ebyte.com/product/2270.html) 单价 49 元，射频模块为 [E32-900M30S](https://www.ebyte.com/product/1509.html)

这两款产品基本配置差不多，基板上焊了一颗 STM32F103C8T6 作为主控，所有 GPIO 均已引出，自带一块 OLED 屏幕，方便离线查看。射频部分都是基于 SX1276 封装的的 868/915MHz LoRa 贴片模块，包含晶振。

![](./images/01.webp)

M30S 还自带 LNA 低噪声放大器，技术参数范围内接收灵敏度应该比 M20S 或者自己画板裸焊 SX1276 要好，但是因为我们测试 POCSAG 的频率不一定在 LNA 设计范围内，可能反而会有一些副作用。

亿佰特还提供了完整的软件示例和原理图，上手难度比从头画 PCB 低得多。

缺点也很明显：前三个项目都设计了与外部的无线通信（Wi-Fi、MQTT 或 Telnet），收到消息后可以实时推送；但这款开发板没有集成无线联网芯片，只能离线使用。当然也可以通过引出的 GPIO 自己外挂 ESP32 或者亿佰特自己的串口转蓝牙芯片来补上。

另外亿佰特还有 [E22](https://www.ebyte.com/product/2616.html) 系列模块，使用的是 SX1262
芯片，比 SX1276 新一代，功耗和灵敏度表现上应该会更好一些，个别型号还用的是温度补偿晶振，有机会之后可以再买来试一下。

## 软件部分

亿佰特官方提供了一套完整的 STM32 示例代码，涵盖屏幕驱动、按键处理、LoRa 收发等常用功能，免去了从寄存器开始撸裸机的痛苦。我基于 PlatformIO 建了一个新项目，避免依赖 STM32 的 IDE，把官方示例里的驱动层和 LoRa 传输逻辑用 AI 重写了一遍，一来熟悉整套外设的 HAL 用法，二来验证 LoRa 模式下射频链路是否正常工作。确认收发通路没问题之后，才正式切入 FSK 模式的开发。这部分软件细节放在下一篇单独展开。

---

[#技术](https://strcpy.me/tags/%E6%8A%80%E6%9C%AF/)
[#POCSAG](https://strcpy.me/tags/pocsag/)
|
微信打赏 |
转载必须注明原文链接

![微信打赏二维码](./images/02.webp)

## 欢迎评论

昵称

邮箱

评论内容

提交
