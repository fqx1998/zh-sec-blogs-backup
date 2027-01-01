---
title: github安卓加固项目分享
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/04/01/github%E5%AE%89%E5%8D%93%E5%8A%A0%E5%9B%BA%E9%A1%B9%E7%9B%AE%E5%88%86%E4%BA%AB
published_at: '2025-03-31'
archived_at: '2027-01-01'
category: 08-mobile-security
tags: []
summary: 链接Release v1.12.2 · luoyesiqiu/dpt-shell 很有意思的项目 我就试了fart可以成功 使用方法1java -jar dpt.jar -f 3.apk 效果 使用后 脱壳frida-dexdump
  小黑盒失败 dumpdex失败
license: 版权归原作者所有
content_hash: sha256:e0ecdc44bea767138d8c312f0295d86fd47d91889ecfeb2caece884a6c1aeea0
---

> **原文标题**：github安卓加固项目分享
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/04/01/github%E5%AE%89%E5%8D%93%E5%8A%A0%E5%9B%BA%E9%A1%B9%E7%9B%AE%E5%88%86%E4%BA%AB>
> **发布日期**：2025-03-31 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-04-012025-04-01

# 链接

[Release v1.12.2 · luoyesiqiu/dpt-shell](https://github.com/luoyesiqiu/dpt-shell/releases/tag/v1.12.2)

很有意思的项目 我就试了fart可以成功

# 使用方法

```
java -jar dpt.jar -f 3.apk
```

# 效果

![image-20250401002756653](./images/01.webp)

使用后

![image-20250401003030145](./images/02.webp)

![image-20250401003115693](./images/03.webp)

# 脱壳

## frida-dexdump

![image-20250401004117772](./images/04.webp)

## 小黑盒

失败

![image-20250401005156512](./images/05.webp)

## dumpdex

失败
