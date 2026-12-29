---
title: 承诺方案（Commitment）学习笔记 1.2
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/commitment-note-1-2
published_at: '2022-09-04'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
summary: 把上次内容展开一下.
license: 版权归原作者所有
content_hash: sha256:18c2cce04d699f51dfadd5de1e0201a6f903a4c8f9233199ab6d28f9a144e2d2
---

> **原文标题**：承诺方案（Commitment）学习笔记 1.2
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/commitment-note-1-2>
> **发布日期**：2022-09-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

更新：由于这篇文章的内容大部分是我的脑洞，所以我不能确保正确性，目前我已经把文章设为隐藏状态，如果你碰巧访问到这篇文章，请自行辨识内容的正确性。

PS：关于非交互承诺方案的一些更严谨的内容目前被写在了我的硕士论文中，在我大论文完成后我也会公开这些内容，所以，别急（

以下是正文：

事情是这样的，[上次](https://tover.xyz/p/commitment-note/)写的笔记内容被我用在某个期末作业上了，由于是写作业上的所以表述会正规一点，而且写的时候也加了新东西，所以可以再水一篇贴了。

# 正文

## 简介

承诺方案（Commitment Scheme）如其名，就是在模拟一个“作出承诺”和“兑现承诺”的过程，但和现实的承诺不同，密码学中的承诺通常是在承诺发送者不会改变某个值，然后在兑现承诺的时候把这个值发送给接收者，接收者收到后验证这个值是否真的没被改变。

承诺（Commitment）的概念最早由[B83]提出，而较正式的承诺方案则在[BCC88]提出，[BCC88]提出的是单比特的承诺方案（Bit Commitment Scheme），目前承诺方案被广泛应用于抛币协议、零知识证明、安全多方计算等协议中，在[C01]提出通用可组合框架（Universally Composable，下简称UC）以后，这些协议相继提出了UC模型下的版本，承诺方案也不例外，最先提出UC模型下承诺方案的是[CF01]，目前（我所了解的）被认为最快的且在UC模型下、不使用Random Oracle的、可承诺任意比特的承诺方案是[Lin11]提出的承诺方案。

## 定义

承诺方案有两个参与者：发送方（Sender）和接收方（Receiver）；承诺方案还有两个阶段：承诺（Commit）和打开（Open）。

在承诺阶段中，发送方承诺某个不会改变的值mmm，利用mmm和随机性rrr计算并发送承诺值ccc给接收方。在打开阶段中，发送方须发送值mmm和一个用于辅助打开承诺的打开值（Opening Value）ddd给接收方，接收方利用收到的mmm、ddd和ccc验证（Verify）mmm是否没被发送方或其他攻击者更改，若验证通过则接受（Accept），否则拒绝（Reject）。大概过程见下图：

Commit:Open:Sender(m)              ReceiverCom(m,r)→(c,d)⟶c⋮⟶m, dVerify(c,m,d)→Accept/Reject\begin{array}{|lc|}
\hline \\
\begin{array}{c}
\rm{Commit: } \\ \\ \\ \\ \rm{Open: }
\end{array} &
\begin{array}{lcl}
\mathrm{Sender}(m) & \ \ \ \ \ \ \ \ \ \ \ \ \ \ & \mathrm{Receiver} \\
\begin{array}{l}
\rm{Com}(m, r) \rightarrow (c, d)
\end{array} & & \\
& \overset{c}{\longrightarrow} & \\
\vdots & & \\
& \overset{m,\ d}{\longrightarrow} & \\
& & \begin{array}{l}
\rm{Verify(c, m, d)} \rightarrow \text{Accept/Reject}
\end{array} \\
\end{array} \\
\hline
\end{array}
Commit:Open:​​Sender(m)Com(m,r)→(c,d)​⋮​              ⟶c​⟶m, d​​ReceiverVerify(c,m,d)→Accept/Reject​​​​

作为一个协议，首先要拥有正确性，一个是取值范围的问题：假设消息的取值范围是M\mathcal{M}M、随机数的取值范围是R\mathcal{R}R、承诺值的范围是C\mathcal{C}C、打开值得范围是D\mathcal{D}D，“←$\overset{\$}{\leftarrow}←$”表示随机选取，则会有：

m∈M;   r∈R;Com(m,r)→(c,d)⇒c∈C;   d∈D;\begin{array}{ccc}
\begin{array}{l}
m \in \mathcal{M} \rm{;} \ \ \
r \in \mathcal{R} \rm{;} \\
\rm{Com}(m, r) \rightarrow (c, d)
\end{array}
& \Rightarrow &
\begin{array}{l}
c \in \mathcal{C} \rm{;} \ \ \
d \in \mathcal{D} \rm{;} \\
\end{array}
\end{array}
m∈M;   r∈R;Com(m,r)→(c,d)​​⇒​c∈C;   d∈D;​​

另一个是，若承诺值和打开值是按正确流程生成的，则一定会通过验证：

m∈M;   r∈R;Com(m,r)→(c,d)⇒Verify(c,m,d)=Accept\begin{array}{ccc}
\begin{array}{l}
m \in \mathcal{M} \rm{;} \ \ \
r \in \mathcal{R} \rm{;} \\
\rm{Com}(m, r) \rightarrow (c, d)
\end{array}
& \Rightarrow &
\begin{array}{l}
\rm{Verify(c, m, d)} = \text{Accept}
\end{array}
\end{array}
m∈M;   r∈R;Com(m,r)→(c,d)​​⇒​Verify(c,m,d)=Accept​​

## 安全属性

除了上面的流程，承诺方案还需要满足两个安全属性：绑定（Binding）和隐藏（Hiding），很遗憾在我目前看到的论文里都没有这两个安全属性的形式化定义，大多论文都选择使用自然语言去定义，目前看到最多的定义如下：

- **绑定属性**：定义一：承诺方不能用两个不同的m≠m′m \ne m'm=m′承诺出同样的承诺值ccc；定义二：承诺方生成的承诺值ccc在打开时不能被两个不同的m≠m′m \ne m'm=m′通过验证。
- **隐藏属性**：接收方不能根据接收到的承诺值ccc恢复出mmm。

显然，绑定针对的是不诚实的承诺方，隐藏则是不诚实的接收方。

### 对绑定属性的一点看法

绑定属性的定义会有点歧义，在目前的论文里，定义一和定义二都有出现，但在我看来，定义二会更准确，因为定义一的安全性并不用考虑打开阶段。而且根据承诺方案的正确性，若有两个不同的m≠m′m \ne m'm=m′承诺出同样的承诺值ccc，那么ccc也应该要被mmm和m′m'm′通过验证，也即其逆否命题也成立：若一个承诺值ccc不能被两个不同的m≠m′m \ne m'm=m′通过验证，则不会有两个不同的m≠m′m \ne m'm=m′承诺出同样的承诺值ccc，符合定义二可推出符合定义一（②⇒①② \Rightarrow ①②⇒①）。

另外，感觉上如果只按照定义一实现绑定的话，可以在打开阶段设置后门，而达到设计虽符合了安全定义但是却不安全的协议。举个较极端的例子，假设我设计一个符合上述绑定属性定义一和隐藏属性的承诺方案（简单地用一个加密函数或者单向函数作Com\rm{Com}Com即可符合），但是在打开阶段的验证函数无论输入是什么都输出接受，即Verify(c,m,d)→alwaysAccept\rm{Verify(c, m, d)} \overset{\text{always}}{\rightarrow} \text{Accept}Verify(c,m,d)→alwaysAccept，根据加密函数或者单向函数性质，这个承诺方案都满足绑定属性的定义一和隐藏属性的定义，但显然这不是一个可以使用的承诺方案，因为无论承诺方承诺什么，接收方都只能接受。

上述的绑定属性定义一的出现，我认为是历史原因导致的。以往的承诺方案其实并不复杂，通常是发送方使用加密函数或者单向函数对信息mmm进行加密或映射，在打开时接收方使用接收到的mmm进行重加密或重映射，然后对比得到的结果是否跟ccc一致，若一致则接受，否则拒绝。在这样的构造下，承诺阶段的操作与打开阶段的几乎一样，没有有两个不同的信息承诺出相同的承诺值的话自然也不会有一个承诺值可以被两个不同的信息通过验证，换句话说，在**这种情况下**，符合定义一可以推出符合定义二（②⇔①② \Leftrightarrow ①②⇔①）。

### 形式化定义的尝试

上面说了，目前我所看的论文里都没有出现绑定和隐藏这两个安全属性的形式化定义，但是根据自然语言的定义给出形式化定义其实是可行的，所以下面我就进行一番尝试，给出针对这两个安全属性的攻击者的优势（Advantage），可以理解为攻击者攻击成功的概率。假设消息的取值范围是M\mathcal{M}M、随机数的取值范围是R\mathcal{R}R、承诺值的范围是C\mathcal{C}C、打开值得范围是D\mathcal{D}D，“ ←$\overset{\$}{\leftarrow}←$ ”表示随机选取。

不诚实得发送者AS\text{A}_\text{S}AS​攻破绑定属性的优势可以表示为：

AdvBinding(AS)=Pr[Verify(c,m,d)=AcceptVerify(c,m′,d′)=Accept:(c,m,m′,d,d′)←AS;m,m′∈M;   m≠m′;d,d′∈D;  c∈C]\text{Adv}_\text{Binding}(A_S) = \text{Pr}\begin{bmatrix}
\begin{array}{ccc}
\begin{array}{l}
\rm{Verify(c, m, d)} = \text{Accept} \\
\rm{Verify(c, m', d')} = \text{Accept}
\end{array}
& \rm{:} &
\begin{array}{l}
(c, m, m', d, d') \leftarrow \text{A}_\text{S} \rm{;} \\
m, m' \in \mathcal{M} \rm{;} \ \ \
m \ne m' \rm{;} \\
d, d' \in \mathcal{D} \rm{;} \ \
c \in \mathcal{C}
\end{array}
\end{array}
\end{bmatrix}
AdvBinding​(AS​)=Pr⎣⎡​Verify(c,m,d)=AcceptVerify(c,m′,d′)=Accept​​:​(c,m,m′,d,d′)←AS​;m,m′∈M;   m=m′;d,d′∈D;  c∈C​​​⎦⎤​

不诚实的接收者AR\text{A}_\text{R}AR​攻破隐藏属性的优势可以表示为：

AdvHiding(AR)=Pr[m=m′:m←$M; r←$R;(c,d)←Com(m,r);m′←AR(c)]\text{Adv}_\text{Hiding}(\text{A}_\text{R}) = \text{Pr}\begin{bmatrix}
\begin{array}{ccc}
\begin{array}{l}
m = m'
\end{array}
& \rm{:} &
\begin{array}{l}
m \overset{\$}{\leftarrow} \mathcal{M} \rm{;} \
r \overset{\$}{\leftarrow} \mathcal{R} \rm{;} \\
(c, d) \leftarrow \rm{Com}(m, r) \rm{;} \\
m' \leftarrow \text{A}_\text{R}(c)
\end{array}
\end{array}
\end{bmatrix}
AdvHiding​(AR​)=Pr⎣⎡​m=m′​​:​m←$M; r←$R;(c,d)←Com(m,r);m′←AR​(c)​​​⎦⎤​

除了上述我编的定义，记cm,rc_{m, r}cm,r​为Com(m,r)\rm{Com}(m, r)Com(m,r)得到的承诺值，目前还流传着其他的定义，常见的如（这里为了与上面的表述相一致，在不改变意思的情况下做了修改）：

- 绑定属性（定义一）：∀m,m′∈M, ∀r,r′∈R, m′≠m⇒cm,r≠cm′,r′\forall m,m' \in \mathcal{M},\ \forall r,r' \in \mathcal{R},\ m' \ne m \Rightarrow c_{m, r} \ne c_{m', r'}∀m,m′∈M, ∀r,r′∈R, m′=m⇒cm,r​=cm′,r′​。按我的理解，还可以被写作：

  AdvBinding′()=Pr[c=c′:m≠m′←$M;  r,r′←$R;(c,d)←Com(m,r);(c′,d′)←Com(m′,r′)]\text{Adv}^{'}_\text{Binding}() = \text{Pr}\begin{bmatrix}
  \begin{array}{ccc}
  \begin{array}{l}
  c = c'
  \end{array}
  & \rm{:} &
  \begin{array}{l}
  m \ne m' \overset{\$}{\leftarrow} \mathcal{M} \rm{;} \ \
  r, r' \overset{\$}{\leftarrow} \mathcal{R} \rm{;} \\
  (c, d) \leftarrow \rm{Com}(m, r) \rm{;} \\
  (c', d') \leftarrow \rm{Com}(m', r')
  \end{array}
  \end{array}
  \end{bmatrix}
  AdvBinding′​()=Pr⎣⎡​c=c′​​:​m=m′←$M;  r,r′←$R;(c,d)←Com(m,r);(c′,d′)←Com(m′,r′)​​​⎦⎤​
- 隐藏属性：通常会被简化表述为∀m,m′∈M, {cm,R}={cm′,R}\forall m,m' \in \mathcal{M},\ \{c_{m, \mathcal{R}}\} = \{c_{m', \mathcal{R}}\}∀m,m′∈M, {cm,R​}={cm′,R​}。按我的理解，还可以被写作（在AdvHiding(AR)=0\text{Adv}_\text{Hiding}(\text{A}_\text{R})=0AdvHiding​(AR​)=0时等号成立）：

  AdvHiding(AR)≤AdvHiding′()=Pr[Cm≠Cm′:m≠m′←$M;Cm={c ∣ (c,d)←Com(m,r); r∈R}Cm′={c′ ∣ (c′,d′)←Com(m′,r′); r′∈R}]\text{Adv}_\text{Hiding}(\text{A}_\text{R}) \le \text{Adv}^{'}_\text{Hiding}() = \text{Pr}\begin{bmatrix}
  \begin{array}{ccc}
  \begin{array}{l}
  \mathcal{C}_m \ne \mathcal{C}_{m'}
  \end{array}
  & \rm{:} &
  \begin{array}{l}
  m \ne m' \overset{\$}{\leftarrow} \mathcal{M} \rm{;} \\
  \mathcal{C}_m = \{c\ |\ (c, d) \leftarrow \rm{Com}(m, r)\rm{;}\ r \in \mathcal{R} \} \\
  \mathcal{C}_{m'} = \{c'\ |\ (c', d') \leftarrow \rm{Com}(m', r')\rm{;}\ r' \in \mathcal{R} \}
  \end{array}
  \end{array}
  \end{bmatrix}
  AdvHiding​(AR​)≤AdvHiding′​()=Pr⎣⎡​Cm​=Cm′​​​:​m=m′←$M;Cm​={c ∣ (c,d)←Com(m,r); r∈R}Cm′​={c′ ∣ (c′,d′)←Com(m′,r′); r′∈R}​​​⎦⎤​

这两个定义的好处是并不用考虑攻击者，即只要构造符合某种属性的Com\rm{Com}Com就可以构造出安全的承诺方案，而且使用在各种证明中都会更简洁，但遗憾的是目前并没有找到绑定属性中定义二的类似表述。AdvBinding′()\text{Adv}^{'}_\text{Binding}()AdvBinding′​()的表述很直观，几乎只是大白话的翻译。AdvHiding′()\text{Adv}^{'}_\text{Hiding}()AdvHiding′​()的大概意思是，若攻击者可以找到m≠m′m \ne m'm=m′使得Cm≠Cm′\mathcal{C}_m \ne \mathcal{C}_{m'}Cm​=Cm′​，那么就会存在r,r′∈Rr, r' \in \mathcal{R}r,r′∈R，使得cm,rc_{m, r}cm,r​、cm′,r′c_{m', r'}cm′,r′​可以区分mmm、m′m'm′。AdvHiding′()=0\text{Adv}^{'}_\text{Hiding}()=0AdvHiding′​()=0时，M\mathcal{M}M中的每个mmm承诺出来的承诺值分布都一样，那么攻击者拿到任何一个c∈Cc \in \mathcal{C}c∈C也不会知道是由哪一个或者哪几个m∈Mm \in \mathcal{M}m∈M产生的，自然也无法恢复出消息mmm，也即AdvHiding(AR)=0\text{Adv}_\text{Hiding}(\text{A}_\text{R})=0AdvHiding​(AR​)=0。

**也许**还可以写出另一个区分性的版本：

AdvHiding(AR)≤AdvHiding′′(AR)=∣Pr[b=b∗:m0≠m1←AR();b∗←${0,1}; r←$R;(c∗,d)←Com(mb∗,r);b←AROra(⋅)(c∗)]−12∣\text{Adv}_\text{Hiding}(\text{A}_\text{R}) \le \text{Adv}^{''}_\text{Hiding}(\text{A}_\text{R}) = \begin{vmatrix}
Pr\begin{bmatrix}
\begin{array}{ccc}
\begin{array}{l}
b = b^*
\end{array}
& \rm{:} &
\begin{array}{l}
m_0 \ne m_1 \leftarrow \text{A}_\text{R}() \rm{;} \\
b^* \overset{\$}{\leftarrow} \{0, 1\} \rm{;} \
r \overset{\$}{\leftarrow} \mathcal{R} \rm{;} \\
(c^*, d) \leftarrow \rm{Com}(m_{b^*}, r) \rm{;} \\
b \leftarrow \text{A}_\text{R}^{\rm{Ora}(·)}(c^*)
\end{array}
\end{array}
\end{bmatrix}
- \frac{1}{2}
\end{vmatrix}
AdvHiding​(AR​)≤AdvHiding′′​(AR​)=∣∣​Pr⎣⎡​b=b∗​​:​m0​=m1​←AR​();b∗←${0,1}; r←$R;(c∗,d)←Com(mb∗​,r);b←AROra(⋅)​(c∗)​​​⎦⎤​−21​​∣∣​

其中

Ora(m):={r←$R; (c,d)←Com(m,r);Output: (c,d)}\rm{Ora}(m) := \begin{Bmatrix}
\begin{array}{l}
r \overset{\$}{\leftarrow} \mathcal{R} \rm{;} \
(c, d) \leftarrow \rm{Com}(m, r) \rm{;} \\
\text{Output: } (c, d)
\end{array}
\end{Bmatrix}
Ora(m):={r←$R; (c,d)←Com(m,r);Output: (c,d)​​}

### 完美安全和计算上安全

上述的绑定和隐藏属性其实还各自分两个安全等级：完美（Perfect）安全和计算上（Computational）安全。所谓完美安全，就是即使是有无限能力（Unbounding）的攻击者也不可能攻破这个安全属性；所谓计算上安全，就是攻击者能攻破该属性的概率可以被忽略，或者说攻击者在多项式时间内不可能攻破。

有了上面的几个定义，这两个安全等级就很好解释了：

- 完美绑定（Perfectly Binding）：AdvBinding(AS)=0\text{Adv}_\text{Binding}(\text{A}_\text{S}) = 0AdvBinding​(AS​)=0，或者至少需要AdvBinding′()=0\text{Adv}^{'}_\text{Binding}() = 0AdvBinding′​()=0，因为前面说了定义二⇒定义一\rm{定义二} \Rightarrow \rm{定义一}定义二⇒定义一，定义一是定义二的一个必然条件；
- 计算上绑定（Computationally Binding）：AdvBinding(AS)=negl\text{Adv}_\text{Binding}(\text{A}_\text{S}) = \rm{negl}AdvBinding​(AS​)=negl，或者至少需要AdvBinding′()=negl\text{Adv}^{'}_\text{Binding}() = \rm{negl}AdvBinding′​()=negl，其中negl\rm{negl}negl为可忽略（Negligible）；
- 完美隐藏（Perfectly Hiding）：AdvHiding(AR)=0\text{Adv}_\text{Hiding}(\text{A}_\text{R}) = 0AdvHiding​(AR​)=0，或者AdvHiding′()=0\text{Adv}^{'}_\text{Hiding}() = 0AdvHiding′​()=0；
- 计算上隐藏（Computationally Hiding）：AdvHiding(AR)=negl\text{Adv}_\text{Hiding}(\text{A}_\text{R}) = \rm{negl}AdvHiding​(AR​)=negl，或者AdvHiding′()=negl\text{Adv}^{'}_\text{Hiding}() = \rm{negl}AdvHiding′​()=negl。

明显，完美安全的安全性比计算上安全的安全性高，但坏消息是，**不能同时实现完美绑定和完美隐藏**，粗略的论证如下：假设AdvBinding′()=0\text{Adv}^{'}_\text{Binding}() = 0AdvBinding′​()=0且AdvHiding′()=0\text{Adv}^{'}_\text{Hiding}() = 0AdvHiding′​()=0，首先根据AdvHiding′()=0\text{Adv}^{'}_\text{Hiding}() = 0AdvHiding′​()=0会有：

∀m≠m′∈M;{c ∣ (c,d)←Com(m,r); r∈R}={c′ ∣ (c′,d′)←Com(m′,r′); r′∈R}\forall m \ne m' \in \mathcal{M} \rm{;} \\
\{c\ |\ (c, d) \leftarrow \rm{Com}(m, r)\rm{;}\ r \in \mathcal{R} \} =
\{c'\ |\ (c', d') \leftarrow \rm{Com}(m', r')\rm{;}\ r' \in \mathcal{R} \}
∀m=m′∈M;{c ∣ (c,d)←Com(m,r); r∈R}={c′ ∣ (c′,d′)←Com(m′,r′); r′∈R}

由两个集合的相等可以推出：

∀m≠m′∈M;  ∃r,r′∈R;s.t.  c=c′;  (c,d)←Com(m,r);  (c′,d′)←Com(m′,r′)\forall m \ne m' \in \mathcal{M} \rm{;} \ \
\exist r, r' \in \mathcal{R} \rm{;} \\
s.t.\ \ c = c' \rm{;}\ \ (c, d) \leftarrow \rm{Com}(m, r)\rm{;}\ \ (c', d') \leftarrow \rm{Com}(m', r')
∀m=m′∈M;  ∃r,r′∈R;s.t.  c=c′;  (c,d)←Com(m,r);  (c′,d′)←Com(m′,r′)

而\rm{Adv}^{'}_\rm{Binding}() = 0会有：

∀m≠m′∈M;  ∀r,r′∈R;c≠c′;  (c,d)←Com(m,r);  (c′,d′)←Com(m′,r′)\forall m \ne m' \in \mathcal{M} \rm{;} \ \
\forall r, r' \in \mathcal{R} \rm{;} \\
c \ne c' \rm{;}\ \ (c, d) \leftarrow \rm{Com}(m, r)\rm{;}\ \ (c', d') \leftarrow \rm{Com}(m', r')
∀m=m′∈M;  ∀r,r′∈R;c=c′;  (c,d)←Com(m,r);  (c′,d′)←Com(m′,r′)

两者矛盾，所以AdvBinding′()=0\text{Adv}^{'}_\text{Binding}() = 0AdvBinding′​()=0和AdvHiding′()=0\text{Adv}^{'}_\text{Hiding}() = 0AdvHiding′​()=0不能同时成立，完美绑定和完美隐藏不能同时实现。

所以在构造承诺方案时，通常会选择“完美绑定+计算上隐藏”或者“计算上绑定+完美隐藏”的组合，实在没办法的情况下才会选择“计算上绑定+计算上隐藏”的组合。

## 模棱两可和提取

模棱两可和提取是两个后门属性，常用于构造通用可组合（UC）安全的承诺方案：

- **模棱两可（Equivocality）属性**：指在知道且仅在知道某个后门值时，可以对一个已经对一个消息mmm做出的承诺在打开时解释为任意不同消息m′m'm′的承诺，且不被接收方发现，即根据m≠m′∈M;m \ne m' \in \mathcal{M}\text{;}m=m′∈M; r∈R;r \in \mathcal{R}\text{;}r∈R;，可以计算出d′∈Dd' \in \mathcal{D}d′∈D，使得Verify(cm,r,m′,d′)=Accept\text{Verify}(c_{m, r}, m', d') = \text{Accept}Verify(cm,r​,m′,d′)=Accept。
- **提取（Extractability）属性**：指在知道且仅在知道某个后门值时，可以仅根据承诺值cm,⋅c_{m, ·}cm,⋅​提取消息mmm。

由于后门的存在，构造满足模棱两可或提取的承诺方案通常会使用公钥系统，即会有一个密钥生成函数Gen\rm{Gen}Gen生成一个公钥和后门的对(pk,td)(pk, td)(pk,td)，在仅知道公钥pkpkpk的情况下无法（或计算上不能）恢复后门tdtdtd，Com\rm{Com}Com操作和Verify\rm{Verify}Verify操作均需要使用公钥pkpkpk，记作Compk\rm{Com}_{pk}Compk​和Verifypk\rm{Verify}_{pk}Verifypk​。

下面说一下形式化定义，同样由于在现有文献中没找到详细的定义，于是就按照自己的理解编一个：

- 密钥生成：(pk,td)←Gen(1κ)(pk, td) \leftarrow \rm{Gen}(1^\kappa)(pk,td)←Gen(1κ)，其中1κ1^\kappa1κ为安全系数；
- 模棱两可：(c,d)←Compk(m,r)(c, d) \leftarrow \rm{Com}_{pk}(m, r)(c,d)←Compk​(m,r)，m≠m′∈Mm \ne m' \in \mathcal{M}m=m′∈M，r∈Rr \in \mathcal{R}r∈R，(c,d)←Com(m,r)(c, d) \leftarrow \rm{Com}(m, r)(c,d)←Com(m,r)，则d′←Equivtd(m,m′,d)d' \leftarrow \rm{Equiv}_{td}(m, m', d)d′←Equivtd​(m,m′,d)，其中d′∈Dd' \in \mathcal{D}d′∈D且Verifypk(c,m′,d′)=Accept\rm{Verify}_{pk}(c, m', d') = \text{Accept}Verifypk​(c,m′,d′)=Accept，由于不能被接收方发现做了假承诺，还需要∃r′∈R s.t. Compk(m′,r′)=(c,d′)\exist r' \in \mathcal{R}\ s.t.\ \rm{Com}_{pk}(m', r') = (c, d')∃r′∈R s.t. Compk​(m′,r′)=(c,d′)（或者说不存在这样的r′r'r′的概率可忽略？又或者存在但是接收方能找到的概率可忽略？）；
- 提取：(c,d)←Compk(m,r)(c, d) \leftarrow \rm{Com}_{pk}(m, r)(c,d)←Compk​(m,r)，m≠m′∈Mm \ne m' \in \mathcal{M}m=m′∈M，r∈Rr \in \mathcal{R}r∈R，则m←Extratd(c)m \leftarrow \rm{Extra}_{td}(c)m←Extratd​(c)。

由于在通用可组合框架中，Equivtd\rm{Equiv}_{td}Equivtd​和Extratd\rm{Extra}_{td}Extratd​都是由模拟者（Simulator）操作的，结合通用可组合框架中的证明套路，还可以借助模拟者的优势给出定义：

- 模拟者的模棱两可优势：

  AdvEquiv(SS)=Pr[Verifypk(c,m′,d′)=Accept:c←SS(); c∈C;m′←$M;d′←SStd(m′)]≥1−negl\text{Adv}_\text{Equiv}(\text{S}_\text{S}) = Pr\begin{bmatrix}
  \begin{array}{ccc}
  \begin{array}{l}
  \rm{Verify}_{pk}(c, m', d') = \text{Accept}
  \end{array}
  & \rm{:} &
  \begin{array}{l}
  c \leftarrow \text{S}_\text{S}() \rm{;} \
  c \in \mathcal{C} \rm{;} \\
  m' \overset{\$}{\leftarrow} \mathcal{M} \rm{;} \\
  d' \leftarrow \text{S}_\text{S}^{td}(m')
  \end{array}
  \end{array}
  \end{bmatrix}
  \ge 1 - \rm{negl}
  AdvEquiv​(SS​)=Pr⎣⎡​Verifypk​(c,m′,d′)=Accept​​:​c←SS​(); c∈C;m′←$M;d′←SStd​(m′)​​​⎦⎤​≥1−negl
- 模拟者的提取优势：

  AdvExtra(SR)=Pr[m=m′:m←$M;  r←$R;(c,d)←Compk(m,r);m′←SStd(c)]≥1−negl\text{Adv}_\text{Extra}(\text{S}_\text{R}) = Pr\begin{bmatrix}
  \begin{array}{ccc}
  \begin{array}{l}
  m = m'
  \end{array}
  & \rm{:} &
  \begin{array}{l}
  m \overset{\$}{\leftarrow} \mathcal{M} \rm{;} \ \
  r \overset{\$}{\leftarrow} \mathcal{R} \rm{;} \\
  (c, d) \leftarrow \rm{Com}_{pk}(m, r) \rm{;} \\
  m' \leftarrow \text{S}_\text{S}^{td}(c)
  \end{array}
  \end{array}
  \end{bmatrix}
  \ge 1 - \rm{negl}
  AdvExtra​(SR​)=Pr⎣⎡​m=m′​​:​m←$M;  r←$R;(c,d)←Compk​(m,r);m′←SStd​(c)​​​⎦⎤​≥1−negl

模棱两可和提取属性的存在直观上好像会分别和前文的绑定属性和隐藏属性相矛盾，从而影响协议的安全性，但其实不然，因为模棱两可和提取均需要知道后门，而在实际的协议设计中，密钥是由一个安全的第三方生成、分发和保管的（如UC框架中的承诺方案），安全第三方并不会泄露后门，而仅知道公钥pkpkpk的情况下后门无法（或计算上不能）被恢复，所以Equivtd\rm{Equiv}_{td}Equivtd​和Extratd\rm{Extra}_{td}Extratd​方法仅有安全第三方可以使用，但这个第三方并不会攻击协议的参与方，所以协议还是安全的。

但是后门的存在会对完美安全属性有影响，结果是，**若承诺方案可模棱两可，则不能实现完美绑定；若可提取，则不能实现完美隐藏**。完美安全要求的是“无限能力的攻击者也不可能攻破”，而无限能力的攻击者是可以算出后门的，所以自然地，若协议有模棱两可属性，则无限能力的攻击者可以实现Equivtd\rm{Equiv}_{td}Equivtd​，从而可以对不同的消息做出相同的承诺，攻破完美绑定属性；类似地，若协议有提取属性，则无限能力的攻击者可以实现Extratd\rm{Extra}_{td}Extratd​，从而可以根据承诺值恢复消息，攻破完美隐藏属性。

更进一步，**直觉上**（其实这里的证明我也不太确定是否正确，所以只是直觉上），**只有实现了完美绑定才会有提取属性；只有实现了完美隐藏才会有模棱两可**。首先假设协议拥有提取属性，但是没有完美绑定属性，则会存在m≠m′∈Mm \ne m' \in \mathcal{M}m=m′∈M和r,r′∈Rr, r' \in \mathcal{R}r,r′∈R，使得cm,r=cm′,r′c_{m, r} = c_{m', r'}cm,r​=cm′,r′​，那么在提取cm,rc_{m, r}cm,r​或者cm′,r′c_{m', r'}cm′,r′​时，就会有mmm和m′m'm′两种可能，攻击者无法分辨哪个才是诚实发送方真正承诺的消息，所以若没有完美绑定属性则没有提取属性；类似地，假设协议拥有模棱两可属性，但是没有隐藏属性，则会存在m,m′∈Mm,m' \in \mathcal{M}m,m′∈M使得 {cm,R}≠{cm′,R}\ \{c_{m, \mathcal{R}}\} \ne \{c_{m', \mathcal{R}}\} {cm,R​}={cm′,R​}，也即存在r∈Rr \in \mathcal{R}r∈R，使得cm,r∉{cm′,R}c_{m, r} \not\in \{c_{m', \mathcal{R}}\}cm,r​∈{cm′,R​}，则不存在r′∈Rr' \in \mathcal{R}r′∈R使得Compk(m′,r′)=(c,d′)\rm{Com}_{pk}(m', r') = (c, d')Compk​(m′,r′)=(c,d′)，即如果恰好选择到这样的mmm和m′m'm′时，模棱两可会被接收者发现进而失败，所以若没有完美隐藏属性则没有模棱两可属性。

由于前文论证了“不能同时实现完美绑定和完美隐藏”，所以结合可以推出提取属性和模棱两可属性直觉上也不能同时实现。

## 从函数性质看安全属性

下面给出一些可能的非通用可组合框架（Plain Model）下的承诺方案构造思路，这里首先分析完美绑定或者完美隐藏的一些特性。

### 从单射函数到完美绑定

复习一下完美绑定的一个必要条件，∀m,m′∈M, ∀r,r′∈R, m′≠m⇒cm,r≠cm′,r′\forall m,m' \in \mathcal{M},\ \forall r,r' \in \mathcal{R},\ m' \ne m \Rightarrow c_{m, r} \ne c_{m', r'}∀m,m′∈M, ∀r,r′∈R, m′=m⇒cm,r​=cm′,r′​，然后对比一下单射函数的定义：

∀a,b∈X, a≠b⇒f(a)≠f(b)\forall a, b \in \mathcal{X},\ a \ne b \Rightarrow f(a) \ne f(b)
∀a,b∈X, a=b⇒f(a)=f(b)

可以看出两者的表述是相似的，也就是说，如果令Comc(m,r)→cm,r\rm{Com}^c(m, r) \rightarrow c_{m, r}Comc(m,r)→cm,r​，只有Comc(m,r)\rm{Com}^c(m, r)Comc(m,r)可被构造为一个单射函数，该承诺方案才会拥有完美绑定属性。或者换个说法，令Comrc(m)→cm,r\rm{Com}_{r}^c(m) \rightarrow c_{m, r}Comrc​(m)→cm,r​，需要符合下面两点：

- ∀m,m′∈M; ∀r∈R; m≠m′⇒Comrc(m)≠Comrc(m′)\forall m, m' \in \mathcal{M}\rm{;}\ \forall r \in \mathcal{R}\rm{;}\ m \ne m' \Rightarrow \rm{Com}_{r}^c(m) \ne \rm{Com}_{r}^c(m')∀m,m′∈M; ∀r∈R; m=m′⇒Comrc​(m)=Comrc​(m′)；
- ∀r,r′∈R,r≠r′⇒{Comrc(M)}∩{Comr′c(M)}=∅\forall r, r' \in \mathcal{R}, r \ne r' \Rightarrow \{\rm{Com}_{r}^c(\mathcal{M})\} \cap \{\rm{Com}_{r'}^c(\mathcal{M})\} = \empty∀r,r′∈R,r=r′⇒{Comrc​(M)}∩{Comr′c​(M)}=∅。

简单论证一下：假设存在m≠m′∈Mm \ne m' \in \mathcal{M}m=m′∈M和r,r′∈Rr, r' \in \mathcal{R}r,r′∈R使得Comrc(m)=Comr′c(m′)\rm{Com}_{r}^c(m) = \rm{Com}_{r'}^c(m')Comrc​(m)=Comr′c​(m′)，由第二点的两集合无交集可得只能r=r′r = r'r=r′，即Comrc(m)=Comrc(m′)\rm{Com}_{r}^c(m) = \rm{Com}_{r}^c(m')Comrc​(m)=Comrc​(m′)，由第一点的单射可得只能m=m′m = m'm=m′，与假设矛盾，所以这样不同的mmm和m′m'm′不存在，即推出∀m,m′∈M, ∀r,r′∈R, m′≠m⇒cm,r≠cm′,r′\forall m,m' \in \mathcal{M},\ \forall r,r' \in \mathcal{R},\ m' \ne m \Rightarrow c_{m, r} \ne c_{m', r'}∀m,m′∈M, ∀r,r′∈R, m′=m⇒cm,r​=cm′,r′​。另外，若令Commc(r)→cm,r\rm{Com}_{m}^c(r) \rightarrow c_{m, r}Commc​(r)→cm,r​，也可以推出类似的条件。

根据以上推出的特性，可以尝试粗略地设计一种完美绑定的承诺方案的通用构造。假设FFF是一个函数簇，对于所有的r∈Rr\in \mathcal{R}r∈R，Fr:M→FF_r:\mathcal{M} \rightarrow \mathcal{F}Fr​:M→F，G:R→GG: \mathcal{R} \rightarrow \mathcal{G}G:R→G是两个单射的函数，则一种完美绑定的承诺方案可以这样设计：

A Toy Commitment Scheme with Perfectly BindingCommit:Open:Sender(m)              Receiverr←$Rf=Fr(m)g=G(r)c=(f,g)⟶c⋮d=r⟶m, dIf f=Fd(m) and g=G(d)→AcceptOtherwise→Reject\text{A Toy Commitment Scheme with Perfectly Binding} \\
\begin{array}{|lc|}
\hline \\
\begin{array}{c}
\rm{Commit: } \\ \\ \\ \\ \\ \\ \\ \rm{Open: } \\ \\ \\ \\
\end{array} &
\begin{array}{lcl}
\mathrm{Sender}(m) & \ \ \ \ \ \ \ \ \ \ \ \ \ \ & \mathrm{Receiver} \\
\begin{array}{l}
r \overset{\$}{\leftarrow} \mathcal{R} \\
f = F_r(m) \\
g = G(r) \\
c = (f, g)
\end{array} & & \\
& \overset{c}{\longrightarrow} & \\
\vdots & & \\ \\
\begin{array}{l} d = r \end{array} & & \\
& \overset{m,\ d}{\longrightarrow} & \\
& & \begin{array}{lll}
\text{If } f = F_d(m) \text{ and } g = G(d) & \rightarrow & \text{Accept} \\
\text{Otherwise} & \rightarrow & \text{Reject}
\end{array} \\
\end{array} \\
\hline
\end{array}
A Toy Commitment Scheme with Perfectly BindingCommit:Open:​​Sender(m)r←$Rf=Fr​(m)g=G(r)c=(f,g)​⋮d=r​​              ⟶c​⟶m, d​​ReceiverIf f=Fd​(m) and g=G(d)Otherwise​→→​AcceptReject​​​​

注：以上的构造只能保证完美绑定属性，如果还要计算上隐藏属性的话，还需要FFF和GGG拥有其他的性质。

以上完美绑定属性的论证并不难，首先假设攻击者可攻破完美绑定属性，则可以找到一个与mmm不同的m′∈Mm' \in \mathcal{M}m′∈M，使得接收者输出接受；而若接收者输出接受则必须f=Fd(m)f = F_d(m)f=Fd​(m)且g=G(d)g = G(d)g=G(d)，由于GGG是单射的且d=rd=rd=r，即f=Fr(m)f = F_r(m)f=Fr​(m)；所以若攻击者可以攻破完美绑定，即可以找到m′≠mm' \ne mm′=m使得Fr(m′)=f=Fr(m)F_r(m') = f = F_r(m)Fr​(m′)=f=Fr​(m)，和FrF_rFr​的单射属性相矛盾，所以不存在这样的攻击者。

可以参考实际的例子，ElGamal承诺方案就是利用类似的思路构造的。令G=<g>\mathbb{G} = <g>G=<g>是一个素数qqq阶的循环群，h,g∈Gh, g \in \mathbb{G}h,g∈G是两个随机的生成元，消息m∈Gm \in \mathbb{G}m∈G，则ElGamal承诺方案可以表示为：

ElGamal Commitment SchemeCommit:Open:Sender(m)              Receiverr←$Zqc0=mhrc1=grc=(c0,c1)⟶c⋮d=r⟶m, dIf c=(mhr,gr)→AcceptOtherwise→Reject\text{ElGamal Commitment Scheme} \\
\begin{array}{|lc|}
\hline \\
\begin{array}{c}
\rm{Commit: } \\ \\ \\ \\ \\ \\ \\ \rm{Open: } \\ \\ \\ \\
\end{array} &
\begin{array}{lcl}
\mathrm{Sender}(m) & \ \ \ \ \ \ \ \ \ \ \ \ \ \ & \mathrm{Receiver} \\
\begin{array}{l}
r \overset{\$}{\leftarrow} \mathbb{Z}_q \\
c_0 = mh^r \\
c_1 = g^r \\
c = (c_0, c_1)
\end{array} & & \\
& \overset{c}{\longrightarrow} & \\
\vdots & & \\ \\
\begin{array}{l} d = r \end{array} & & \\
& \overset{m,\ d}{\longrightarrow} & \\
& & \begin{array}{lll}
\text{If } c = (mh^r, g^r) & \rightarrow & \text{Accept} \\
\text{Otherwise} & \rightarrow & \text{Reject}
\end{array} \\
\end{array} \\
\hline
\end{array}
ElGamal Commitment SchemeCommit:Open:​​Sender(m)r←$Zq​c0​=mhrc1​=grc=(c0​,c1​)​⋮d=r​​              ⟶c​⟶m, d​​ReceiverIf c=(mhr,gr)Otherwise​→→​AcceptReject​​​​

令Fr(m)=mhrF_r(m) = mh^rFr​(m)=mhr、G(r)=grG(r) = g^rG(r)=gr这就是上面通用构造的一个实例化，显然Fr(m)F_r(m)Fr​(m)和G(r)G(r)G(r)都是单射函数。

### 从满射函数到完美隐藏

先复习一下完美隐藏的定义：∀m,m′∈M, {cm,R}={cm′,R}\forall m,m' \in \mathcal{M},\ \{c_{m, \mathcal{R}}\} = \{c_{m', \mathcal{R}}\}∀m,m′∈M, {cm,R​}={cm′,R​}，这里假设C\mathcal{C}C中不包含多余的承诺值，即C={cm,r ∣ m∈M; r∈R}\mathcal{C} = \{ c_{m, r}\ |\ m \in \mathcal{M}\rm{;}\ r \in \mathcal{R} \}C={cm,r​ ∣ m∈M; r∈R}，则可以得到∀m∈M, {cm,R}=C\forall m \in \mathcal{M},\ \{c_{m, \mathcal{R}}\} = \mathcal{C}∀m∈M, {cm,R​}=C，也即∀m∈M; ∀c∈C;\forall m \in \mathcal{M}\rm{;}\ \forall c \in \mathcal{C}\rm{;}∀m∈M; ∀c∈C; ∃r∈R\exist r \in \mathcal{R}∃r∈R s.t. cm,r=cs.t.\ c_{m, r} = cs.t. cm,r​=c。类似地，对比满射的定义，设F:X→YF: \mathcal{X} \to \mathcal{Y}F:X→Y，则：

∀y∈Y; ∃x∈X; s.t. F(x)=y\forall y \in \mathcal{Y}\rm{;}\ \exist x \in \mathcal{X}\rm{;}\ s.t.\ F(x)=y
∀y∈Y; ∃x∈X; s.t. F(x)=y

两个表述是相似的，如果令Commc(r)→cm,r\rm{Com}_{m}^c(r) \rightarrow c_{m, r}Commc​(r)→cm,r​，则当且仅当对所有m∈Mm \in \mathcal{M}m∈M，Commc(r)\rm{Com}_{m}^c(r)Commc​(r)满射到C\mathcal{C}C时，承诺方案拥有完美隐藏属性。

首先论证⇒\Rightarrow⇒方向：若对所有m∈Mm \in \mathcal{M}m∈M，Commc(r)\rm{Com}_{m}^c(r)Commc​(r)满射到C\mathcal{C}C，则∀m∈M; ∀c∈C; ∃r∈R s.t.Commc(r)=c\forall m \in \mathcal{M}\rm{;}\ \forall c \in \mathcal{C}\rm{;}\ \exist r \in \mathcal{R}\ s.t. \rm{Com}_{m}^c(r)=c∀m∈M; ∀c∈C; ∃r∈R s.t.Commc​(r)=c，即符合上面的完美隐藏定义推导；

接着论证⇐\Leftarrow⇐方向：假设存在某个m∈Mm \in \mathcal{M}m∈M使得Commc(r)\rm{Com}_{m}^c(r)Commc​(r)不满射到C\mathcal{C}C，则存在m′∈Mm' \in \mathcal{M}m′∈M和r′∈Rr' \in \mathcal{R}r′∈R，使得c′=Comm′c(r′)∉{Commc(R)}c' = \rm{Com}_{m'}^c(r') \not\in \{ \rm{Com}_{m}^c(\mathcal{R}) \}c′=Comm′c​(r′)∈{Commc​(R)}，可得c′∈({Comm′c(R)}−{Commc(R)})≠∅c' \in (\{ \rm{Com}_{m'}^c(\mathcal{R}) \} - \{ \rm{Com}_{m}^c(\mathcal{R}) \}) \ne \emptyc′∈({Comm′c​(R)}−{Commc​(R)})=∅，即存在m′∈Mm' \in \mathcal{M}m′∈M和r′∈Rr' \in \mathcal{R}r′∈R，使得{Comm′c(R)}≠{Commc(R)}\{ \rm{Com}_{m'}^c(\mathcal{R}) \} \ne \{ \rm{Com}_{m}^c(\mathcal{R}) \}{Comm′c​(R)}={Commc​(R)}，和完美隐藏的定义相悖，所以不存在这样的mmm。

根据以上推出的特性，下面尝试粗略地设计一种完美隐藏的承诺方案的通用构造。假设FFF是一个函数簇，对于所有的m∈Mm\in \mathcal{M}m∈M，FmF_mFm​都能从R\mathcal{R}R满射到C\mathcal{C}C，则一种完美隐藏的承诺方案可以这样设计：

A Toy Commitment Scheme with Perfectly HidingCommit:Open:Sender(m)              Receiverr←$Rc=Fm(r)⟶c⋮d=r⟶m, dIf c=Fm(d)→AcceptOtherwise→Reject\text{A Toy Commitment Scheme with Perfectly Hiding} \\
\begin{array}{|lc|}
\hline \\
\begin{array}{c}
\rm{Commit: } \\ \\ \\ \\ \\ \\ \rm{Open: } \\ \\ \\ \\
\end{array} &
\begin{array}{lcl}
\mathrm{Sender}(m) & \ \ \ \ \ \ \ \ \ \ \ \ \ \ & \mathrm{Receiver} \\
\begin{array}{l}
r \overset{\$}{\leftarrow} \mathcal{R} \\
c = F_m(r)
\end{array} & & \\
& \overset{c}{\longrightarrow} & \\
\vdots & & \\ \\
\begin{array}{l} d = r \end{array} & & \\
& \overset{m,\ d}{\longrightarrow} & \\
& & \begin{array}{lll}
\text{If } c = F_m(d) & \rightarrow & \text{Accept} \\
\text{Otherwise} & \rightarrow & \text{Reject}
\end{array} \\
\end{array} \\
\hline
\end{array}
A Toy Commitment Scheme with Perfectly HidingCommit:Open:​​Sender(m)r←$Rc=Fm​(r)​⋮d=r​​              ⟶c​⟶m, d​​ReceiverIf c=Fm​(d)Otherwise​→→​AcceptReject​​​​

注：以上的构造只能保证完美隐藏属性，如果还要计算上隐藏属性的话，还需要FFF拥有其他的性质。

以上完美隐藏属性的论证也不难，假设攻击者可以攻破完美隐藏属性，则可以仅根据c=Fm(r)c = F_m(r)c=Fm​(r)恢复mmm，但由于∀m∗∈M\forall m^* \in \mathcal{M}∀m∗∈M，Fm∗F_{m^*}Fm∗​满射到C\mathcal{C}C，即对于任意的m∗∈Mm^* \in \mathcal{M}m∗∈M，都可能存在r∗∈Rr^* \in \mathcal{R}r∗∈R使得Fm∗(r∗)=cF_{m^*}(r^*) = cFm∗​(r∗)=c，所以攻击者不可能知道ccc是由哪个m∗m^*m∗选出的函数所映射的。

来个实际的例子，Pedersen承诺方案就是利用类似的思路构造承诺方案的。令G=<g>\mathbb{G} = <g>G=<g>是一个素数qqq阶的循环群，h,g∈Gh, g \in \mathbb{G}h,g∈G是两个随机的生成元，消息m∈Zqm \in \mathbb{Z}_qm∈Zq​，则Pedersen承诺方案可以表示为：

Pedersen Commitment SchemeCommit:Open:Sender(m)              Receiverr←$Zqc=gmhr⟶c⋮d=r⟶m, dIf c=gmhd→AcceptOtherwise→Reject\text{Pedersen Commitment Scheme} \\
\begin{array}{|lc|}
\hline \\
\begin{array}{c}
\rm{Commit: } \\ \\ \\ \\ \\ \\ \\ \rm{Open: } \\ \\ \\ \\
\end{array} &
\begin{array}{lcl}
\mathrm{Sender}(m) & \ \ \ \ \ \ \ \ \ \ \ \ \ \ & \mathrm{Receiver} \\
\begin{array}{l}
r \overset{\$}{\leftarrow} \mathbb{Z}_q \\
c = g^mh^r
\end{array} & & \\
& \overset{c}{\longrightarrow} & \\
\vdots & & \\ \\
\begin{array}{l} d = r \end{array} & & \\
& \overset{m,\ d}{\longrightarrow} & \\
& & \begin{array}{lll}
\text{If } c = g^mh^d & \rightarrow & \text{Accept} \\
\text{Otherwise} & \rightarrow & \text{Reject}
\end{array} \\
\end{array} \\
\hline
\end{array}
Pedersen Commitment SchemeCommit:Open:​​Sender(m)r←$Zq​c=gmhr​⋮d=r​​              ⟶c​⟶m, d​​ReceiverIf c=gmhdOtherwise​→→​AcceptReject​​​​

令Fm(r)=gmhrF_m(r) = g^mh^rFm​(r)=gmhr，这就是上面构造的一个实例化。显然对于所有m∈Zqm \in \mathbb{Z}_qm∈Zq​，FmF_mFm​满射到G\mathbb{G}G，因为∣Zq∣=∣G∣=q|\mathbb{Z}_q| = |\mathbb{G}| = q∣Zq​∣=∣G∣=q，假设存在某个m∈Gm \in \mathbb{G}m∈G使得FmF_mFm​不满射到G\mathbb{G}G，则存在r≠r′∈Zqr \ne r' \in \mathbb{Z}_qr=r′∈Zq​，使得Fm(r)=Fm(r′)F_m(r) = F_m(r')Fm​(r)=Fm​(r′)，即gmhr≡gmhr′g^mh^r \equiv g^mh^{r'}gmhr≡gmhr′ (in G)(\rm{in}\ \mathbb{G})(in G)，也即hr≡hr′ (in G)h^r \equiv h^{r'}\ (\rm{in}\ \mathbb{G})hr≡hr′ (in G)，由于hhh是G\mathbb{G}G的生成元，即当且仅当r=r′r = r'r=r′时成立，与假设矛盾。

### 从单向函数到计算上安全

计算上安全的构造则没有那么直观，因为计算上安全要求是攻击成功的概率可忽略，就需要把安全性规约到某个难题上，但现有的难题五花八门，很难找到一种“模板”的构造方法。但也许可以用单向函数（One-way Function）做个尝试，首先看一下单向函数的定义：若函数f:X→Yf: \mathcal{X} \to \mathcal{Y}f:X→Y是单向函数，则任何多项式算法FFF算出fff的伪逆（Pseudo Inverse）的概率可忽略，即

Pr[f(F(f(x)))=f(x)]≤negl\rm{Pr}[f(F(f(x))) = f(x)] \le \rm{negl}
Pr[f(F(f(x)))=f(x)]≤negl

首先单向函数可以很直观地推出计算上隐藏属性，假设Comrc(m):M→C\rm{Com}_r^c(m): \mathcal{M} \to \mathcal{C}Comrc​(m):M→C是单向函数，若攻击者AR\text{A}_\text{R}AR​可以在多项式时间内攻破隐藏属性，则会有AR(Comrc(m))=m\text{A}_\text{R}(\rm{Com}_r^c(m)) = mAR​(Comrc​(m))=m，即Pr[Comrc(AR(Comrc(m)))=Comrc(m)]>negl\rm{Pr}[\rm{Com}_r^c(\text{A}_\text{R}(\rm{Com}_r^c(m))) = \rm{Com}_r^c(m)] > \rm{negl}Pr[Comrc​(AR​(Comrc​(m)))=Comrc​(m)]>negl，可以调用AR\text{A}_\text{R}AR​攻击Comrc(m)\rm{Com}_r^c(m)Comrc​(m)的单向性，即计算上隐藏的安全性可规约到Comrc(m)\rm{Com}_r^c(m)Comrc​(m)的单向性。

计算上绑定的规约则每那么直观，可能需要先定义一个更宽松的绑定属性，在AdvBinding\text{Adv}_\text{Binding}AdvBinding​的定义中，攻击者AS\text{A}_\text{S}AS​需要在同一时间给出mmm和m′m'm′，但承诺方案中真正攻击的流程也许并不是这样的，比如在通用可组合框架的证明过程中的模拟者，需要先生成一个承诺值c∈Cc \in \mathcal{C}c∈C，然后由环境给出消息m′∈Mm' \in \mathcal{M}m′∈M，然后再由模拟者生成d′d'd′把ccc打开为m′m'm′的承诺。根据这个流程，可以给出以下定义：

AdvBindinglossy(AS)=Pr[Verify(c,m′,d′)=Accept:c←AS();  c∈C;m′←$M;d′←ASm′(c);  d′∈D;]\text{Adv}^\text{lossy}_\text{Binding}(\text{A}_\text{S}) = Pr\begin{bmatrix}
\begin{array}{ccc}
\begin{array}{l}
\rm{Verify(c, m', d')} = \text{Accept}
\end{array}
& \rm{:} &
\begin{array}{l}
c \leftarrow \text{A}_\text{S}() \rm{;} \ \
c \in \mathcal{C} \rm{;} \\
m' \overset{\$}{\leftarrow} \mathcal{M} \rm{;} \\
d' \leftarrow \text{A}^{m'}_\text{S}(c) \rm{;} \ \
d' \in \mathcal{D} \rm{;} \\
\end{array}
\end{array}
\end{bmatrix}
AdvBindinglossy​(AS​)=Pr⎣⎡​Verify(c,m′,d′)=Accept​​:​c←AS​();  c∈C;m′←$M;d′←ASm′​(c);  d′∈D;​​​⎦⎤​

这里由于m′m'm′是随机选择而不是让攻击者选择，所以定义变宽松了而且安全性也变弱，但是证明时的可操作空间也更大。现在假设Commc(r):R→C\rm{Com}_m^c(r): \mathcal{R} \to \mathcal{C}Commc​(r):R→C是单向函数，且假设在构造时令d=rd=rd=r（或者使用类似的构造），假设Verify(c∗,m,r):=Commc(r)=?c\rm{Verify}(c^*, m, r) := \rm{Com}_m^c(r) \overset{?}{=} cVerify(c∗,m,r):=Commc​(r)=?c的运算并对比得出的值是否和承诺值ccc相等。因为AS\text{A}_\text{S}AS​在生成ccc时并不知道m′m'm′的任何信息，所以对于Comm′\rm{Com}_{m'}Comm′​来说ccc是一个完全随机的像，而在选出m′m'm′后，若AS\text{A}_\text{S}AS​输出的d′d'd′可以通过验证，则Comm′(d′)=c\rm{Com}_{m'}(d') = cComm′​(d′)=c，即有Pr[Comm′c(AS(c))=c]>negl\rm{Pr}[\rm{Com}_{m'}^c(\text{A}_\text{S}(c)) = c] > \rm{negl}Pr[Comm′c​(AS​(c))=c]>negl，和Commc\rm{Com}_m^cCommc​是单向函数的假设冲突。虽然论证如是说，但由于不能自由控制ccc的选取，并不能直观地进行规约，所以这里的证明能否通过还需要斟酌。

### 从陷门置换到后门属性

由于模棱两可和提取这两个后门属性都需要一个后门值，所以考虑后门属性的构造时，最先想到的会是陷门函数（Trapdoor Function）。陷门函数本身也是一个单向函数，单向函数要求求出伪逆的概率可忽略，而陷门函数则说，如果知道后门的话，则存在可以容易地求出逆（或伪逆）的逆函数，假设F:X→YF: \mathcal{X} \to \mathcal{Y}F:X→Y是陷门函数、Gen\rm{Gen}Gen是密钥生成函数、Invert\rm{Invert}Invert是逆函数，则：

- (pk,td)←Gen(1κ)(pk, td) \leftarrow \rm{Gen}(1^\kappa)(pk,td)←Gen(1κ)；
- x′←Inverttd(Fpk(x)), Fpk(x)=Fpk(x′)x' \leftarrow \rm{Invert}_{td}(F_{pk}(x)),\ F_{pk}(x) = F_{pk}(x')x′←Inverttd​(Fpk​(x)), Fpk​(x)=Fpk​(x′)。

陷门置换（Trapdoor Permutation）则是双射的陷门函数。

利用陷门置换构造提取属性是直观的，假设Compk,rc(m):M→C\rm{Com}_{pk,r}^c(m): \mathcal{M} \to \mathcal{C}Compk,rc​(m):M→C是一个陷门置换，令

Extratd(c):=InverttdCompk,rc(c)\rm{Extra}_{td}(c) := \rm{Invert}^{\rm{Com}_{pk,r}^c}_{td}(c)
Extratd​(c):=InverttdCompk,rc​​(c)

即可实现提取操作。由于Compk,rc(m)\rm{Com}_{pk,r}^c(m)Compk,rc​(m)是双射的，即至少是单射的，也即不存在m′≠m∈Mm' \ne m \in \mathcal{M}m′=m∈M使得Compk,rc(m′)=c\rm{Com}_{pk,r}^c(m')=cCompk,rc​(m′)=c，自然Extratd\rm{Extra}_{td}Extratd​提取出m′≠mm' \ne mm′=m，即提取出来的是真实的逆，不是伪逆。

然后是利用陷门置换构造模棱两可属性，假设Compk,mc(r):R→C\rm{Com}_{pk,m}^c(r): \mathcal{R} \to \mathcal{C}Compk,mc​(r):R→C是陷门置换，且假设在构造时令d=rd=rd=r（或者使用类似的构造），假设Verifypk(c∗,m,r):=Compk,mc(r)=?c∗\rm{Verify}_{pk}(c^*, m, r) := \rm{Com}_{pk, m}^c(r) \overset{?}{=} c^*Verifypk​(c∗,m,r):=Compk,mc​(r)=?c∗的运算并对比得出的值是否和承诺值ccc相等。令

Equivtd(m,m′,r):=InverttdCompk,m′c(Compk,mc(r))\rm{Equiv}_{td}(m, m', r) := \rm{Invert}^{\rm{Com}_{pk,m'}^c}_{td}(\rm{Com}_{pk,m}^c(r))
Equivtd​(m,m′,r):=InverttdCompk,m′c​​(Compk,mc​(r))

即可实现模棱两可操作。由于Compk,mc\rm{Com}_{pk,m}^cCompk,mc​双射到C\mathcal{C}C，即c=Compk,mc(r)∈Cc = \rm{Com}_{pk,m}^c(r) \in \mathcal{C}c=Compk,mc​(r)∈C，且存在唯一的r′∈Rr' \in \mathcal{R}r′∈R使得Compk,m′c(r′)=c\rm{Com}_{pk,m'}^c(r') = cCompk,m′c​(r′)=c，可得r′=Equivtd(m,m′,r)=InverttdCompk,m′c(Compk,mc(r))r' = \rm{Equiv}_{td}(m, m', r) = \rm{Invert}^{\rm{Com}_{pk,m'}^c}_{td}(\rm{Com}_{pk,m}^c(r))r′=Equivtd​(m,m′,r)=InverttdCompk,m′c​​(Compk,mc​(r))，代入Verifypk(c,m′,r′)\rm{Verify}_{pk}(c, m', r')Verifypk​(c,m′,r′)，根据陷门函数的性质可得

Compk,m′c(r′)=Compk,m′c(InverttdCompk,m′c(Compk,mc(r)))=Compk,mc(r)=c\rm{Com}_{pk, m'}^c(r') = \rm{Com}_{pk, m'}^c(\rm{Invert}^{\rm{Com}_{pk,m'}^c}_{td}(\rm{Com}_{pk,m}^c(r))) = \rm{Com}_{pk,m}^c(r) = c
Compk,m′c​(r′)=Compk,m′c​(InverttdCompk,m′c​​(Compk,mc​(r)))=Compk,mc​(r)=c

