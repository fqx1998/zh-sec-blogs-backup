---
title: 正向写了点 Android 之后回头看逆向：三层项目骨架与踩坑整理
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/android-dev-to-reverse-notes
published_at: '2026-05-21'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 出完新生赛安卓题之后顺手系统摸了一遍 Android 正向开发：用一句话立住 Manifest / XML / Java / R / Gradle 的三层骨架，再对照逆向和 CrackMe 视角把正向构建与反编译链路彻底打通
license: 版权归原作者所有
content_hash: sha256:55140496ec537621af4dd578ed60297688da3d1b8413813ba5710845d9911e35
---

> **原文标题**：正向写了点 Android 之后回头看逆向：三层项目骨架与踩坑整理
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/android-dev-to-reverse-notes>
> **发布日期**：2026-05-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

>_📂 知识库目录树 (46)▸

>_KNOWLEDGE

展开/收起

[📚全部知识库索引46](/posts)

🚩CTF 安全笔记41

🌱入门历程9

[Python 入门与 C 对比小记](/posts/from-c-to-python-first-reverse-scripts "Python 学习：和 C 对比领悟到的一点小看法和这周的进度")[IDA 刷题入门与迷宫踩坑](/posts/ida-beginner-pitfalls-and-maze-extraction "这周刷了几道入门逆向题，顺便被 IDA 插件和迷宫折腾麻了")[安卓初见、Base64、TEA 与 RC4 动调](/posts/reverse-toolbox-upx-base64-rc4-android "这周开了不少新地图：安卓初见、UPX、Base64、TEA 倒灌和 RC4 动态调试")[去符号函数识别与数独逆向](/posts/stripped-binary-function-recognition "遇到一道去符号的题被震撼到了：靠代码骨架盲认常见函数，外加一道数独逆向")[手动 Patch、E8 偏移与 IDA 快捷键](/posts/ida-patching-e8-offset-and-shortcuts "被一道难度 1 的题按着摩擦了一整周：小端序、手动 Patch 机器码和我的 IDA 快捷键表")[ISCTF 复盘：PyInstaller 与 ESP 脱壳](/posts/isctf-pyinstaller-and-esp-unpacking "打完 ISCTF 坐牢一周的小复盘：PyInstaller 解包和 ESP 定律脱壳初体验")[输入缓冲区、大整数与 Z3 入门](/posts/z3-solver-and-input-buffer-notes "寒假第一周小记：getchar 输入缓冲区、大整数转十六进制和 Z3 求解器入门")[初识栈帧、SMC 与多线程逆向](/posts/week8-stack-frame-smc-and-cpp-reverse "开始刷攻防世界难度 2 了：初识栈帧、第一次 C++ 逆向、静态拆 SMC 和多线程消元")[8086 汇编起步与 secret-galaxy](/posts/week9-8086-asm-start-and-secret-galaxy "正式开始啃 8086 汇编基础，外加 secret-galaxy-300 和三道每日杂项")

🎯逆向体系13

