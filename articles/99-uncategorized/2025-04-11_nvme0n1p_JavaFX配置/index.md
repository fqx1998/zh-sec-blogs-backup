---
title: JavaFX配置
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/config-java-fx
published_at: '2025-04-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 技术
summary: 水文而已
license: 版权归原作者所有
content_hash: sha256:90a4d5317860a4dc8e3068df0eb9d831496aec424bc7f1cb1115f01b9876a788
---

> **原文标题**：JavaFX配置
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/config-java-fx>
> **发布日期**：2025-04-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在mac上装的java都是11甚至更高的版本。在运行一些安全工具时，会出现一些问题：

`Error: Could not find or load main class com.summersec.attack.UI.Main`

这是因为Java FX已经被分离出去，需要额外的配置和参数。

#### 下载

[JavaFX - Gluon](https://gluonhq.com/products/javafx/)

Roadmap Release GA Date Latest version Minimum JDK Long Term Support Extended or custom support Details 25 September 2025 early access 22 no 24 March 2025 24 (March 2025) 22 no upon request details 23 September 2024 23.0.2 (January 2025) 21 no upon request details 22 March 2024 22.0.2 (July 2024) 17 no upon request […]

在这里下载Java FX，尽量不要选择最新版本，因为需要用更新的java。我选的是21

下载后随便找个地方解压即可。

然后运行的话，正常操作是

```bash
java --module-path ~/Documents/ctf/javafx-sdk-21.0.6/lib --add-modules javafx.controls,javafx.fxml xxx.jar
```

当然，你也可以选择把他加到.zshrc中：

```javascript
alias jfx="java --module-path ~/Documents/ctf/javafx-sdk-21.0.6/lib --add-modules javafx.controls,javafx.fxml "
```

此时，启动的命令就变成`jfx -jar xxx.jar`了