验证通过。

## 例子

以下利用上述构造思路构造两种承诺方案，并给出相应的证明。

### 例子一

首先尝试构造计算上绑定、完美隐藏且拥有模棱两可属性的承诺方案。假设F:R→FF: \mathcal{R} \to \mathcal{F}F:R→F是一个陷门置换，公钥为pkpkpk、后门为tdtdtd；设GGG是一个置换的簇，由m∈Mm \in \mathcal{M}m∈M选出一个置换函数Gm:F→CG_m: \mathcal{F} \to \mathcal{C}Gm​:F→C，且在知道mmm时存在多项式算法Gm−1G_m^{-1}Gm−1​计算置换的逆，则该承诺方案可以构造为：

Commit:Open:Sender(m)              Receiverr←$Rc=Gm(Fpk(r))⟶c⋮d=r⟶m, dIf c=Gm(Fpk(d))→AcceptOtherwise→Reject\begin{array}{|lc|}
\hline \\
\begin{array}{c}
\rm{Commit: } \\ \\ \\ \\ \\ \\ \\ \rm{Open: } \\ \\ \\ \\
\end{array} &
\begin{array}{lcl}
\mathrm{Sender}(m) & \ \ \ \ \ \ \ \ \ \ \ \ \ \ & \mathrm{Receiver} \\
\begin{array}{l}
r \overset{\$}{\leftarrow} \mathcal{R} \\
c = G_m(F_{pk}(r))
\end{array} & & \\
& \overset{c}{\longrightarrow} & \\
\vdots & & \\ \\
\begin{array}{l} d = r \end{array} & & \\
& \overset{m,\ d}{\longrightarrow} & \\
& & \begin{array}{lll}
\text{If } c = G_m(F_{pk}(d)) & \rightarrow & \text{Accept} \\
\text{Otherwise} & \rightarrow & \text{Reject}
\end{array} \\
\end{array} \\
\hline
\end{array}
Commit:Open:​​Sender(m)r←$Rc=Gm​(Fpk​(r))​⋮d=r​​              ⟶c​⟶m, d​​ReceiverIf c=Gm​(Fpk​(d))Otherwise​→→​AcceptReject​​​​

