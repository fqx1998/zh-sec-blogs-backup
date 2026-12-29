---
title: Frida逆向实战-Live2dViewerEx破解
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/CTF/Reverse/Live2dviewerexKill
published_at: '2024-11-24'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- 汇编
- Re
- frida
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:b06a3f29df2acd7d3e934b72b38442e4b825bea46a6cb160568ea25a1b86c50d
---

> **原文标题**：Frida逆向实战-Live2dViewerEx破解
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/CTF/Reverse/Live2dviewerexKill>
> **发布日期**：2024-11-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Live2dViewerEx，是一个安卓 Live2D 动态壁纸软件，这篇文章记录了对它的破解过程

Live2dViewerEx 是一个老牌软件了，相当于 PC 端的 WallpaperEngine，还移植了 Steam 的创意工坊，安卓 5.1 时代我就用他当手机壁纸软件（谁能拒绝在桌面养一直萌娘呢）。我在中学生时代曾尝试过破解这个软件（无限点数，创意工坊的 kawaii 模型不就可以随便下了吗），但最后以失败告终（当时只会看 Java 层，改了几个类只能修改表层点数，真正的点数并没有办法修改）。如今逆向技术有成重新回过头来分析乐趣无穷。

![桌面](./images/01.webp)

## 软件框架

Live2dViewerEx 并不是原生应用，他核心由 Unity 编写，再与 Java 层通信渲染 UI 界面，软件逆向的核心是安卓 Unity 逆向。

## 逆向工具

Frida，Ida64，Il2CppDumper，Jadx-gui

## Java 层分析

通过 Java 层字符串索引，和 OnClick 函数调用堆栈，锁定到 UnityMessenger 类。这个类是处理 Unity 和 Java 层的消息传递的，
`onReceive` 类接收了字符串通过 base64 解密转化为 JSON 对象

```java
Java.perform(function () {
```

尝试 hook 并修改消息内容，和以前效果一样，只是安卓端 UI 界面改变，下载模型点数任然按受限。
Java 层的 Jadx 逆向数据虽然只是前端显示，但我们可以借此分析消息协议。
如：消息号 1006 为同步点数的消息，消息号 1093 为看广告增加的点数消息

## So 层符号恢复

`libil2cpp.so` 里是 Unity 代码的主逻辑，ida 直接分析缺失符号信息，assets 里的 `global-metadata.dat` 含有字符串和符号信息。
用 Il2CppDumper 可以生成符号导入脚本和 C# 的类信息。
IDA 使用运行符号导入脚本，等待重新分析完成即可，时间有点长，这个时候可以看看 Il2CppDumper 生成的 DLL 文件。用 dnspy 打开 Assembly-CSharp.dll 看看，这里只有类结构和空的函数头，函数主体并不在内，但是我们可以借此看到函数偏移和类的结构信息。搜索 UnityMessenger，发现一个 `onReceive`  函数，还有一个 `SendUnityMessage` 函数，感觉很可疑。Java 层的 `onReceive` 收到来自 Unity 的消息来渲染前端，那么发送这个信息的一定是一个 Send。

## Frida 分析 Unity 消息系统

等等 ida 分析完成进行 hook`UnityMessenger_SendUnityMessage'。

```js
var mInterval = setInterval(function () {
```

hook 到的消息正是 Java 层分析时 `onReceive` 接收到的消息，可以判断 Unity 消息由此函数发送。
交叉索引这个函数可以得到很多调用，那到底是那个调用发送点数消息呢，借助 Java 层分析可知消息号 1006 是同步增加的点数消息，我们在 hook 里打印 `SendUnityMessage` 函数调用堆栈，再找到消息号 1006 下的调用堆栈就可以知道 1006 同步点数消息从哪个地方被发送。

```js
var mInterval = setInterval(function () {
```

frida 打印如下消息

```bash
Send2 arg2:
```

消息是 json 字符串，其中 `msg` 是消息号 1006， `i` 正是我当前点数 14。
可以锁定点数同步调用地址 `0x1e01950` ,IDA 查看伪代码，核心如下。

```c
v45 = UnityMessage__FPMMBDMKELA(1006);
```

`UnityMessage__FPMMBDMKELA(1006)` 应该是消息号声明，后面一段直到发送消息为止都是构建消息内容的调用，我们只要分析这几行代码就行了。
对 `GMAOFAGNCIO__LJGKLPOHDKL(0, v46, v44)` 进行函数的基本礼仪（交叉引用）。查看其中一个引用 `UnityMessageHandler__LAJNIAIBCOK` 时代码如下

```c
if ( GMAOFAGNCIO__LJGKLPOHDKL(0, v7, a3) < a2 * a1 )
```

在消息接收处理函数里居然有对这行返回值大小的判断，可以大胆猜测这是 Java 传递的消耗点数的消息。
为了验证这一点，我们 hook 这里就好了

```js
var mInterval = setInterval(function () {
```

hook 在 frida 控制台返回 0xe，这正是我当前的点数，写个代码修改返回值。

```js
var mInterval = setInterval(function () {
```

打开软件查看点数真变成 10000 了，而且在创新工坊，15 点数的模型下载也没有问题。大喜过望，修改成功了！！！
`GMAOFAGNCIO__LJGKLPOHDKL` 就是软件返回点数数据的函数。

## 修改程序

因为一开始的目的就是奔着破解软件去的，hook 后还没结束，应该修改代码。
查看 `GMAOFAGNCIO__LJGKLPOHDKL` 的 arm 汇编。
ARM 架构返回值通常会存储在 R0 寄存器。
`GMAOFAGNCIO__LJGKLPOHDKL` 最后跳转到 `UnityEngine.Mathf$$Max_10639724` 函数，交叉引用后感觉并不是很重要的函数。直接修改函数汇编代码，让返回值改变。

```asm
il2cpp:00A2596C                 MOV             R1, #0x400
il2cpp:00A25970                 MOV             R0, #0x400
il2cpp:00A25974                 BX              LR
```

如此修改即可返回 1024 个点数。Apply Patch 后覆盖原本的 lib。

## 破解签名验证

修改了 lib 安装完成发现软件打开就闪退。经过 Hook 发现闪退位置还是在 Java 层的 `SendUnityMessage` , 仔细查看有下面的可疑代码。

```java
case 1007:
```

分析函数是 APk 签名验证的，哈哈，那我就安装原来没修改的软件，然后 Hook 签名数据，再修改 Smali，伪装一个正确的签名。
定位 Smali 代码，并修改数据如下。

```smali
invoke-static {v0}, Lcom/pavostudio/exlib/util/AppUtil;->getSignature(Landroid/content/Context;)Ljava/lang/String;
```

到此重新签名软件，安装，软件正常打开，没有闪退。
打开软件测试，不管怎么下载模型，点数都被锁定为 1024，软件破解成功，美滋滋。

## 总结

熟练掌握 Frida 后分析软件真是事半功倍，逆向乐趣无穷。
想要 Live2dViewerEx 破解版的朋友可以在评论区留下邮箱，哈哈哈哈。

[汇编](/tags/%E6%B1%87%E7%BC%96/)
 [Re](/tags/Re/)
 [frida](/tags/frida/)
