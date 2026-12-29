---
title: Android底部简约风格对话框
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/IT/Nowork/dialog
published_at: '2021-06-19'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- Android
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:1f9becfc7801e9b758e24cd6b7f64ada28004a3f61426c6625019eaf2a94d1f5
---

> **原文标题**：Android底部简约风格对话框
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/IT/Nowork/dialog>
> **发布日期**：2021-06-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在开发的过程中，纠结于对话框的制作，各种博客上 Android 对话框的制作教程很多，在此记录下自己制作对话框详细的过程。

在安卓开发中，软件整体 UI 是否赏心悦目决定了用户对这个软件的评价，而对话框是用弹出的控件提醒用户操作的工具，说是 APP 的面子也不过分
我曾经在很多简约风格软件中看见过圆角的底部对话框，便感觉到了这种风格的美丽。便一直想实现它，便在网上翻找教程，但大多都是多了些复杂，而且描述并不清晰，对于我这种小白，更多带来的是头疼，经过查找资料，终于清晰了实现这种对话框的方法。
对话框可以选择 `Dialog` 或者 v7 包里的 `Alertdialog` ，使用方法和效果都差不太多
建议使用 Dialog，比起 v7 包的那一大堆东西，我更喜欢 `Dialog`
这里将要用到的文件有

- a.java : 一个 Activity
- bottomdialog.xml : 对话框的布局文件
- translate_dialog_in.xml : 对话框进入动画
- translate_dialog_out.xml : 对话框关闭动画

首先要设置对话框样式，找到项目中 value 文件夹里的 `style.xml` 并在其中添加如下代码

```xml
<style name="BottomDialog" parent="@android:style/Theme.Dialog">
```

在 res 中添加 anim 文件夹，用来存放动画
在文件夹中添加 translate_dialog_in.xml 和 translate_dialog_out.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
```

```xml
<?xml version="1.0" encoding="utf-8"?>
```

接下来按照你自己的需要制作底部对话框布局
我的是这样的

```xml
<?xml version="1.0" encoding="utf-8"?>
```

以下是成品

![image](./images/01.webp)

[Android](/tags/Android/)