下面作简略证明：

- 计算上绑定：假设多项式时间的攻击者AS\text{A}_\text{S}AS​的AdvBinding(AS)\text{Adv}_\text{Binding}(\text{A}_\text{S})AdvBinding​(AS​)优势不可忽略，则可以找到m≠m′∈Mm \ne m' \in \mathcal{M}m=m′∈M和r,r′∈Rr, r' \in \mathcal{R}r,r′∈R使得Gm(Fpk(r))=Gm′(Fpk(r′))G_m(F_{pk}(r)) = G_{m'}(F_{pk}(r'))Gm​(Fpk​(r))=Gm′​(Fpk​(r′))，则在不知道tdtdtd的情况下有不可忽略的概率可以算出r’∈Rr’ \in \mathcal{R}r’∈R使得Fpk(r′)=Gm′−1(Gm(Fpk(r)))F_{pk}(r') = G_{m'}^{-1}(G_{m}(F_{pk}(r)))Fpk​(r′)=Gm′−1​(Gm​(Fpk​(r)))即，

  Pr[Fpk(AS(Fpk(r)))=Fpk(r)]>negl\rm{Pr}[F_{pk}(\text{A}_\text{S}(F_{pk}(r))) = F_{pk}(r)] > \rm{negl}
  Pr[Fpk​(AS​(Fpk​(r)))=Fpk​(r)]>negl

  从而攻破FpkF_{pk}Fpk​的单向性。