[王爽《汇编语言》内存形状与主线](/posts/wangshuang-asm-memory-shape-and-core "先把内存的形状立起来：王爽《汇编语言》整书主线与底层速查笔记")[王爽汇编（一）：内存、段与栈](/posts/wangshuang-asm-part1-memory-segments-stack "王爽《汇编语言》笔记（一）：总线、分段内存形状、栈与多段程序")[王爽汇编（二）：寻址、调用与标志位](/posts/wangshuang-asm-part2-addressing-jmp-call-flags "王爽《汇编语言》笔记（二）：灵活寻址、转移原理、CALL/RET 与标志寄存器")[王爽汇编（三）：中断、端口与定址表](/posts/wangshuang-asm-part3-interrupts-ports-bios "王爽《汇编语言》笔记（三）：中断向量表、端口 CMOS、外中断与直接定址表")[学完汇编重看调试器与断点策略](/posts/relearning-debugger-after-assembly "学完了汇编，觉得得重新认识一下调试器：寄存器、常用指令与三类断点怎么选")[SMC、脱壳修 IAT 与反调试绕过](/posts/reverse-smc-unpack-iat-antidebug "逆向进阶整理（上）：SMC 自修改代码、脱壳修 IAT 与常规反调试绕过")[SEH、Shellcode 与 VM 骨架初探](/posts/reverse-seh-shellcode-and-vm-intro "逆向进阶整理（下）：SEH 异常隐藏控制流、Shellcode 与 VM 保护骨架")[VM 虚拟机保护逆向进阶](/posts/vm-protection-reverse-deep-dive "VM 虚拟机保护逆向进阶：手写极简栈 VM、Handler 混淆与追踪分析思路")[Android 正向开发与逆向视角](/posts/android-dev-to-reverse-notes "正向写了点 Android 之后回头看逆向：三层项目骨架与踩坑整理")[C++ 反汇编笔记（上）](/posts/cpp-assembly-data-types-and-memory "C++ 反汇编笔记（上）：数据类型、启动函数、流程控制与栈帧")[C++ 反汇编（中）：数组、结构体与 x64](/posts/cpp-assembly-scope-arrays-structs-x64 "C++ 反汇编笔记（中）：变量作用域、数组寻址、结构体对齐与 x64 调用约定")[C++ 反汇编（下）：对象与虚表](/posts/cpp-assembly-oop-this-vtable "C++ 反汇编笔记（下）：对象内存布局、this 指针、构造析构与虚表")

🛠️逆向实践1

[NW.js 整合包卡密验证分析](/posts/nwjs-key-vault-verification-analysis "一次真实的逆向排查：Princess Synergy 整合包卡密验证层的启动链溯源")

🔐密码学5

[密码算法逆向识别总纲](/posts/crypto-algorithm-recognition-guide "逆向里的密码算法识别总纲：先认轮廓，再抓魔改")[AES 与 DES：分组密码原理与逆向识别](/posts/aes-des "AES 与 DES：分组密码原理与逆向识别")[RC4 / ARC4 算法原理与逆向拆解](/posts/rc4 "RC4 / ARC4 算法原理与逆向拆解")[SM4 国密分组算法整理与逆向定位](/posts/sm4 "SM4 国密分组算法整理与逆向定位")[TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别](/posts/tea-family "TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别")

🌐Web 与杂项4

[日志指纹与 SSRF 流量分析实战](/posts/week8-forensics-logs-and-ssrf-pcap "寒假每日杂项与流量分析记：Apache 浏览器指纹、Brainfuck、图片修复和 SSRF 时间盲注")[Web 安全（上）：协议与信息收集](/posts/web-security-protocols-and-recon "Web 安全入门笔记（上）：HTTP/HTTPS 协议、基础靶场技巧与信息收集")[Web 安全（下）：SQL 注入与靶场复盘](/posts/web-security-sqli-and-xway-wp "Web 安全入门笔记（下）：SQL 注入核心原理、无回显思维与 XWAY 靶场复盘")[Wireshark 与 TCP/HTTP 抓包拆解](/posts/wireshark-tcp-http-packet-analysis "Wireshark 抓包实战拆解：从 DNS 解析到 TCP 握手、HTTP 响应与四次挥手")

🤖AI 安全1

[玩酒馆摸到的 AI 安全与协议逆向](/posts/llm-security-from-sillytavern "玩 AI 酒馆顺手摸到的安全边界：LLM 三大漏洞、生成参数与协议逆向")

🏆比赛与刷题 WP3

[4.15 特长班赛 CTF Writeup](/posts/wp-2026-04-special-class-ctf "4.15 校内特长班赛 WP 复盘：逆向回老家、双网关路由分流与 Misc 杂项")[初夏五道逆向实战 WP](/posts/wp-2026-06-five-reverse-challenges "初夏五道逆向实战 WP：ez_tea、de_Shell、brainfrick、v.AppImage 与 ezaim")[长城杯 2026 RE 题解](/posts/wp-2026-12-ccb-ciscn-prelim-reverse "2026 长城杯初赛 Reverse 题解：七道逆向与一扇差点推开的迷宫门")

✍️招新与命题官解4

