---
title: 第二幕：数据推送与播放控制
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/embedding-dev/vs1053/%E7%AC%AC%E4%BA%8C%E5%B9%95-%E6%95%B0%E6%8D%AE%E6%8E%A8%E9%80%81%E4%B8%8E%E6%92%AD%E6%94%BE%E6%8E%A7%E5%88%B6.html
published_at: '2026-05-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 初始化之后，SCI 管控制、SDI 管数据。这一幕实现从打开 WAV 文件到流式播放的完整逻辑，外加进度计算和 seek。 Vs1053 结构体 注意文件系统控制器直接长在播放器里：打开文件、读数据都通过 vol_mgr，这样
  play 和 process 就能自包含地操作 SD 卡。 打开文件并解析 WAV 头 by...
license: 版权归原作者所有
content_hash: sha256:54f1cd106aae13d6982c8ade01129dad18d50b2f65c9c0069edc2f2a65b86c0a
---

> **原文标题**：第二幕：数据推送与播放控制
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/embedding-dev/vs1053/%E7%AC%AC%E4%BA%8C%E5%B9%95-%E6%95%B0%E6%8D%AE%E6%8E%A8%E9%80%81%E4%B8%8E%E6%92%AD%E6%94%BE%E6%8E%A7%E5%88%B6.html>
> **发布日期**：2026-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/9大约 2 分钟嵌入式开发STM32SPIVS1053

---

初始化之后，SCI 管控制、SDI 管数据。这一幕实现从打开 WAV 文件到流式播放的完整逻辑，外加进度计算和 seek。

##

```rust
pub struct Vs1053<'d, BD, TS>
where
    BD: BlockDevice,
    TS: TimeSource,
{
    spi: Spi<'d, Async, Master>,
    xcs: Output<'d>,
    xdcs: Output<'d>,
    rst: Output<'d>,
    dreq: ExtiInput<'d, Async>,
    volume: u16,

    vol_mgr: Controller<BD, TS>,
    sd_volume: Volume,
    root_dir: Directory,

    current_file: Option<embedded_sdmmc::File>,
    state: PlaybackState,
    byte_rate: u32,     // 字节率，seek 和进度都靠它
    file_offset: u32,
    file_length: u32,
}
```

注意文件系统控制器直接长在播放器里：打开文件、读数据都通过 `vol_mgr`，这样 `play` 和 `process` 就能自包含地操作 SD 卡。

##

```rust
pub async fn play(&mut self, filename: &str) -> Result<(), spi::Error> {
    self.stop()?;

    let file = self.vol_mgr
        .open_file_in_dir(
            &mut self.sd_volume,
            &self.root_dir,
            filename,
            embedded_sdmmc::Mode::ReadOnly,
        )
        .await
        .map_err(|_| spi::Error::ModeFault)?;

    self.file_length = file.length();
    self.file_offset = 0;
    self.byte_rate = 0;
    self.current_file = Some(file);
    self.state = PlaybackState::Playing;

    // 读前 64 字节，从 WAV 头提取 byte_rate（第 28~31 字节，小端）
    let mut header = [0u8; 64];
    if let Some(f) = &mut self.current_file {
        if let Ok(bytes_read) = self.vol_mgr.read(&self.sd_volume, f, &mut header).await
            && bytes_read >= 44
        {
            self.byte_rate = u32::from_le_bytes(header[28..32].try_into().unwrap());
        }
        let _ = f.seek_from_start(0);
    }
    Ok(())
}
```

`byte_rate = sample_rate × channels × bits_per_sample / 8`，48 kHz 双声道 16 bit 就是 192000 字节/秒。它是进度条和 seek 换算的核心。

##

每次读 512 字节，再按最多 32 字节切成小块发送，块间等 DREQ：

