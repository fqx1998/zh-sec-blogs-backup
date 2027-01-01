---
title: 一次真实的逆向排查：Princess Synergy 整合包卡密验证层的启动链溯源
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/nwjs-key-vault-verification-analysis
published_at: '2026-04-27'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 一次从“误以为是外层 MTool 壳”到靠“单开 PS.exe 仍弹验证”关键反证、最终揪出 NW.js 根插件 JsScript190Set.js 前 30 行注入联网校验层的真实静态排查记录
license: 版权归原作者所有
content_hash: sha256:902b8dbfbf908aa5e4cf530174dd0b25866175019d2d19cdcb2eb194aaca8bc3
---

> **原文标题**：一次真实的逆向排查：Princess Synergy 整合包卡密验证层的启动链溯源
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/nwjs-key-vault-verification-analysis>
> **发布日期**：2026-04-27 ｜ **归档日期**：2027-01-02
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

- [一、先摸清整合包最外层的装配链](#一先摸清整合包最外层的装配链)
- [二、关键转折点：单开 PS.exe 怎么还是弹卡密？](#二关键转折点单开-psexe-怎么还是弹卡密)
- [三、拆解根插件前 30 行的 Key Vault 校验流程](#三拆解根插件前-30-行的-key-vault-校验流程)
- [3.1 配置常量与本地缓存状态机](#31-配置常量与本地缓存状态机)
- [3.2 四路兜底的联网传输层 _send()](#32-四路兜底的联网传输层-_send)
- [3.3 全屏 DOM 遮罩拦截 _build()](#33-全屏-dom-遮罩拦截-_build)
- [四、一键静态取证脚本](#四一键静态取证脚本)
- [五、从安全分析视角回头看](#五从安全分析视角回头看)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🎯逆向体系](/posts?cat=ctf%2Freverse)/[🛠️逆向实践](/posts?cat=ctf%2Freverse%2Fpractice)

CTF 安全笔记 / 逆向体系 / 逆向实践·2026-04-27·约 9 分钟阅读

一次从“误以为是外层 MTool 壳”到靠“单开 PS.exe 仍弹验证”关键反证、最终揪出 NW.js 根插件 JsScript190Set.js 前 30 行注入联网校验层的真实静态排查记录

[#Writeup](/posts?tag=Writeup)[#Reverse](/posts?tag=Reverse)[#Web](/posts?tag=Web)

前段时间帮自己研究一个 RPG Maker / NW.js 小游戏汉化整合包（`Princess Synergy`）里莫名其妙弹出来的第三方“卡密验证”窗口，意外走完了一整套特别标准的**真实世界启动链逆向排查**

最有意思的地方不在于验证算法有多难，而在于**第一轮直觉差点把我带偏到外层 `MTool` 工具链上**，直到一个很朴素的对照实验——“不走批处理，单独双击 `PS.exe` 照样弹卡密”——才让我瞬间掉头，揪出了真正藏在根游戏插件最前 30 行的第三方注入层

---

## 一、先摸清整合包最外层的装配链

第一轮静态排查先看分发者给的启动批处理 `与工具一同启动.bat`，很快发现这根本不是一个“只启动游戏”的干净目录，而是一整条第三方挂载链：

- `与工具一同启动.bat` 第 18 行调用 `Tool\loaders\inject.exe` 把 `Tool\loaders\mzHook32.dll` 注入到 `PS.exe`
- 第 19 行紧接着拉起 `Tool\MTool.exe`
- `Tool/package.json` 把这套外壳标识为 `MToolClient`，`Tool/serverURI` 指向本地 `127.0.0.1:11799`
- `Tool/www/rawres/LangTL.json` 里直接能搜到一堆支持者卡密文案：`applySupportsKey`、`pleaseInputSupportsKey`、`supportExpired`、`cantUseThisKey`
- `Tool/www/loader.bin.*` 里还藏着 `HelloMtool`、`hiMtool`、`trsdev.mtool.app`、`cntrs.mtool.app:1300`

顺手拿哈希验了一下 `Tool/MTool.exe` 的真身，发现它压根不是自己编译的原生 C++ 启动器，而就是**改了名字的同目录 `nw.exe`（NW.js 运行时）**，两个文件 SHA-256 一字不差：

```
MTool.exe SHA256: d48ae12a7b8bea18ec76770f08c2d0098b4d036bc2ba905526c1705e291f6827
nw.exe    SHA256: d48ae12a7b8bea18ec76770f08c2d0098b4d036bc2ba905526c1705e291f6827
```

换句话说，外层 `Tool/` 确实打包了一整套基于 NW.js 二次封装的 `MTool` 生态

---

## 二、关键转折点：单开 `PS.exe` 怎么还是弹卡密？

如果到这里就急着下结论“卡密验证是 `MTool` 搞的”，那就彻底翻车了

做逆向最怕只看表面假设——我顺手做了个最小控制变量实验：**彻底绕开批处理和 `Tool/` 目录，直接双击根目录的 `PS.exe`**

结果屏幕一闪，卡密验证界面照弹不误！

这一现象瞬间推翻了第一轮猜想：外层工具链虽然存在，但**此刻真正拦住启动流程的拦截点绝对不在 `Tool/` 里，而在 `PS.exe` 自己加载的根目录游戏资源里**

立刻把火力切回根目录的 `www/`：

1. `PS.exe` 本身是标准 NW.js 启动器，启动后会加载根 `www/index.html`
2. 根 `www/index.html` 尾部已经被改过，多插了一段会在根目录落地论坛标记文件的脚本
3. 查看 RPG Maker 插件清单 `www/js/plugins.js`，确认 `JsScript190Set` 处于 `status: true` 启用状态
4. 点开 `www/js/plugins/JsScript190Set.js` 一看，彻底破案了：
   - **第 1 ~ 30 行**：一整段压缩混淆过的自执行校验器（`Powered by Key Vault`）
   - **第 31 行往后**：才是原本干干净净的 RPG Maker / Live2D 正常插件正文！

原来整合包作者为了防止别人删掉 `Tool` 单独开游戏，直接把一段独立的第三方联网校验器**“借壳前插”**进了游戏原本必加载的 Live2D 根插件头部

---

## 三、拆解根插件前 30 行的 `Key Vault` 校验流程

把 `JsScript190Set.js` 头部这 30 行摊开理顺，整套验证逻辑其实非常清晰：

### 3.1 配置常量与本地缓存状态机

- `_a = 'https://keqing.us.ci/api/verify'`：联网校验接口
- `_b = '_runtime.dat'`：本地许可缓存文件
- `_d = '__kv_rt'`：浏览器侧 `localStorage` 键名
- `_e = 30`：默认许可有效期 30 天

启动时先跑本地状态流：

- `_ld()` 读取 `_runtime.dat` 或 `localStorage['__kv_rt']` 并解码
- `_vl()` 检查缓存是否存在、是否过期、时间戳是否合法——**只要 `_vl()` 返回真，脚本直接 `return` 放行，根本不构造遮罩**
- 校验通过后由 `_sv()` 把到期时间、key 哈希和当前时间戳写回缓存

### 3.2 四路兜底的联网传输层 `_send()`

为了让卡密校验在各种稀奇古怪的 Windows 环境下尽可能连上接口，脚本同时写了四条传输回退路径：

1. Node.js 原生 `https.request`
2. 直接拉起系统 `curl.exe`
3. 调用 `powershell.exe` + `Invoke-WebRequest`
4. 浏览器侧 `XMLHttpRequest`

只要四条路里有一条拿到合法 JSON 就继续，全部失败就循环重试最长 60 秒，超时就弹出写死的提示文案：`"你的网络环境无法校验，请私信 up 主来帮你解决"`

### 3.3 全屏 DOM 遮罩拦截 `_build()`

本地无有效缓存时，`_build()` 在页面最顶层插入一个全屏遮罩 `kv-block-overlay`（标题“卡密验证”，输入框占位符 `KV-XXXXX-XXXXX-XXXXX-XXXXX`），根据接口返回展示 `invalid_key`、`key_used`、`key_expired`、`key_revoked` 等错误提示

---

## 四、一键静态取证脚本

为了把整条证据链固化下来，写了一段纯只读的 Python 取证脚本，一次性核对 `MTool` 外壳哈希和根插件头部注入痕迹：

```python
from pathlib import Path
from hashlib import sha256

game = Path("./Princess_Synergy")
tool = game / "Tool"
root_plugins = game / "www" / "js"
target_plugin = root_plugins / "plugins" / "JsScript190Set.js"

def sha256_file(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()

def hit_lines(path: Path, needles):
    text = path.read_text(encoding="utf-8", errors="ignore")
    return [
        (idx, line.strip())
        for idx, line in enumerate(text.splitlines(), 1)
        if any(n in line for n in needles)
    ]

print("[1] 外层启动链")
for idx, line in hit_lines(game / "与工具一同启动.bat", ["inject.exe", "mzHook32.dll", "MTool.exe"]):
    print(f"{idx}: {line}")

print("\n[2] MTool 运行时身份")
mtool, nw = tool / "MTool.exe", tool / "nw.exe"
print("same hash:", sha256_file(mtool) == sha256_file(nw))

print("\n[3] 根插件启用状态")
for idx, line in hit_lines(root_plugins / "plugins.js", ["JsScript190Set"]):
    print(f"{idx}: {line}")

print("\n[4] 根插件前 30 行 Key Vault 注入痕迹")
head = target_plugin.read_text(encoding="utf-8", errors="ignore").splitlines()[:30]
markers = ["keqing.us.ci", "_runtime.dat", "__kv_rt", "curl.exe", "Invoke-WebRequest", "卡密验证", "Key Vault"]
for idx, line in enumerate(head, 1):
    if any(m in line for m in markers):
        print(f"{idx}: {line.strip()}")
```

---

## 五、从安全分析视角回头看

这次排查让我对“客户端纯前端保护”的边界有了极其直观的认识：

1. **找准真拦截点靠的是控制变量，不是盲猜**：如果不是顺手试了“单开 `PS.exe`”，很可能在 `Tool/MTool` 和 `mzHook32.dll` 里白白浪费一下午
2. **客户端纯明文 JS 注入几乎没有防护深度**：整段 `Key Vault` 自执行校验器既没有做资源加密解耦，也没有对核心脚本做完整性签名校验，只是孤零零地贴在 `JsScript190Set.js` 最前面——一旦定位到入口函数，第一行直接提前 `return;` 整套遮罩就瞬间成了摆设（顺便也提醒自己：以后如果给应用做鉴权，关键业务和状态校验绝对不能只留在客户端一层遮罩上）

[← PREV

C++ 反汇编（下）：对象与虚表](/posts/cpp-assembly-oop-this-vtable)[NEXT →

密码算法逆向识别总纲](/posts/crypto-algorithm-recognition-guide)

## >_RELATED NOTES

[招新与命题官解09-21

ZYPC-SEC 2026 一面官解

#Writeup#Reverse](/posts/wp-2026-09-lab-first-interview "ZYPC-SEC 2026 招新「一面」完整官解与知识点讲解")[比赛与刷题 WP12-30

长城杯 2026 RE 题解

#Writeup#Reverse](/posts/wp-2026-12-ccb-ciscn-prelim-reverse "2026 长城杯初赛 Reverse 题解：七道逆向与一扇差点推开的迷宫门")[招新与命题官解10-18

ZYPC-SEC 2026 二面官解

#Writeup#Reverse](/posts/wp-2026-10-lab-second-interview "ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解")

## >_COMMENTS