[ZYPC×ADCTF 新生赛 RE & Mobile](/posts/wp-2026-freshman-reverse-mobile "ZYPC × ADCTF 2026 新生赛 Reverse & Mobile 官解与原理讲解")[ZYPC×ADCTF 新生赛 Misc & 音频](/posts/wp-2026-freshman-misc-audio "ZYPC × ADCTF 2026 新生赛 Misc 与音频隐写官解与格式讲解")[ZYPC-SEC 2026 一面官解](/posts/wp-2026-09-lab-first-interview "ZYPC-SEC 2026 招新「一面」完整官解与知识点讲解")[ZYPC-SEC 2026 二面官解](/posts/wp-2026-10-lab-second-interview "ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解")

📚附录与速查2

[逆向速查：机器码与 ASCII 表](/posts/appendix-reverse-cheatsheet-ascii-opcodes "逆向常用速查表：x86 机器码、文件魔数、脚本随手记与完整 ASCII 表")[汇编一页速查卡](/posts/appendix-8086-x86-assembly-quickref "8086 / x86 汇编一页速查卡：公式、寄存器、条件跳转与中断端口")

🛠️开发与折腾5

⚡建站与工程1

[从零重造「千里山中」：一次推倒重来的建站、逆向与骨骼精修实录](/posts/building-senrizan-blog "从零重造「千里山中」：一次推倒重来的建站、逆向与骨骼精修实录")

🎧AI 音频翻唱2

[让喜多郁代开口唱歌：MSST、RVC 与 GPT-SoVITS 音频工作流折腾记](/posts/msst-rvc-gpt-sovits-audio-pipeline "让喜多郁代开口唱歌：MSST、RVC 与 GPT-SoVITS 音频工作流折腾记")[把 56.5GB 翻唱工作室搬上云端：Colab GPU 踩坑、波形破案与跨代 PK Seed-VC 实录](/posts/colab-cloud-rvc-msst-seedvc-debugging "把 56.5GB 翻唱工作室搬上云端：Colab GPU 踩坑、波形破案与跨代 PK Seed-VC 实录")

✨AI Agent & Bot1

[养一只会看气氛的「强化版喜多郁代」：我的 QQ AI Bot 半年架构演进记](/posts/qq-ai-bot-kita-evolution "养一只会看气氛的「强化版喜多郁代」：我的 QQ AI Bot 半年架构演进记")

🔧系统与驱动排障1

[合盖醒来锁死 60Hz ？九日控制变量法精彩追凶，应用层 1Hz 绝杀内核驱动 !](/posts/windows-60hz-sleep-lock-debugging "合盖醒来锁死 60Hz ？九日控制变量法精彩追凶，应用层 1Hz 绝杀内核驱动 !")

>_📑 本篇目录 (8)▸