- 完美隐藏：由于FpkF_{pk}Fpk​和GmG_mGm​都双射，所以对于任意m≠m′∈Mm \ne m' \in \mathcal{M}m=m′∈M，

  {Gm(Fpk(R))}={Gm(F)}=C={Gm′(F)}={Gm′(Fpk(R))}\{ G_m(F_{pk}(\mathcal{R})) \} = \{ G_m(\mathcal{F}) \} = \mathcal{C} = \{ G_{m'}(\mathcal{F}) \} = \{ G_{m'}(F_{pk}(\mathcal{R})) \}
  {Gm​(Fpk​(R))}={Gm​(F)}=C={Gm′​(F)}={Gm′​(Fpk​(R))}

  AdvHiding(AR)=0\text{Adv}_\text{Hiding}(\text{A}_\text{R})=0AdvHiding​(AR​)=0。
- 模棱两可：和计算上绑定的证明类似，但知道tdtdtd的情况下可以对FpkF_{pk}Fpk​求逆，

  Equivtd(m,m′,d):=InverttdF(Gm′−1(Gm(Fpk(r))))\rm{Equiv}_{td}(m, m', d) := \rm{Invert}_{td}^{F}(G_{m'}^{-1}(G_{m}(F_{pk}(r))))
  Equivtd​(m,m′,d):=InverttdF​(Gm′−1​(Gm​(Fpk​(r))))

