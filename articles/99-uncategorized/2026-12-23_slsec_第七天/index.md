---
title: 第七天
author: slsec
blog_name: SLsec 实验室
blog_url: https://slsec.top/
source_url: https://slsec.top/freshman/c-in-one-week/day-7.html
published_at: '2026-12-23'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 走完前面六天，你的 Brainfuck 虚拟机 v1.0 其实已经全部完成了。今天不加新语法，我们做三件事：回头看清整台机器的全貌、用一组测试程序把各种正常与异常情况都跑一遍、再聊聊出错了怎么查和下一步可以怎么玩。 七天全景回顾
  合起来的完整数据流是这样的： Brainfuck VM v1.0 整体流程 整个核心代码加...
license: 版权归原作者所有
content_hash: sha256:dd80f844267d113a090ab7289543161111aa72a38627a9f443184e0fe862b9a9
---

> **原文标题**：第七天
> **作者 / 博客**：slsec（[SLsec 实验室](https://slsec.top/)）
> **原文链接**：<https://slsec.top/freshman/c-in-one-week/day-7.html>
> **发布日期**：2026-12-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[SLsec 实验室](https://github.com/PDSU-SLsec)2026/12/23大约 5 分钟新生焚决C语言

---

走完前面六天，你的 Brainfuck 虚拟机 `v1.0` 其实已经全部完成了。今天不加新语法，我们做三件事：**回头看清整台机器的全貌、用一组测试程序把各种正常与异常情况都跑一遍、再聊聊出错了怎么查和下一步可以怎么玩**。

##

| 天数 | 版本 | 做了什么 | 顺手学到的 C 内容 |
| --- | --- | --- | --- |
| Day 1 | `v0.1` | 搭环境、写 `Makefile`、建目录 | 编译运行、头文件与多文件工程结构 |
| Day 2 | `v0.2` | 定义 `BrainfuckVM` 与 `init_bf_vm` | `#define`、`uint8_t`/`uint16_t`、`struct`/`typedef`、`{0}` 清零 |
| Day 3 | `v0.3` | 实现 `load_program` 载入程序 | 指针、`&`、`->`、`const`、`NULL`、`memcpy`、`strlen`、`fprintf` |
| Day 4 | `v0.4` | 加括号表并实现 `preprocess` | 结构体数组、手搓栈、`switch`、`goto err;` |
| Day 5 | `v0.5` | 8 条指令与 `bf_step` 执行循环 | `bool`、`while`、`getchar()`/`EOF`、三目运算符、`%02x` |
| Day 6 | `v0.6` | 改造 `main.c` 跑 `.bf` 与 `stdin` | `argc`/`argv`、`calloc`/`free`、`fopen`/`fread`/`fclose`、`fgets` |
| Day 7 | `v1.0` | 整合、测试、排查与收尾 | 调试构建（`DEBUG=1`）、测试思维 |

合起来的完整数据流是这样的：

![Brainfuck VM v1.0 整体流程](./images/01.svg)

整个核心代码加起来也就两百多行（`vm.h` + `vm.c` + `main.c`），你现在应该已经能从头到尾读懂每一行在干什么了。

##

只跑通一个 `Hello World!` 还不算真正测完。至少要把**输入、输出、循环、边界保护、错误提示**这几类场景都过一遍。

先把下面几个小文件放到项目根目录，然后逐条运行测试。

###

文件内容：

```
,[.,]
```

逻辑非常简单：先读一个字符；只要不是 `0`（遇到 EOF 时我们的 `bf_step` 会把当前格设成 `0`），就原样输出并再读下一个。

```bash
printf 'KanaDE!' | ./build/brainfuck ./cat.bf
```

预期输出：

```
KanaDE!
```

###

文件内容：

```
,>,[<+>-]++++++[<-------->-]<.
```

它读入两个数字字符（如 `'3'` 和 `'5'`，ASCII 分别是 `51` 和 `53`），先通过 `[<+>-]` 把它们加到 `data_mem[0]`（得到 `104`），再用 `6 * 8 = 48` 减掉多余的一个 `'0'`（得到 `56`，即 `'8'`），最后 `<.` 输出结果。

提示

只支持结果为一位数（`0`～`9`）的组合，因为最后只用 `.` 打印了一个 ASCII 字符。

```bash
printf '35' | ./build/brainfuck ./add.bf
printf '27' | ./build/brainfuck ./add.bf
```

预期依次输出：

```
8
9
```

###

把下面三个测试文件也跑一遍，确认你的虚拟机遇到坏输入时不会“静默胡跑”，而是按预期拦截或告警：

| 测试文件 | 内容 | 执行命令 | 预期输出 |
| --- | --- | --- | --- |
| `bad_bracket.bf` | `+[>[<-]` | `./build/brainfuck ./bad_bracket.bf` | `Illegal bracket pair, check your brainfuck code.` |
| `underflow.bf` | `<` | `./build/brainfuck ./underflow.bf` | `Error: data pointer underflow at IP=0.` |
| `warn.bf` | `abc` | `./build/brainfuck ./warn.bf` | 三条 `Warning: Illegal opcode 0x61/0x62/0x63 at IP=0/1/2` |

##

以后自己改代码或写新程序遇到问题，可以按这张表快速定位：

| 现象 / 报错 | 先查哪里 |
| --- | --- |
| `undefined reference to ...` | 函数在 `vm.h` 声明了，但 `vm.c` 没实现，或者函数名拼错了 |
| `No targets specified and no makefile found` | 终端当前目录不在项目根目录，或文件名不是 `Makefile` |
| `Illegal bracket pair...` | 程序里的 `[` 和 `]` 数量或顺序不配对 |
| `Error: data pointer underflow/overflow` | 程序把 `DP` 移出了 `0 ~ 32767` 的范围 |
| 跑带英文注释的 `.bf` 刷屏 `Warning: Illegal opcode` | 当前实现会把非空白非指令字符告警，这是预期行为 |
| 输出乱码或什么都没打出来 | 先确认 `add`/`cat` 等测试里 `.` 对应的格子数值是不是可打印 ASCII 码 |

###

Day 1 的 `Makefile` 里早就埋了一个彩蛋开关：

```bash
make re DEBUG=1
```

它会把优化选项从 `-O2` 切回 `-g -O0`（保留调试符号、关闭编译器优化）。如果你装了 `gdb`，就可以用 `gdb ./build/brainfuck` 打断点在 `bf_step` 上，一步一步盯着 `vm->IP`、`vm->DP` 和 `vm->data_mem[vm->DP]` 怎么变化——这比对着代码干瞪眼快得多。

##

如果你想在现有项目上再往前走一步，这里有几个现成的小方向可以挑着玩：

1. **把 `main.c` 的报错补齐全**：给 `fopen` 失败加上 `perror(argv[1])`；检查文件是否超过 `VM_CODE_MEM_SIZE`（32 KB）并在超限时明确报错，而不是静默截断。
2. **给跳转表提速**：现在 `bf_step` 遇到 `[` 和 `]` 时要遍历 `bracket_mem` 查找；试着把它改成按指令下标直接索引的 `O(1)` 跳转表。
3. **支持注释**：在 `bf_step` 的 `default:` 分支里静默忽略非指令字符，去网上找一份带详细注释的复杂 `.bf` 程序（比如分形图、99 乘法表）跑跑看。
4. **给虚拟机加单步跟踪模式**：比如传 `-d` 参数时，每执行一条指令就往 `stderr` 打印 `IP`、`DP`、`opcode` 和当前格的值，相当于自己写了一个迷你调试器。

##

回头看序章，我们本来就没打算让你“七天精通 C 语言”。但你现在确实做到了几件很实在的事：

- 从零搭出了一个多文件 C 工程，并能用 `make` 编译调试。
- 亲手写出了一台约两百行、能真正跑 `.bf` 文件的哈佛架构虚拟机。
- 把变量、分支、循环、数组、结构体、栈、指针、动态内存和文件读写都在真实代码里过了一遍。

以后看到新的 C 项目，别怕代码长——拆开来看，它们也不过就是由这一块块小积木拼起来的。

---

彩蛋

正经课程到这里就结束了。如果你已经学完，想见识一下 C 语言里那些让人血压升高的奇葩写法，可以点进 [Extra：猎奇抽象狗屎代码](/freshman/c-in-one-week/extra.html) 乐一乐——**看完记得别往自己项目里抄**。

最近更新: 2026/12/23 14:23

贡献者: kanaDE

[上一页

第六天](/freshman/c-in-one-week/day-6.html)[下一页

Extra：猎奇抽象狗屎代码](/freshman/c-in-one-week/extra.html)
