---
title: Cracking 逃离鸭科夫
author: taardisaa
blog_name: Taardis’s Blog
blog_url: https://taardisaa.github.io/
source_url: https://taardisaa.github.io/posts/cracking-%E9%80%83%E7%A6%BB%E9%B8%AD%E7%A7%91%E5%A4%AB
published_at: '2026-04-07'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- Binary Analysis
- Patch Verification
- Software Security
- Agentic RL
- Artificial Intelligence
- HPC
- LLM
- Reinforcement Learning
- Security Policy
- Software Supply Chain
summary: 锁血
license: 版权归原作者所有
content_hash: sha256:094c0bd60172f1be68a292ccb1d00a6ca79b7add924c6672bd84480a9e9f4304
---

> **原文标题**：Cracking 逃离鸭科夫
> **作者 / 博客**：taardisaa（[Taardis’s Blog](https://taardisaa.github.io/)）
> **原文链接**：<https://taardisaa.github.io/posts/cracking-%E9%80%83%E7%A6%BB%E9%B8%AD%E7%A7%91%E5%A4%AB>
> **发布日期**：2026-04-07 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted  Apr 7, 2026    Updated  Apr 12, 2026

By  *[Mark Ren](https://twitter.com/ren_hao38292)*

*33 min* read

Cracking 逃离鸭科夫

 Contents

Cracking 逃离鸭科夫

## 锁血

参考教程：https://www.bilibili.com/video/BV1vok1BFE9Z

这篇文章以一个具体案例为切入点，简单梳理游戏逆向中的一些基础概念，并走通一套相对完整的逆向分析与破解流程。

> Disclaimer: 《逃离鸭科夫》是单机游戏，本文内容仅用于学习和研究参考。

先启动 Duckov，然后在主界面使用 Cheat Engine 附加到游戏进程。

在菜单中选择 `Mono -> Activate mono features`。

接着打开 `Mono -> .Net Info`。

弹出的窗口里会显示 .NET 相关的各种信息，从 Images、Classes 到具体的方法。每一个方法都会被映射到当前进程中的实际地址。

[![.Net Info](./images/01.webp)](/../assets/img/posts/duckov/net_info.png)

如上图所示，我们的目标是“锁血”，也就是让敌人无法对玩家单位造成伤害。因此可以先把目标方法锁定为 `Health` 类中的 `Hurt` 方法。由于这个类会被所有单位继承，所以不能简单粗暴地直接 patch；必须加上一层判断逻辑，只在目标是玩家时跳过伤害，而对其他敌方单位仍然保持正常行为。

双击目标方法，打开反汇编视图：

```asm
Health:Hurt - 55                    - push rbp
Health:Hurt+1- 48 8B EC              - mov rbp,rsp
Health:Hurt+4- 48 81 EC 90060000     - sub rsp,00000690 { 1680 }
Health:Hurt+b- 48 89 5D C8           - mov [rbp-38],rbx
Health:Hurt+f- 48 89 75 D0           - mov [rbp-30],rsi
Health:Hurt+13- 48 89 7D D8           - mov [rbp-28],rdi
Health:Hurt+17- 4C 89 65 E0           - mov [rbp-20],r12
Health:Hurt+1b- 4C 89 6D E8           - mov [rbp-18],r13
Health:Hurt+1f- 4C 89 75 F0           - mov [rbp-10],r14
Health:Hurt+23- 4C 89 7D F8           - mov [rbp-08],r15
```

函数起始地址是 `194B2942670`。

记下这个地址后，再用 IDA Pro 附加到进程里看伪代码。毕竟原始反汇编又长又杂，直接硬读体验并不好。

[![attach ida](./images/02.webp)](/../assets/img/posts/duckov/ida_attach.png)

直接跳转到地址 `194B2942670`，然后反编译。

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
```

其中，`if ( *(_BYTE *)(a1 + 125) )` 对应的是 `Health` 类中的字段：

`07d invincible System.Boolean`

`074 isDead System.Boolean`

一旦命中这两个条件，后续就不会再对该单位继续造成伤害。

剩下的逻辑分析起来还是比较费劲，所以这里换用 DnSpy，直接去看 JIT 之前的 IL 层代码。

把 `Escape from Duckov\Duckov_Data\Managed\TeamSoda.Duckov.Core.dll` 直接拖进 DnSpy，然后找到 `Health::Hurt()` (见附录)

看到这里，基本已经接近源码级别的信息了。

重点看这一段：

```
1
2
3
4
```

可以看出，它的判断逻辑是 `this.team == Teams.player`。换句话说，我们只需要读取 `team` 字段并据此做判断就够了。

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
```

枚举默认从 `0` 开始，因此 `Teams::player` 的值就是 `0`。

回到 CE 里继续查字段：

`050 team Teams`

也就是说，这个字段位于 `0x50` 偏移处。

接下来就是写 hook。常见做法有两个：

1. 直接用 CE 写注入脚本。
2. 用 Frida 做动态注入。

Frida那个其实更原始一点，需要自己去allocate memory，自己从头到尾把code injection的pipeline走完。所以我这里直接用CE做了。

### CE Auto Assembler注入

思路很简单：在函数 prologue 之后注入 hook，并加入如下判断：

```
1
2
3
4
```

打开 `Memory Viewer -> Tools -> Auto Assembler`。

这里的目标是做 Code Injection，所以直接使用 Code Injection Template 就行，省事很多。

我这里选择在下面这条指令处注入：

```
1
```

注入最好在第一个basic block，重点在于必须确保此时 `rcx` 仍然指向 `this` 指针。

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
```

## 无限子弹+full auto+no reload+no burst cooling+ignore duration

这里的目标：

1. **无限子弹。**具体而言定义为：在触发fire的时候，子弹数量不会减少。
2. **全自动。**将所有的武器全部换成全自动.
3. **No Burst Cooling.**取消武器的过热冷却。代码里叫“burstCounter”。
4. **Ignore Duration.**武器的耐久度将不会影响武器使用，具体而言是攻击。
5. **No Reload.**没有reload time. Reload在切换新武器的时候还是会有的，因此这里也有点必要。

下面用DnSpy看代码。好处是没啥混淆，因此就能直接跟源码一样看了。

这里搜索ItemAgent_Gun，这个类里面一堆函数。先分析UpdateStates() method:

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
```

还有另一个部分：

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
```

OK我承认是有点乱了。现在直接开始总结：

### Patch 无限子弹

直接 NOP 掉 TransToFire 里的 `this.GunItemSetting.UseABullet()` 调用即可。子弹数永远不减少，`BulletEmpty` 和 `BulletCount <= 0` 这些检查自然不会触发，不需要逐个去堵。

```
1
2
```

JIT里面在：

ItemAgent_Gun:TransToFire+1df6 - 49 BB 90D80B39CD010000 - mov r11,ItemSetting_Gun:UseABullet { (-326416180) } ItemAgent_Gun:TransToFire+1e00 - 41 FF D3 - call r11

### Full Auto

Patch UpdateStates 中 `ready` 分支的 trigger mode 判断，让 `flag` 无条件为 `true`，或者将 `currentTriggerMode` 强制设为 `auto`：

```
1
2
3
4
5
6
```

具体方法是：

```
1
2
3
4
5
6
7
8
```

这里是整个switch-case的开头的dispatcher，是一个jump table:

```
1
2
3
4
5
6
7
8
9
10
```

这个table的每个元素是8字节长（从shl rax, 3看出），然后head在000001CD2FBFD800。

这样的话我们要找的是`case ItemAgent_Gun.GunStates.ready:`，这个值其实是1.

整个表dump出来：

000001CD2FBFCF95 000001CD2FBFD025 000001CD2FBFD128 000001CD2FBFD20F 000001CD2FBFD2A8 000001CD2FBFD340

第二个也就是index=1了。000001CD2FBFD025

ItemAgent_Gun:UpdateStates+145 - 33 C0 - xor eax,eax ItemAgent_Gun:UpdateStates+147 - 48 0FB6 F8 - movzx rdi,al ItemAgent_Gun:UpdateStates+14b - 48 8B CE - mov rcx,rsi ItemAgent_Gun:UpdateStates+14e - 49 BB 0097B72FCD010000 - mov r11,ItemAgent_Gun:get_GunItemSetting { (-326416299) } ItemAgent_Gun:UpdateStates+158 - 41 FF D3 - call r11 ItemAgent_Gun:UpdateStates+15b - 48 8B C8 - mov rcx,rax ItemAgent_Gun:UpdateStates+15e - 83 38 00 - cmp dword ptr [rax],00 { 0 } ItemAgent_Gun:UpdateStates+161 - 48 8D 64 24 00 - lea rsp,[rsp+00] ItemAgent_Gun:UpdateStates+166 - 49 BB 30D8BF2FCD010000 - mov r11,ItemSetting_Gun:get_currentTriggerMode { (-326416299) } ItemAgent_Gun:UpdateStates+170 - 41 FF D3 - call r11 ItemAgent_Gun:UpdateStates+173 - 4C 8B F8 - mov r15,rax ItemAgent_Gun:UpdateStates+176 - 48 8B CE - mov rcx,rsi ItemAgent_Gun:UpdateStates+179 - 48 8D 64 24 00 - lea rsp,[rsp+00] ItemAgent_Gun:UpdateStates+17e - 49 BB B0D9BF2FCD010000 - mov r11,ItemAgent_Gun:get_BulletEmpty { (-326416299) }

和ready的开头部分一致：

```
1
2
3
4
5
6
7
8
```

相关代码应该在这：

```
1
2
3
4
5
6
7
8
```

这里r15d是currentTriggerMode，因此这里面的就是currentTriggerMode==0(auto)的情况。

然后+ED偏移渠道的应该是this.triggerInput，如果是1就让flag=true。（flag现在存在rdi里面）

之后jump到+1f6. +1f6：

ItemAgent_Gun:UpdateStates+1f6 - 85 FF - test edi,edi ItemAgent_Gun:UpdateStates+1f8 - 74 1E - je ItemAgent_Gun:UpdateStates+218 ItemAgent_Gun:UpdateStates+1fa - 0FB6 96 EE000000 - movzx edx,byte ptr [rsi+000000EE] ItemAgent_Gun:UpdateStates+201 - 48 8B CE - mov rcx,rsi ItemAgent_Gun:UpdateStates+204 - 66 90 - nop 2 ItemAgent_Gun:UpdateStates+206 - 49 BB C0340B39CD010000 - mov r11,ItemAgent_Gun:TransToFire { (-326416299) } ItemAgent_Gun:UpdateStates+210 - 41 FF D3 - call r11 ItemAgent_Gun:UpdateStates+213 - E9 54040000 - jmp ItemAgent_Gun:UpdateStates+66c ItemAgent_Gun:UpdateStates+218 - 0FB6 86 28010000 - movzx eax,byte ptr [rsi+00000128]

就是检测flag==1？true的话就进入里面的逻辑，call TransToFire.

所以现在的逻辑可以设计的简单粗暴：将+1a1改成nop：

ItemAgent_Gun:UpdateStates+1a1 - 75 1A - jne ItemAgent_Gun:UpdateStates+1bd

这个是判断currentTriggerMode的，因此改成nop就没有这个的判断了。然后就只剩下`if (this.triggerInput)`，而这个显然是需要保留的。不能在没trigger的情况下也发射。

### No Reload

UpdateStates:

```
1
2
3
4
5
6
```

这个在reloading，也就是entry 5，000001CD2FBFD340

开头：

ItemAgent_Gun:UpdateStates+460 - C6 86 F0000000 00 - mov byte ptr [rsi+000000F0],00 { 0 } ItemAgent_Gun:UpdateStates+467 - F3 0F10 86 1C010000 - movss xmm0,[rsi+0000011C] ItemAgent_Gun:UpdateStates+46f - F3 0F5A C0 - cvtss2sd xmm0,xmm0 ItemAgent_Gun:UpdateStates+473 - F2 0F11 45 D0 - movsd [rbp-30],xmm0 ItemAgent_Gun:UpdateStates+478 - 48 8D 64 24 00 - lea rsp,[rsp+00] ItemAgent_Gun:UpdateStates+47d - 90 - nop ItemAgent_Gun:UpdateStates+47e - 49 BB 8E9338F4CC010000 - mov r11,000001CCF438938E { (73) } ItemAgent_Gun:UpdateStates+488 - 41 FF D3 - call r11 ItemAgent_Gun:UpdateStates+48b - F3 0F5A C8 - cvtss2sd xmm1,xmm0 ItemAgent_Gun:UpdateStates+48f - F2 0F10 45 D0 - movsd xmm0,[rbp-30] ItemAgent_Gun:UpdateStates+494 - F2 0F58 C1 - addsd xmm0,xmm1 ItemAgent_Gun:UpdateStates+498 - F2 0F5A E8 - cvtsd2ss xmm5,xmm0 ItemAgent_Gun:UpdateStates+49c - F3 0F11 AE 1C010000 - movss [rsi+0000011C],xmm5 ItemAgent_Gun:UpdateStates+4a4 - F3 0F10 86 1C010000 - movss xmm0,[rsi+0000011C] ItemAgent_Gun:UpdateStates+4ac - F3 0F5A C0 - cvtss2sd xmm0,xmm0 ItemAgent_Gun:UpdateStates+4b0 - F2 0F11 45 D8 - movsd [rbp-28],xmm0 ItemAgent_Gun:UpdateStates+4b5 - 48 8B CE - mov rcx,rsi ItemAgent_Gun:UpdateStates+4b8 - 48 8D 64 24 00 - lea rsp,[rsp+00] ItemAgent_Gun:UpdateStates+4bd - 90 - nop ItemAgent_Gun:UpdateStates+4be - 49 BB 52D6BF2FCD010000 - mov r11,000001CD2FBFD652 { (73) } ItemAgent_Gun:UpdateStates+4c8 - 41 FF D3 - call r11 ItemAgent_Gun:UpdateStates+4cb - F3 0F5A C8 - cvtss2sd xmm1,xmm0 ItemAgent_Gun:UpdateStates+4cf - F2 0F10 45 D8 - movsd xmm0,[rbp-28] ItemAgent_Gun:UpdateStates+4d4 - 66 0F2F C8 - comisd xmm1,xmm0 ItemAgent_Gun:UpdateStates+4d8 - 0F86 0C000000 - jbe ItemAgent_Gun:UpdateStates+4ea

最后的jbe应该就是判断`if (this.stateTimer < this.ReloadTime)`后的跳转。

这里的patch很简单：jbe改成jmp，强制跳转。直接无视前面的conditional check。

### No Burst Cooling

~~只需要两个 patch。Patch 掉 `burstCounter >= BurstCount` 之后，枪永远不会进入 `shootCooling` 状态，所以那个分支不用管。~~

实测发现不能直接阻止进入 burst cooling。原因：`triggerInput` 的检查只在 `ready` 状态里做。如果枪永远不进入 `shootCooling`，控制流就会卡在 `fire → burstEachShotCooling → fire → ...` 的死循环里，永远回不到 `ready`，松开扳机也停不下来。

正确做法：让枪正常进入 `shootCooling`，但让 `TransToReady()` 无条件执行（跳过 `stateTimer >= burstCoolTime` 的等待），这样枪能瞬间回到 `ready` 重新检查 trigger 状态。

~~UpdateStates（阻止进入 burst cooling）:~~（已停用）

```
1
2
3
4
5
6
7
```

这个在fire（0x2）里：000001CD2FBFD128

ItemAgent_Gun:UpdateStates+2d4 - 0F8C 36000000 - jl ItemAgent_Gun:UpdateStates+310

~~简单方式是直接把jl 改成jmp，这样就保证不会满足`if (this.burstCounter >= this.BurstCount)`。~~（已停用，原因见上）

UpdateStates（让 burst cooling 瞬间完成）:

需要 patch `shootCooling` 分支（jump table index 0，入口 `000001CD2FBFCF95`），让 `TransToReady()` 无条件执行：

```
1
2
3
4
5
6
7
8
```

TODO: 需要从 CE 反汇编中确认 shootCooling 分支内条件跳转的具体偏移。

UpdateStates（消除每发之间的间隔冷却）:

```
1
2
3
4
5
6
```

这个是optional的，可以保留现有射速。主要是防止射太多把游戏也卡死了。

### Ignore Duration

TransToFire：

```
1
2
3
4
5
```

ItemAgent_Gun:TransToFire+116 - 49 BB F085432DCD010000 - mov r11,ItemStatsSystem.Item:get_Durability { (-326416299) } ItemAgent_Gun:TransToFire+120 - 41 FF D3 - call r11 ItemAgent_Gun:TransToFire+123 - F3 0F5A C0 - cvtss2sd xmm0,xmm0 ItemAgent_Gun:TransToFire+127 - 66 0F57 C9 - xorpd xmm1,xmm1 ItemAgent_Gun:TransToFire+12b - 66 0F2F C8 - comisd xmm1,xmm0 ItemAgent_Gun:TransToFire+12f - 72 05 - jb ItemAgent_Gun:TransToFire+136 ItemAgent_Gun:TransToFire+131 - E9 89230000 - jmp ItemAgent_Gun:TransToFire+24bf ItemAgent_Gun:TransToFire+136 - C7 86 24010000 02000000 - mov [rsi+00000124],00000002 { 2 }

ItemAgent_Gun:TransToFire+12f的jb改成jmp即可。

### CE Auto Assembler 脚本

锁血的 code injection 在前面已经写过了，这里只写武器相关的 patch。

注意：所有偏移基于 JIT 地址，每次启动游戏可能变化。如果偏移失效，需要重新在 CE 反汇编中确认。

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
```

## 重量

CharacterMainControl:UpdateWeightState

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
```

把switch-tablepatch成永远作用于light即可。

CharacterMainControl:UpdateWeightState+1a2 - 0F83 F3000000 - jae CharacterMainControl:UpdateWeightState+29b CharacterMainControl:UpdateWeightState+1a8 - 48 8B 45 E0 - mov rax,[rbp-20] CharacterMainControl:UpdateWeightState+1ac - 48 C1 E0 03 - shl rax,03 { 3 } CharacterMainControl:UpdateWeightState+1b0 - 8B C8 - mov ecx,eax CharacterMainControl:UpdateWeightState+1b2 - 48 B8 C08DB6AC7B020000 - mov rax,0000027BACB68DC0 { (27BACB68C64) } CharacterMainControl:UpdateWeightState+1bc - 48 03 C1 - add rax,rcx CharacterMainControl:UpdateWeightState+1bf - 48 8B 00 - mov rax,[rax] CharacterMainControl:UpdateWeightState+1c2 - FF E0 - jmp rax

0000027BACB68C64 0000027BACB68D3B 0000027BACB68C98 0000027BACB68CD0 0000027BACB68D08

这里选择

CharacterMainControl:UpdateWeightState+1bc - 48 03 C1 - add rax,rcx

改成`nop`.这样就强制只跳进第一个case，也就是light case。

```
1
2
3
4
5
6
7
8
9
10
11
12
```

## 金钱

Economy:EconomyManager:Pay:

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
```

我的想法是把amount param hook了，强制改成0.

IsEnough:

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
```

强制返回true

还有get_Money()方法：

Duckov.Economy.EconomyManager:get_Money - 55 - push rbp Duckov.Economy.EconomyManager:get_Money+1- 48 8B EC - mov rbp,rsp Duckov.Economy.EconomyManager:get_Money+4- 48 83 EC 20 - sub rsp,20 { 32 } Duckov.Economy.EconomyManager:get_Money+8- 48 B8 488B581BAB010000 - mov rax,000001AB1B588B48 { (0) } Duckov.Economy.EconomyManager:get_Money+12- 48 8B 08 - mov rcx,[rax] Duckov.Economy.EconomyManager:get_Money+15- 33 D2 - xor edx,edx Duckov.Economy.EconomyManager:get_Money+17- 48 8D AD 00000000 - lea rbp,[rbp+00000000] Duckov.Economy.EconomyManager:get_Money+1e- 49 BB D0705929AC010000 - mov r11,UnityEngine.Object:op_Equality { (-326416299) } Duckov.Economy.EconomyManager:get_Money+28- 41 FF D3 - call r11 Duckov.Economy.EconomyManager:get_Money+2b- 85 C0 - test eax,eax Duckov.Economy.EconomyManager:get_Money+2d- 74 04 - je Duckov.Economy.EconomyManager:get_Money+33 Duckov.Economy.EconomyManager:get_Money+2f- 33 C0 - xor eax,eax Duckov.Economy.EconomyManager:get_Money+31- EB 11 - jmp Duckov.Economy.EconomyManager:get_Money+44 Duckov.Economy.EconomyManager:get_Money+33- 48 B8 488B581BAB010000 - mov rax,000001AB1B588B48 { (0) } Duckov.Economy.EconomyManager:get_Money+3d- 48 8B 00 - mov rax,[rax] Duckov.Economy.EconomyManager:get_Money+40- 48 8B 40 40 - mov rax,[rax+40] Duckov.Economy.EconomyManager:get_Money+44- 48 8D 65 00 - lea rsp,[rbp+00] Duckov.Economy.EconomyManager:get_Money+48- 5D - pop rbp Duckov.Economy.EconomyManager:get_Money+49- C3 - ret

对应为Money里的get方法：

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
```

这里也可以hook，强制返回一个long类型（int64）中很大的值。

## 附录

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
158
159
160
161
162
163
164
165
166
167
168
169
170
171
```

## Ideas

1. 能不能把 Cheat Engine 和 MCP 结合起来？
2. 是否可以定制 Cheat Engine，做一些简单的检测绕过？
3. 能不能把 `.Net Info` 自动导出来？目前 CE 本身没有提供这个能力。
4. 是否可以写一个小脚本，把伪代码里很长的变量定义区折叠掉，方便阅读？

This post is licensed under  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  by the author.

Share