### 例子二

接下来尝试构造完美绑定、计算上隐藏且拥有提取属性的承诺方案。假设FFF是一个函数簇，对于所有的r∈Rr\in \mathcal{R}r∈R，Fr:M→FF_r:\mathcal{M} \rightarrow \mathcal{F}Fr​:M→F是单射函数，且在知道mmm时存在多项式算法IndexF(m):=r\rm{Index}^F(m) := rIndexF(m):=r计算选择函数的值，在知道rrr时存在多项式算法Fr−1F_r^{-1}Fr−1​计算函数的逆；G:R→GG: \mathcal{R} \rightarrow \mathcal{G}G:R→G是单射的陷门函数，公钥为pkpkpk、私钥为tdtdtd，则该承诺方案可以构造为：

Commit:Open:Sender(m)              Receiverr←$Rf=Fr(m)g=Gpk(r)c=(f,g)⟶c⋮d=r⟶m, dIf f=Fd(m) and g=Gpk(d)→AcceptOtherwise→Reject\begin{array}{|lc|}
\hline \\
\begin{array}{c}
\rm{Commit: } \\ \\ \\ \\ \\ \\ \\ \rm{Open: } \\ \\ \\ \\
\end{array} &
\begin{array}{lcl}
\mathrm{Sender}(m) & \ \ \ \ \ \ \ \ \ \ \ \ \ \ & \mathrm{Receiver} \\
\begin{array}{l}
r \overset{\$}{\leftarrow} \mathcal{R} \\
f = F_r(m) \\
g = G_{pk}(r) \\
c = (f, g)
\end{array} & & \\
& \overset{c}{\longrightarrow} & \\
\vdots & & \\ \\
\begin{array}{l} d = r \end{array} & & \\
& \overset{m,\ d}{\longrightarrow} & \\
& & \begin{array}{lll}
\text{If } f = F_d(m) \text{ and } g = G_{pk}(d) & \rightarrow & \text{Accept} \\
\text{Otherwise} & \rightarrow & \text{Reject}
\end{array} \\
\end{array} \\
\hline
\end{array}
Commit:Open:​​Sender(m)r←$Rf=Fr​(m)g=Gpk​(r)c=(f,g)​⋮d=r​​              ⟶c​⟶m, d​​ReceiverIf f=Fd​(m) and g=Gpk​(d)Otherwise​→→​AcceptReject​​​​

