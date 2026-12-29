---
title: rust_socks 流量转发
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2025/07/rust-socks
published_at: '2025-07-10'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: 在分享网络时，某些代理客户端限制了只能暴露在 127.0.0.1 (设置为 0.0.0.0 也不行，大概率是bug) 于是就有了下面这个 rust 流量转发程序，程序利用 tokio （优秀的异步运行时框架），将本地（localhost）
  7890 暴露到 （0.0.0.0） 7891，方便外部畅享网络
license: 版权归原作者所有
content_hash: sha256:bd73c9cfe92e43cd5276e92381107f21027bbd31d1d9d1c92ae02f5685100580
---

> **原文标题**：rust_socks 流量转发
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2025/07/rust-socks>
> **发布日期**：2025-07-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

July 10, 2025

4 min read

在分享网络时，某些代理客户端限制了只能暴露在 `127.0.0.1` (设置为 `0.0.0.0` 也不行，大概率是bug)

于是就有了下面这个 rust 流量转发程序，程序利用 tokio （优秀的异步运行时框架），将本地（localhost） 7890 暴露到 （0.0.0.0） 7891，方便外部畅享网络

```
// Cargo.toml 中添加：
// [dependencies]
// tokio = { version = "1", features = ["full"] }
// anyhow = "1.0"

use anyhow::Result;
use tokio::{
    io,
    net::{TcpListener, TcpStream},
};

#[tokio::main]
async fn main() -> Result<()> {
    // 在所有接口上监听 7891，转发到本地 7890
    let listener = TcpListener::bind("0.0.0.0:7891").await?;
    println!("Forwarding 0.0.0.0:7891 → 127.0.0.1:7890");

    loop {
        let (mut inbound, _) = listener.accept().await?;
        tokio::spawn(async move {
            if let Err(e) = tunnel(&mut inbound).await {
                eprintln!("转发出错: {}", e);
            }
        });
    }
}

async fn tunnel(inbound: &mut TcpStream) -> Result<()> {
    // 连接本地 SOCKS5 服务
    let mut outbound = TcpStream::connect("127.0.0.1:7890").await?;
    // 使用 copy_bidirectional 协调双向流量和优雅关闭
    io::copy_bidirectional(inbound, &mut outbound).await?;
    Ok(())
}
```

使用方法

1. 确保 Cargo.toml 中已添加以下内容：

```toml
[dependencies]
tokio = { version = "1", features = ["full"] }
anyhow = "1.0"
```

2. 将上面代码保存到 src/main.rs。
3. 运行：

```bash
cargo run --release
```

4. 此时外部连接到 `0.0.0.0:7891` 的流量会被转发到本地 `127.0.0.1:7890` 的 SOCKS5 服务器。
