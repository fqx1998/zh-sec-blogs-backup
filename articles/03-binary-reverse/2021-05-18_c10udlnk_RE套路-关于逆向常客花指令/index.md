---
title: RE套路 - 关于逆向常客花指令
author: c10udlnk
blog_name: c10udlnk' Blog
blog_url: https://c10udlnk.top/
source_url: https://c10udlnk.top/p/reSkillsOn-ALLaboutJunkCode
published_at: '2021-05-18'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- Reverse
- u5eful
summary: RE套路 - 关于逆向常客花指令
license: 版权归原作者所有
content_hash: sha256:1adf278f417876dd9b11cf2efa484eaf50fd5118fd891292c2bc73071022f10a
---

> **原文标题**：RE套路 - 关于逆向常客花指令
> **作者 / 博客**：c10udlnk（[c10udlnk' Blog](https://c10udlnk.top/)）
> **原文链接**：<https://c10udlnk.top/p/reSkillsOn-ALLaboutJunkCode>
> **发布日期**：2021-05-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

此文用来整理和分析做题过程中所遇到的那些花指令，必然持续更新。

关于花指令的介绍见：[花指令 · 逆向工程入门指南](https://wizardforcel.gitbooks.io/re-for-beginners/content/Part-III/Chapter-50.html)，这里只总结例子啦~

# call $+5模式

## [2021 ISCC] 擂台题-ZCM

![](./images/01.webp)

```
...:00815023 038 E8 00 00 00 00          call    $+5
...:00815028 03C 55                      push    ebp
...:00815029 040 8B EC                   mov     ebp, esp
...:0081502B                             db      36h
...:0081502B 040 36 83 45 04 0A          add     dword ptr [ebp+4], 0Ah
...:00815030 040 5D                      pop     ebp
...:00815031 03C C3                      retn
```

这一段可以完全等同于等同长度字节的nop，但是却能干扰IDA的反编译器。

首先我们知道：

```
call addr ;将返回地址（即call的下一条指令首地址）压入栈中，等同于：push 下一条指令的首地址; mov ip,addr
ret ;将栈顶地址作为返回地址进行跳转，等同于pop ip
```

那么执行完前三条指令（到`0x0081502B`时）栈区分布大概是：

![](./images/02.webp)

在本例中，`ret_addr=0x00815028`，而`add dword ptr [ebp+4], 0Ah`根据栈区分布可以很明显地知道`[ebp+4]就是ret_addr`，所以是`ret_addr+=0x0A`即`ret_addr=0x00815032`。

而`0x00815032`这个返回地址正是`ret`指令的下一条指令，也就是说这一整段`0x00815023-0x00815031`代码是完全无意义的，甚至没有破坏寄存器值，所以可以完全用相同长度的`nop`指令代替。

**[划重点] 去花方法：等同于相同长度的`nop`指令。**

## [2021 CISCN总决赛] junk

![](./images/03.webp)

```
.text:0000000000401641 018 E8 00 00 00 00          call    $+5
.text:0000000000401646 020 48 83 04 24 06          add     [rsp+18h+var_18], 6
.text:000000000040164B 020 C3                      retn
```

由局部变量定义区可知`var_18=-0x18`，那么`0x401646`处的指令可以等同于`add [rsp], 6`，同理可知`call`时栈顶处仅新增了`ret_addr=0x401646`，而这条指令就是将栈顶处的值+6，即将`ret_addr+6=0x40164c`，正好是`retn`指令后的下一条指令，所以`0x401641-0x40164B`这段也可以全部`nop`掉。

**[划重点] 去花方法：等同于相同长度的`nop`指令。**

## [2021 CISCN总决赛] junk

![](./images/04.webp)

```
.text:000000000040166F 018 49 C7 C0 0D 00 00 00    mov     r8, 0Dh
.text:0000000000401676 018 E8 00 00 00 00          call    $+5
.text:000000000040167B 020 41 59                   pop     r9
.text:000000000040167D 018 4D 01 C1                add     r9, r8
.text:0000000000401680 018 41 51                   push    r9
.text:0000000000401682 020 C3                      retn

.text:0000000000401683 48 89 EC                    mov     rsp, rbp
.text:0000000000401686 5D                          pop     rbp
.text:0000000000401687 C3                          retn
```

`pop r9; add r9, r8; push r9`这一段就是把栈顶值（即`ret_addr=0x40167B`）取出来以后自加`0x0D`，结果为`ret_addr=0x401688`，所以在下一步执行`retn`时返回地址设置成了`0x401688`，就会直接跳过下面三条指令跳到`0x401688`处。

这里有破坏寄存器`r8`和`r9`的值，所以patch的时候不能直接`nop`掉，要注意更改寄存器的值（当然如果这两个寄存器后面都没用到的话当我没说x 不过保险起见，建议还是补上最好）。

**[划重点] 去花方法：patch成以下指令，多于字节用`nop`填充。**
