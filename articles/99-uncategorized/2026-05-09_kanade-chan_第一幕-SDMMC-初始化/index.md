---
title: 第一幕：SDMMC 初始化
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/embedding-dev/sdio/%E7%AC%AC%E4%B8%80%E5%B9%95-SDMMC%E5%88%9D%E5%A7%8B%E5%8C%96.html
published_at: '2026-05-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: STM32F407 的 SDIO 外设在 Embassy 里叫 sdmmc。项目用 4 线模式，配合 DMA 做高速块传输。 引脚连接 4 线模式同时使用 D0-D3，带宽是 1 线模式的 4 倍，持续读 WAV 文件不会卡顿。
  时钟配置 项目时钟树从 HSI 出发，经过 PLL 得到 168 MHz 系统时钟和 48...
license: 版权归原作者所有
content_hash: sha256:ecbaed0ddccb690f50f3f731997964640b1b832afd0a31238b4ced5ec7bfae3f
---

> **原文标题**：第一幕：SDMMC 初始化
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/embedding-dev/sdio/%E7%AC%AC%E4%B8%80%E5%B9%95-SDMMC%E5%88%9D%E5%A7%8B%E5%8C%96.html>
> **发布日期**：2026-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/9大约 2 分钟嵌入式开发STM32SDIO

---

STM32F407 的 SDIO 外设在 Embassy 里叫 `sdmmc`。项目用 4 线模式，配合 DMA 做高速块传输。

##

| SDIO 信号 | GPIO 引脚 | 说明 |
| --- | --- | --- |
| SDIO_CK | PC12 | 时钟线 |
| SDIO_CMD | PD2 | 命令/响应线 |
| SDIO_D0 | PC8 | 数据线 0 |
| SDIO_D1 | PC9 | 数据线 1 |
| SDIO_D2 | PC10 | 数据线 2 |
| SDIO_D3 | PC11 | 数据线 3 |

4 线模式同时使用 D0-D3，带宽是 1 线模式的 4 倍，持续读 WAV 文件不会卡顿。

##

项目时钟树从 HSI 出发，经过 PLL 得到 168 MHz 系统时钟和 48 MHz 外设时钟：

```rust
let mut rcc = RccConfig::default();
rcc.hsi = true;
rcc.pll_src = PllSource::HSI;
rcc.pll = Some(Pll {
    prediv: PllPreDiv::DIV16,    // HSI 16 MHz / 16 = 1 MHz
    mul: PllMul::MUL336,         // 1 MHz × 336 = 336 MHz
    divp: Some(PllPDiv::DIV2),   // 336 / 2 = 168 MHz (SYSCLK)
    divq: Some(PllQDiv::DIV7),   // 336 / 7 = 48 MHz (SDIO/USB)
    divr: None,
});
rcc.sys = Sysclk::PLL1_P;
rcc.ahb_pre = AHBPrescaler::DIV1;
rcc.apb1_pre = APBPrescaler::DIV4;
rcc.apb2_pre = APBPrescaler::DIV2;
```

SD 卡协议要求数据传输阶段最高 25 MHz，所以 SDMMC 时钟取 24 MHz，由 48 MHz 经内部分频得到。

##

```rust
let mut sdmmc = Sdmmc::new_4bit(
    p.SDIO,
    p.DMA2_CH6,
    Irqs,
    p.PC12,  // CK
    p.PD2,   // CMD
    p.PC8,   // D0
    p.PC9,   // D1
    p.PC10,  // D2
    p.PC11,  // D3
    Default::default(),
);
```

`SDIO` 中断处理命令/响应，`DMA2_CH6` 负责数据块搬运完成后的通知，两者都要在 `bind_interrupts!` 里注册。

##

`StorageDevice::new_sd_card` 会执行完整初始化序列（CMD0 → CMD8 → ACMD41 → CMD2 → CMD3）。卡没插好或者刚上电时会失败，所以项目里用循环重试，失败时屏幕提示插卡：

```rust
let mut cmd_block = CmdBlock::new();

let storage = loop {
    match StorageDevice::new_sd_card(&mut sdmmc, &mut cmd_block, mhz(24)).await {
        Ok(storage) => break storage,
        Err(_) => {
            warn!("sd card init failed");
            if let Some(screen) = screen.as_mut() {
                screen.show_error("SD CARD", "Insert FAT card");
            }
            Timer::after_millis(1000).await;
        }
    }
};
```

识别成功后，`storage` 就是一个可随机读写的块设备。下一步是给它套上文件系统。

最近更新: 2026/8/4 15:32

贡献者: sunsi

[下一页

第二幕：FAT32 文件系统挂载](/study/embedding-dev/sdio/%E7%AC%AC%E4%BA%8C%E5%B9%95-FAT32%E6%96%87%E4%BB%B6%E7%B3%BB%E7%BB%9F.html)
