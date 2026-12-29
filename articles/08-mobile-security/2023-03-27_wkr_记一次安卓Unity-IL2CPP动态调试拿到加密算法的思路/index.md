---
title: 记一次安卓Unity-IL2CPP动态调试拿到加密算法的思路
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/884.html
published_at: '2023-03-27'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- IL2CPP
- Unity
summary: 前言 今天逛游戏广告的时候发现了一个除了广告和充值功能都是单机的挂机类游戏。其数据自然是走的Unity那套的PlayerPrefs，去看看SP里面包名开头的那个xml的内容，因为PlayerPrefs在安卓下的表现是包名.v2.playerprefs.xml，官方说明在这。
  可以尝试解一下，…
license: 版权归原作者所有
content_hash: sha256:8e8b237b23b332f170403e5e824758b24cb8115103613b4425bb89a0b935802b
---

> **原文标题**：记一次安卓Unity-IL2CPP动态调试拿到加密算法的思路
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/884.html>
> **发布日期**：2023-03-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

今天逛游戏广告的时候发现了一个除了广告和充值功能都是单机的挂机类游戏。其数据自然是走的`Unity`那套的`PlayerPrefs`，去看看SP里面包名开头的那个xml的内容，因为`PlayerPrefs`在安卓下的表现是`包名.v2.playerprefs.xml`，[官方说明在这](https://docs.unity3d.com/2020.3/Documentation/ScriptReference/PlayerPrefs.html)。

![file](./images/01.webp)

可以尝试解一下，如果一点明文都没有的话就肯定是加密的，如果有一点点字符串啥的那可能是protobuf的，当然也有可能直接存明文的。这里解了下是加密的，那么就尝试找找加密方式或者能直接绕过的方法呗。

## 探索

其`lib`目录内容如下：

![file](./images/02.webp)

有个`libil2cpp.so`，那么只要不是开发者闲着没事干打包着玩，基本上可以确定是`IL2CPP`方案打包的`Unity`游戏。

再看看`assets/bin/Data/Managed`目录的内容：

![file](./images/03.webp)

果然没有`Assembly-CSarp.dll`，那么确实是`IL2CPP`打包了。

ida看了下`libil2cpp.so`，没带符号表，属于是正常情况。

![file](./images/04.webp)

静态分析的话有个方案是[Il2CppDumper](https://github.com/Perfare/Il2CppDumper)，不过今天咱们要用动态调试去做，所以用另一个方案：[frida-il2cpp-bridge](https://github.com/vfsfitvnm/frida-il2cpp-bridge)+[Il2CppHookScripts](https://github.com/axhlzy/Il2CppHookScripts)。

## 环境

首先自然是adb连上真机，然后真机上`frida-server`也开起来。

![file](./images/05.webp)

然后把`Il2CppHookScripts`给编译一下，直接`npm install`就行，因为有声明`"prepare": "npm run build"`，所以`install`环节会直接给`build`一遍，不需要再手动`npm run build`和`npm run watch`。我这边因为考虑到环境问题，直接在docker里面编译了。

不过因为我这会的时候这个项目还在重构，所以编译时需要改一下`agent/API`目录的大小写，不然有报错。

![报错了的编译](./images/06.webp)

![修好的编译](./images/07.webp)

> 其实不用编译也行，因为仓库里面就有编译好的（作者给的ReadMe让手动编译，很奇怪）

然后就直接按作者给的方法，`frida -U -f com.esigame.coalmininginc -l ./Il2CppHookScripts/Il2cppHook/_Ufunc.js`去`spawn`上来呗，然后发现花屏了。

![file](./images/08.webp)

不确定具体问题是在`Unity`、`frida`、`frida-il2cpp-bridge`、`Il2CppHookScripts`其中的哪个上面，那就先启动游戏然后`frida -U -F -l ./Il2CppHookScripts/Il2cppHook/_Ufunc.js`去`attach`吧。

![file](./images/09.webp)

尝试`HookPlayerPrefs()`一下，结果发现没识别到`Unity`版本，报了个`il2cpp: couldn't determine the Unity version, please specify it manually`。

![file](./images/10.webp)

查了下是`frida-il2cpp-bridge`那边的报错，于是根据[couldn't determine the Unity version](https://github.com/vfsfitvnm/frida-il2cpp-bridge/issues/149)里面给的方案加了段代码在`Il2CppHookScripts`的`agent/index.ts`里面。

顺带跟开发者反馈了下这么个情况，具体见[有指定 Unity 版本的方法吗？](https://github.com/axhlzy/Il2CppHookScripts/issues/22)，所以现在可以直接改`fixMoreVerison`函数里面的版本来指定版本（不过感觉有点暴力，后续看看能不能提个pr改成更优雅的实现。

![file](./images/11.webp)

不过这个`HookPlayerPrefs`函数默认只打印寄存器不打印堆栈，所以要`HookPlayerPrefs(true)`。

![file](./images/12.webp)

看看`0x797400`这个位置在IDA里面是啥。

![file](./images/13.webp)

发现是`0x7971C8`的函数，那`showAsm('0x7971C8')`看看函数名是啥。

![file](./images/14.webp)

好像没认出来，不确定是啥情况，不过这个数据是`TimerInfo`的，不太重要，看看`ShopInfo`的堆栈吧。

![file](./images/15.webp)

所以去看看`0xa4e580`这个位置的函数入口是啥。

![file](./images/16.webp)

是`0xA4E504`，再`showAsm`看看。

![file](./images/17.webp)

可以看到是`Assembly-CSharp.DataStatic`下的`AutoSave`函数，那么看名字已经很明显了，就是个定时自动保存用的。

然后上下看了下其他几个数据的调用堆栈，就是下面那四个`Save`函数（至于为啥地址都和实际`BL`的地方差一行，应该是Hook时候解析堆栈实现上的锅）。所以尝试看看其中一个，比如说还是上面那个`ShopInfo`，那应该就是去看`0x680688`。

![file](./images/18.webp)

发现没识别出来有啥函数，可以尝试`Il2Cpp.trace().assemblies(Il2Cpp.Domain.tryAssembly("Assembly-CSharp")).and().methods(Il2Cpp.Domain.tryAssembly("Assembly-CSharp").image.tryClass("ShopModel").tryMethod("Save")).start().attach()`跟一下内部调用链。（`.start()`是我刚给`frida-il2cpp-bridge`pr的一个方法，用来指定起始函数以过滤输出结果，所以可能需要大家自行编译一下，见[add filter start methods to Tracer](https://github.com/vfsfitvnm/frida-il2cpp-bridge/pull/271)）

![file](./images/19.webp)

因为内部调用堆栈比较长，截图贴不下，我粘贴出来：

```
il2cpp: 0x00680688 ┌─ShopModel.Save
il2cpp: 0x008f71f0 │ ┌─PlayerPrefsHelper.SetData
il2cpp: 0x008f726c │ │ ┌─PlayerPrefsHelper.SerializeObject
il2cpp: 0x00721a28 │ │ │ ┌─LitJson.JsonMapper.ToJson
il2cpp: 0x00bcc2fc │ │ │ │ ┌─LitJson.JsonWriter.Reset
il2cpp: 0x006061b4 │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcc2fc │ │ │ │ └─LitJson.JsonWriter.Reset
il2cpp: 0x0073de88 │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073acc0 │ │ │ │ │ ┌─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x0073acc0 │ │ │ │ │ └─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x00bcccd8 │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcccd8 │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bccdc0 │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc3dc │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc3dc │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccb00 │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteArrayStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bccb00 │ │ │ │ │ │ └─LitJson.JsonWriter.WriteArrayStart
il2cpp: 0x0073de88 │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ └─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x0073de88 │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073de88 │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ └─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x0073de88 │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073de88 │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ └─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x0073de88 │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073de88 │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ └─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x0073de88 │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcca10 │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteArrayEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcca10 │ │ │ │ │ │ └─LitJson.JsonWriter.WriteArrayEnd
il2cpp: 0x0073de88 │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccb00 │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteArrayStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bccb00 │ │ │ │ │ │ └─LitJson.JsonWriter.WriteArrayStart
il2cpp: 0x0073de88 │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ └─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x0073de88 │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073de88 │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ └─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x0073de88 │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073de88 │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x0073acc0 │ │ │ │ │ │ │ └─LitJson.JsonMapper.AddTypeProperties
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ ┌─LitJson.WriterContext..ctor
il2cpp: 0x006061b4 │ │ │ │ │ │ │ │ └─LitJson.WriterContext..ctor
il2cpp: 0x00bcccd8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectStart
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bccbe8 │ │ │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x0073de88 │ │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcca10 │ │ │ │ │ │ ┌─LitJson.JsonWriter.WriteArrayEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcca10 │ │ │ │ │ │ └─LitJson.JsonWriter.WriteArrayEnd
il2cpp: 0x0073de88 │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc6c0 │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc3dc │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc3dc │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccdc0 │ │ │ │ │ ┌─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x00bcbbec │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbf80 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutString
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcbf80 │ │ │ │ │ │ └─LitJson.JsonWriter.PutString
il2cpp: 0x00bccdc0 │ │ │ │ │ └─LitJson.JsonWriter.WritePropertyName
il2cpp: 0x0073de88 │ │ │ │ │ ┌─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc3dc │ │ │ │ │ │ ┌─LitJson.JsonWriter.Write
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bcc3dc │ │ │ │ │ │ └─LitJson.JsonWriter.Write
il2cpp: 0x0073de88 │ │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bccbe8 │ │ │ │ │ ┌─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x00bcbbec │ │ │ │ │ │ ┌─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbbec │ │ │ │ │ │ └─LitJson.JsonWriter.DoValidation
il2cpp: 0x00bcbef0 │ │ │ │ │ │ ┌─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbef0 │ │ │ │ │ │ └─LitJson.JsonWriter.PutNewline
il2cpp: 0x00bcbe54 │ │ │ │ │ │ ┌─LitJson.JsonWriter.Put
il2cpp: 0x00bcbe54 │ │ │ │ │ │ └─LitJson.JsonWriter.Put
il2cpp: 0x00bccbe8 │ │ │ │ │ └─LitJson.JsonWriter.WriteObjectEnd
il2cpp: 0x0073de88 │ │ │ │ └─LitJson.JsonMapper.WriteValue
il2cpp: 0x00bcc290 │ │ │ │ ┌─LitJson.JsonWriter.ToString
il2cpp: 0x00bcc290 │ │ │ │ └─LitJson.JsonWriter.ToString
il2cpp: 0x00721a28 │ │ │ └─LitJson.JsonMapper.ToJson
il2cpp: 0x008f726c │ │ └─PlayerPrefsHelper.SerializeObject
il2cpp: 0x008f72d0 │ │ ┌─PlayerPrefsHelper.RijndaelEncrypt
il2cpp: 0x008f72d0 │ │ └─PlayerPrefsHelper.RijndaelEncrypt
il2cpp: 0x008f71f0 │ └─PlayerPrefsHelper.SetData
il2cpp: 0x00680688 └─ShopModel.Save
```

可以很明显地发现最后调用了`PlayerPrefsHelper.RijndaelEncrypt`这个方法，这名字写得这么明显了，铁加密没跑了，还是微软特色的`Rijndael`算法。

所以去`showAsm('0x008f72d0')`看看这个方法吧。

![file](./images/20.webp)

正好两个参数，一个数据一个密钥，那么直接`Il2Cpp.trace().methods(Il2Cpp.Domain.tryAssembly("Assembly-CSharp").image.tryClass("PlayerPrefsHelper").tryMethod("RijndaelEncrypt")).and().attach("detailed")`看一下输入输出咯。

![file](./images/21.webp)

所以密钥就是`dovixxxxxxxxxxxxxxxxxxxxxxxxxxxx`，尝试在线解密一下数据看看具体模式啥的，发现就是默认的。

![file](./images/22.webp)

尝试加密回去，发现结尾不对，猜测是`padding`的问题，于是改成`pkcs7`，成功复原加密情况。

![file](./images/23.webp)

然后这不就看见了个叫`hasNoAds`的字段了嘛，看字面意思是开通了去广告的增值功能咯。

所以现在可以尝试覆写一个`hasNoAds`为`true`的加密数据，不过由于这个游戏有定时保存，所以`frida`里面改`PlayerPrefs`可能不太靠谱，我这里直接关掉游戏改安卓的`xml`文件。

![file](./images/24.webp)

![file](./images/25.webp)

成功变成无广告模式，但是不太直观，再改个数值吧。

![file](./images/26.webp)

成功拿下。

---

The End