- [一、先认清一个 Android 项目的三层核心骨架](#一先认清一个-android-项目的三层核心骨架)
- [1. AndroidManifest.xml：应用的“身份证”与启动入口](#1-androidmanifestxml应用的身份证与启动入口)
- [2. activity_main.xml：应用的“脸”](#2-activity_mainxml应用的脸)
- [3. MainActivity.java：应用的“大脑”](#3-mainactivityjava应用的大脑)
- [4. R.java：连接界面和代码的资源目录表](#4-rjava连接界面和代码的资源目录表)
- [二、界面布局与基本交互怎么写顺手](#二界面布局与基本交互怎么写顺手)
- [三、从正向回到逆向：为什么正向和逆向其实是同一张图？](#三从正向回到逆向为什么正向和逆向其实是同一张图)
- [四、构建打包与新手避坑清单](#四构建打包与新手避坑清单)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🎯逆向体系](/posts?cat=ctf%2Freverse)

CTF 安全笔记 / 逆向体系·2026-05-21·约 8 分钟阅读

出完新生赛安卓题之后顺手系统摸了一遍 Android 正向开发：用一句话立住 Manifest / XML / Java / R / Gradle 的三层骨架，再对照逆向和 CrackMe 视角把正向构建与反编译链路彻底打通

[#Reverse](/posts?tag=Reverse)[#Android](/posts?tag=Android)

之前一直只拿着 Jadx 从外面硬拆别人的 APK，出完上个月的新生赛安卓题之后觉得光会拆还不够透彻，干脆自己装上 Android Studio 正向写了个入门小 App 走了一整遍构建流程

如果只用一句话把 Android 开发的整体骨架先立在最前面，其实就是：

> **`AndroidManifest.xml` 负责告诉系统怎么启动，`XML` 负责画界面，`Java/Kotlin` 负责写逻辑，`R.java` 充当中间资源索引表，`Gradle` 负责把它们全部打包成 APK**

正向写过一遍之后再回头看逆向，整张地图一下变得特别亮堂

---

## 一、先认清一个 Android 项目的三层核心骨架

刚打开 Android Studio 很容易被满屏目录劝退，其实先盯死下面四个角色就够了：

### 1. `AndroidManifest.xml`：应用的“身份证”与启动入口

它既不画界面也不写逻辑，专门用来向系统登记基本信息：包名、图标、主题、注册了哪些 `Activity` 页面、需要申请哪些权限（联网/文件/相机等），以及**最关键的桌面启动入口**：

```xml
<intent-filter>
    <action android:name="android.intent.action.MAIN" />
    <category android:name="android.intent.category.LAUNCHER" />
</intent-filter>
```

挂着 `MAIN` + `LAUNCHER` 的那个 `Activity`，就是用户点桌面图标后弹出来的第一屏——所以无论正向开发还是拿到陌生 APK 做逆向，**第一步永远先看 Manifest 锁入口**

### 2. `activity_main.xml`：应用的“脸”

路径通常在 `app/src/main/res/layout/activity_main.xml`，本质就是拿 XML 摆积木，描述按钮、输入框、图片、卡片的位置和样子：

```xml
<Button
    android:id="@+id/btn_check"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="检查" />
```

其中 `android:id="@+id/btn_check"` 相当于给控件起名字，后面的 Java 代码才能按名字把它拎出来

### 3. `MainActivity.java`：应用的“大脑”

路径在 `app/src/main/java/<包名>/MainActivity.java`，专门管交互和业务逻辑：

```java
Button btnCheck = findViewById(R.id.btn_check);
btnCheck.setOnClickListener(v -> {
    Toast.makeText(this, "你点击了按钮", Toast.LENGTH_SHORT).show();
});
```

两条最核心的胶水语句：

- `findViewById(R.id.btn_check)`：按 ID 把 XML 里画出来的按钮抓到手
- `setOnClickListener`：给按钮绑点击回调，用户一按就跑里面的校验逻辑

### 4. `R.java`：连接界面和代码的资源目录表

XML 里写的布局、图片、字符串、控件 ID 都会被构建系统自动汇总进 `R` 类（比如 `R.id.input_flag`），不需要手改；一旦资源文件名写非法或者改完没 Sync，`R.id.xxx` 就会大片报红

---

## 二、界面布局与基本交互怎么写顺手

入门阶段别一上来搞复杂动画，先做到**看得清、点得到、错了知道哪里错**：

- **布局选择**：
  - `LinearLayout` 按 `vertical`（竖排）或 `horizontal`（横排）顺着摆控件，新手最直观
  - `ConstraintLayout` 靠上下左右约束定位，页面复杂后更灵活
- **更好用的 Material 控件**：
  - `MaterialCardView`：用 `app:cardCornerRadius="12dp"` 和 `app:cardElevation="4dp"` 把输入区、结果区分块包成卡片，层次立刻清楚
  - `TextInputLayout` + `TextInputEditText`：比裸 `EditText` 舒服很多，校验失败时直接 `textInputLayout.setError("Flag 不正确")`，错误提示贴在输入框底下比光弹个 `Toast` 直观多了
- **交互与输入清洗**：
  - 用 `Toast.makeText(...).show()` 做短提示，用 `view.setVisibility(View.VISIBLE / View.GONE)` 控制结果图或进度条显隐
  - 别盲信用户输入，拿文本前先顺手 `.trim()` 去首尾空格、判个 `isEmpty()`，避免多敲个空格误判失败

---

## 三、从正向回到逆向：为什么正向和逆向其实是同一张图？

如果自己写 CrackMe，千万别在代码里直接写 `if (userInput.equals("flag{real_flag}"))`——APK 扔进 Jadx 全局一搜 `flag{` 直接就白给了，哪怕只是入门练手，也至少先把明文做一层 XOR 或编码藏进 `byte[] CIPHER_TEXT`

当然，XOR/Base64 挡不住真正的逆向（看 Java、看 smali、动调、Frida Hook 改返回值都能过），但自己写完再亲手拿 Jadx 反编译自己打包的 APK，才真正体会到**正向开发和逆向分析走的是完全对称的同一条路径**：

| 环节 | 正向开发（写 App） | 逆向分析（拆 APK） |
| --- | --- | --- |
| **找入口** | 在 `AndroidManifest.xml` 配 `MAIN`/`LAUNCHER` | 打开 APK 第一步翻 Manifest 找入口 Activity |
| **找界面** | 写 `activity_main.xml` 给控件起 `@+id/xxx` | 看 `onCreate` 里的 `setContentView` 定位布局 |
| **找绑定** | 用 `findViewById(R.id.xxx)` 拿控件对象 | 顺着 `findViewById` 找到输入框和按钮变量 |
| **找核心** | 在 `setOnClickListener` 里写校验算法 | 直奔按钮回调里拆字符串、字节数组与加密函数 |

学会正向之后，逆向时就不再是没头苍蝇在包里乱翻了，直接顺着生命周期一路摸到核心校验点

---

## 四、构建打包与新手避坑清单

- **分清 `Gradle` 和 `apktool`**：
  - **`Gradle`** 是正向构建管家，管下依赖、编 Java/Kotlin、处理资源、出 `.dex` 并打包签名成 APK；改完 `build.gradle`、依赖或图片资源一定要点一下 **Sync**
  - **`apktool`** 是逆向重打包工具，负责解包资源、反编译出 `smali`、修改后回编译，不能直接当正向编译链用
- **五条实踩避坑提醒**：
  1. **`res/` 下资源命名极度严格**：只允许**小写字母、数字、下划线**（像 `Success Icon.png`、`成功图片.png`、`my-icon.png` 全会直接导致编译报错！）
  2. **Java 文件首行 `package` 必须和目录及 Manifest 严格一致**，不然找不到类或 Activity 注册失败
  3. **XML 里改了控件 `id`，Java 里的 `R.id.xxx` 记得同步改**
  4. **文字“消失”先查颜色**：浅色/深色主题下很容易撞色，排查时先临时指定 `#000000` 确认是不是颜色吞字
  5. **SDK 和 Gradle 版本别盲目追最新**：稳定跑通（比如 API 34 稳定组合）比追最新版本号省心一百倍，真机跑不起来先查 USB 调试授权和设备 `online` 状态

[← PREV · 同目录上一篇

VM 虚拟机保护逆向进阶](/posts/vm-protection-reverse-deep-dive)[同目录下一篇 · NEXT →

C++ 反汇编笔记（上）](/posts/cpp-assembly-data-types-and-memory)

## >_RELATED NOTES

[招新与命题官解09-18

ZYPC×ADCTF 新生赛 RE & Mobile

#Reverse#Android](/posts/wp-2026-freshman-reverse-mobile "ZYPC × ADCTF 2026 新生赛 Reverse & Mobile 官解与原理讲解")[比赛与刷题 WP06-01

初夏五道逆向实战 WP

#Reverse#Android](/posts/wp-2026-06-five-reverse-challenges "初夏五道逆向实战 WP：ez_tea、de_Shell、brainfrick、v.AppImage 与 ezaim")[入门历程11-18

安卓初见、Base64、TEA 与 RC4 动调

#Reverse#Android](/posts/reverse-toolbox-upx-base64-rc4-android "这周开了不少新地图：安卓初见、UPX、Base64、TEA 倒灌和 RC4 动态调试")

## >_COMMENTS
