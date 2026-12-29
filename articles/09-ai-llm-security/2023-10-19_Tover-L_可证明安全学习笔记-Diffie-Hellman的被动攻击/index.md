---
title: 可证明安全学习笔记——Diffie-Hellman的被动攻击
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/Provable-security-Diffie-Hellman
published_at: '2023-10-19'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags:
- Crypto
- Math
summary: 如题.
license: 版权归原作者所有
content_hash: sha256:eca22d0c0a4677ca137b72e0a7c0a23b2af4d24c4e264956869d263eed6231c1
---

> **原文标题**：可证明安全学习笔记——Diffie-Hellman的被动攻击
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/Provable-security-Diffie-Hellman>
> **发布日期**：2023-10-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

如题

可证明安全是我研究生三年所学习的东西，感觉以后应该会很少搞这方面的东西了，总所周知，这东西一段时间不看的话就很容易会忘记，所以还是得做个笔记

[Diffie-Hellman](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange)就是著名的DH密钥交换协议，用它做第一篇可证明安全学习笔记的原因有俩，一个是[@Bintou](https://lbwang.github.io/)在上周组会中刚好用DH做栗子给新人讲了可证明安全，另一个原因是，DH的协议比较简单，而且有一系列专门为它定制的难题，所以规约的过程也会相对简单

# 前置知识

## 密钥交换

所谓密钥交换，可以大概理解为：PiP_iPi​和PjP_jPj​两个参与方想要通信，但又不想他们的通信被别人窃听，所以会希望用一个密钥加密他们的信息，于是就会产生一个问题，密钥怎么协商呢

通常这个密钥我们想要的是对称密钥，原因是对称加解密的速度会比非对称加解密的速度快很多，而且如果用非对称加解密通信的话其实也并没有协商密钥的必要

一般来说，参与通信的双方的物理距离都很远，所以用线下协商密钥的方式并不现实，通常最容易会想到的另一种方法是，由某一方生成密钥，然后发送给另一方，但这显然是不行的，因为这个密钥可以被攻击者截获

所以，密钥交换协议要做就是，让通信双方协商出一个相同的密钥，而且这个密钥不能被第三方知道

关于密钥交换的更多内容建议自己翻一下wiki，这里就不展开了

## 协议流程

首先DH协议通常运行在一个循环群GGG中，（GGG是一个通用的表达，为了方便理解，你可以直接令G=Zp∗G = \mathbb{Z}_p^*G=Zp∗​，其中ppp是素数），令GGG的群阶为∣G∣=q|G| = q∣G∣=q，令ggg为GGG的生成元，即G=<g>G = <g>G=<g>

为了方便后面表述，这里设一个`Gen`函数，即G,g,q←Gen()G, g, q \leftarrow \text{Gen()}G,g,q←Gen()，来生成DH所使用的群

PS：一般qqq为素数，即GGG为素阶群

Pi             Pjx←$ZqX=gx (in G)y←$ZqY=gy (in G)⟶X⟵YKi=Yx (in G)Kj=Xy (in G)\begin{array}{|l|}
\hline
\begin{array}{lcl}
\text{$P_i$}
& \ \ \ \ \ \ \ \ \ \ \ \ \ &
\text{$P_j$} \\
\begin{array}{l} \\
x \overset{\$}{\leftarrow} \mathbb{Z}_{q} \\
X = g^x \text{ (in $G$)}
\end{array} & &
\begin{array}{l} \\
y \overset{\$}{\leftarrow} \mathbb{Z}_{q} \\
Y = g^y \text{ (in $G$)}
\end{array}\\
& \overset{X}{\longrightarrow} & \\
& \overset{Y}{\longleftarrow} & \\
\begin{array}{l}
K_i = Y^x \text{ (in $G$)} \\
\end{array} & &
\begin{array}{l}
K_j = X^y \text{ (in $G$)} \\
\end{array}\\
\end{array} \\
\hline
\end{array}
Pi​x←$Zq​X=gx (in G)​Ki​=Yx (in G)​​             ⟶X​⟵Y​​Pj​y←$Zq​Y=gy (in G)​Kj​=Xy (in G)​​​​

首先可以简单证明一下PiP_iPi​和PjP_jPj​在以上协议中生成了相同的密钥，即Ki=KjK_i = K_jKi​=Kj​：

Ki=Yx=gyx=gxy=Xy=Kj (in G)K_i = Y^x = g^{yx} = g^{xy} = X^y = K_j \text{ (in $G$)}
Ki​=Yx=gyx=gxy=Xy=Kj​ (in G)

然后就是证明其安全性，这篇文章的主要内容，留到后面说

## 可证明安全

一个协议的安全性当然不是说“我认为它是安全的”，它就是安全的，而是需要严谨的证明

在可证明安全中有三个中重要的部件：安全定义、难题和规约：

- 安全定义：即定义一个协议符合什么条件才是安全的，通常在安全定义中会界定攻击者的攻击能力，即攻击者只能进行什么攻击，不能进行什么攻击
- 难题：顾名思义，就是一些被证明的或者公认的多项式时间内不可解决的问题，关于难题可以去复习一下[计算理论](https://en.wikipedia.org/wiki/Computational_complexity_theory)
- 规约：比如说把问题AAA规约到问题BBB，大概的意思是，如果问题BBB被解了，那么问题AAA也可被解，关于规约也可以去复习一下[计算理论](https://en.wikipedia.org/wiki/Reduction_(complexity))

利用这三个部件，可证明安全的思路大概如下，其实是一个反证法：

- 首先构造一种规约，把某个难题规约到安全定义，详细点说即，如果存在一个符合我安全定义的攻击能力的攻击者，可以攻破我安全定义中设定的条件的话，那么就可以使用这个攻击者去解决这个难题
- 规约完成后，即是如果安全定义被攻击则难题被攻击，安全定义→难题\text{安全定义} \to \text{难题}安全定义→难题，如果把这个命题逆否一下，即¬难题→¬安全定义\neg\text{难题} \to \neg\text{安全定义}¬难题→¬安全定义，根据假设，难题在多项式时间内不可解，所以安全定义也在多项式时间内不可被攻破
- 另外，详细来说，在以上规约中，还需要一个模拟者S\text{S}S来模拟规约的过程，即假设存在一个攻击者A\text{A}A能够攻破我的安全定义，那么模拟者则需要通过调用A\text{A}A来解决难题

可以先把这个思路记住，然后在后面栗子中慢慢体会

PS：多嘴说一下，以上说的规约定义都是按照计算理论抄的，在别的论文或文章中会有一种像“方案的安全性可以规约到xxx问题”的说法，这里的“规约”比较像是这个方案基于xxx问题的意思，注意区分就好

## 安全难题

马克一下后面会用到的一些难题，这些问题目前都只是假设，没有人能证明他是困难的，但目前（在Zp∗\mathbb{Z}_p^*Zp∗​上）也没人能解

### CDH假设

计算性DH假设（[Computational Diffie–Hellman assumption](https://en.wikipedia.org/wiki/Computational_Diffie%E2%80%93Hellman_assumption)）

![](./images/01.webp)

这个假设的大概意思是（可能会跟上图有点不一样）

令GGG为循环群，ggg为其生成元，qqq为其群阶，在Zq\mathbb{Z}_qZq​中均匀随机选择xxx和yyy，若存在攻击者A\text{A}A，在仅知道公开信息(G,g,q)(G, g, q)(G,g,q)和输入(gx,gy)(g^x, g^y)(gx,gy)的情况下，可以在多项式时间内计算出gxyg^{xy}gxy，则称攻击者A\text{A}A攻破了CDH难题

这个定义虽然没啥问题，但它只是定义了一个事件，我们很难把这个事件应用到证明中，所以一般会使用这个事件的概率，形式化地表示这个概率就是

Pr[A(gx,gy)=gxy:x,y←$Zq]\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\text{A}(g^x, g^y) = g^{xy}
& \text{:} &
x, y \overset{\$}{\leftarrow} \mathbb{Z}_{q}
\end{array}
\end{bmatrix}
Pr[A(gx,gy)=gxy​:​x,y←$Zq​​​]

准确地说，我们像知道的是攻击者的优势（Advantage），即攻击者A\text{A}A算中gxyg^{xy}gxy的概率比他睁着眼睛乱猜的概率大多少

由于攻击者乱猜的概率非常小（1/q1/q1/q），所以通常会忽略，即直接

AdvCDH(A):=Pr[A(gx,gy)=gxy:x,y←$Zq]\text{Adv}_\text{CDH}(\text{A}) :=
\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\text{A}(g^x, g^y) = g^{xy}
& \text{:} &
x, y \overset{\$}{\leftarrow} \mathbb{Z}_{q}
\end{array}
\end{bmatrix}
AdvCDH​(A):=Pr[A(gx,gy)=gxy​:​x,y←$Zq​​​]

PS：个人认为准确点说应该是

AdvCDH(A):=∣Pr[A(gx,gy)=gxy:x,y←$Zq]−1q∣\text{Adv}_\text{CDH}(\text{A}) :=
\begin{vmatrix}
\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\text{A}(g^x, g^y) = g^{xy}
& \text{:} &
x, y \overset{\$}{\leftarrow} \mathbb{Z}_{q}
\end{array}
\end{bmatrix} - \frac{1}{q}
\end{vmatrix}
AdvCDH​(A):=∣∣​Pr[A(gx,gy)=gxy​:​x,y←$Zq​​​]−q1​​∣∣​

不过人人都用上面哪个，就算了，反正写着更简单

最后如果对于所有多项式攻击者A\text{A}A，攻击CDH的优势都可忽略（Negligible），记作AdvCDH(A)≤negl\text{Adv}_\text{CDH}(\text{A}) \le \text{negl}AdvCDH​(A)≤negl，则认为CDH问题不可被解决

反之如果存在一个多项式攻击者A\text{A}A，其攻击CDH的优势不可忽略，记作AdvCDH(A)>negl\text{Adv}_\text{CDH}(\text{A}) > \text{negl}AdvCDH​(A)>negl，则CDH问题可被解决

CDH假设声称CDH问题不可被解决，则不存在优势不可忽略的多项式攻击者

### DDH假设

判定性DH假设（[Decisional Diffie–Hellman assumption](https://en.wikipedia.org/wiki/Decisional_Diffie%E2%80%93Hellman_assumption)）

![](./images/02.webp)

这个假设和上面的类似，但又不一样，大概意思是（可能会跟上图有点不一样）

令GGG为循环群，ggg为其生成元，qqq为其群阶，在Zq\mathbb{Z}_qZq​中均匀随机选择xxx、yyy和zzz，若存在攻击者A\text{A}A，在仅知道公开信息(G,g,q)(G, g, q)(G,g,q)和输入(gx,gy,Z)(g^x, g^y, Z)(gx,gy,Z)的情况下，可以分辨Z=gxyZ = g^{xy}Z=gxy还是Z=gzZ = g^zZ=gz，则称攻击者A\text{A}A攻破了DDH难题

类似地表达攻击者的优势（Game的定义）：

AdvDDH(A):=∣Pr[A(gx,gy,Z)=b:x,y,z←$Zq; b←${0,1}Z={gxy,b=0gz,b=1]−12∣\text{Adv}_\text{DDH}(\text{A}) :=
\begin{vmatrix}
\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\text{A}(g^x, g^y, Z) = b
& \text{:} &
\begin{array}{l}
x, y, z \overset{\$}{\leftarrow} \mathbb{Z}_{q} \text{; }
b \overset{\$}{\leftarrow} \{0, 1\} \\
Z = \left\{\begin{aligned}
g^{xy} &, b = 0 \\
g^{z} &, b = 1
\end{aligned}\right.
\end{array}
\end{array}
\end{bmatrix} - \frac{1}{2}
\end{vmatrix}
AdvDDH​(A):=∣∣​Pr⎣⎡​A(gx,gy,Z)=b​:​x,y,z←$Zq​; b←${0,1}Z={gxygz​,b=0,b=1​​​​⎦⎤​−21​​∣∣​

这里的优势和CDH的会不太一样，因为攻击者A\text{A}A有1/21/21/2的概率猜bbb，这是个不可忽略的概率，所以需要减去

当然也可以用上面图的定义，即概率分布不可区分的定义

AdvDDH(A):=∣Pr[A(gx,gy,gxy)=1:x,y←$Zq]−Pr[A(gx,gy,gz)=1:x,y,z←$Zq]∣\text{Adv}_\text{DDH}(\text{A}) :=
\begin{vmatrix}
\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\text{A}(g^x, g^y, g^{xy}) = 1
& \text{:} &
x, y \overset{\$}{\leftarrow} \mathbb{Z}_{q}
\end{array}
\end{bmatrix}
-
\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\text{A}(g^x, g^y, g^{z}) = 1
& \text{:} &
x, y, z \overset{\$}{\leftarrow} \mathbb{Z}_{q}
\end{array}
\end{bmatrix}
\end{vmatrix}
AdvDDH​(A):=∣∣​Pr[A(gx,gy,gxy)=1​:​x,y←$Zq​​​]−Pr[A(gx,gy,gz)=1​:​x,y,z←$Zq​​​]​∣∣​

但这个定义没有描述攻击游戏（Game），在规约的时候可能会有点麻烦，不过在Game Sequence的证明中会很好用，所以还是看具体证明中哪个好用来做选择吧

最后如果对于所有多项式攻击者A\text{A}A，攻击DDH的优势都可忽略（Negligible），记作AdvDDH(A)≤negl\text{Adv}_\text{DDH}(\text{A}) \le \text{negl}AdvDDH​(A)≤negl，则认为DDH问题不可被解决

反之如果存在一个多项式攻击者A\text{A}A，其攻击DDH的优势不可忽略，记作AdvDDH(A)>negl\text{Adv}_\text{DDH}(\text{A}) > \text{negl}AdvDDH​(A)>negl，则DDH问题可被解决

DDH假设声称DDH问题不可被解决，则不存在优势不可忽略的多项式攻击者

### DDH规约到CDH

到这里就可以先体验一波规约了，从上面定义不难看出，DDH可以规约到CDH，即如果CDH可解，则DDH可解，因为只要算出gxyg^{xy}gxy然后对比是否等于ZZZ就可以了，下面来更严谨的证明

首先假设攻击者A\text{A}A可以解决CDH问题，以下构造模拟者S\text{S}S，通过调用攻击者A\text{A}A解决DDH问题（使用Game的定义），S\text{S}S的操作如下：

- 在接收到(gx,gy,Z)(g^x, g^y, Z)(gx,gy,Z)后，把(gx,gy)(g^x, g^y)(gx,gy)输入给攻击者A\text{A}A
- 接收到攻击者A\text{A}A输出的ZAZ_AZA​后，对比ZAZ_AZA​和ZZZ是否相等，若相等则输出000，否则输出111

如果A\text{A}A成功解决CDH，则ZA=gxyZ_A = g^{xy}ZA​=gxy，如果此时ZA=ZZ_A = ZZA​=Z，则Z=gxyZ = g^{xy}Z=gxy，即b=0b=0b=0，否则Z≠gxyZ \ne g^{xy}Z=gxy，即只能Z=gzZ = g^zZ=gz，b=1b = 1b=1

所以如果A\text{A}A能成功攻击CDH的话，S\text{S}S也能成功攻击DDH

但其实A\text{A}A不是百分百成功攻击CDH的，所以通常会用两者的优势表示这个规约结果

AdvDDH(SA)≥AdvCDH(A)\text{Adv}_\text{DDH}(\text{S}^\text{A}) \ge \text{Adv}_\text{CDH}(\text{A})
AdvDDH​(SA)≥AdvCDH​(A)

# 01-最简单的栗子（CDH）

有了上面知识就可以看实际的栗子了，复习一下最开始的DH协议

Pi             Pjx←$ZqX=gx (in G)y←$ZqY=gy (in G)⟶X⟵YKi=Yx (in G)Kj=Xy (in G)\begin{array}{|l|}
\hline
\begin{array}{lcl}
\mathrm{P_i}
& \ \ \ \ \ \ \ \ \ \ \ \ \ &
\mathrm{P_j} \\
\begin{array}{l} \\
x \overset{\$}{\leftarrow} \mathbb{Z}_{q} \\
X = g^x \text{ (in $G$)}
\end{array} & &
\begin{array}{l} \\
y \overset{\$}{\leftarrow} \mathbb{Z}_{q} \\
Y = g^y \text{ (in $G$)}
\end{array}\\
& \overset{X}{\longrightarrow} & \\
& \overset{Y}{\longleftarrow} & \\
\begin{array}{l}
K_i = Y^x \text{ (in $G$)} \\
\end{array} & &
\begin{array}{l}
K_j = X^y \text{ (in $G$)} \\
\end{array}\\
\end{array} \\
\hline
\end{array}
Pi​x←$Zq​X=gx (in G)​Ki​=Yx (in G)​​             ⟶X​⟵Y​​Pj​y←$Zq​Y=gy (in G)​Kj​=Xy (in G)​​​​

首先要给出DH的安全定义，安全定义其实有很多种，只要别人认可，你也可以自己创一个安全定义

为了方便，我把DH协议的过程封装成一个`DH`函数（其中因为K=Ki=KjK = K_i = K_jK=Ki​=Kj​，所以我就直接让K=gxyK = g^{xy}K=gxy了）

DH(G,g,q):01x,y←$Zq02X=gx (in G)03Y=gy (in G)04K=gxy (in G)05return X,Y,K\begin{array}{|ll|}
\hline
& \text{DH$(G, g, q)$:} \\
\textcolor{lightgray}{01} & x, y \overset{\$}{\leftarrow} \mathbb{Z}_{q} \\
\textcolor{lightgray}{02} & X = g^x \text{ (in $G$)} \\
\textcolor{lightgray}{03} & Y = g^y \text{ (in $G$)} \\
\textcolor{lightgray}{04} & K = g^{xy} \text{ (in $G$)} \\
\textcolor{lightgray}{05} & \text{return $X, Y, K$} \\
\hline
\end{array}
0102030405​DH(G,g,q):x,y←$Zq​X=gx (in G)Y=gy (in G)K=gxy (in G)return X,Y,K​​

然后下面给一种DH中最简单的安全定义，以下定义攻击者A\text{A}A实施被动攻击DH的优势为：

AdvDH01(A):=Pr[A(X,Y)=K:G,g,q←Gen()X,Y,K←DH(G,g,q)]\text{Adv}_\text{DH01}(\text{A}) :=
\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\text{A}(X, Y) = K
& \text{:} &
\begin{array}{l}
G, g, q \leftarrow \text{Gen()} \\
X, Y, K \leftarrow \text{DH$(G, g, q)$}
\end{array}
\end{array}
\end{bmatrix}
AdvDH01​(A):=Pr[A(X,Y)=K​:​G,g,q←Gen()X,Y,K←DH(G,g,q)​​​]

如果对于所有多项式的攻击者A\text{A}A，都有AdvDH01(A)≤negl\text{Adv}_\text{DH01}(\text{A}) \le \text{negl}AdvDH01​(A)≤negl，则称DH协议安全

可以看出这个定义其实跟CDH的定义很像，所以会选择把它的安全性规约到CDH

假设存在攻击者A\text{A}A，能以AdvDH01(A)>negl\text{Adv}_\text{DH01}(\text{A}) > \text{negl}AdvDH01​(A)>negl的优势攻破DH协议，以下构造模拟者S\text{S}S，通过调用A\text{A}A，以AdvCDH(SA)>negl\text{Adv}_\text{CDH}(\text{S}^\text{A}) > \text{negl}AdvCDH​(SA)>negl的优势解决CDH问题，SA\text{S}^\text{A}SA的操作如下：

1. 在接收到CDH问题输入的(gx,gy)(g^x, g^y)(gx,gy)后，给A\text{A}A输入(gx,gy)(g^x, g^y)(gx,gy)
2. 接收到A\text{A}A输出的KKK后，输出KKK

显然，如果A\text{A}A可以成功攻破DH协议，则K=gxyK = g^{xy}K=gxy，恰好是CDH的解，所以有（因为至少知道A\text{A}A攻击成功的话S\text{S}S可以解难题，但不清楚S\text{S}S是否有其他途径解难题，所以是≥\ge≥）

AdvCDH(SA)≥AdvDH01(A)>negl\text{Adv}_\text{CDH}(\text{S}^\text{A}) \ge \text{Adv}_\text{DH01}(\text{A}) > \text{negl}
AdvCDH​(SA)≥AdvDH01​(A)>negl

但根据CDH假设，AdvCDH(SA)≤negl\text{Adv}_\text{CDH}(\text{S}^\text{A}) \le \text{negl}AdvCDH​(SA)≤negl，产生了矛盾，所以最开始的假设AdvDH01(A)>negl\text{Adv}_\text{DH01}(\text{A}) > \text{negl}AdvDH01​(A)>negl不成立，即AdvDH01(A)≤negl\text{Adv}_\text{DH01}(\text{A}) \le \text{negl}AdvDH01​(A)≤negl，DH协议安全

还算容易吧

# 02-猜比特（DDH）

在以上定义中，需要攻击者恢复完整的Key，这其实是一个比较严格的要求，如果放宽对攻击者的要求的话，可以让攻击者只需猜Key的“一个比特”，那么如何定义这种猜“一个比特”，其实可以让攻击者某个输入是由DH算法生成的Key还是一个睁着眼睛乱选的Key

根据上面讨论，定义攻击者A\text{A}A猜中DH Key的优势为

AdvDH02(A):=∣Pr[A(X,Y,Kb)=b:G,g,q←Gen()X,Y,K0←DH(G,g,q)K1←$G; b←${0,1}]−12∣\text{Adv}_\text{DH02}(\text{A}) :=
\begin{vmatrix}
\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\text{A}(X, Y, K_b) = b
& \text{:} &
\begin{array}{l}
G, g, q \leftarrow \text{Gen()} \\
X, Y, K_0 \leftarrow \text{DH$(G, g, q)$} \\
K_1 \overset{\$}{\leftarrow} G \text{; }
b \overset{\$}{\leftarrow} \{0, 1\} \\
\end{array}
\end{array}
\end{bmatrix}
- \frac{1}{2}
\end{vmatrix}
AdvDH02​(A):=∣∣​Pr⎣⎡​A(X,Y,Kb​)=b​:​G,g,q←Gen()X,Y,K0​←DH(G,g,q)K1​←$G; b←${0,1}​​​⎦⎤​−21​​∣∣​

注：因为攻击者即使乱猜也有12\frac{1}{2}21​的概率猜中bbb，所以这里的优势需要减去这个12\frac{1}{2}21​

如果对于所有多项式的攻击者A\text{A}A，都有AdvDH02(A)≤negl\text{Adv}_\text{DH02}(\text{A}) \le \text{negl}AdvDH02​(A)≤negl，则称DH协议安全

可以看出这个定义其实跟DDH的定义很像，所以会选择把它的安全性规约到DDH

假设存在攻击者A\text{A}A，能以AdvDH02(A)>negl\text{Adv}_\text{DH02}(\text{A}) > \text{negl}AdvDH02​(A)>negl的优势攻破DH协议，以下构造模拟者S\text{S}S，通过调用A\text{A}A，以AdvDDH(SA)>negl\text{Adv}_\text{DDH}(\text{S}^\text{A}) > \text{negl}AdvDDH​(SA)>negl的优势解决DDH问题，SA\text{S}^\text{A}SA的操作如下：

1. 接收到DDH问题输入的(gx,gy,Z)(g^x, g^y, Z)(gx,gy,Z)后，把(gx,gy,Z)(g^x, g^y, Z)(gx,gy,Z)输入到A\text{A}A
2. 接收到A\text{A}A输出的bbb后，输出bbb

简单证明一下，如果DDH输入的ZZZ是gxyg^{xy}gxy，则ZZZ和安全定义的K0K_0K0​同分布，如果ZZZ是gzg^zgz，则ZZZ和安全定义的K1K_1K1​同分布，所以如果DDH问题里是b=0b=0b=0的情况，则S\text{S}S给A\text{A}A输入的是安全定义中b=0b=0b=0的情况，A\text{A}A应该以AdvDH02(A)\text{Adv}_\text{DH02}(\text{A})AdvDH02​(A)的优势输出b=0b=0b=0，b=1b=1b=1的情况类似，略，所以

AdvDDH(SA)≥AdvDH02(A)>negl\text{Adv}_\text{DDH}(\text{S}^\text{A}) \ge \text{Adv}_\text{DH02}(\text{A}) > \text{negl}
AdvDDH​(SA)≥AdvDH02​(A)>negl

但根据DDH假设，AdvDDH(SA)≤negl\text{Adv}_\text{DDH}(\text{S}^\text{A}) \le \text{negl}AdvDDH​(SA)≤negl，产生了矛盾，所以最开始的假设AdvDH02(A)>negl\text{Adv}_\text{DH02}(\text{A}) > \text{negl}AdvDH02​(A)>negl不成立，即AdvDH02(A)≤negl\text{Adv}_\text{DH02}(\text{A}) \le \text{negl}AdvDH02​(A)≤negl，DH协议安全

由于这个规约也是比较直接，就不详细展开说了（应该还挺好懂吧，

# 03-多个Session（CDH）

Session就是会话的意思，可以把DH协议中的一次密钥交换看作一个Session，即把上面协议图完整执行一遍后就是完成一个Session

在上面定义中，要求攻击者对于每一个Session都能算出其密钥，这对攻击者的要求有点高，因为在实际应用中，攻击者只需要猜中一个Session的Key就可能会产生严重的影响，所以需要一个新的定义，以放松对攻击者的要求

（注：由于一时间没找到相关定义，以下定义的一些部分是我自己编的）

首先定义一下Session如何产生，这里假设攻击者可以访问所有Session的Transcript（即DH协议中的(X,Y)(X, Y)(X,Y)），然后Session的数量固定，假设共有nsn_sns​个Session，以下定义一个`Init`函数，生成攻击游戏中所有Session的Transcript和Key

Init(ns,G,g,q):01T=[ ]02K=[ ]04for i from 0 to ns−1:05Xi,Yi,Ki←DH(G,g,q)06T.append((Xi,Yi))07K.append(Ki)08return T,K\begin{array}{|ll|}
\hline
& \text{Init$(n_s, G, g, q)$:} \\
\textcolor{lightgray}{01} & \mathcal{T} = [\ ] \\
\textcolor{lightgray}{02} & \mathcal{K} = [\ ] \\
\textcolor{lightgray}{04} & \text{for $i$ from $0$ to $n_s-1$:} \\
\textcolor{lightgray}{05} & \quad X_i, Y_i, K_i \leftarrow \text{DH$(G, g, q)$} \\
\textcolor{lightgray}{06} & \quad \mathcal{T}\text{.append($(X_i, Y_i)$)} \\
\textcolor{lightgray}{07} & \quad \mathcal{K}\text{.append($K_i$)} \\
\textcolor{lightgray}{08} & \text{return $\mathcal{T}, \mathcal{K}$} \\
\hline
\end{array}
01020405060708​Init(ns​,G,g,q):T=[ ]K=[ ]for i from 0 to ns​−1:Xi​,Yi​,Ki​←DH(G,g,q)T.append((Xi​,Yi​))K.append(Ki​)return T,K​​

其中返回的T\mathcal{T}T就是所有Session的Transcript，K\mathcal{K}K就是所有Session的Key

于是以下定义攻击者A\text{A}A在多个Session中猜中一个Session Key的优势为：

AdvDH03(A):=Pr[A(T)→KK∈K:G,g,q←Gen()T,K←Init(ns,G,g,q)]\text{Adv}_\text{DH03}(\text{A}) :=
\text{Pr}
\begin{bmatrix}
\begin{array}{ccc}
\begin{array}{l}
\text{A}(\mathcal{T}) \to K \\
K \in \mathcal{K}
\end{array}
& \text{:} &
\begin{array}{l}
G, g, q \leftarrow \text{Gen()} \\
\mathcal{T}, \mathcal{K} \leftarrow \text{Init$(n_s, G, g, q)$}
\end{array}
\end{array}
\end{bmatrix}
AdvDH03​(A):=Pr[A(T)→KK∈K​​:​G,g,q←Gen()T,K←Init(ns​,G,g,q)​​​]

如果对于所有多项式的攻击者A\text{A}A，都有AdvDH03(A)≤negl\text{Adv}_\text{DH03}(\text{A}) \le \text{negl}AdvDH03​(A)≤negl，则称DH协议安全

接下来是证明，大概思路和上一节的类似，安全性规约到CDH，假设存在攻击者A\text{A}A，能以AdvDH03(A)>negl\text{Adv}_\text{DH03}(\text{A}) > \text{negl}AdvDH03​(A)>negl的优势攻破DH协议，以下构造模拟者S\text{S}S，通过调用A\text{A}A，以AdvCDH(SA)>negl\text{Adv}_\text{CDH}(\text{S}^\text{A}) > \text{negl}AdvCDH​(SA)>negl的优势解决CDH问题

到这里有一个问题，就是S\text{S}S从CDH问题中只能拿到一对(X∗,Y∗)(X_*, Y_*)(X∗​,Y∗​)，而S\text{S}S调用AAA的时候需要给他nsn_sns​对不同的(Xi,Yi)(X_i, Y_i)(Xi​,Yi​)，所以下面S\text{S}S在调用AAA时需要自己生成ns−1n_s - 1ns​−1对(Xi,Yi)(X_i, Y_i)(Xi​,Yi​)，然后再把CDH问题的(X∗,Y∗)(X_*, Y_*)(X∗​,Y∗​)嵌入其中，组成nsn_sns​对不同的(Xi,Yi)(X_i, Y_i)(Xi​,Yi​)作为A\text{A}A的输入

以下描述S\text{S}S的操作：

1. 在接收到CDH问题输入的(gx,gy)(g^x, g^y)(gx,gy)后，运行Init(ns−1)\text{Init}(n_s-1)Init(ns​−1)获得TS\mathcal{T}_\text{S}TS​和KS\mathcal{K}_\text{S}KS​，把(gx,gy)(g^x, g^y)(gx,gy)嵌入到TS\mathcal{T}_\text{S}TS​随机位置，然后把TS\mathcal{T}_\text{S}TS​输入给A\text{A}A
2. 接收A\text{A}A的输出KKK，然后输出KKK

首先需要证明以上模拟中的TS\mathcal{T}_\text{S}TS​和安全定义中的T\mathcal{T}T分布一致，不然攻击者A\text{A}A会在以上模拟中和安全定义中有不同的攻击优势，从而导致规约失败

明显，TS\mathcal{T}_\text{S}TS​和T\mathcal{T}T只有嵌入的(gx,gy)(g^x, g^y)(gx,gy)分布（可能）不一样，在T\mathcal{T}T中由DH(G,g,q)\text{DH}(G, g, q)DH(G,g,q)抽样得出，在TS\mathcal{T}_\text{S}TS​中则由CDH问题生成，由于CDH输出的(gx,gy)(g^x, g^y)(gx,gy)和DH(G,g,q)\text{DH}(G, g, q)DH(G,g,q)抽样的(X,Y)(X, Y)(X,Y)分布一致，所以易得TS\mathcal{T}_\text{S}TS​和T\mathcal{T}T分布一致

而由于TS\mathcal{T}_\text{S}TS​中的每个Transcript都分布一致而且相互独立，所以A\text{A}A只能在其中挑选一个(Xi,Yi)(X_i, Y_i)(Xi​,Yi​)去攻击出它的KiK_iKi​，即A\text{A}A有1ns\frac{1}{n_s}ns​1​的概率挑中(gx,gy)(g^x, g^y)(gx,gy)然后攻击出对应的K∗K_*K∗​

于是如果在以上模拟中A\text{A}A挑中了(gx,gy)(g^x, g^y)(gx,gy)而且成功攻击的话，S\text{S}S就可以成功攻击CDH，其中挑选中(gx,gy)(g^x, g^y)(gx,gy)的概率是1ns\frac{1}{n_s}ns​1​，随机挑选时成功攻击的优势是AdvDH03(A)\text{Adv}_\text{DH03}(\text{A})AdvDH03​(A)，于是总结出SA\text{S}^\text{A}SA攻击CDH的优势为

AdvCDH(SA)≥1nsAdvDH03(A)>negl\text{Adv}_\text{CDH}(\text{S}^\text{A}) \ge \frac{1}{n_s} \text{Adv}_\text{DH03}(\text{A}) > \text{negl}
AdvCDH​(SA)≥ns​1​AdvDH03​(A)>negl

注：关于可忽略量，一个多项式乘上一个可忽略量依然是可忽略量，反之，一个多项式乘上一个不可忽略量也依然是不可忽略量，这里1ns\frac{1}{n_s}ns​1​是多项式，所以在假设AdvDH02(A)\text{Adv}_\text{DH02}(\text{A})AdvDH02​(A)为不可忽略量的前提下，AdvCDH(SA)\text{Adv}_\text{CDH}(\text{S}^\text{A})AdvCDH​(SA)为不可忽略量

所以但根据CDH假设，AdvCDH(SA)≤negl\text{Adv}_\text{CDH}(\text{S}^\text{A}) \le \text{negl}AdvCDH​(SA)≤negl，产生了矛盾，所以最开始的假设AdvDH03(A)>negl\text{Adv}_\text{DH03}(\text{A}) > \text{negl}AdvDH03​(A)>negl不成立，即AdvDH03(A)≤negl\text{Adv}_\text{DH03}(\text{A}) \le \text{negl}AdvDH03​(A)≤negl，DH协议安全

这里最后的优势表达和上一节的有点不同，多了个1ns\frac{1}{n_s}ns​1​，通常这种在A\text{A}A的优势前面多了个系数（通常这个系数小于111）的规约，都被称为不紧致（Non-tight）的规约，而像上一节的在A\text{A}A的优势前面没有系数的则称为紧致（Tight）规约

## 更紧致的规约？

（注意：以下只是个人观点，不一定对，）

那么能不能把上面规约做紧致呢，目前来说如果没有额外假设的情况下，并不能在以上定义中基于CDH做到紧致，但好像能做得更紧致

观察一下上面的模拟，在接收到A\text{A}A的输出KKK后，如果KKK落在KS\mathcal{K}_\text{S}KS​里的话，就可知道A\text{A}A对某个(gx,gy)(g^x, g^y)(gx,gy)以外的Transcript攻击成功，但S\text{S}S需要的是(gx,gy)(g^x, g^y)(gx,gy)对应的K∗K_*K∗​，所以这个KKK肯定不是S\text{S}S想要的，所以若发现K∈KK \in \mathcal{K}K∈K，即可抛弃这个KKK，然后重新调用一次A\text{A}A进行攻击

于是，改进后的模拟者S\text{S}S的操作如下：

1. 接收CDH问题输入的(gx,gy)(g^x, g^y)(gx,gy)
2. 运行Init(ns−1)\text{Init}(n_s-1)Init(ns​−1)获得TS\mathcal{T}_\text{S}TS​和KS\mathcal{K}_\text{S}KS​，把(gx,gy)(g^x, g^y)(gx,gy)嵌入到TS\mathcal{T}_\text{S}TS​随机位置，然后把TS\mathcal{T}_\text{S}TS​输入给A\text{A}A
3. 接收A\text{A}A的输出KKK，若K∈KSK \in \mathcal{K}_\text{S}K∈KS​，则跳转到操作2，否则跳转到操作4
4. 输出KKK

首先分布一致的证明是一样的，这里就不重复了

然后这里有一个循环（Loop），所以需要证明模拟者S\text{S}S可以停机，即这个模拟者是多项式的，简单来说的话，这里至少A\text{A}A选中(gx,gy)(g^x, g^y)(gx,gy)的话是可以停机的，所以S\text{S}S停机的概率大于等于1ns\frac{1}{n_s}ns​1​，不是可忽略的概率，所以S\text{S}S依然是多项式的

接下来绑定S\text{S}S的优势，S\text{S}S的输出可以分为两种情况：A\text{A}A对任意一个Transcript攻击失败或者A\text{A}A对(gx,gy)(g^x, g^y)(gx,gy)的Transcript攻击成功

其中A\text{A}A对任意一个Transcript攻击失败的概率是1−AdvDH03(A)1 - \text{Adv}_\text{DH03}(\text{A})1−AdvDH03​(A)，而A\text{A}A对(gx,gy)(g^x, g^y)(gx,gy)攻击成功的概率为1nsAdvDH03(A)\frac{1}{n_s} \text{Adv}_\text{DH03}(\text{A})ns​1​AdvDH03​(A)，而S\text{S}S只有在A\text{A}A对(gx,gy)(g^x, g^y)(gx,gy)攻击成功时才能攻击成功，所以总结出S\text{S}S的优势为

AdvCDH(SA)≥1nsAdvDH03(A)1−AdvDH03(A)+1nsAdvDH03(A)=AdvDH03(A)ns−(ns−1)AdvDH03(A)>negl\text{Adv}_\text{CDH}(\text{S}^\text{A}) \ge
\frac{\frac{1}{n_s} \text{Adv}_\text{DH03}(\text{A})}
{1 - \text{Adv}_\text{DH03}(\text{A}) + \frac{1}{n_s} \text{Adv}_\text{DH03}(\text{A})}
=
\frac{\text{Adv}_\text{DH03}(\text{A})}
{n_s - (n_s-1) \text{Adv}_\text{DH03}(\text{A})}
> \text{negl}
AdvCDH​(SA)≥1−AdvDH03​(A)+ns​1​AdvDH03​(A)ns​1​AdvDH03​(A)​=ns​−(ns​−1)AdvDH03​(A)AdvDH03​(A)​>negl

这个规约依然是不紧致的，因为令n′=ns−(ns−1)AdvDH03(A)n' = n_s - (n_s-1) \text{Adv}_\text{DH03}(\text{A})n′=ns​−(ns​−1)AdvDH03​(A)的话，就是

AdvCDH(SA)≥1n′AdvDH03(A)>negl\text{Adv}_\text{CDH}(\text{S}^\text{A}) \ge
\frac{1}{n'} \text{Adv}_\text{DH03}(\text{A})
> \text{negl}
AdvCDH​(SA)≥n′1​AdvDH03​(A)>negl

但是显然n′≤nsn' \le n_sn′≤ns​，所以会比原来的紧致了一些

# 04-多Session猜比特（CDH）

这一章有点问题，所以先删去

# 总结

关于DH的被动攻击安全证明，大概就是以上这些

个人总结，未免有错，发现错误，请提Issue

然后，其实文章只是用了简单规约的技术，实际上用的比较多的还有Game Sequence的技巧，留个坑