```rust
pub async fn send_data(&mut self, mut data: &[u8]) -> Result<(), spi::Error> {
    const MAX_SIZE: usize = 32;
    while !data.is_empty() {
        self.wait_freq().await;
        let chunk = if data.len() > MAX_SIZE {
            &data[..MAX_SIZE]
        } else {
            data
        };
        self.xdcs.set_low();
        self.spi.write(chunk).await?;
        self.xdcs.set_high();
        data = &data[chunk.len()..];
    }
    Ok(())
}
```

主循环每轮调用一次 `process()`，读一块、推一块：

```rust
pub async fn process(&mut self) -> Result<(), spi::Error> {
    if self.state != PlaybackState::Playing {
        return Ok(());
    }

    let mut buf = [0u8; 512];
    let read = if let Some(file) = &mut self.current_file {
        Some(self.vol_mgr.read(&self.sd_volume, file, &mut buf).await)
    } else {
        None
    };

    match read {
        Some(Ok(0)) | None => {
            self.stop()?;                 // EOF
        }
        Some(Ok(bytes_read)) => {
            self.send_data(&buf[..bytes_read]).await?;
            self.file_offset = self.file_offset.saturating_add(bytes_read as u32);
        }
        Some(Err(_)) => {
            error!("SD Card Error!");
            self.stop()?;
        }
    }
    Ok(())
}
```

流式读取意味着内存里永远只有 512 字节，整首歌不占 SRAM。

##

```rust
pub enum PlaybackState { Stopped, Playing, Paused }
```

```
Stopped ──play()──▶ Playing ──pause()──▶ Paused
   ▲                  │                     │
   └──stop()◀─────────┘   continue_play()───┘
```

`stop()` 不只是关文件，还会向 VS1053 发送 2048 字节全零数据，把解码器 FIFO 清空，防止残留音频串到下一首：

```rust
async fn flush_buffer(&mut self) -> Result<(), spi::Error> {
    let end_fill = [0u8; 32];
    for _ in 0..(2048 / 32) {
        self.send_data(&end_fill).await?;
    }
    Ok(())
}
```

##

进度用 `file_offset` 和 `byte_rate` 算：

```rust
pub fn progress(&self) -> Option<PlaybackProgress> {
    if self.byte_rate == 0 || self.file_length <= WAV_HEADER_BYTES {
        return None;
    }
    let data_length = self.file_length - WAV_HEADER_BYTES;
    let data_offset = self.file_offset.saturating_sub(WAV_HEADER_BYTES).min(data_length);
    let elapsed_seconds = data_offset / self.byte_rate;
    let total_seconds = data_length / self.byte_rate;
    let percent = ((u64::from(data_offset) * 100) / u64::from(data_length)).min(100) as u8;
    Some(PlaybackProgress { elapsed_seconds, total_seconds, percent })
}
```

seek 则反着来：目标秒数 × byte_rate + 44 字节文件头，就是文件偏移：

```rust
pub async fn seek_seconds(&mut self, total_seconds: u32) -> Result<(), spi::Error> {
    let data_length = self.file_length - WAV_HEADER_BYTES;
    let max_seconds = data_length / self.byte_rate;
    let total_seconds = total_seconds.min(max_seconds);

    let offset = WAV_HEADER_BYTES + total_seconds * self.byte_rate;
    let _ = file.seek_from_start(offset);
    self.file_offset = offset.min(self.file_length);
    self.flush_buffer().await?;   // 跳转后清 FIFO，避免旧数据混音
    Ok(())
}
```

这套进度/seek 机制是后面“手摇转盘跳进度”的地基：转盘角度累加被换算成秒数，再调用 `seek_seconds`。

最近更新: 2026/8/4 15:32

贡献者: sunsi

[上一页

第一幕：硬件初始化与SCI命令](/study/embedding-dev/vs1053/%E7%AC%AC%E4%B8%80%E5%B9%95-%E7%A1%AC%E4%BB%B6%E5%88%9D%E5%A7%8B%E5%8C%96%E4%B8%8ESCI%E5%91%BD%E4%BB%A4.html)