以下作简略证明：

- 完美绑定：假设AdvBinding(AS)≠0\text{Adv}_\text{Binding}(\text{A}_\text{S})\ne 0AdvBinding​(AS​)=0，则存在m≠m′∈Mm \ne m' \in \mathcal{M}m=m′∈M和r,r′∈Rr, r' \in \mathcal{R}r,r′∈R使得Fr(m)=Fr′(m′)F_r(m) = F_{r'}(m')Fr​(m)=Fr′​(m′)和Gpk(r)=Gpk(r′)G_{pk}(r) = G_{pk}(r')Gpk​(r)=Gpk​(r′)，由于GpkG_{pk}Gpk​是单射函数，所以r=r′r = r'r=r′，即Fr(m)=Fr(m′)F_r(m) = F_{r}(m')Fr​(m)=Fr​(m′)，由于FrF_rFr​也是单射函数，所以m=m′m = m'm=m′，与假设矛盾，所以AdvBinding(AS)=0\text{Adv}_\text{Binding}(\text{A}_\text{S}) = 0AdvBinding​(AS​)=0。
- 计算上隐藏：假设多项式时间的攻击者AR\text{A}_\text{R}AR​的AdvHiding(AR)\text{Adv}_\text{Hiding}(\text{A}_\text{R})AdvHiding​(AR​)优势不可忽略，则可以在不知道tdtdtd的情况下根据Fr(m)F_r(m)Fr​(m)和Gpk(r)G_{pk}(r)Gpk​(r)算出mmm，随即可以算出r=IndexF(m)r = \rm{Index}^F(m)r=IndexF(m)，即

  Pr[Gpk(AR(Gpk(r)))=Gpk(r)]>negl\rm{Pr}[G_{pk}(\text{A}_\text{R}(G_{pk}(r))) = G_{pk}(r)] > \rm{negl}
  Pr[Gpk​(AR​(Gpk​(r)))=Gpk​(r)]>negl

  从而攻破GpkG_{pk}Gpk​的单向性。
- 提取：和计算上隐藏的证明类似，但在知道tdtdtd的情况下可以对GpkG_{pk}Gpk​求逆：

  Extratd(c):=FInverttdG(g)−1(c)\rm{Extra}_{td}(c) := F^{-1}_{\rm{Invert}_{td}^G(g)}(c)
  Extratd​(c):=FInverttdG​(g)−1​(c)

### 额外的思路

#### 异或

例子一中的GGG函数和例子二的FFF函数其实都可以利用异或操作构造。

首先，当n∈Z+n \in \mathbb{Z^+}n∈Z+、a,b∈{0,1}na,b \in \{0, 1\}^na,b∈{0,1}n时，函数Fa(b):=a⨁bF_a(b) := a \bigoplus bFa​(b):=a⨁b是一个{0,1}n→{0,1}n\{0, 1\}^n \to \{0, 1\}^n{0,1}n→{0,1}n的置换：

- 单射性：假设存在b≠b′∈{0,1}nb \ne b' \in \{0, 1\}^nb=b′∈{0,1}n使得Fa(b)=Fa(b′)F_a(b) = F_a(b')Fa​(b)=Fa​(b′)，则a⨁b=a⨁b′a \bigoplus b = a \bigoplus b'a⨁b=a⨁b′，则b=b′b = b'b=b′，矛盾。所以

  ∀a∈{0,1}n; ∀b,b′∈{0,1}n; b≠b′⇒Fa(b)≠Fa(b′)\forall a \in \{0, 1\}^n \rm{;}\ \forall b, b' \in \{0, 1\}^n \rm{;}\ b \ne b' \Rightarrow F_a(b) \ne F_a(b')
  ∀a∈{0,1}n; ∀b,b′∈{0,1}n; b=b′⇒Fa​(b)=Fa​(b′)
- 满射性：假设存在c∈{0,1}nc \in \{0, 1\}^nc∈{0,1}n使得∀b∈{0,1}n, Fa(b)≠c\forall b \in \{0, 1\}^n,\ F_a(b) \ne c∀b∈{0,1}n, Fa​(b)=c，由于FaF_aFa​定义域与值域相同，则∃b≠b′ s.t. Fa(b)=Fa(b′)\exist b \ne b'\ s.t.\ F_a(b) = F_a(b')∃b=b′ s.t. Fa​(b)=Fa​(b′)，即∃b≠b′ s.t. a⨁b=a⨁b′\exist b \ne b'\ s.t.\ a \bigoplus b = a \bigoplus b'∃b=b′ s.t. a⨁b=a⨁b′，当且仅当∃b≠b′ s.t. b=b′\exist b \ne b'\ s.t.\ b = b'∃b=b′ s.t. b=b′，矛盾，所以

  ∀c∈{0,1}n; ∃b∈{0,1}n s.t.  Fa(b)=c\forall c \in \{0, 1\}^n\rm{;}\ \exist b \in \{0, 1\}^n\ s.t.\ \ F_a(b) = c
  ∀c∈{0,1}n; ∃b∈{0,1}n s.t.  Fa​(b)=c

然后证明若Fa(b)=c=a⨁bF_a(b) = c = a \bigoplus bFa​(b)=c=a⨁b，例子二的两个性质存在：

- IndexF(b,c):=b⨁c=a\rm{Index}^{F}(b, c) := b \bigoplus c = aIndexF(b,c):=b⨁c=a
- Fa−1(c):=c⨁aF_a^{-1}(c) := c \bigoplus aFa−1​(c):=c⨁a

# 通用可组合下的承诺方案

（如无意外下次可以写这个了，留坑）

# 参考

Crypto wiki：https://cryptography.fandom.com/wiki/Commitment_scheme

[B83] Blum M. Coin flipping by telephone a protocol for solving impossible problems[J]. ACM SIGACT News, 1983, 15(1): 23-27.

[BCC88] Brassard G, Chaum D, Crépeau C. Minimum disclosure proofs of knowledge[J]. Journal of computer and system sciences, 1988, 37(2): 156-189.

[BCP+13] Blazy O, Chevalier C, Pointcheval D, et al. Analysis and improvement of Lindell’s UC-secure commitment schemes[C]//International Conference on Applied Cryptography and Network Security. Springer, Berlin, Heidelberg, 2013: 534-551.

[BGM19] Branco P, Goulão M, Mateus P. UC-Commitment Schemes with Phase-Adaptive Security from Trapdoor Functions[J]. Cryptology ePrint Archive, 2019.

[C01] Canetti R. Universally composable security: A new paradigm for cryptographic protocols[C]//Proceedings 42nd IEEE Symposium on Foundations of Computer Science. IEEE, 2001: 136-145.

[CF01] Canetti R, Fischlin M. Universally composable commitments[C]//Annual International Cryptology Conference. Springer, Berlin, Heidelberg, 2001: 19-40.

[CJS14] Canetti R, Jain A, Scafuro A. Practical UC security with a global random oracle[C]//Proceedings of the 2014 ACM SIGSAC Conference on Computer and Communications Security. 2014: 597-608.

[CLOS02] Canetti R, Lindell Y, Ostrovsky R, et al. Universally composable two-party and multi-party secure computation[C]//Proceedings of the thiry-fourth annual ACM symposium on Theory of computing. 2002: 494-503.

[DN02] Damgård I, Nielsen J B. Perfect hiding and perfect binding universally composable commitment schemes with constant expansion factor[C]//Annual International Cryptology Conference. Springer, Berlin, Heidelberg, 2002: 581-596.

[Lin11] Lindell Y. Highly-efficient universally-composable commitments based on the DDH assumption[C]//Annual International Conference on the Theory and Applications of Cryptographic Techniques. Springer, Berlin, Heidelberg, 2011: 446-466.
