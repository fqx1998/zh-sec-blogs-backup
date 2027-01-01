---
title: Untitled vacation
author: blog
blog_name: y11han's icu
blog_url: https://blog.y11han.top/
source_url: https://blog.y11han.top/notes/139
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 81-essays-life
tags:
- 博客
- 技术
- 分享
- 个人
- 安全
- 运维
- Linux
- Arch
- Android
- 搞机
- 哲学
- 原神
summary: '无比繁忙的假期，处处都发生非预期或突发状况。 我的计划队列要么被阻塞要么被直接丢弃。 生活已经炸了，但我必须自己处理这些 panic 😇。 #![no_std] assert_eq!(life_is_shit(), false);
  #[panic_handler] fn panic(_'
license: 版权归原作者所有
content_hash: sha256:651b925d8a7c6534be24ebd8e90d398036b081c437aa0fd5e8589fbb8d9f7052
---

> **原文标题**：Untitled vacation
> **作者 / 博客**：blog（[y11han's icu](https://blog.y11han.top/)）
> **原文链接**：<https://blog.y11han.top/notes/139>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

无比繁忙的假期，处处都发生非预期或突发状况。

我的计划队列要么被阻塞要么被直接丢弃。

生活已经炸了，但我必须自己处理这些 panic 😇。

RUST

```
#![no_std]

assert_eq!(life_is_shit(), false);

#[panic_handler]
fn panic(_: &PanicInfo) -> ! {
    loop {}
}
```

![](./images/01.webp)

![](./images/02.webp)

![](./images/03.webp)
