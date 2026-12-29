---
title: XDU 计算复杂性原理 期末复习
author: Steesha
blog_name: Steesha
blog_url: https://blog.steesha.cn/
source_url: https://blog.steesha.cn/posts/xdu-ji-suan-fu-za-xing-yuan-li-qi-mo-fu-xi
published_at: '2026-01-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: XDU 计算复杂性原理 期末重点复习
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:f8d36c02b52c9911fe1fe186a3bd2e33759031e6333d9e8fcd1fafbe8565cdbb
---

> **原文标题**：XDU 计算复杂性原理 期末复习
> **作者 / 博客**：Steesha（[Steesha](https://blog.steesha.cn/)）
> **原文链接**：<https://blog.steesha.cn/posts/xdu-ji-suan-fu-za-xing-yuan-li-qi-mo-fu-xi>
> **发布日期**：2026-01-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 关于

主讲教师：Patrick Rebeschini

记号约定：复杂性类用正体（P\mathrm{P}、NP\mathrm{NP}、PSPACE\mathrm{PSPACE}），语言用无衬线体（𝖯𝖠𝖳𝖧\mathsf{PATH}、𝖲𝖠𝖳\mathsf{SAT}），⟨⋅⟩\langle \cdot \rangle 表示对象的编码。

## 复杂性类之间的关系

### 基本定义

TIME(t(n))\mathrm{TIME}(t(n))：所有能被某台确定型图灵机在 O(t(n))O(t(n)) 时间内判定的语言。

NTIME(t(n))\mathrm{NTIME}(t(n))：所有能被某台非确定型图灵机（NTM）在 O(t(n))O(t(n)) 时间内判定的语言。

SPACE(s(n))\mathrm{SPACE}(s(n)) / NSPACE(s(n))\mathrm{NSPACE}(s(n))：同理，限制的是使用的纸带格数。

L=SPACE(log⁡n),NL=NSPACE(log⁡n),P=⋃kTIME(nk),NP=⋃kNTIME(nk),PSPACE=⋃kSPACE(nk),EXPTIME=⋃kTIME(2nk).
\begin{aligned}
\mathrm{L} &= \mathrm{SPACE}(\log n), & \mathrm{NL} &= \mathrm{NSPACE}(\log n), \\
\mathrm{P} &= \textstyle\bigcup_k \mathrm{TIME}(n^k), & \mathrm{NP} &= \textstyle\bigcup_k \mathrm{NTIME}(n^k), \\
\mathrm{PSPACE} &= \textstyle\bigcup_k \mathrm{SPACE}(n^k), & \mathrm{EXPTIME} &= \textstyle\bigcup_k \mathrm{TIME}(2^{n^k}).
\end{aligned}

### 总览

L⊆NL=coNL⊆P⊆NP⊆PSPACE=NPSPACE⊆EXPTIME
\mathrm{L} \subseteq \mathrm{NL} = \mathrm{coNL} \subseteq \mathrm{P} \subseteq \mathrm{NP} \subseteq \mathrm{PSPACE} = \mathrm{NPSPACE} \subseteq \mathrm{EXPTIME}

P=coP⊆coNP⊆PSPACE
\mathrm{P} = \mathrm{coP} \subseteq \mathrm{coNP} \subseteq \mathrm{PSPACE}

由层次定理得到的严格包含：

NL⊊PSPACE,P⊊EXPTIME
\mathrm{NL} \subsetneq \mathrm{PSPACE}, \qquad \mathrm{P} \subsetneq \mathrm{EXPTIME}

至今未解决的问题：

P=?NP,NP=?coNP,P=?PSPACE,L=?NL
\mathrm{P} \overset{?}{=} \mathrm{NP}, \qquad \mathrm{NP} \overset{?}{=} \mathrm{coNP}, \qquad \mathrm{P} \overset{?}{=} \mathrm{PSPACE}, \qquad \mathrm{L} \overset{?}{=} \mathrm{NL}

### 重点：四大类之间的包含关系及理由

考试要求能判断 P\mathrm{P}、NP\mathrm{NP}、(N)PSPACE\mathrm{(N)PSPACE}、(co)NL\mathrm{(co)NL} 之间的关系，并说出原因。

#### P⊆NP\mathrm{P} \subseteq \mathrm{NP}，L⊆NL\mathrm{L} \subseteq \mathrm{NL}

确定型机器是非确定型机器的特例。

用验证器的语言说：对任意 L∈PL \in \mathrm{P}，设 AA 是判定它的多项式时间算法。构造验证器 V(x,w)V(x, w)，忽略证书 ww，直接运行 A(x)A(x)，AA 接受则接受，否则拒绝。VV 是多项式时间的，所以 L∈NPL \in \mathrm{NP}。L⊆NL\mathrm{L} \subseteq \mathrm{NL} 同理。

#### NP⊆PSPACE\mathrm{NP} \subseteq \mathrm{PSPACE}

思路：NTM 只跑多项式步，所以只能碰到多项式个格子，即 NTIME⊆NSPACE\mathrm{NTIME} \subseteq \mathrm{NSPACE}；再用 Savitch 定理把非确定空间换成确定空间。

1. 对任意 L∈NPL \in \mathrm{NP}，存在 NTM MM 在 p(n)p(n) 步内判定 LL，其中 pp 是多项式。
2. MM 至多走 p(n)p(n) 步，所以至多访问 O(p(n))O(p(n)) 个格子，即 NTIME(p(n))⊆NSPACE(p(n))\mathrm{NTIME}(p(n)) \subseteq \mathrm{NSPACE}(p(n))，故 L∈NSPACE(p(n))L \in \mathrm{NSPACE}(p(n))。
3. Savitch 定理：对任意 s(n)≥log⁡ns(n) \ge \log n，NSPACE(s(n))⊆SPACE(s(n)2)\mathrm{NSPACE}(s(n)) \subseteq \mathrm{SPACE}(s(n)^2)。取 s=ps = p 得 L∈SPACE(p(n)2)L \in \mathrm{SPACE}(p(n)^2)。
4. p(n)2p(n)^2 仍是多项式，所以 L∈PSPACEL \in \mathrm{PSPACE}。

#### NL⊆P\mathrm{NL} \subseteq \mathrm{P}

设 L∈NLL \in \mathrm{NL}，判定它的 NTM 在长度为 nn 的输入上只用 O(log⁡n)O(\log n) 格工作带。一个**格局**由状态、读写头位置和工作带内容组成，格局总数至多

∣Q∣⋅n⋅O(log⁡n)⋅∣Γ∣O(log⁡n)=2O(log⁡n)=nO(1).
|Q| \cdot n \cdot O(\log n) \cdot |\Gamma|^{O(\log n)} = 2^{O(\log n)} = n^{O(1)}.

把格局当作顶点、一步转移当作有向边，得到多项式大小的**格局图**。MM 接受 xx 当且仅当格局图中从起始格局能到达某个接受格局，用 BFS 在多项式时间内判定即可。

#### NL=coNL\mathrm{NL} = \mathrm{coNL}

Immerman–Szelepcsényi 定理。

#### PSPACE=NPSPACE\mathrm{PSPACE} = \mathrm{NPSPACE}

PSPACE⊆NPSPACE\mathrm{PSPACE} \subseteq \mathrm{NPSPACE} 显然成立。

反方向由 Savitch 定理：取 s(n)=nks(n) = n^k，

NSPACE(nk)⊆SPACE(n2k)⊆PSPACE,
\mathrm{NSPACE}(n^k) \subseteq \mathrm{SPACE}(n^{2k}) \subseteq \mathrm{PSPACE},

对所有 kk 取并即得 NPSPACE⊆PSPACE\mathrm{NPSPACE} \subseteq \mathrm{PSPACE}。

## 规约

### 多项式时间规约

语言 AA **多项式时间映射规约**到 BB，记作 A≤pBA \le_{\mathrm p} B：存在多项式时间可计算的函数 ff，使得对所有 ww，

w∈A  ⟺  f(w)∈B.
w \in A \iff f(w) \in B.

性质：≤p\le_{\mathrm p} 有传递性；若 A≤pBA \le_{\mathrm p} B 且 B∈PB \in \mathrm{P}（或 NP\mathrm{NP}），则 A∈PA \in \mathrm{P}（或 NP\mathrm{NP}）。用于定义 NP-Hard / NP-Complete 和 PSPACE-Hard / PSPACE-Complete。

### 对数空间规约

把上面的 ff 换成对数空间可计算（只读输入带、只写输出带、工作带 O(log⁡n)O(\log n)），记作 A≤LBA \le_{\mathrm L} B。P\mathrm{P} 以内的类（比如 NL\mathrm{NL}）用多项式时间规约没有意义，所以 NL-Complete 用对数空间规约定义。

## 各个复杂性类的典型证明

### L

> Let AA be the language of properly nested parentheses. For example, `(())` and `(()(()))()` are in AA, but `)(` is not. Show that AA is in L\mathrm{L}.

证明一个语言在 L\mathrm{L} 里，只需要给出一个只用 O(log⁡n)O(\log n) 工作空间的算法。这里用一个计数器：

**Algorithm 1:** ParenCheck(ww)

**Input:** 括号串 w=w1w2⋯wnw = w_1 w_2 \cdots w_n

**Output:** accept 当且仅当 w∈Aw \in A

1. 1:c←0c \gets 0
2. 2:**for** i←1i \gets 1 **to** nn **do**
3. 3:**if** wi=w_i = `(` **then**
4. 4:c←c+1c \gets c + 1
5. 5:**else**
6. 6:**if** c=0c = 0 **then**▷ 右括号多于左括号
7. 7:**return** reject
8. 8:**end if**
9. 9:c←c−1c \gets c - 1
10. 10:**end if**
11. 11:**end for**
12. 12:**if** c=0c = 0 **then** **return** accept **else** **return** reject

算法只存了下标 ii 和计数器 cc，两者都不超过 nn，用二进制各需 O(log⁡n)O(\log n) 位，所以 A∈LA \in \mathrm{L}。

### NL 与 coNL

证明 NL 时如果正面不好做，就证明补问题在 NL\mathrm{NL}，再由 Immerman–Szelepcsényi 定理 coNL=NL\mathrm{coNL} = \mathrm{NL} 得到原问题在 NL\mathrm{NL}。作业里的二分图问题就是这样做的，见[二分图问题在 NL](#bipartite-nl)。

### NL-Complete

和 NPC 一样：证明 L∈NLL \in \mathrm{NL}，再证明 LL 是 NL-Hard（选一个已知的 NL-Hard 问题，用对数空间规约规约到 LL）。

最常用的 NL-Complete 问题是 𝖯𝖠𝖳𝖧\mathsf{PATH}（也叫 ST-CONN）：

𝖯𝖠𝖳𝖧={⟨G,s,t⟩∣G 是有向图，且 G 中存在从 s 到 t 的有向路径}.
\mathsf{PATH} = \{ \langle G, s, t \rangle \mid G \text{ 是有向图，且 } G \text{ 中存在从 } s \text{ 到 } t \text{ 的有向路径} \}.

#### 例：2-SAT 是 NL-Hard

把 𝖯𝖠𝖳𝖧\mathsf{PATH} 的补规约到 2-SAT。对每个顶点 uu 引入布尔变量 xux_u，含义是"uu 从 ss 可达"：

- 对每条边 u→vu \to v，加入蕴含 xu⇒xvx_u \Rightarrow x_v，即子句 (¬xu∨xv)(\neg x_u \lor x_v)；
- 加入单文字子句 xsx_s 和 ¬xt\neg x_t。

所有子句至多两个文字，是 2-CNF。若存在 s→ts \to t 的路径，沿路径的蕴含链迫使 xtx_t 为真，与 ¬xt\neg x_t 矛盾；若不存在，令 xu=[u 从 s 可达]x_u = [u \text{ 从 } s \text{ 可达}] 即满足所有子句。所以

⟨G,s,t⟩∉𝖯𝖠𝖳𝖧  ⟺  φG 可满足.
\langle G, s, t \rangle \notin \mathsf{PATH} \iff \varphi_G \text{ 可满足}.

构造只需逐条扫描边，对数空间可完成，所以 𝖯𝖠𝖳𝖧‾≤L𝟤𝖲𝖠𝖳\overline{\mathsf{PATH}} \le_{\mathrm L} \mathsf{2SAT}。由于 NL=coNL\mathrm{NL} = \mathrm{coNL}，𝖯𝖠𝖳𝖧‾\overline{\mathsf{PATH}} 也是 NL-Complete，因此 2-SAT 是 NL-Hard。

#### 例：强连通图判定是 NL-Complete

> Recall that a directed graph is ***strongly connected*** if every two nodes are connected by a directed path in each direction. Let
>
> 𝖲𝖳𝖱𝖮𝖭𝖦𝖫𝖸-𝖢𝖮𝖭𝖭𝖤𝖢𝖳𝖤𝖣={⟨G⟩∣G is a strongly connected graph}.\mathsf{STRONGLY\text{-}CONNECTED} = \{ \langle G \rangle \mid G \text{ is a strongly connected graph} \}.
>
> Show that 𝖲𝖳𝖱𝖮𝖭𝖦𝖫𝖸-𝖢𝖮𝖭𝖭𝖤𝖢𝖳𝖤𝖣\mathsf{STRONGLY\text{-}CONNECTED} is NL-complete.

**属于 NL。** 确定地枚举所有有序点对 (u,v)(u, v)（只存两个下标，O(log⁡n)O(\log n)），对每一对非确定地猜一条 u→vu \to v 的路径：每步猜下一个顶点，至多走 nn 步，到达 vv 就继续下一对，走满 nn 步还没到就拒绝。全部点对检查完就接受。整个过程只存当前点对、当前顶点和步数计数器，都是 O(log⁡n)O(\log n) 位。

**是 NL-Hard。** 证明 𝖯𝖠𝖳𝖧≤L𝖲𝖳𝖱𝖮𝖭𝖦𝖫𝖸-𝖢𝖮𝖭𝖭𝖤𝖢𝖳𝖤𝖣\mathsf{PATH} \le_{\mathrm L} \mathsf{STRONGLY\text{-}CONNECTED}。给定 ⟨G,s,t⟩\langle G, s, t \rangle，构造 G′G'：保留 GG 的所有点和边，再对每个顶点 vv 加入边 v→sv \to s 和 t→vt \to v。

- 若 GG 中有 s→ts \to t 的路径，则 G′G' 中任意 u→vu \to v 都可以走 u→s⇝t→vu \to s \leadsto t \to v，G′G' 强连通。
- 若 G′G' 强连通，取 G′G' 中一条 s→ts \to t 的简单路径。新加的边要么指向 ss、要么从 tt 出发，简单路径不会再回到 ss，也不会在到达 tt 之前离开 tt，所以这条路径只用了 GG 的边。

构造时只需依次输出原边和新边，存当前顶点下标即可，是对数空间规约。

所以 𝖲𝖳𝖱𝖮𝖭𝖦𝖫𝖸-𝖢𝖮𝖭𝖭𝖤𝖢𝖳𝖤𝖣\mathsf{STRONGLY\text{-}CONNECTED} 是 NL-Complete。

### P

#### 例：P 对并、连接、补封闭

> Show that P\mathrm{P} is closed under union, concatenation, and complement.

设 A,B∈PA, B \in \mathrm{P}，分别由多项式时间机器 MAM_A、MBM_B 判定。

- **并** A∪BA \cup B：在输入 xx 上依次运行 MAM_A、MBM_B，任一接受则接受。时间是两者之和，仍为多项式。
- **连接** A∘BA \circ B：输入 w=w1⋯wnw = w_1 \cdots w_n，枚举 n+1n + 1 个切分点 ii，检查 MA(w1⋯wi)M_A(w_1 \cdots w_i) 与 MB(wi+1⋯wn)M_B(w_{i+1} \cdots w_n) 是否都接受，有一个切分成功就接受。时间 (n+1)⋅poly(n)(n+1) \cdot \mathrm{poly}(n)，仍为多项式。
- **补** A‾\overline{A}：运行 MAM_A，把结果取反。

#### 例：三角形检测

> A ***triangle*** in an undirected graph is a 3-clique. Show that 𝖳𝖱𝖨𝖠𝖭𝖦𝖫𝖤∈P\mathsf{TRIANGLE} \in \mathrm{P}, where 𝖳𝖱𝖨𝖠𝖭𝖦𝖫𝖤={⟨G⟩∣G contains a triangle}\mathsf{TRIANGLE} = \{ \langle G \rangle \mid G \text{ contains a triangle} \}.

证明在 P\mathrm{P} 里只需给出多项式时间算法：枚举所有三元组 {a,b,c}\{a, b, c\}（共 (n3)=O(n3)\binom{n}{3} = O(n^3) 个），检查 (a,b)(a,b)、(a,c)(a,c)、(b,c)(b,c) 是否都是边，都是则接受。用邻接矩阵每次检查 O(1)O(1)，总时间 O(n3)O(n^3)，所以 𝖳𝖱𝖨𝖠𝖭𝖦𝖫𝖤∈P\mathsf{TRIANGLE} \in \mathrm{P}。

### NP

**定义（验证器）。** L∈NPL \in \mathrm{NP} 当且仅当存在多项式时间验证器 VV 和多项式 pp，使得

x∈L  ⟺  ∃ w, ∣w∣≤p(∣x∣), V(x,w) 接受.
x \in L \iff \exists\, w,\ |w| \le p(|x|),\ V(x, w) \text{ 接受}.

等价地，NP\mathrm{NP} 是被多项式时间 NTM 判定的语言类。证明 L∈NPL \in \mathrm{NP} 就是说清楚：**证书是什么**，以及**怎么在多项式时间内验证**。

#### 例：图同构在 NP

> Call graphs GG and HH ***isomorphic*** if the nodes of GG may be reordered so that it is identical to HH. Let 𝖨𝖲𝖮={⟨G,H⟩∣G and H are isomorphic graphs}\mathsf{ISO} = \{ \langle G, H \rangle \mid G \text{ and } H \text{ are isomorphic graphs} \}. Show that 𝖨𝖲𝖮∈NP\mathsf{ISO} \in \mathrm{NP}.

GG 与 HH 同构，即存在双射 π:V(G)→V(H)\pi : V(G) \to V(H)，使得

∀ u,v∈V(G):(u,v)∈E(G)  ⟺  (π(u),π(v))∈E(H).
\forall\, u, v \in V(G):\quad (u, v) \in E(G) \iff (\pi(u), \pi(v)) \in E(H).

**证书**就是 π\pi。**验证**：检查 π\pi 是双射，再对每对 u,vu, v 检查上面的等价是否成立，共 O(n2)O(n^2) 次检查。所以 𝖨𝖲𝖮∈NP\mathsf{ISO} \in \mathrm{NP}。

#### 例：若 P = NP，则整数分解可在多项式时间内完成

> Show that if P=NP\mathrm{P} = \mathrm{NP}, you can factor integers in polynomial time.

P\mathrm{P} 和 NP\mathrm{NP} 里都是判定问题，而分解要输出具体的因子，所以先构造一个判定问题：

𝖧𝖠𝖵𝖤-𝖥𝖠𝖢𝖳𝖮𝖱={⟨a,b,c⟩∣a 有因子 y 满足 b≤y≤c 且 1<y<a}.
\mathsf{HAVE\text{-}FACTOR} = \{ \langle a, b, c \rangle \mid a \text{ 有因子 } y \text{ 满足 } b \le y \le c \text{ 且 } 1 < y < a \}.

𝖧𝖠𝖵𝖤-𝖥𝖠𝖢𝖳𝖮𝖱∈NP\mathsf{HAVE\text{-}FACTOR} \in \mathrm{NP}：证书是 yy，验证 b≤y≤cb \le y \le c 且 y∣ay \mid a，一次除法即可。注意不能"遍历 bb 到 cc 的所有整数"，那是关于 aa 的位数 log⁡a\log a 的指数时间。

由 P=NP\mathrm{P} = \mathrm{NP}，𝖧𝖠𝖵𝖤-𝖥𝖠𝖢𝖳𝖮𝖱\mathsf{HAVE\text{-}FACTOR} 有多项式时间判定算法 DD。用它二分查找出一个因子，再递归分解：

**Algorithm 2:** Factor(aa)

**Input:** 整数 a≥2a \ge 2

**Output:** aa 的全部素因子

1. 1:**if** **not** D(⟨a,2,a−1⟩)D(\langle a, 2, a - 1 \rangle) **then**▷ aa 没有非平凡因子
2. 2:**return** {a}\{a\}
3. 3:**end if**
4. 4:lo←2lo \gets 2, hi←a−1hi \gets a - 1
5. 5:**while** lo<hilo < hi **do**▷ 二分，O(log⁡a)O(\log a) 次调用 DD
6. 6:mid←⌊(lo+hi)/2⌋mid \gets \lfloor (lo + hi) / 2 \rfloor
7. 7:**if** D(⟨a,lo,mid⟩)D(\langle a, lo, mid \rangle) **then** hi←midhi \gets mid **else** lo←mid+1lo \gets mid + 1
8. 8:**end while**
9. 9:**return** Factor(lolo) ∪\cup Factor(a/loa / lo)

每次二分调用 DD 共 O(log⁡a)O(\log a) 次，每次是 log⁡a\log a 的多项式时间。aa 至多有 log⁡2a\log_2 a 个素因子（最坏情况是 22 的幂），所以递归总次数也是 O(log⁡a)O(\log a)。整体是输入长度 log⁡a\log a 的多项式时间。

### coNP

**定义。** coNP={L∣L‾∈NP}\mathrm{coNP} = \{ L \mid \overline{L} \in \mathrm{NP} \}。直观上，NP\mathrm{NP} 的"是"有短证书，coNP\mathrm{coNP} 的"否"有短证书。显然 P=coP⊆NP∩coNP\mathrm{P} = \mathrm{coP} \subseteq \mathrm{NP} \cap \mathrm{coNP}。

#### 例：最小布尔公式（若 P = NP）

> Say that two Boolean formulas are equivalent if they have the same set of variables and are true on the same set of assignments to those variables (i.e., they describe the same Boolean function). A Boolean formula is minimal if no shorter Boolean formula is equivalent to it. Let 𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠\mathsf{MIN\text{-}FORMULA} be the collection of minimal Boolean formulas.
>
> Show that if P=NP\mathrm{P} = \mathrm{NP}, then 𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠∈P\mathsf{MIN\text{-}FORMULA} \in \mathrm{P}.

直接证明 𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠∈NP\mathsf{MIN\text{-}FORMULA} \in \mathrm{NP} 是做不到的（“没有更短的等价公式"没有短证书），正确做法是看它的补：

𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠‾={⟨φ⟩∣∃ φ′, ∣φ′∣<∣φ∣, φ′≡φ}.
\overline{\mathsf{MIN\text{-}FORMULA}} = \{ \langle \varphi \rangle \mid \exists\, \varphi',\ |\varphi'| < |\varphi|,\ \varphi' \equiv \varphi \}.

1. **等价性检验在 P\mathrm{P} 里。** 判断 φ′≢φ\varphi' \not\equiv \varphi 在 NP\mathrm{NP} 中：证书是一组使两者取值不同的赋值。由 P=NP\mathrm{P} = \mathrm{NP}，不等价性可在多项式时间判定，取反后等价性也在 P\mathrm{P}。
2. **𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠‾∈NP\overline{\mathsf{MIN\text{-}FORMULA}} \in \mathrm{NP}。** 证书是更短的 φ′\varphi'，验证 ∣φ′∣<∣φ∣|\varphi'| < |\varphi| 并用第 1 步的多项式算法检验 φ′≡φ\varphi' \equiv \varphi。
3. 由 P=NP\mathrm{P} = \mathrm{NP}，𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠‾∈P\overline{\mathsf{MIN\text{-}FORMULA}} \in \mathrm{P}，而 P\mathrm{P} 对补封闭，所以 𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠∈P\mathsf{MIN\text{-}FORMULA} \in \mathrm{P}。

同一题的第二问（证明 𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠∈PSPACE\mathsf{MIN\text{-}FORMULA} \in \mathrm{PSPACE}）见 [PSPACE](#min-formula-pspace) 一节。

### NP-Complete

NPC 是 NP\mathrm{NP} 中最难的一类判定问题。证明 LL 是 NPC 分两步：

1. 证明 L∈NPL \in \mathrm{NP}；
2. 证明 LL 是 NP-Hard，即所有 NP\mathrm{NP} 问题都能多项式时间规约到 LL。利用 ≤p\le_{\mathrm p} 的传递性，只需选一个已知的 NP-Hard 问题 KK，证明 K≤pLK \le_{\mathrm p} L。

L∈NP ∧ L∈NP-Hard ⟹ L∈NPC
L \in \mathrm{NP} \ \land\ L \in \text{NP-Hard} \ \Longrightarrow\ L \in \mathrm{NPC}

常用来规约的 NPC 问题：𝖲𝖠𝖳\mathsf{SAT}、𝟥𝖲𝖠𝖳\mathsf{3SAT}、哈密顿路径 𝖧𝖠𝖬𝖯𝖠𝖳𝖧\mathsf{HAMPATH} / 𝖴𝖧𝖠𝖬𝖯𝖠𝖳𝖧\mathsf{UHAMPATH}（经过每个顶点恰好一次的路径）、𝖢𝖫𝖨𝖰𝖴𝖤\mathsf{CLIQUE}、𝖵𝖤𝖱𝖳𝖤𝖷-𝖢𝖮𝖵𝖤𝖱\mathsf{VERTEX\text{-}COVER}。

#### 例：SPATH 与 LPATH

> Let GG represent an undirected graph. Also let
>
> 𝖲𝖯𝖠𝖳𝖧={⟨G,a,b,k⟩∣G contains a simple path of length at most k from a to b},𝖫𝖯𝖠𝖳𝖧={⟨G,a,b,k⟩∣G contains a simple path of length at least k from a to b}.\begin{aligned} \mathsf{SPATH} &= \{ \langle G, a, b, k \rangle \mid G \text{ contains a simple path of length at most } k \text{ from } a \text{ to } b \}, \\ \mathsf{LPATH} &= \{ \langle G, a, b, k \rangle \mid G \text{ contains a simple path of length at least } k \text{ from } a \text{ to } b \}. \end{aligned}
>
> **a.** Show that 𝖲𝖯𝖠𝖳𝖧∈P\mathsf{SPATH} \in \mathrm{P}.
>
> **b.** Show that 𝖫𝖯𝖠𝖳𝖧\mathsf{LPATH} is NP-complete.
>
> [Hint for part **b**: You can consider an undirected version of the Hamiltonian path problem, called 𝖴𝖧𝖠𝖬𝖯𝖠𝖳𝖧\mathsf{UHAMPATH}, and assume that 𝖴𝖧𝖠𝖬𝖯𝖠𝖳𝖧\mathsf{UHAMPATH} is NP-complete.]

**a.** 从 aa 做 BFS 得到 aa 到 bb 的最短路长度 dd（最短路一定是简单路径），检查 d≤kd \le k 即可，时间 O(∣V∣+∣E∣)O(|V| + |E|)，所以 𝖲𝖯𝖠𝖳𝖧∈P\mathsf{SPATH} \in \mathrm{P}。

**b.** **𝖫𝖯𝖠𝖳𝖧∈NP\mathsf{LPATH} \in \mathrm{NP}**：证书是一条从 aa 到 bb 的路径，验证它是简单路径、每一步都是边、长度 ≥k\ge k，多项式时间。

**NP-Hard**：证明 𝖴𝖧𝖠𝖬𝖯𝖠𝖳𝖧≤p𝖫𝖯𝖠𝖳𝖧\mathsf{UHAMPATH} \le_{\mathrm p} \mathsf{LPATH}，其中

𝖴𝖧𝖠𝖬𝖯𝖠𝖳𝖧={⟨G,a,b⟩∣无向图 G 中有从 a 到 b 的哈密顿路径}.
\mathsf{UHAMPATH} = \{ \langle G, a, b \rangle \mid \text{无向图 } G \text{ 中有从 } a \text{ 到 } b \text{ 的哈密顿路径} \}.

设 GG 有 mm 个顶点，令 f(⟨G,a,b⟩)=⟨G,a,b,m−1⟩f(\langle G, a, b \rangle) = \langle G, a, b, m - 1 \rangle。

- 哈密顿路径经过全部 mm 个顶点，长度恰为 m−1m - 1，所以 ⟨G,a,b⟩∈𝖴𝖧𝖠𝖬𝖯𝖠𝖳𝖧⇒f(⋅)∈𝖫𝖯𝖠𝖳𝖧\langle G, a, b \rangle \in \mathsf{UHAMPATH} \Rightarrow f(\cdot) \in \mathsf{LPATH}。
- 反过来，GG 中长度 ≥m−1\ge m - 1 的简单路径至少经过 mm 个顶点，只能恰好经过所有顶点，就是哈密顿路径。

ff 只是数一下顶点数，显然多项式时间。所以 𝖫𝖯𝖠𝖳𝖧\mathsf{LPATH} 是 NP-Complete。

#### 例：≠SAT 是 NP-Complete

> Let ϕ\phi be a 3cnf-formula. An ***≠-assignment*** to the variables of ϕ\phi is one where each clause contains two literals with unequal truth values. In other words, an ≠-assignment satisfies ϕ\phi without assigning three true literals in any clause.
>
> **a.** Show that the negation of any ≠-assignment to ϕ\phi is also an ≠-assignment.
>
> **b.** Let ≠𝖲𝖠𝖳\mathsf{{\neq}SAT} be the collection of 3cnf-formulas that have an ≠-assignment. Show that we obtain a polynomial time reduction from 𝟥𝖲𝖠𝖳\mathsf{3SAT} to ≠𝖲𝖠𝖳\mathsf{{\neq}SAT} by replacing each clause cic_i
>
> (y1∨y2∨y3)(y_1 \lor y_2 \lor y_3)
>
> with the two clauses
>
> (y1∨y2∨zi)and(zi‾∨y3∨b),(y_1 \lor y_2 \lor z_i) \quad \text{and} \quad (\overline{z_i} \lor y_3 \lor b),
>
> where ziz_i is a new variable for each clause cic_i, and bb is a single additional new variable.
>
> **c.** Conclude that ≠𝖲𝖠𝖳\mathsf{{\neq}SAT} is NP-complete.

**a.** ≠-赋值下每个子句里既有真文字又有假文字。把所有变量取反后，原来的真文字变假、假文字变真，每个子句里仍然一真一假，所以仍是 ≠-赋值。

**b.** 记替换后的公式为 ϕ′\phi'，构造只需逐子句改写，多项式时间。下面证明 ϕ∈𝟥𝖲𝖠𝖳  ⟺  ϕ′∈≠𝖲𝖠𝖳\phi \in \mathsf{3SAT} \iff \phi' \in \mathsf{{\neq}SAT}（y1,y2,y3y_1, y_2, y_3 是文字）。

(⇒)(\Rightarrow) 取 ϕ\phi 的满足赋值，令 b=0b = 0，对每个子句 cic_i 这样选 ziz_i：

| 情况 | ziz_i | (y1∨y2∨zi)(y_1 \lor y_2 \lor z_i) | (zi‾∨y3∨b)(\overline{z_i} \lor y_3 \lor b) |
| --- | --- | --- | --- |
| y1y_1 或 y2y_2 为真 | 00 | 真：y1/y2y_1/y_2；假：ziz_i | 真：zi‾\overline{z_i}；假：bb |
| y1=y2=0y_1 = y_2 = 0，则 y3=1y_3 = 1 | 11 | 真：ziz_i；假：y1y_1 | 真：y3y_3；假：zi‾\overline{z_i} |

每个子句都一真一假，得到 ϕ′\phi' 的 ≠-赋值。

(⇐)(\Leftarrow) 取 ϕ′\phi' 的 ≠-赋值。由 (a)，必要时整体取反，可设 b=0b = 0。对每个 cic_i：第二个子句必须含真文字，所以 zi‾=1\overline{z_i} = 1 或 y3=1y_3 = 1。若 y3=1y_3 = 1，cic_i 已满足；否则 zi=0z_i = 0，第一个子句必须含真文字，于是 y1y_1 或 y2y_2 为真，cic_i 也满足。所以该赋值满足 ϕ\phi。

因此 𝟥𝖲𝖠𝖳≤p≠𝖲𝖠𝖳\mathsf{3SAT} \le_{\mathrm p} \mathsf{{\neq}SAT}。

**c.** ≠𝖲𝖠𝖳∈NP\mathsf{{\neq}SAT} \in \mathrm{NP}：证书是一组赋值，逐子句检查是否一真一假，多项式时间。𝟥𝖲𝖠𝖳\mathsf{3SAT} 是 NP-Complete 且 𝟥𝖲𝖠𝖳≤p≠𝖲𝖠𝖳\mathsf{3SAT} \le_{\mathrm p} \mathsf{{\neq}SAT}，所以 ≠𝖲𝖠𝖳\mathsf{{\neq}SAT} 是 NP-Hard。综上，≠𝖲𝖠𝖳\mathsf{{\neq}SAT} 是 NP-Complete。

### PSPACE

**定义。** PSPACE=⋃kSPACE(nk)\mathrm{PSPACE} = \bigcup_k \mathrm{SPACE}(n^k)。由 Savitch 定理它等于 NPSPACE\mathrm{NPSPACE}，并且 NP∪coNP⊆PSPACE\mathrm{NP} \cup \mathrm{coNP} \subseteq \mathrm{PSPACE}。PSPACE-Hard 用**多项式时间**规约定义；典型的 PSPACE-Complete 问题是 𝖳𝖰𝖡𝖥\mathsf{TQBF} 和各种广义棋类博弈。

#### 例：PSPACE-Hard 蕴含 NP-Hard

> We say that a problem is *NP-hard*, if every problem in NP can be reduced in polynomial time to it, even though it may not be in NP [so, a problem is NP-complete if it is both in NP and NP-hard.] Analogously, we say that a problem is *PSPACE-hard*, if every problem in PSPACE can be reduced in polynomial *time* to it, even though it may not be in PSPACE [so, a problem is PSPACE-complete if it is both in PSPACE and PSPACE-hard.]
>
> Show that any PSPACE-hard language is also NP-hard.

关键是 NP⊆PSPACE\mathrm{NP} \subseteq \mathrm{PSPACE}。设 AA 是 PSPACE-Hard，即任意 L∈PSPACEL \in \mathrm{PSPACE} 都有 L≤pAL \le_{\mathrm p} A。任取 L′∈NPL' \in \mathrm{NP}，由 NP⊆PSPACE\mathrm{NP} \subseteq \mathrm{PSPACE} 有 L′∈PSPACEL' \in \mathrm{PSPACE}，所以 L′≤pAL' \le_{\mathrm p} A。因此 AA 是 NP-Hard。

#### 例：若 NP-Hard 都是 PSPACE-Hard，则 PSPACE = NP

> Show that if every NP-hard language is also PSPACE-hard, then PSPACE=NP\mathrm{PSPACE} = \mathrm{NP}.

用 𝖲𝖠𝖳\mathsf{SAT} 当桥梁，反向规约：

1. 𝖲𝖠𝖳\mathsf{SAT} 是 NP-Complete，所以是 NP-Hard；由题设，它也是 PSPACE-Hard。
2. 于是任意 L∈PSPACEL \in \mathrm{PSPACE} 都有 L≤p𝖲𝖠𝖳L \le_{\mathrm p} \mathsf{SAT}。
3. 𝖲𝖠𝖳∈NP\mathsf{SAT} \in \mathrm{NP}，而 NP\mathrm{NP} 对 ≤p\le_{\mathrm p} 封闭，所以 L∈NPL \in \mathrm{NP}，即 PSPACE⊆NP\mathrm{PSPACE} \subseteq \mathrm{NP}。
4. 又 NP⊆PSPACE\mathrm{NP} \subseteq \mathrm{PSPACE}，所以 PSPACE=NP\mathrm{PSPACE} = \mathrm{NP}。

#### 例：最小布尔公式在 PSPACE

> Show that 𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠∈PSPACE\mathsf{MIN\text{-}FORMULA} \in \mathrm{PSPACE}.

这一问不再假设 P=NP\mathrm{P} = \mathrm{NP}（第一问见 [coNP](#conp) 一节）。

𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠={⟨φ⟩∣∀ φ′≡φ, ∣φ′∣≥∣φ∣}.
\mathsf{MIN\text{-}FORMULA} = \{ \langle \varphi \rangle \mid \forall\, \varphi' \equiv \varphi,\ |\varphi'| \ge |\varphi| \}.

只需逐个枚举更短的公式并检验等价，枚举和检验都可以复用同一块空间：

**Algorithm 3:** MinFormula(φ\varphi)

**Input:** 布尔公式 φ\varphi，n=∣φ∣n = |\varphi|

**Output:** accept 当且仅当 φ\varphi 是最小公式

1. 1:**for each** 公式 φ′\varphi' with ∣φ′∣<n|\varphi'| < n **do**▷ 按字典序枚举，只存当前一个
2. 2:**if** φ′\varphi' 与 φ\varphi 的变量集相同 **then**
3. 3:eq←eq \gets **true**
4. 4:**for each** 赋值 σ∈{0,1}vars\sigma \in \{0, 1\}^{\text{vars}} **do**▷ 只存当前赋值
5. 5:**if** φ′(σ)≠φ(σ)\varphi'(\sigma) \ne \varphi(\sigma) **then** eq←eq \gets **false**
6. 6:**end for**
7. 7:**if** eqeq **then** **return** reject▷ 找到更短的等价公式
8. 8:**end if**
9. 9:**end for**
10. 10:**return** accept

**空间**：当前枚举的公式 φ′\varphi' 占 O(n)O(n)；当前赋值 σ\sigma 每个变量一位，变量数不超过 nn，占 O(n)O(n)；对公式求值也只需 O(n)O(n)。时间是指数的，但空间是 O(n)O(n)，所以 𝖬𝖨𝖭-𝖥𝖮𝖱𝖬𝖴𝖫𝖠∈PSPACE\mathsf{MIN\text{-}FORMULA} \in \mathrm{PSPACE}。

#### 例：广义五子棋

> The Japanese game *go-moku* is played by two players, “X” and “O,” on a 19×1919 \times 19 grid. Players take turns placing markers, and the first player to achieve five of her markers consecutively in a row, column, or diagonal is the winner. Consider this game generalized to an n×nn \times n board. Let
>
> 𝖦𝖬={⟨B⟩∣B is a position in generalized go-moku, where player "X" has a winning strategy}.\mathsf{GM} = \{ \langle B \rangle \mid B \text{ is a position in generalized go-moku, where player "X" has a winning strategy} \}.
>
> By a *position* we mean a board with markers placed on it, such as may occur in the middle of a play of the game, together with an indication of which player moves next. Show that 𝖦𝖬∈PSPACE\mathsf{GM} \in \mathrm{PSPACE}.

博弈类问题证 PSPACE 的套路一样：写一个递归搜索博弈树的算法，分析它的空间。“X 有必胜策略"的意思是：从当前局面出发，无论 O 怎么走，X 都能按策略取胜。

**Algorithm 4:** Win(BB)

**Input:** 局面 BB（棋盘 + 轮到谁走）

**Output:** true 当且仅当 X 从 BB 出发有必胜策略

1. 1:**if** X 已连成五子 **then** **return** **true**
2. 2:**if** O 已连成五子 **or** 棋盘已满 **then** **return** **false**
3. 3:**if** 轮到 X **then**▷ 存在一步走法能赢
4. 4:**for each** 空位 pp **do**
5. 5:**if** Win(BB 在 pp 落 X) **then** **return** **true**
6. 6:**end for**
7. 7:**return** **false**
8. 8:**else**▷ 轮到 O：O 的每一步走法下 X 都要能赢
9. 9:**for each** 空位 pp **do**
10. 10:**if** **not** Win(BB 在 pp 落 O) **then** **return** **false**
11. 11:**end for**
12. 12:**return** **true**
13. 13:**end if**

在输入 ⟨B⟩\langle B \rangle 上运行 Win(BB)，返回 true 则接受，否则拒绝。

**空间**：每层递归保存一个 n×nn \times n 棋盘，O(n2)O(n^2)；每走一步就少一个空位，递归深度至多 n2n^2。总空间 O(n2)⋅n2=O(n4)O(n^2) \cdot n^2 = O(n^4)，是多项式，所以 𝖦𝖬∈PSPACE\mathsf{GM} \in \mathrm{PSPACE}。

## SAT 的定义与证明应用

要点：SAT 的定义与可满足性判断、证明 SAT 类问题的思路、Cook–Levin 定理（𝖲𝖠𝖳\mathsf{SAT} 是 NP-Complete）。

### 定义

𝖲𝖠𝖳={⟨φ⟩∣φ 是可满足的布尔公式}.
\mathsf{SAT} = \{ \langle \varphi \rangle \mid \varphi \text{ 是可满足的布尔公式} \}.

一个公式**可满足**，是指存在一组变量赋值使它为真。𝖲𝖠𝖳∈NP\mathsf{SAT} \in \mathrm{NP}：证书就是这组赋值，代入求值是多项式时间。Cook–Levin 定理说明 𝖲𝖠𝖳\mathsf{SAT} 是 NP-Complete，限制为 3-CNF 的 𝟥𝖲𝖠𝖳\mathsf{3SAT} 同样是 NP-Complete。

### 例：DOUBLE-SAT 是 NP-Complete

> Let 𝖣𝖮𝖴𝖡𝖫𝖤-𝖲𝖠𝖳={⟨ϕ⟩∣ϕ has at least two satisfying assignments}\mathsf{DOUBLE\text{-}SAT} = \{ \langle \phi \rangle \mid \phi \text{ has at least two satisfying assignments} \}. Show that 𝖣𝖮𝖴𝖡𝖫𝖤-𝖲𝖠𝖳\mathsf{DOUBLE\text{-}SAT} is NP-complete.
>
> [Hint: reduce 𝖲𝖠𝖳\mathsf{SAT} to 𝖣𝖮𝖴𝖡𝖫𝖤-𝖲𝖠𝖳\mathsf{DOUBLE\text{-}SAT} by a map that uses an extra variable xx and the construct ∧(x∨x‾)\land (x \lor \overline{x})]

**𝖣𝖮𝖴𝖡𝖫𝖤-𝖲𝖠𝖳∈NP\mathsf{DOUBLE\text{-}SAT} \in \mathrm{NP}**：证书是两组不同的赋值，分别代入检查都满足，多项式时间。

**NP-Hard**：证明 𝖲𝖠𝖳≤p𝖣𝖮𝖴𝖡𝖫𝖤-𝖲𝖠𝖳\mathsf{SAT} \le_{\mathrm p} \mathsf{DOUBLE\text{-}SAT}。取 φ\varphi 中未出现的新变量 xx，令

f(⟨φ⟩)=⟨φ∧(x∨¬x)⟩.
f(\langle \varphi \rangle) = \langle \varphi \land (x \lor \neg x) \rangle.

- 若 φ\varphi 可满足，取它的满足赋值，再令 x=0x = 0 或 x=1x = 1，得到两组不同的满足赋值。
- 若 f(⟨φ⟩)f(\langle \varphi \rangle) 有满足赋值，限制到原变量上就满足 φ\varphi。

加一个子句是多项式时间，所以 𝖣𝖮𝖴𝖡𝖫𝖤-𝖲𝖠𝖳\mathsf{DOUBLE\text{-}SAT} 是 NP-Complete。

## CNF 的子句求值

**子句**（clause）是若干文字（literal）的析取：

C=(ℓ1∨ℓ2∨⋯∨ℓk)
C = (\ell_1 \lor \ell_2 \lor \cdots \lor \ell_k)

只要有一个文字为真，子句就为真。

**CNF** 是若干子句的合取：

F=C1∧C2∧⋯∧Cm
F = C_1 \land C_2 \land \cdots \land C_m

所有子句都为真，CNF 才为真。每个子句恰好 kk 个文字时称为 kk-CNF。

## 图灵机模型

要点：时间复杂度与空间复杂度之间的推导，多带图灵机的运行机制，如何分析图灵机运行时间的上界。

### 定义

**图灵机**由有限状态控制器、纸带和读写头组成。单带图灵机只有一条纸带，输入、工作和输出都在这一条带上。

**运行时间**：设 t:ℕ→ℕt : \mathbb{N} \to \mathbb{N}。若图灵机 MM 在所有长度为 nn 的输入上都在 t(n)t(n) 步内停机，就说 MM **在 t(n)t(n) 时间内运行**。

TIME(t(n))={L∣L 被某台 O(t(n)) 时间的确定型图灵机判定}.
\mathrm{TIME}(t(n)) = \{ L \mid L \text{ 被某台 } O(t(n)) \text{ 时间的确定型图灵机判定} \}.

### 多带图灵机

多带图灵机的结构：

- 有 kk 条纸带（k≥1k \ge 1，且 **kk 是常数，不能依赖输入长度 nn**），每条带无限长、划分为格子；
- 每条带有一个**独立的读写头**，可以左右移动；
- 一个**有限状态控制器**，根据当前状态和 kk 个读写头读到的符号决定下一步动作；
- 通常约定第一条带为输入带（只读），最后一条为输出带（只写），中间为工作带（可读写）。

**定理.** 若多带图灵机在 t(n)t(n) 时间内判定语言 BB（t(n)≥nt(n) \ge n），则存在单带图灵机在 O(t(n)2)O(t(n)^2) 时间内判定 BB。

**证明思路.** 单带机把 kk 条带的内容**分段**存放在一条带上，段与段之间用定界符 `#` 隔开；为了记住每个读写头的位置，在读写头所指的符号上做标记，比如把 aa 记为 a˙\dot{a}，称为**虚拟读写头**：

纯文本

```
多带机（方括号是读写头）       单带机上的编码
  tape 1:  0  1 [1] 0
  tape 2:  a [b] b         ⟹    # 0 1 1̇ 0 # a ḃ b # ẋ y #
  tape 3: [x] y
```

多带机每走一步，单带机就从左到右扫描一遍，读出所有虚拟读写头下的符号，再扫描一遍按转移函数更新符号并移动标记（某段需要变长时把后面的内容整体右移一格）。多带机 tt 步内每条带至多用 tt 格，所以编码区长度是 O(t)O(t)，模拟一步耗时 O(t)O(t)，模拟 tt 步共 t⋅O(t)=O(t2)t \cdot O(t) = O(t^2)。

### 时间与空间复杂度

#### 例：TIME(2n)=TIME(2n+1)\mathrm{TIME}(2^n) = \mathrm{TIME}(2^{n+1})

> Prove that TIME(2n)=TIME(2n+1)\mathrm{TIME}(2^n) = \mathrm{TIME}(2^{n+1}).

L∈TIME(f(n))L \in \mathrm{TIME}(f(n)) 的含义：存在确定型图灵机 MM 和常数 cc，使得 MM 在所有长度为 nn 的输入上至多 c⋅f(n)c \cdot f(n) 步判定 LL。

- ⊆\subseteq：2n<2n+12^n < 2^{n+1}，所以 c⋅2nc \cdot 2^n 步内判定也就是 c⋅2n+1c \cdot 2^{n+1} 步内判定。
- ⊇\supseteq：若 MM 在 c⋅2n+1c \cdot 2^{n+1} 步内判定 LL，而 c⋅2n+1=(2c)⋅2nc \cdot 2^{n+1} = (2c) \cdot 2^n，取常数 c′=2cc' = 2c 即得 L∈TIME(2n)L \in \mathrm{TIME}(2^n)。

两边互相包含，所以相等。本质是大 OO 会吸收常数因子 22。

#### 时间上界 ⟹ 空间上界

TIME(t(n))⊆SPACE(t(n)),NTIME(t(n))⊆NSPACE(t(n)).
\mathrm{TIME}(t(n)) \subseteq \mathrm{SPACE}(t(n)), \qquad \mathrm{NTIME}(t(n)) \subseteq \mathrm{NSPACE}(t(n)).

理由：读写头每步只能左移、右移或不动，t(n)t(n) 步内至多访问 t(n)t(n) 个格子，所以空间不超过 O(t(n))O(t(n))。

#### 空间上界 ⟹ 时间上界

SPACE(s(n))⊆NSPACE(s(n))⊆TIME(2O(s(n))),s(n)≥log⁡n.
\mathrm{SPACE}(s(n)) \subseteq \mathrm{NSPACE}(s(n)) \subseteq \mathrm{TIME}\big(2^{O(s(n))}\big), \qquad s(n) \ge \log n.

理由：空间为 s(n)s(n) 的机器格局数至多 2O(s(n))2^{O(s(n))}。确定型机器不会重复格局（否则死循环），所以至多运行 2O(s(n))2^{O(s(n))} 步；非确定型机器则在格局图上做 BFS 判定可达性，时间关于格局数是多项式，仍是 2O(s(n))2^{O(s(n))}。

#### 非确定空间 ⟹ 确定空间

Savitch 定理：

NSPACE(s(n))⊆SPACE(s(n)2),s(n)≥log⁡n.
\mathrm{NSPACE}(s(n)) \subseteq \mathrm{SPACE}\big(s(n)^2\big), \qquad s(n) \ge \log n.

由此直接推出 NPSPACE=PSPACE\mathrm{NPSPACE} = \mathrm{PSPACE}，以及 NP⊆PSPACE\mathrm{NP} \subseteq \mathrm{PSPACE}。

## 无向图相关考察

要点：二分图的定义与充要条件、二分图问题在 NL、规约到 2SAT。

### 二分图的定义

给定无向图 G=(V,E)G = (V, E)，若能把顶点集 VV 划分成两个不相交的集合 LL 和 RR，满足：

1. V=L∪RV = L \cup R，且 L∩R=∅L \cap R = \varnothing；
2. **每一条边** (u,v)∈E(u, v) \in E 都跨两个集合：要么 u∈L,v∈Ru \in L, v \in R，要么 u∈R,v∈Lu \in R, v \in L，

那么 GG 叫**二分图**（bipartite graph）。

### 二分图的充要条件

以下三者等价：

1. GG 是二分图；
2. GG **可 2-着色**：能用两种颜色给所有顶点染色，使每条边两端颜色不同；
3. GG **没有奇环**：不存在长度为奇数的环。

(1) ⟺ (2) 显然：LL、RR 就是两种颜色。

**二分图 ⟹ 没有奇环。** 证逆否命题。设 GG 有奇环 x1,x2,…,x2m+1,x1x_1, x_2, \ldots, x_{2m+1}, x_1。若 x1∈Lx_1 \in L，沿环交替得 x2∈Rx_2 \in R、x3∈Lx_3 \in L……x2m+1∈Lx_{2m+1} \in L，但 x2m+1x_{2m+1} 与 x1x_1 相邻却同在 LL，矛盾。所以有奇环的图不是二分图。

**没有奇环 ⟹ 二分图.** 对每个连通分量任选起点 uu，把到 uu 距离为偶数的顶点放入 LL、奇数的放入 RR。若有一条边 (v,w)(v, w) 两端同在一个集合，则 u⇝vu \leadsto v、边 (v,w)(v, w)、w⇝uw \leadsto u 构成一条奇数长的闭途径，其中必含奇环，矛盾。

### 二分图问题在 NL

𝖡𝖨𝖯𝖠𝖱𝖳𝖨𝖳𝖤={⟨G⟩∣G 是二分图}.
\mathsf{BIPARTITE} = \{ \langle G \rangle \mid G \text{ 是二分图} \}.

正面证明不好做，证明补集 𝖡𝖨𝖯𝖠𝖱𝖳𝖨𝖳𝖤‾\overline{\mathsf{BIPARTITE}}（存在奇环）在 NL\mathrm{NL}：

**Algorithm 5:** OddCycle(GG)

**Input:** 无向图 GG，n=∣V∣n = |V|

**Output:** 某个分支接受当且仅当 GG 含奇环

1. 1:猜一个起点 ss
2. 2:v←sv \gets s, c←0c \gets 0
3. 3:**repeat**
4. 4:猜 vv 的一个邻居 ww；若没有邻居则 reject
5. 5:v←wv \gets w, c←c+1c \gets c + 1
6. 6:**if** v=sv = s **and** cc 为奇数 **then** **return** accept▷ 回到起点且走了奇数步
7. 7:**until** c>nc > n
8. 8:**return** reject

只存 ss、vv 两个顶点下标和计数器 c≤n+1c \le n + 1，都是 O(log⁡n)O(\log n) 位。奇数长的闭途径必含奇环，且最短的奇环长度不超过 nn，所以算法正确。于是 𝖡𝖨𝖯𝖠𝖱𝖳𝖨𝖳𝖤‾∈NL\overline{\mathsf{BIPARTITE}} \in \mathrm{NL}，由 coNL=NL\mathrm{coNL} = \mathrm{NL} 得 𝖡𝖨𝖯𝖠𝖱𝖳𝖨𝖳𝖤∈NL\mathsf{BIPARTITE} \in \mathrm{NL}。

### 二分图问题规约到 2SAT

对每个顶点 uu 引入变量 xux_u（表示 uu 的颜色），对每条边 (u,v)(u, v) 用两个子句编码"两端颜色不同”，即 xu⊕xvx_u \oplus x_v：

φG=⋀(u,v)∈E[(xu∨xv)∧(¬xu∨¬xv)]
\varphi_G = \bigwedge_{(u, v) \in E} \Big[ (x_u \lor x_v) \land (\neg x_u \lor \neg x_v) \Big]

每个子句两个文字，φG\varphi_G 是 2-CNF。下证 GG 是二分图   ⟺  \iff φG\varphi_G 可满足。

(⇐)(\Leftarrow) 取 φG\varphi_G 的满足赋值，把 xu=1x_u = 1 的顶点染色 11、xu=0x_u = 0 的染色 00。对任意边 (u,v)(u, v)：子句 (xu∨xv)(x_u \lor x_v) 说明 u,vu, v 不同为 00，子句 (¬xu∨¬xv)(\neg x_u \lor \neg x_v) 说明不同为 11，所以两端颜色不同，GG 可 2-着色，是二分图。

(⇒)(\Rightarrow) 若 GG 是二分图，划分为 LL、RR，令 LL 中顶点 xu=0x_u = 0、RR 中顶点 xu=1x_u = 1。任意边 (u,v)(u, v) 两端分属 LL、RR，恰好一真一假，所以 (xu∨xv)(x_u \lor x_v) 和 (¬xu∨¬xv)(\neg x_u \lor \neg x_v) 都为真，φG\varphi_G 被满足。
