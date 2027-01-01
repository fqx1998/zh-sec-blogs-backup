---
title: 离散数学与C++程序设计学习笔记
author: Tianz
blog_name: Tianz's Blog
blog_url: https://gendo.dpdns.org/
source_url: https://gendo.dpdns.org/%E7%A6%BB%E6%95%A3%E6%95%B0%E5%AD%A6%E4%B8%8EC-%E7%A8%8B%E5%BA%8F%E8%AE%BE%E8%AE%A1%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0
published_at: '2026-07-07'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 此学习笔记兹用于记录自学内容和两门课的学习证明. 离散数学命题逻辑命题命题是唯一真值的陈述句。命题有两种基本类型：简单命题和复合命题。简单命题是不能再分解的陈述句，而复合命题是由一个或多个简单命题通过逻辑联结词（如“与”、“或”、“非”等）构成的陈述句。
  逻辑联结词否定命题是对原命题的否定，记作¬p。若p为真，则¬p为...
license: 版权归原作者所有
content_hash: sha256:e8ec770985d83a801c5e323ec30489137c0fd52790584556b82648aaf5674311
---

> **原文标题**：离散数学与C++程序设计学习笔记
> **作者 / 博客**：Tianz（[Tianz's Blog](https://gendo.dpdns.org/)）
> **原文链接**：<https://gendo.dpdns.org/%E7%A6%BB%E6%95%A3%E6%95%B0%E5%AD%A6%E4%B8%8EC-%E7%A8%8B%E5%BA%8F%E8%AE%BE%E8%AE%A1%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0>
> **发布日期**：2026-07-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

此学习笔记兹用于记录自学内容和两门课的学习证明.

# 离散数学

## 命题逻辑

### 命题

命题是唯一真值的陈述句。命题有两种基本类型：简单命题和复合命题。简单命题是不能再分解的陈述句，而复合命题是由一个或多个简单命题通过逻辑联结词（如“与”、“或”、“非”等）构成的陈述句。

### 逻辑联结词

否定命题是对原命题的否定，记作¬p。若p为真，则¬p为假；若p为假，则¬p为真。
合取命题是由两个命题通过逻辑联结词“与”构成的复合命题，记作p∧q。若p和q都为真，则p∧q为真；否则，p∧q为假。
析取命题是由两个命题通过逻辑联结词“或”构成的复合命题，记作p∨q。若p和q至少有一个为真，则p∨q为真；否则，p∨q为假。
条件命题是由两个命题通过逻辑联结词“如果……那么……”构成的复合命题，记作p→q。若p为真且q为假，则p→q为假；否则，p→q为真。p为前件，q为后件。
双条件命题是由两个命题通过逻辑联结词“当且仅当”构成的复合命题，记作p↔q。若p和q具有相同的真值，则p↔q为真；否则，p↔q为假。

### 命题公式

命题公式是用命题变元和逻辑联结词按照一定规则构成的表达式。规定:

1. 单个命题变元本身是命题公式。
2. 若p是命题公式，则¬p也是命题公式。
3. 若p和q是命题公式，则(p∧q)、(p∨q)、(p→q)和(p↔q)都是命题公式。
4. 只有通过有限次应用上述规则得到的表达式才是命题公式。
   优先级:¬ > ∧ > ∨ > → > ↔,相同的优先级从左到右结合,圆括号可以省略,最外层的圆括号可以省略。

### 真值表

真值表是用来表示命题公式在不同命题变元取值下的真值情况的表格。通过列出所有可能的命题变元取值组合，并计算出对应的命题公式的真值，可以得到真值表。真值表可以帮助我们分析命题公式的逻辑性质，如永真式、矛盾式和可满足性等。
成真指派是指将命题变元赋予特定的真值，使得命题公式的真值为真。成假指派是指将命题变元赋予特定的真值，使得命题公式的真值为假。
永真式是指在所有可能的命题变元取值下，命题公式的真值都为真。矛盾式是指在所有可能的命题变元取值下，命题公式的真值都为假。可满足性是指存在至少一种命题变元取值组合，使得命题公式的真值为真。

### 常见等价式

双重否定律: ¬(¬p) ↔ p
交换律: p∧q ↔ q∧p, p∨q ↔ q∨p
幂等律: p∧p ↔ p, p∨p ↔ p
结合律: (p∧q)∧r ↔ p∧(q∧r), (p∨q)∨r ↔ p∨(q∨r)
分配律: p∧(q∨r) ↔ (p∧q)∨(p∧r), p∨(q∧r) ↔ (p∨q)∧(p∨r)
德摩根律: ¬(p∧q) ↔ ¬p∨¬q, ¬(p∨q) ↔ ¬p∧¬q
吸收律: p∧(p∨q) ↔ p, p∨(p∧q) ↔ p
同一律: p∧T ↔ p, p∨F ↔ p
零律: p∧F ↔ F, p∨T ↔ T
否定律: p∧¬p ↔ F, p∨¬p ↔ T

条件转换律: (p→q) ↔ (¬p∨q)
假言易位: (p→q) ↔ (¬q→¬p)

双条件转换律: (p↔q) ↔ (p→q)∧(q→p)
双条件否定等值式: (p↔q) ↔ (¬p↔¬q)
输出律: p→(q→r) ↔ (p∧q)→r
归谬论: (p→q)∧(p→¬q) ↔ ¬p

### 其他逻辑联结词

异或: p⊕q ↔ ¬(p↔q) ↔ (p∧¬q)∨(¬p∧q) ↔ (p∨q)∧¬(p∧q)
同或: p⊙q ↔ ¬(p⊕q) ↔ (p∧q)∨(¬p∧¬q) ↔ (p↔q)
与非: p↑q ↔ ¬(p∧q)
或非: p↓q ↔ ¬(p∨q)

### 对偶与范式

对偶:给定命题公式A中的逻辑联结词“∧”和“∨”互换，同时将真值T和F互换，得到的新命题公式称为原命题公式的对偶式。
合取范式:一个命题公式称为合取范式（CNF），当且仅当$A_1 \land A_2 \land \cdots \land A_n(n \geq 1)$,其中每个$A_i$是一个析取式，且每个析取式是由一个或多个命题变元或其否定通过逻辑联结词“∨”构成的。
析取范式:一个命题公式称为析取范式（DNF），当且仅当$A_1 \lor A_2 \lor \cdots \lor A_n(n \geq 1)$,其中每个$A_i$是一个合取式，且每个合取式是由一个或多个命题变元或其否定通过逻辑联结词“∧”构成的。
范式存在定理:每个命题公式都可以化为合取范式和析取范式。方法:1.条件和双条件转换律2.德摩根律和双重否定律3.分配律和结合律

小项:n个命题变元的一个合取式，且每个命题变元或其否定恰好出现一次。n个命题可以组成$2^n$个小项。
小项的性质:当每个小项的真值指派与编码一致时，该小项的真值为真，否则为假;任意两个不同的小项的合取式为矛盾式;全体小项的析取式为永真式。
主析取范式:对于一个命题公式A,如果有一个等价的析取范式$A_1 \lor A_2 \lor \cdots \lor A_n(n \geq 1)$,其中每个$A_i$是一个小项，则称该析取范式为A的主析取范式。
例子:求(p∨q)∧(p→r)的主析取范式。
(p∨q)∧(p→r) ↔ (p∨q)∧(¬p∨r) ↔ (p∧¬p)∨(p∧r)∨(q∧¬p)∨(q∧r) ↔ (p∧r)∨(q∧¬p)∨(q∧r)
$$p \land r \Leftrightarrow (p \land r) \land (q \lor \neg q) \Leftrightarrow (p \land q \land r) \lor (p \land \neg q \land r)$$
$$\neg p \land q \Leftrightarrow (\neg p \land q) \land (r \lor \neg r) \Leftrightarrow (\neg p \land q \land r) \lor (\neg p \land q \land \neg r)$$
$$q \land r \Leftrightarrow (q \land r) \land (p \lor \neg p) \Leftrightarrow (p \land q \land r) \lor (\neg p \land q \land r)$$
利用幂等律（$A \lor A \Leftrightarrow A$）去除重复的项
$$\Leftrightarrow (\neg p \land q \land \neg r) \lor (\neg p \land q \land r) \lor (p \land \neg q \land r) \lor (p \land q \land r)$$
将上述极小项转换为二进制编码（变量为真记作 $1$，为假记作 $0$）：
$\neg p \land q \land \neg r \rightarrow 010 \rightarrow m_2$
$\neg p \land q \land r \rightarrow 011 \rightarrow m_3$
$p \land \neg q \land r \rightarrow 101 \rightarrow m_5$
$p \land q \land r \rightarrow 111 \rightarrow m_7$
因此，编码表示为：
$$m_2 \lor m_3 \lor m_5 \lor m_7 \leftrightarrow \Sigma_{2,3,5,7}$$

大项:n个命题变元的一个析取式，且每个命题变元或其否定恰好出现一次。n个命题可以组成$2^n$个大项。其性质与小项相反
$\prod\limits_{i=0}^{2^n-1}M_i$为矛盾式,同样也有对应的主合取范式。
例子:求(p∨q)∧(p→r)的主合取范式
$$(p \lor q) \land (p \rightarrow r) \Leftrightarrow (p \lor q) \land (\neg p \lor r)$$
$$\Leftrightarrow (p \lor q \lor r) \land (p \lor q \lor \neg r) \land (\neg p \lor q \lor r) \land (\neg p \lor \neg q \lor r)$$
将上述极大项转换为二进制编码（变量为假 0 记作原变量，为真 1 记作否定变量）：
$p \lor q \lor r \rightarrow 000 \rightarrow M_0$
$p \lor q \lor \neg r \rightarrow 001 \rightarrow M_1$
$\neg p \lor q \lor r \rightarrow 100 \rightarrow M_4$
$\neg p \lor \neg q \lor r \rightarrow 110 \rightarrow M_6$
因此，编码表示为：$M_0 \land M_1 \land M_4 \land M_6$ 或 $\prod(0, 1, 4, 6)$

### 真值函数

{F,T}^n \to {F,T}的n元函数称为n元真值函数。n元真值函数的个数为$2^{2^n}$。每个n元真值函数都可以用一个命题公式表示。
全功能联结词集合:n元真值函数仅由该集合S中的逻辑联结词构成.如果在集合S中去掉任何一个逻辑联结词,不能表示n元真值函数,则称S是一个最小全功能联结词集合。其中或非和与非,{↑},{↓}是最小全功能联结词集合。

### 推理理论

当且仅当$p \rightarrow q$是永真式时，称命题公式$p$蕴含命题公式$q$，记作$p \Rightarrow q$。
推理的结构:命题公式$H_1,H_2,\cdots,H_n$称为前提，命题公式$C$称为结论，若$H_1,H_2,\cdots,H_n \Rightarrow C$，则称从前提$H_1,H_2,\cdots,H_n$可以推出结论$C$.
反证法
$H_1 \land H_2 \land \cdots \land H_n \rightarrow C$,应用条件转换律,记$H_1 \land H_2 \land \cdots \land H_n $为A,
A → C ↔ ¬A ∨ C永真,其 ¬(¬A ∨ C) ↔ ¬¬A ∧ ¬C ↔ A ∧ ¬C为矛盾式,证明时将¬C作为前提加入,若能推出矛盾式,则原命题成立。
CP规则
证明形如$H_1,H_2,\cdots,H_n \Rightarrow (R \rightarrow C)$的结论,可以将$R$作为前提加入,证明$H_1,H_2,\cdots,H_n,R \Rightarrow C$。
A → (R → C) ↔ A → (¬R ∨ C) ↔ ¬A ∨ (¬R ∨ C) ↔ (¬A ∨ ¬R) ∨ C ↔ (A ∧ R) → C

## 逻辑谓词

### 谓词与量词

一元谓词与多元谓词在命题逻辑中，我们无法深入分析命题的内部结构。谓词逻辑引入了个体（Individual）和谓词（Predicate）的概念，用来描述事物的性质及事物间的关系。
个体：所研究对象中可以独立存在的具体或抽象的客体。通常用小写字母 $a, b, c$（个体常项）或 $x, y, z$（个体变项）表示。
谓词：表示个体性质或个体间关系的词项。通常用大写字母 $P, Q, R$ 表示。
一元谓词：只包含一个客体变量的谓词，通常表示个体的性质。示例：设 $P(x)$ 表示“$x$ 是学生”，则 $P(a)$ 表示“$a$ 是学生”。
多元谓词：包含两个或两个以上客体变量的谓词，通常表示个体之间的关系。示例：设 $L(x, y)$ 表示“$x$ 大于 $y$”，这是一个二元谓词。$R(x, y, z)$ 则是三元谓词。
全称量词和存在量词为了表达“所有”或“存在部分”这样的数量概念，谓词逻辑引入了量词。
全称量词 (Universal Quantifier)：记作 $\forall$。$\forall x$ 表示“对论域中的所有个体 $x$”。$\forall x P(x)$ 读作：对任意 $x$，$P(x)$ 成立。
存在量词 (Existential Quantifier)：记作 $\exists$。$\exists x$ 表示“在论域中存在至少一个个体 $x$”。$\exists x P(x)$ 读作：存在 $x$，$使得 P(x)$ 成立。
论域 (个体域)：个体变元取值的范围。如果未指明，通常默认指的是全总个体域（包含所有事物的集合）。引入特性谓词可以限制论域。

### 谓词公式及复合命题谓词符号化

将自然语言转化为严格的谓词逻辑公式是核心技能。
原子公式 (Atomic Formula)：由谓词和个体常元或变元组成的表达式，如 $P(x), R(x, y)$。
合式公式 (Well-Formed Formula, WFF)：由原子公式通过逻辑联结词 ($\neg, \land, \lor, \rightarrow, \leftrightarrow$) 和量词 ($\forall, \exists$) 按一定规则组合而成的有意义的公式。
符号化基本规则：
全称量词通常与蕴含 ($\rightarrow$) 搭配。示例：“所有人都是必死的。” 符号化为：$\forall x (M(x) \rightarrow D(x))$ （$M(x)$: $x$是人，$D(x)$: $x$是必死的）。
存在量词通常与合取 ($\land$) 搭配。示例：“有的人很聪明。” 符号化为：$\exists x (M(x) \land S(x))$ （$M(x)$: $x$是人，$S(x)$: $x$很聪明）。

### 约束变元与自由变元

在谓词公式中，量词的作用范围称为辖域 (Scope)。
约束变元 (Bound Variable)：出现在量词辖域内，且受该量词指导的变元。自由变元 (Free Variable)：不受任何量词约束的变元。
示例：在公式 $\forall x (P(x) \rightarrow Q(x, y))$ 中：$x$ 是受 $\forall x$ 约束的约束变元。$y$ 不受任何量词约束，是自由变元。
变量替换规则：
换名规则：约束变元可以更换名称（如将 $x$ 换成 $z$），但不改变公式的真值，且不能与辖域内的其他变元同名。
代入规则：自由变元可以被其他常元或变元替换，但替换后的变元不能被现有的量词约束。

### 谓词演算的等价式与蕴含式

谓词逻辑中包含命题逻辑的所有等价式和蕴含式，并增加了与量词相关的基本定律。
量词否定等价式 (量词的德·摩根定律)：$\neg \forall x P(x) \Leftrightarrow \exists x \neg P(x)$ （“并非所有人都及格” $\Leftrightarrow$ “存在人没及格”）$\neg \exists x P(x) \Leftrightarrow \forall x \neg P(x)$ （“不存在长生不老的人” $\Leftrightarrow$ “所有人都不能长生不老”）
量词分配律：$\forall x (P(x) \land Q(x)) \Leftrightarrow \forall x P(x) \land \forall x Q(x)$ （全称量词对合取可分配）$\exists x (P(x) \lor Q(x)) \Leftrightarrow \exists x P(x) \lor \exists x Q(x)$ （存在量词对析取可分配）
注意：$\forall$ 对 $\lor$ 不可直接分配；$\exists$ 对 $\land$ 不可直接分配。
辖域扩张/收缩律：若 $Q$ 中不含自由变元 $x$，则：$\forall x (P(x) \lor Q) \Leftrightarrow \forall x P(x) \lor Q$
$\exists x (P(x) \land Q) \Leftrightarrow \exists x P(x) \land Q$
**前束范式** (Prenex Normal Form)为了统一处理谓词公式，常将其化为一种标准形式——前束范式。定义：一个公式如果所有的量词都位于公式的最左端，且量词的辖域延伸到公式的末尾，则称之为前束范式。形式：$Q_1 x_1 Q_2 x_2 \dots Q_n x_n M(x_1, x_2, \dots, x_n)$ （其中 $Q_i$ 为 $\forall$ 或 $\exists$，$M$ 为不含任何量词的母式）。
化简步骤：消去蕴含式 $\rightarrow$ 和等价式 $\leftrightarrow$ （利用 $A \rightarrow B \Leftrightarrow \neg A \lor B$）。利用量词否定等价式（德·摩根定律），将否定符号 $\neg$ 移到原子公式前。利用换名规则和代入规则，对变量进行标准化，确保不同量词约束的变量名不同。利用量词辖域扩张律，将所有量词提取到公式最前面。

### 谓词演算推理理论

谓词逻辑的推理除了使用命题逻辑的推理规则（如假言推理、拒取式等）外，还需要四条量词消去与引入规则：
全称化去规则 (Universal Specification, US)：$\forall x P(x) \Rightarrow P(c)$ （若对所有 $x$ 均成立，则对任意具体的个体常项 $c$ 也成立）。
全称生成规则 (Universal Generalization, UG)：$P(c) \Rightarrow \forall x P(x)$ （若对任意选取的个体 $c$ 均成立，则可推广至所有 $x$）。
存在化去规则 (Existential Specification, ES)：$\exists x P(x) \Rightarrow P(c)$ （若存在某个 $x$ 成立，则可以给这个特定的存在指派一个新的、之前未出现过的常量名 $c$）。
存在生成规则 (Existential Generalization, EG)：$P(c) \Rightarrow \exists x P(x)$ （若对某个特定的 $c$ 成立，则必然存在某个 $x$ 使得其成立）。
**谓词逻辑推理的一般过程**:
前提引入：列出给定的前提条件（通常是含有量词的谓词公式）。
消去量词：使用全称化去规则 (US) 或 存在化去规则 (ES)，剥离公式前端的量词，将包含约束变元的谓词公式转化为不含量词、只含自由变元或常元的命题公式。
注意：若同时需要使用US和ES规则，通常优先使用ES规则，以确保存在化去时引入的个体常元是“全新”的，避免与已有的全称化去常元发生冲突。
命题演算：将上一步得到的命题公式，利用命题逻辑的推理规则（如假言推理 MP、拒取式 MT、化简律、合取律等）进行推导，得出无量词的中间结论。
引入量词：根据需要，使用全称生成规则 (UG) 或 存在生成规则 (EG)，为中间结论重新添加量词，从而得到最终需要的谓词逻辑结论。
证明:$\exists x(P(x) \land Q(x)) \Rightarrow \exists x P(x) \land \exists x Q(x)$
(1)$\exists x(P(x) \land Q(x))$前提引入
(2)$P(c) \land Q(c)$存在化去规则 (ES)。指派特定的常元 $c$
(3)$P(c)$ 化简律（合取词消除）
(4)$\exists x P(x)$存在生成规则 (EG)
(5)$Q(c)$化简律（合取词消除）
(6)$\exists x Q(x)$存在生成规则 (EG)
(7)$\exists x P(x) \land \exists x Q(x)$合取律（合取词引入）
苏格拉底三段论:
定义一元谓词 $H(x)$：$x$ 是人。定义一元谓词 $M(x)$：$x$ 是必死的。定义个体常项 $s$：苏格拉底。
由前提 $\forall x (H(x) \rightarrow M(x))$ 和 $H(s)$，可逻辑推导出 $M(s)$
(1)$\forall x(H(x) \rightarrow M(x))$前提引入（所有人都是必死的）
(2)$H(s) \rightarrow M(s)$全称化去规则 (US)。用特定的个体 $s$ 代替变元 $x$
(3)$H(s)$前提引入（苏格拉底是人）
(4)$M(s)$假言推理 (Modus Ponens, MP)

## 集合与关系

### 集合的基本概念

集合是数学中最基本的概念之一,指具有某种特定性质的具体或抽象对象的全体。
构成集合的对象称为元素,集合根据元素的性质可以分为有限集和无限集。有限集是指元素个数有限的集合,无限集是指元素个数无限的集合。
集合中元素的个数称为集合的基数,对于含有n个元素的有限集,称为n元集.
元素和集合可以通过隶属关系来表示,如果元素a属于集合A,记作a∈A,如果元素a不属于集合A,记作a∉A.
对与确定的元素a和集合A,必然有a∈A或a∉A,称为元素的确定性.
表示方法：
列举法：列出集合中的所有元素，如 $A = {1, 2, 3}$。
谓词描述法：用谓词概括集合元素的共同性质，如 $B = {x \mid P(x)}$。
元素的任意性：集合中的元素可以是任何对象，如数字、字母、函数等。
元素的互异性：集合中的元素是互不相同的。
元素的无序性：集合中的元素没有特定的顺序。
元素的确定性：对于任意元素 $a$ 和集合 $A$，要么 $a \in A$，要么 $a \notin A$。
根据正则公理,$A \notin A$
不含任何元素的集合称为空集,记作∅,空集是任何集合的子集.
空集记作 ∅ = {x | P(x) ∧ ¬P(x)} 其中 P(x) 是任意谓词.
针对具体问题,可以规定一个包含所有相关元素的集合,称为全集,记作E.
E = {x | P(x) ∨ ¬P(x)} 其中 P(x) 是任意谓词.即命题∀x(x∈E)为永真式.
集合间的关系:
设A,B为集合,若A的所有元素都是B的元素,则称A是B的子集,记作A⊆B,如果A不是B的子集,则记作A⊈B.
设A,B为集合,若A是B的子集,且B是A的子集,则称A与B相等,记作A=B.如果A与B不相等,则记作A≠B.
设A,B为集合,若A是B的子集,且A不等于B,则称A是B的真子集,记作A⊂B.如果A不是B的真子集,则记作A⊄B.
其谓词逻辑表示为:
A⊆B ↔ ∀x(x∈A → x∈B)
A=B ↔ ∀x(x∈A ↔ x∈B)
A⊂B ↔ (A⊆B) ∧ (A≠B) ↔ ∀x(x∈A → x∈B) ∧ ∃x(x∈B ∧ x∉A)
设A,B,C为集合,则有:

1. A⊆A (自反性)
2. A⊆B ∧ B⊆C → A⊆C (传递性)
3. A⊆B ∧ A≠B → B⊄A (反对称性)
   对于任意集合A,有∅⊆A,且A⊆E,其中E为全集.
   ∅⊆A ↔ ∀x(x∈∅ → x∈A) ↔ ∀x(F → x∈A) ↔ ∀x(T) ↔ T
   空集是唯一的:假设存在两个空集∅1和∅2,则有∅1⊆∅2且∅2⊆∅1,由此可得∅1=∅2,因此空集是唯一的.
   对于n元集合,其中含有m个元素的子集简称为m元子集,m元子集的个数为C(n,m)=n!/m!(n-m)!,n元集合的所有子集的个数为2^n.
   幂集（Power Set）：集合 $A$ 的所有子集构成的集合，记作 $P(A)$ 或 $2^A$。若集合 $A$ 有 $n$ 个元素，则其幂集包含 $2^n$ 个元素。采用谓词表示法：P(A) = {B | B ⊆ A}。

### 集合的运算

集合运算用于从已有集合构造新的集合。
并集（Union）：$A \cup B = {x \mid x \in A \lor x \in B}$
交集（Intersection）：$A \cap B = {x \mid x \in A \land x \in B}$
相对补集 / 差集（Difference）：$A - B = {x \mid x \in A \land x \notin B}$
绝对补集（Complement）：在全集 $E$ 下，$\sim A = E - A$ （也常记作 $\overline{A}$ 或 $A^c$）,$\sim A = {x \mid x \in E \land x \notin A}$
对称差（Symmetric Difference）：$A \oplus B = (A - B) \cup (B - A)$,$A \oplus B = {x \mid (x \in A \land x \notin B) \lor (x \in B \land x \notin A)}$
集合的基本运算性质：
双重否定律：$\sim(\sim A) = A$
幂等律：$A \cup A = A$, $A \cap A = A$
交换律：$A \cup B = B \cup A$, $A \cap B = B \cap A$
结合律：$A \cup (B \cup C) = (A \cup B) \cup C$, $A \cap (B \cap C) = (A \cap B) \cap C$
分配律：$A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$, $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$
同一律：$A \cup \emptyset = A$, $A \cap E = A$
零律：$A \cup E = E$, $A \cap \emptyset = \emptyset$
否定律：$A \cup \sim A = E$, $A \cap \sim A = \emptyset$
吸收律：$A \cup (A \cap B) = A$, $A \cap (A \cup B) = A$
补交转换律：$A - B = A \cap \sim B$
德摩根律：$\sim(A \cup B) = \sim A \cap \sim B$, $\sim(A \cap B) = \sim A \cup \sim B$
$A - (B \cap C) = (A - B) \cup (A - C)$, $A - (B \cup C) = (A - B) \cap (A - C)$
$\sim E = \emptyset$, $\sim \emptyset = E$
通过逻辑演算证明补交转换律$A - B = A \cap \sim B$:
$\forall x$,$x \in A - B \Leftrightarrow x \in A \land x \notin B \Leftrightarrow x\in A \land (T \land x \notin B) \Leftrightarrow x \in A \land (x \in E \land x \notin B) \Leftrightarrow x \in A \land x \in \sim B \Leftrightarrow x \in A \cap \sim B$
也可以用集合演算来证明德摩根律$A - (B \cap C) = (A - B) \cup (A - C)$:
$$A - (B \cap C) = A \cap \sim(B \cap C) = A \cap (\sim B \cup \sim C) = (A \cap \sim B) \cup (A \cap \sim C) = (A - B) \cup (A - C)$$
包含排斥原理（Inclusion-Exclusion Principle）：用于计算有限集合的并集的基数。对于两个集合 $A$ 和 $B$：
$$|A \cup B| = |A| + |B| - |A \cap B|$$
对于三个集合 $A$、$B$ 和 $C$：
$$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|$$
对于n个集合 $A_1, A_2, \ldots, A_n$，包含排斥原理的一般形式为：
$$|A_1 \cup A_2 \cup \ldots \cup A_n| = \sum_{i=1}^{n} |A_i| - \sum_{1 \le i < j \le n} |A_i \cap A_j| + \sum_{1 \le i < j < k \le n} |A_i \cap A_j \cap A_k| - \ldots + (-1)^{n+1} |A_1 \cap A_2 \cap \ldots \cap A_n|$$

### 序偶与笛卡尔积

序偶 / 有序对（Ordered Pair）：由两个元素按特定次序组成的二元组，记作 $\langle x, y \rangle$
根据定义有:
当$x \not = y$时，$\langle x, y \rangle \not = \langle y, x \rangle$
对于任意序偶 $\langle x, y \rangle , \langle u, v \rangle,\langle x, y \rangle = \langle u, v \rangle当且仅当x = u且y = v$
三元组也是一个序偶,表示为 $\langle \langle x, y \rangle , z \rangle$,简记为 $\langle x, y, z \rangle$.
特别的$\langle x, \langle y, z \rangle \rangle$不是三元组,且$\langle x, \langle y, z \rangle \rangle \not = \langle x, y, z \rangle$.
笛卡尔积（Cartesian Product）：给定两个集合 $A$ 和 $B$(允许A = B),并以A中的元素为第一分量，B中的元素为第二分量，构成的所有序偶的集合称为A与B的笛卡尔积，记作$A \times B$。
$$A \times B = {\langle a, b \rangle \mid a \in A, b \in B}$$
显然|A × B| = |A| × |B|.
笛卡尔积的性质：
$A \times \emptyset = \emptyset$
$ \emptyset \times B = \emptyset$
$A \times B \not = B \times A$ ($A \not = \emptyset,B \not = \emptyset 且 A \not = B$)
$(A \times B) \times C \not = A \times (B \times C)$ ($A \not = \emptyset,B \not = \emptyset,C \not = \emptyset$)
$A \times (B \cup C) = (A \times B) \cup (A \times C)$
$A \times (B \cap C) = (A \times B) \cap (A \times C)$
$(B \cup C) \times A = (B \times A) \cup (C \times A)$
$(B \cap C) \times A = (B \times A) \cap (C \times A)$
$A \subseteq C \land B \subseteq D \Rightarrow A \times B \subseteq C \times D$
同样的对于n元组,有n重笛卡尔积,
$$A_1 \times A_2 \times \ldots \times A_n = {\langle a_1, a_2, \ldots, a_n \rangle \mid a_i \in A_i, i = 1, 2, \ldots, n}$$
显然|A₁ × A₂ × … × Aₙ| = |A₁| × |A₂| × … × |Aₙ|.

### 关系

关系是基于笛卡尔积建立的，用于描述元素之间的联系。
二元关系（Binary Relation）：
设 $A, B$ 为集合，任何子集 $R \subseteq A \times B$ 称为从 $A$ 到 $B$ 的二元关系。将上述关系记为 $R$，即 $R \subseteq A \times B$。
如果 $A = B$，则称 $R$ 是集合 $A$ 上的二元关系。
记法：$\langle x, y \rangle \in R$ 通常简记为 $x R y$。
对于从A到B的二元关系R，R中所有序偶的第一元素构成的集合称为R的前域（Domain），记作domR,R中所有序偶的第二元素构成的集合称为R的值域（Range），记作ranR,利用谓词描述法:
$$\text{dom}R = {x \mid \exists y(y \in B \land \langle x, y \rangle \in R)}$$
$$\text{ran}R = {y \mid \exists x(x \in A \land \langle x, y \rangle \in R)}$$
R的前域和值域的并集称为R的域（Field），记作fldR,利用谓词描述法.
同样的二元关系可以进一步推广到n元关系（n-ary Relation）
考虑从A到B的二元关系,对于空集$\emptyset \subseteq A \times B$,称为空关系.
对于A和B的笛卡尔积$A \times B$,称为全域关系,记为$E_{A \times B}$.
针对A上的二元关系,还存在一个特殊的关系,称为恒等关系,记作$I_A$,定义为$I_A = {\langle x, x \rangle \mid x \in A}$。
对于实数集R的任意子集A,可以定义A上的小于等于关系$R_{\leq} = {\langle x, y \rangle \mid x, y \in A \land x \leq y}$。同样的可以定义大于等于关系$R_{\geq} = {\langle x, y \rangle \mid x, y \in A \land x \geq y}$。
对于正整数集$\mathbb{Z}^+$，可以定义A上的整除关系$R_{|} = {\langle x, y \rangle \mid x, y \in A \land x | y}$。
对于任意正整数a,b以及给定的整数n,可以定义A上的同余关系$R_{\equiv} = {\langle x, y \rangle \mid x, y \in A \land x \equiv y (\text{mod } n)}$。
对于某些集合构成的集合,可以定义A上的包含关系$R_{\subseteq} = {\langle x, y \rangle \mid x, y \in A \land x \subseteq y}$。
**关系的表示方法**：
集合表示法：直接列举序偶，如 $R = {\langle 1, 2 \rangle, \langle 2, 3 \rangle}$。
关系矩阵（Relation Matrix）：用布尔矩阵 $M$ 表示，$M_{ij} = 1$ 当且仅当 $x_i R y_j$。
关系图（Relation Graph）：有向图，节点为集合元素，若 $x R y$ 则从 $x$ 到 $y$ 画一条有向边。
关系的运算：
关系的本质是集合,特别的对与从A到B的二元关系,通常将全域关系$E_{A \times B}$作为全集
包含交、并、差、逆关系 $R^{-1}$ 和关系的复合 $R \circ S$。
复合关系:设R为从A到B的二元关系,S为从B到C的二元关系,则R与S的复合关系$R \circ S$定义为:
$$R \circ S = {\langle x, z \rangle \mid x \in A \land z \in C \land \exists y(y \in B \land \langle x, y \rangle \in R \land \langle y, z \rangle \in S)}$$
可见$R \circ S$是从A到C的二元关系
逆关系:设R为从A到B的二元关系,则R的逆关系$R^{-1}$定义为:
$$R^{-1} = {\langle y, x \rangle \mid x \in A \land y \in B \land \langle x, y \rangle \in R}$$
可见$R^{-1}$是从B到A的二元关系,且$(R^{-1})^{-1} = R$
可以在集合{0,1}上定义逻辑加法和逻辑乘法,其对应于析取和合取
对于0-1矩阵$M_R,M_S,M_T$,设$M_R$与$M_T$是m×n矩阵,$M_S$是n×p矩阵
$M_R与M_T$的矩阵逻辑加法运算记为$M_R + M_T$,其结果是m×n矩阵$M_U$,其元素$u_{ij} = r_{ij} \lor t_{ij}$
$M_R与M_S$的矩阵逻辑乘法运算记为$M_R \times M_S$,其结果是m×p矩阵$M_V$,其元素$v_{ij} = \bigvee_{k=1}^{n}(r_{ik} \land s_{kj})$
$M_{R \circ S} = M_R \times M_S$
$M_{R^{-1}} = M_R^T$
同样的两个关系的复合运算可以推广到n个关系的复合运算
对于A上的二元关系R,可在复合运算的基础上定义R的幂次运算,记作$R^n$,其定义为:
$$R^0 = I_A$$
$$R^1 = R$$
$$R^{n+1} = R^n \circ R,n \in \mathbb{N}$$
R的关系矩阵为$M_R$,$R^n$的关系矩阵为$M_R^n$
对于非空集合A,B,C,D,设R为从A到B的二元关系,S为从B到C的二元关系,W为从C到D的二元关系,则有:
$domR^{-1} = ranR$
$ranR^{-1} = domR$
$(R \cap S)^-1 = R^{-1} \cap S^{-1}$
$(R \cup S)^-1 = R^{-1} \cup S^{-1}
$(R - S)^-1 = R^{-1} - S^{-1}$
$(R \circ S)^{-1} = S^{-1} \circ R^{-1}$
$R \circ (S \circ W) = (R \circ S) \circ W$
对于非空集合A上的二元关系R有:
若A为有限集,|A| = n,则$\exist s,t \in \mathbb{N}$使得$R^s = R^t$
证明
$$R_1 \subseteq R_2 \Rightarrow R_1^n \subseteq R_2^n$$
采用归纳法证明:
(1)当n=1时,显然成立
(2)假设当n=k时成立,即$R_1^k \subseteq R_2^k$
(3)当n=k+1时,$R_1^{k+1} = R_1^k \circ R_1$,$\forall <x,y> \in R_1^{k} \circ R_1 \Rightarrow \exists t
(<x,t> \in R_1^k \land <t,y> \in R_1) \Rightarrow \exist t(<x,t> \in R_2^k \land <t,y> \in R_2) \Rightarrow <x,y> \in R_2^{k+1}$

### 关系的性质

在非空集合 $A$ 上的二元关系 $R$，常讨论以下五种核心性质：

| 性质 | 形式化定义 | 关系矩阵特征 | 关系图特征 |
| --- | --- | --- | --- |
| 自反性 (Reflexive) | $\forall x \in A, \langle x, x \rangle \in R$ | 主对角线全为 1 | 每个节点都有自环 |
| 反自反性 (Irreflexive) | $\forall x \in A, \langle x, x \rangle \notin R$ | 主对角线全为 0 | 没有任何节点有自环 |
| 对称性 (Symmetric) | $x R y \implies y R x$ | 矩阵是对称矩阵 ($M = M^T$) | 节点间的边总是成对双向出现 |
| 反对称性 (Antisymmetric) | $(x R y \land y R x) \implies x = y$ | 除主对角线外，对称位置不能同为 1 | 两个不同节点间最多只有单向边 |
| 传递性 (Transitive) | $(x R y \land y R z) \implies x R z$ | $M^2$ 中非零元素位置，在 $M$ 中必为 1 | 有 $x \to y$ 和 $y \to z$，必有 $x \to z$ |

### 关系的闭包

闭包（Closure）是指包含原关系 $R$ 且满足特定性质的“最小”关系。
自反闭包 $r(R)$：$r(R) = R \cup I_A$ （$I_A$ 为恒等关系）。
对称闭包 $s(R)$：$s(R) = R \cup R^{-1}$。
传递闭包 $t(R)$：$t(R) = R \cup R^2 \cup R^3 \cup \dots$。
算法拓展：在算法实现（如 C++ 编程）中，求解传递闭包通常使用 Warshall 算法，其本质是基于动态规划思想，时间复杂度为 $O(n^3)$。

### 等价关系

等价关系用于对集合进行分类。
定义：设 $R$ 是集合 $A$ 上的二元关系，如果 $R$ 是自反的、对称的、传递的，则称 $R$ 为等价关系。通常记作 $\sim$。
等价类（Equivalence Class）：由与元素 $x$ 有等价关系的所有元素构成的集合，记作 $[x]_R = {y \in A \mid x R y}$。
商集（Quotient Set）：集合 $A$ 关于等价关系 $R$ 的所有等价类构成的集合，记作 $A/R = {[x]_R \mid x \in A}$。
划分（Partition）：等价关系与集合的划分是一一对应的。一个等价关系能够唯一确定集合 $A$ 的一个划分，反之亦然。

### 偏序关系

偏序关系描述了集合元素之间的一种“次序”关系，但这种次序不要求所有元素都可以相互比较。
定义：设 $R$ 是集合 $A$ 上的二元关系，如果 $R$ 是自反的、反对称的、传递的，则称 $R$ 为偏序关系。通常记作 $\preceq$。
偏序集（Poset）：集合 $A$ 和其上的偏序关系 $\preceq$ 一起称为偏序集，记作 $\langle A, \preceq \rangle$。
哈斯图（Hasse Diagram）：利用偏序关系的性质简化的有向图：
省略所有自环（因自反性）。
省略所有由传递性可推导出的边。
规定方向自下而上，省略箭头。
特定元素：在偏序集或其子集中，常需识别以下极端元素：
极大元 / 极小元（Maximal / Minimal）：没有比它更大/更小的元素（可能存在多个）。
最大元 / 最小元（Greatest / Least）：比所有其他元素都大/都小（唯一）。
上界 / 下界（Upper bound / Lower bound）。
上确界 / 下确界（Supremum / Infimum）：上界中最小的 / 下界中最大的。

## 函数

### 函数的概念

函数（Function）是定义在一种特殊二元关系基础上的映射机制。
定义：设 $A, B$ 是两个非空集合，$f$ 是从 $A$ 到 $B$ 的二元关系（即 $f \subseteq A \times B$）。如果对于任意的 $x \in A$，都存在唯一的 $y \in B$，使得 $\langle x, y \rangle \in f$，则称 $f$ 是从 $A$ 到 $B$ 的函数（或映射、变换），记作：
$$f: A \to B$$
对应地，$\langle x, y \rangle \in f$ 通常记作 $f(x) = y$。
核心术语：
定义域（Domain）：集合 $A$ 称为函数 $f$ 的定义域，记作 $\text{dom}(f) = A$。每一个元素都必须有定义。
陪域（Codomain）：集合 $B$ 称为函数 $f$ 的陪域（目标集）。
值域（Range / Image）：所有自变量经 $f$ 映射后的像所构成的集合，记作 $\text{ran}(f)$ 或 $f(A)$。
$$\text{ran}(f) = {f(x) \mid x \in A} \subseteq B$$
像与原像（Image & Pre-image）：若 $f(x) = y$，则称 $y$ 是 $x$ 在 $f$ 下的像，$x$ 是 $y$ 的一个原像（注意：原像可能不唯一）。

### 函数的性质

根据定义域到陪域的映射分布特征，函数常具有以下三种重要性质：

1. 单射 (Injective / One-to-One)
   定义：不同的自变量映射到不同的因变量。也就是说，没有任何两个不同的元素拥有相同的像。
   形式化：
   $$\forall x_1, x_2 \in A, (x_1 \neq x_2 \implies f(x_1) \neq f(x_2))$$
   证明时常用逆否命题：$\forall x_1, x_2 \in A, (f(x_1) = f(x_2) \implies x_1 = x_2)$。
2. 满射 (Surjective / Onto)
   定义：陪域中的每一个元素至少是定义域中某一个元素的像。换言之，值域等于陪域。
   形式化：$$\forall y \in B, \exists x \in A \text{ s.t. } f(x) = y \quad (\text{即 } \text{ran}(f) = B)$$
3. 双射 (Bijective / One-to-One Correspondence)
   定义：既是单射又是满射的函数。此时，定义域 $A$ 与陪域 $B$ 的元素之间存在一一对应的关系。
   基数性质：若 $A$ 和 $B$ 是有限集，且 $f: A \to B$ 是双射，则必有 $|A| = |B|$。

##复合函数和逆函数

1. 复合函数 (Composite Function)
   定义：设有两个函数 $f: A \to B$ 和 $g: B \to C$，则 $f$ 和 $g$ 的复合关系也是一个函数，称为 $f$ 与 $g$ 的复合函数，记作 $g \circ f$。
   $$g \circ f: A \to C$$
   对于任意 $x \in A$，定义为：$(g \circ f)(x) = g(f(x))$。
   存在条件：只有当前一个函数的值域包含在后一个函数的定义域内时（即 $\text{ran}(f) \subseteq \text{dom}(g)$），复合函数才有意义。
   重要性质：
   结合律：$(h \circ g) \circ f = h \circ (g \circ f)$
   不满足交换律：一般情况下，$g \circ f \neq f \circ g$（甚至可能连单边复合的条件都不满足）。
   性质保持：
   若 $f$ 和 $g$ 都是单射，则 $g \circ f$ 也是单射。
   若 $f$ 和 $g$ 都是满射，则 $g \circ f$ 也是满射。
   若 $f$ 和 $g$ 都是双射，则 $g \circ f$ 也是双射。
2. 逆函数 (Inverse Function)
   定义：设 $f: A \to B$ 是一个函数。若其逆关系 $f^{-1} \subseteq B \times A$ 也能构成一个从 $B$ 到 $A$ 的函数，则称 $f^{-1}$ 为 $f$ 的逆函数。
   $$f^{-1}: B \to A$$
   满足：$f^{-1}(y) = x \iff f(x) = y$。
   存在定理：函数 $f: A \to B$ 存在逆函数 $f^{-1}$ 的充要条件是 $f$ 必须是双射。
   核心恒等式：$f^{-1} \circ f = I_A$ （$I_A$ 为集合 $A$ 上的恒等函数，即 $\forall x \in A, I_A(x)=x$）
   $f \circ f^{-1} = I_B$
   $(f^{-1})^{-1} = f$
   复合函数的逆：若 $f: A \to B$ 和 $g: B \to C$ 均为双射，则 $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$（注意穿脱原理，复合顺序会调换）。

## 代数系统

### 代数系统和运算的概念和性质

1. 二元运算与代数系统
   二元运算 (Binary Operation)：设 $S$ 为非空集合，一个从 $S \times S$ 到 $S$ 的映射 $f: S \times S \to S$ 称为 $S$ 上的二元代数运算，通常用算符（如 $\circ, *, +$）表示。
   封闭性 (Closure)：由于映射的定义，对任意 $x, y \in S$，必有 $x \circ y \in S$。封闭性是二元运算的基础前提。
   代数系统 (Algebraic System)：由一个或多个非空集合以及定义在这些集合上的一个或多个运算组成的系统，记作 $\langle S, \circ \rangle$ 或 $\langle S, *, \Delta \rangle$。
2. 运算的代数性质
   在代数系统 $\langle S, \circ \rangle$ 中，运算 $\circ$ 可能满足以下性质（对任意 $x, y, z \in S$）：
   交换律 (Commutative)：$x \circ y = y \circ x$
   结合律 (Associative)：$(x \circ y) \circ z = x \circ (y \circ z)$
   分配律 (Distributive)：若存在另一个运算 $*$，满足 $x \circ (y * z) = (x \circ y) * (x \circ z)$（左分配）及 $(y * z) \circ x = (y \circ x) * (z \circ x)$（右分配）。
   吸收律 (Absorption)：若存在运算 $*$，满足 $x \circ (x * y) = x$ 且 $x * (x \circ y) = x$。
   消去律 (Cancellation)：
   左消去：$x \circ y = x \circ z \implies y = z \quad (x \neq \text{零元})$
   右消去：$y \circ x = z \circ x \implies y = z \quad (x \neq \text{零元})$
3. 特殊元素
   单位元 / 么元 (Identity Element)：存在 $e \in S$，使得对任意 $x \in S$，都有 $e \circ x = x \circ e = x$。
   定理：若单位元存在，则必唯一。
   零元 (Zero Element)：存在 $\theta \in S$，使得对任意 $x \in S$，都有 $\theta \circ x = x \circ \theta = \theta$。定理：若零元存在，则必唯一。
   逆元 (Inverse Element)：若存在单位元 $e$，对于 $x \in S$，若存在 $y \in S$ 使得 $x \circ y = y \circ x = e$，则称 $y$ 是 $x$ 的逆元，记作 $x^{-1}$。
   定理：在满足结合律的代数系统中，若 $x$ 存在逆元，则必唯一。

### 半群、独异点、群的概念

这三者是代数结构中约束条件由浅入深的典型代表：

```
[代数系统: 封闭]
       ↓ 满足结合律
[半群 (Semigroup)]
       ↓ 存在单位元 e
[独异点 (Monoid)]
       ↓ 每个元素都存在逆元
[群 (Group)]
```

1. 半群 (Semigroup)
   定义：代数系统 $\langle S, \circ \rangle$，若运算 $\circ$ 满足结合律，则称其为半群。
2. 独异点 / 含幺半群 (Monoid)
   定义：含有单位元的半群称为独异点，记作 $\langle S, \circ, e \rangle$。
3. 群 (Group)
   定义：一个独异点 $\langle G, \circ, e \rangle$，若其中每一个元素存在逆元，则称 $\langle G, \circ \rangle$ 为一个群。
   群的等价定义：一个非空集合 $G$ 及其上的二元运算 $\circ$ 满足：
   封闭性
   结合律
   存在唯一单位元 $e$
   每个元素都有唯一逆元

### 特殊的群

1. 阿贝尔群 / 交换群 (Abelian Group)
   定义：若群 $\langle G, \circ \rangle$ 中的运算 $\circ$ 还满足交换律，则称该群为阿贝尔群。
2. 循环群 (Cyclic Group)
   定义：如果群 $G$ 中的每一个元素都可以由某一个固定元素 $g \in G$ 的幂次构成，即 $G = {g^k \mid k \in \mathbb{Z}}$，则称 $G$ 为循环群，$g$ 称为 $G$ 的生成元 (Generator)，记作 $G = \langle g \rangle$。
   分类与阶 (Order)：
   若 $G$ 是有限群，$|G| = n$，则 $g^n = e$。
   循环群必为阿贝尔群。
3. 置换群与对称群 (Permutation Group)
   置换：非空有限集 $S$ 到自身的一个双射映射。
   对称群：$n$ 个元素的所有置换在置换复合运算下构成的群，记作 $S_n$，其阶为 $n!$。$S_n$ 的任意子群称为置换群。
4. 子群 (Subgroup)
   定义：设 $\langle G, \circ \rangle$ 是一个群，$H$ 是 $G$ 的非空子集。如果 $\langle H, \circ \rangle$ 本身也构成一个群，则称 $H$ 是 $G$ 的子群，记作 $H \le G$。
   子群判定定理（最常用）：$$H \le G \iff \forall x, y \in H, , x \circ y^{-1} \in H$$

### 陪集和拉格朗日定理

1. 陪集 (Coset)
   定义：设 $H$ 是群 $G$ 的子群，$a \in G$。
   左陪集 (Left Coset)：$aH = {a \circ h \mid h \in H}$
   右陪集 (Right Coset)：$Ha = {h \circ a \mid h \in H}$
   陪集的性质：
   $a \in aH$（因为 $e \in H$）。
   $|aH| = |H|$（各个陪集的基数相等）。
   两个左陪集要么完全相等，要么互不相交，即 $aH = bH$ 或 $aH \cap bH = \emptyset$。因此，子群 $H$ 的所有左陪集构成了群 $G$ 的一个划分。
2. 拉格朗日定理 (Lagrange’s Theorem)
   定理内容：设 $\langle G, \circ \rangle$ 是一个有限群，$H$ 是 $G$ 的子群，则子群的阶 $|H|$ 必整除大群的阶 $|G|$。
   $$|G| = [G : H] \cdot |H|$$
   其中 $[G : H]$ 表示 $H$ 在 $G$ 中的不同陪集的个数，称为 $H$ 对 $G$ 的指数。
   重要推论：
   有限群 $G$ 中任意元素 $a$ 的阶（满足 $a^m = e$ 的最小正整数 $m$）必整除群的阶 $|G|$。
   阶数为质数（素数）的群必定是循环群，且除了单位元外，任何元素都可以作为生成元。

### 同态与同构的性质

同态与同构用于研究两个不同的代数系统在“结构”上的相似性。

1. 代数同态 (Homomorphism)
   定义：设 $\langle A, \circ \rangle$ 和 $\langle B, * \rangle$ 是两个代数系统，$f$ 是从 $A$ 到 $B$ 的映射。如果对于任意 $x, y \in A$，都有：
   $$f(x \circ y) = f(x) * f(y)$$
   则称 $f$ 是从 $A$ 到 $B$ 的同态映射（简称同态）。
2. 同态的分类
   满同态：$f$ 是满射。
   单同态：$f$ 是单射。
   同构 (Isomorphism)：$f$ 是双射（既单且满）。若 $A$ 到 $B$ 存在同构映射，称 $A$ 与 $B$ 结构相同，记作 $A \cong B$。
   自同态 / 自同构：当代数系统 $A = B$ 时的同态或同构。
3. 同态的性质
   若 $f: A \to B$ 是同态：若 $A$ 满足结合律/交换律，则其像 $f(A)$ 也在运算 $*$ 下满足结合律/交换律。
   $f(e_A) = e_B$（单位元的像仍是单位元）。
   $f(x^{-1}) = [f(x)]^{-1}$（逆元的像等于像的逆元）。

### 环与域

在单个集合上引入两种二元运算（通常称为加法 $+$ 和乘法 $\cdot$）的代数结构。

1. 环 (Ring)
   定义：代数系统 $\langle R, +, \cdot \rangle$ 满足：
   $\langle R, + \rangle$ 是一个阿贝尔群 (交换群)。
   $\langle R, \cdot \rangle$ 是一个半群（满足结合律）。
   乘法 $\cdot$ 对加法 $+$ 满足分配律。
   特殊环：
   交换环：乘法满足交换律。
   含幺环：乘法具有单位元（通常记为 $1$）。
2. 整环 (Integral Domain)
   零因子 (Zero Divisor)：在环中，若非零元素 $a, b \neq 0$ 满足 $a \cdot b = 0$，则称 $a, b$ 为零因子。
   定义：一个无零因子的含幺交换环称为整环（如整数集环 $\langle \mathbb{Z}, +, \cdot \rangle$）。
3. 域 (Field)
   定义：一个代数系统 $\langle F, +, \cdot \rangle$，如果：
   $\langle F, +, \cdot \rangle$ 是一个含幺交换环（且 $1 \neq 0$）。
   每一个非零元素在乘法运算 $\cdot$ 下都存在逆元。
   简释：域意味着 $\langle F^*, \cdot \rangle$ 构成阿贝尔群（其中 $F^* = F - {0}$）。常见的域有有理数域 $\mathbb{Q}$、实数域 $\mathbb{R}$、复数域 $\mathbb{C}$。

### 格与布尔代数

1. 格的偏序定义 (Lattice)
   定义：设 $\langle L, \le \rangle$ 是一个偏序集。若对于 $L$ 中的任意两个元素 $a, b$，它们的子集 ${a, b}$ 在 $L$ 中都存在唯一最小上界（上确界，记作 $a \vee b$）和唯一最大下界（下确界，记作 $a \wedge b$），则称 $\langle L, \le \rangle$ 为一个格。
2. 格的代数定义
   格也可以看作代数系统 $\langle L, \wedge, \vee \rangle$，这两个二元运算（交 $\wedge$ 和并 $\vee$）必须满足：
   交换律：$a \wedge b = b \wedge a$, $a \vee b = b \vee a$
   结合律：$(a \wedge b) \wedge c = a \wedge (b \wedge c)$, $(a \vee b) \vee c = a \vee (b \vee c)$
   吸收律：$a \wedge (a \vee b) = a$, $a \vee (a \wedge b) = a$
3. 特殊的格
   分配格 (Distributive Lattice)：运算 $\wedge$ 和 $\vee$ 之间满足相互分配律的格。
   有补格 (Complemented Lattice)：存在全上界（最大元 $1$）和全下界（最小元 $0$），且其中每个元素 $a$ 都有补元 $a’$ （满足 $a \wedge a’ = 0$ 且 $a \vee a’ = 1$）。
4. 布尔代数 (Boolean Algebra)
   定义：一个有补的分配格称为布尔代数。
   代数系统形式：通常记作 $\langle B, \wedge, \vee, ‘, 0, 1 \rangle$，它是计算机科学中逻辑电路设计和开关理论的数学基石。

## 图论 (Graph Theory)

### 图的基本概念

图论是研究“顶点”与“边”所组成的数学结构的学科，广泛应用于网络拓扑、数据结构与算法设计中。

1. 图的定义
   无向图 (Undirected Graph)：一个二元组 $G = \langle V, E \rangle$，其中：
   $V = {v_1, v_2, \dots, v_n}$ 是非空有限集，称为顶点集 (Vertex set)。
   $E = {e_1, e_2, \dots, e_m}$ 是多重集，其元素是 $V$ 中两个元素的无序对，称为边集 (Edge set)。
   有向图 (Directed Graph)：$G = \langle V, E \rangle$，其中边集 $E$ 中的元素是 $V$ 中元素的有序对（又称弧，Arc），记作 $\langle u, v \rangle$，表示从起点 $u$ 指向终点 $v$。
2. 特殊概念
   邻接 (Adjacency) 与关联 (Incidence)：边 $e = (u, v)$，则称顶点 $u$ 与 $v$ 互为邻接点；边 $e$ 与顶点 $u, v$ 互为关联。
   自环 (Loop)：两端点重合的边。
   孤立点 (Isolated Vertex)：不与任何边关联的顶点（度数为 0）。
   多重图 (Multigraph)：含有重边（相同端点间有多条边）的图。
   简单图 (Simple Graph)：既不含自环也不含重边的图。
   完全图 (Complete Graph)：任一顶点对之间都有边相连的简单图。
   无向完全图记作 $K_n$，其边数为 $\frac{n(n-1)}{2}$。
   子图 (Subgraph)：若 $V’ \subseteq V$ 且 $E’ \subseteq E$，则 $G’ = \langle V’, E’ \rangle$ 是 $G$ 的子图。
3. 顶点的度数 (Degree)
   无向图的度：与顶点 $v$ 关联的边的条数（自环算 2 度），记作 $\text{deg}(v)$。
   有向图的度：
   入度 (In-degree)：以 $v$ 为终点的边数，记作 $\text{deg}^-(v)$。
   出度 (Out-degree)：以 $v$ 为起点的边数，记作 $\text{deg}^+(v)$。
   总度数：$\text{deg}(v) = \text{deg}^-(v) + \text{deg}^+(v)$。
   握手定理 (Handshaking Lemma)：
   任何图中，所有顶点的度数之和等于边数的 2 倍。
   $$\sum_{v \in V} \text{deg}(v) = 2|E|$$
   推论：任何图中，度数为奇数的顶点个数必定是偶数。
   有向图对应定理：$\sum_{v \in V} \text{deg}^-(v) = \sum_{v \in V} \text{deg}^+(v) = |E|$。

### 通路与回路

1. 基本定义
   通路 / 途径 (Walk)：顶点与边的交替序列 $v_0, e_1, v_1, e_2, \dots, e_k, v_k$，其中 $e_i$ 的端点为 $v_{i-1}$ 和 $v_i$。长度为边数 $k$。
   回路 (Closed Walk)：起点与终点相同的通路（$v_0 = v_k$）。
   简单通路 (Trail)：所有边互不相同的通路。
   初级通路 / 路径 (Path)：所有顶点互不相同的通路。
   初级回路 / 圈 (Cycle)：除 $v_0 = v_k$ 外，其余顶点互不相同的回路。
2. 连通性 (Connectivity)
   无向图的连通性：
   若任意两点间都存在通路，则称图是连通图。
   非连通图可以划分为若干个最大连通子图，称为连通分支 (Connected Component)。
   有向图的连通性：
   强连通 (Strongly Connected)：任意两顶点 $u, v$ 之间，既存在从 $u$ 到 $v$ 的有向通路，也存在从 $v$ 到 $u$ 的有向通路。
   单向连通 (Unilaterally Connected)：任意两顶点 $u, v$ 之间，至少存在一条单向通路（要么 $u \to v$，要么 $v \to u$）。
   弱连通 (Weakly Connected)：略去有向边的方向后，所得的无向基础图是连通的。
   强连通 $\implies$ 单向连通 $\implies$ 弱连通。

### 图的矩阵表示

矩阵表示将图的拓扑结构转化为代数结构，便于利用计算机处理和求解。

1. 邻接矩阵 (Adjacency Matrix)
   设 $G$ 有 $n$ 个顶点，其邻接矩阵 $A(G) = (a_{ij})*{n \times n}$ 定义为：$$a*{ij} = \text{顶点 } v_i \text{ 与 } v_j \text{ 之间的边数（或有向边 } \langle v_i, v_j \rangle \text{ 的条数）}$$
   性质：
   无向图的邻接矩阵是对称矩阵。
   通路计数定理：在矩阵 $A^m$ 中，元素 $a_{ij}^{(m)}$ 表示从顶点 $v_i$ 到 $v_j$ 长度为 $m$ 的通路数目。
2. 关联矩阵 (Incidence Matrix)设 $G$ 有 $n$ 个顶点，$m$ 条边，无向简单图的关联矩阵 $M(G) = (m_{ij})*{n \times m}$ 定义为：
   $$m*{ij} = \begin{cases} 1, & \text{顶点 } v_i \text{ 与边 } e_j \text{ 关联} \ 0, & \text{不关联} \end{cases}$$
   性质：无向图中每列恰好有两个 1（每条边关联两个端点）。
3. 可达矩阵 (Reachability Matrix)
   描述有向图中顶点之间是否存在通路。矩阵 $P = (p_{ij})*{n \times n}$：
   $$p*{ij} = \begin{cases} 1, & v_i \text{ 到 } v_j \text{ 可达（存在长度 } \ge 0 \text{ 的通路）} \ 0, & \text{不可达} \end{cases}$$
   计算方法：$P = I \vee A \vee A^2 \vee \dots \vee A^{n-1}$（可通过布尔矩阵加乘运算或 Warshall 算法 快速求解）。

### 欧拉图与哈密尔顿图

1. 欧拉图 (Eulerian Graph) —— 关注“边”
   定义：
   欧拉通路 (Eulerian Trail)：通过图中每条边恰好一次的简单通路。
   欧拉回路 (Eulerian Circuit)：通过图中每条边恰好一次的简单回路。
   欧拉图：具有欧拉回路的图。
   判定定理 (充要条件)：
   无向图 $G$ 是欧拉图 $\iff$ $G$ 连通且所有顶点的度数均为偶数。
   无向图 $G$ 含有欧拉通路 $\iff$ $G$ 连通且恰有两个奇数度顶点（这两个顶点分别为起点和终点）。
   有向图 $G$ 是欧拉图 $\iff$ $G$ 强连通且每个顶点的入度等于出度 ($\text{deg}^-(v) = \text{deg}^+(v)$)。
2. 哈密尔顿图 (Hamiltonian Graph) —— 关注“顶点”
   定义：
   哈密尔顿路径 (Hamiltonian Path)：通过图中每个顶点恰好一次的初级路径。
   哈密尔顿回路 (Hamiltonian Cycle)：通过图中每个顶点恰好一次的初级回路。
   哈密尔顿图：具有哈密尔顿回路的图。
   判定条件 (非充要)：
   必要条件：若 $G$ 是哈密尔顿图，则对于 $V$ 的任意非空真子集 $S$，从图中删去 $S$ 后所得的连通分支数 $p(G - S) \le |S|$。
   充分条件 (Dirac 定理)：设 $G$ 是 $n , (n \ge 3)$ 个顶点的无向简单图，若对任意顶点 $v \in V$，都有 $\text{deg}(v) \ge \frac{n}{2}$，则 $G$ 是哈密尔顿图。
   充分条件 (Ore 定理)：若对任意一对不邻接的顶点 $u, v$，都有 $\text{deg}(u) + \text{deg}(v) \ge n$，则 $G$ 是哈密尔顿图。

### 平面图与对偶图

1. 平面图 (Planar Graph)
   定义：可以画在平面上，且使得任何两条边除端点外均不相交的图。
   面 (Face) 与次数 (Degree of a face)：
   平面图将平面划分成的区域称为面（包括一个无限外部面）。
   包围面的回路边数称为该面的次数，记作 $\text{deg}(R)$。割边在回路中计算两次。
   边界性质：所有面的次数之和等于边数的 2 倍：$\sum \text{deg}(R_i) = 2|E|$。
   欧拉公式 (Euler’s Formula)：设 $G$ 是一个连通的平面图，有 $n$ 个顶点，$m$ 条边，$f$ 个面，则：
   $$n - m + f = 2$$
   重要推论：对于 $n \ge 3$ 的连通简单平面图，有 $m \le 3n - 6$。
   库拉托夫斯基定理 (Kuratowski’s Theorem)：
   一个图是平面图的充要条件是：它不包含可以收缩（或同相）为完全图 $K_5$ 或完全二部图 $K_{3,3}$ 的子图。
2. 对偶图 (Dual Graph)
   构造方法：设 $G$ 是平面图的某个平面嵌入。
   在 $G$ 的每一个面 $R_i$ 内放置一个新顶点 $v_i^*$。
   若 $G$ 中的边 $e$ 是面 $R_i$ 与 $R_j$ 的公共边界，则跨过边 $e$ 连一条有向/无向边 $e^*$ 连接 $v_i^*$ 与 $v_j^*$。
   基本性质：
   对偶图 $G^*$ 总是连通的平面图。
   $G^*$ 的顶点数等于 $G$ 的面数；$G^*$ 的边数等于 $G$ 的边数；$G^*$ 的面数等于 $G$ 的顶点数。

### 树和最小生成树

1. 树的基本概念
   无向树 (Tree)：一个连通且无回路的无向简单图。树中的度为 1 的顶点称为叶 (Leaf)，度大于 1 的顶点称为内点 (Branch node)。
   森林 (Forest)：每个连通分支都是树的图。
   树的等价定义（设图 $G$ 有 $n$ 个顶点，$m$ 条边）：
   $G$ 连通且无回路。
   $G$ 中任意两个顶点之间有且仅有一条初级路径。
   $G$ 连通，且 $m = n - 1$。
   $G$ 无回路，且 $m = n - 1$。
   $G$ 无回路，但在任意不邻接两点间加一条边，可唯一生成一个圈。
2. 生成树 (Spanning Tree)
   定义：若树 $T$ 是连通图 $G$ 的生成子图（包含 $G$ 的所有顶点），则称 $T$ 为 $G$ 的生成树。
   属于 $T$ 的边称为树枝 (Branch)；不属于 $T$ 的边称为弦 (Chord)。
   弦的集合构成的补图称为余树 (Cotree)。
3. 最小生成树 (Minimum Spanning Tree, MST)在边上带有权值的连通图（带权图）中，权值之和最小的生成树。通常有两种经典算法：

   | 算法名称 | 核心策略 | 适用场景 / 复杂度 |
   | --- | --- | --- |
   | Kruskal (克鲁斯卡尔) 算法 | 按边拓展。将边按权值从小到大排序，每次选择不与已选边构成回路的最小权值边。 | 稀疏图效果好。配合并查集优化复杂度为 $O(m \log m)$。 |
   | Prim (普里姆) 算法 | 按点拓展。从某个起始顶点开始，每次在连接“已选顶点集”与“未选顶点集”的边中，选择权值最小的边和对应顶点加入。 | 稠密图效果好。优先队列优化复杂度为 $O(m + n \log n)$。 |

### 最优树与哈夫曼编码

1. 有根树与二叉树
   根树 (Rooted Tree)：具有一个特定顶点（称为根）的有向树，根的入度为 0，其余顶点的入度均为 1。
   $m$ 叉树：每个内点出度最多为 $m$ 的根树。若每个内点出度恰好为 $m$ 或 0，且所有叶节点深度相同，则称为完全 $m$ 叉树。
2. 最优树（哈夫曼树, Huffman Tree）
   带权路径长度 (WPL)：设有一棵二叉树有 $t$ 个叶子节点，每个叶子带有权值 $w_i$，且该叶子到根节点的路径长度（层数）为 $l_i$。则该树的带权路径长度为：
   $$\text{WPL} = \sum_{i=1}^{t} w_i \cdot l_i$$
   最优二叉树：在所有拥有相同叶子节点和对应权值的二叉树中，$\text{WPL}$ 达到最小的二叉树。
3. 哈夫曼算法 (Huffman’s Algorithm)
   构造最优二叉树的贪心方法：
   给定 $t$ 个权值的集合 $W = {w_1, w_2, \dots, w_t}$，将它们看作 $t$ 棵孤立的单节点树组成的森林。
   在森林中选取两棵根节点权值最小的树作为左右子树，构造一棵新的二叉树，新树根节点的权值为两子树权值之和。
   从森林中删除这两棵子树，并将新构造的树加入森林。
   重复步骤 2 和 3，直到森林中只剩下一棵树为止。这棵树即为哈夫曼树。
4. 哈夫曼编码 (Huffman Coding)
   前缀编码 (Prefix Code)：在一组编码中，任何一个字符的编码都不是另一个字符编码的前缀。前缀编码可实现无二义性的逐位译码。
   应用：利用哈夫曼树，规定向左分支编码为 0，向右分支编码为 1。由于待编码的字符全部处于叶子节点上，因此其产生的编码天然是前缀编码，且能保证高频（权值大）字符编码短，低频（权值小）字符编码长，从而实现数据压缩率的最优化。

# C++程序设计

C++ 既支持面向过程的程序设计，也支持基于对象和面向对象的程序设计。学习时可以按照“基本语法与算法组织 → 类与对象封装 → 继承与多态”的顺序逐步深入。

## 基于过程的程序设计

基于过程的程序设计以函数为基本单位，把一个复杂问题分解为若干相互协作的子问题。程序关注的是“需要执行哪些步骤”以及“数据如何在函数之间传递”。

### C++程序设计初步

#### C++程序的基本结构

一个完整的 C++ 程序通常由预处理命令、命名空间声明、函数和语句组成。

```cpp
#include <iostream>

int main() {
    std::cout << "Hello, C++!" << '\n';
    return 0;
}
```

- `#include <iostream>`：引入标准输入输出流。
- `main`：程序入口，每个可执行程序必须有且只有一个 `main` 函数。
- `std::cout`：标准输出流对象。
- `return 0`：表示程序正常结束。

可以使用 `using namespace std;` 简化标准库名称，但在较大的工程和头文件中更推荐保留 `std::`，以避免命名冲突。

#### 标识符、关键字与注释

标识符用于表示变量、函数、类等程序实体，命名时应遵守以下规则：

- 由字母、数字和下划线组成。
- 不能以数字开头。
- 不能使用 C++ 关键字。
- C++ 区分大小写，例如 `value` 与 `Value` 是两个不同的标识符。
- 名称应准确表达用途，例如 `studentCount` 比 `a` 更易读。

```cpp
// 单行注释

/*
多行注释
*/
```

#### 基本数据类型

| 类型 | 含义 | 示例 |
| --- | --- | --- |
| `bool` | 逻辑值 | `true`、`false` |
| `char` | 字符 | `'A'` |
| `short` | 短整型 | `short n = 10;` |
| `int` | 整型 | `int age = 18;` |
| `long long` | 长整型 | `long long total = 1000000LL;` |
| `float` | 单精度浮点型 | `3.14F` |
| `double` | 双精度浮点型 | `3.1415926` |
| `void` | 无类型或无返回值 | `void print();` |

不同平台中类型占用的字节数可能不同，可以通过 `sizeof` 运算符查询：

```cpp
std::cout << sizeof(int) << '\n';
```

#### 常量与变量

变量在使用前必须定义。推荐在接近首次使用的位置定义变量，并进行初始化。

```cpp
int count = 0;
double price{19.9};
char grade = 'A';
bool passed = true;
```

常量在初始化后不能被修改：

```cpp
const double PI = 3.1415926;
constexpr int MAX_SIZE = 100;
```

- `const` 表示只读对象。
- `constexpr` 表示能够在编译期求值的常量表达式。

#### 输入与输出

```cpp
int age;
std::string name;

std::cin >> name >> age;
std::cout << "姓名：" << name << "，年龄：" << age << '\n';
```

`std::cin >>` 遇到空白字符会停止读取。如果需要读取包含空格的一整行，应使用 `std::getline`：

```cpp
std::string line;
std::getline(std::cin, line);
```

如果前面使用过 `std::cin >>`，缓冲区中可能残留换行符，可以先调用：

```cpp
std::cin.ignore();
```

#### 运算符与表达式

常见运算符包括：

- 算术运算符：`+`、`-`、`*`、`/`、`%`。
- 关系运算符：`<`、`<=`、`>`、`>=`、`==`、`!=`。
- 逻辑运算符：`&&`、`||`、`!`。
- 赋值运算符：`=`、`+=`、`-=`、`*=`、`/=`。
- 自增、自减运算符：`++`、`--`。
- 条件运算符：`条件 ? 表达式1 : 表达式2`。

整数除法只保留整数部分：

```cpp
std::cout << 5 / 2 << '\n';       // 2
std::cout << 5.0 / 2 << '\n';     // 2.5
```

不要把赋值运算符 `=` 误写成相等运算符 `==`：

```cpp
if (score == 100) {
    std::cout << "满分\n";
}
```

#### 类型转换

隐式类型转换由编译器自动完成，但可能造成精度损失。需要明确转换意图时，应使用 C++ 风格的强制类型转换：

```cpp
double average = static_cast<double>(sum) / count;
```

常用转换包括：

- `static_cast`：普通的数值转换、相关类型转换。
- `dynamic_cast`：多态类型的安全向下转换。
- `const_cast`：增加或去除 `const` 属性。
- `reinterpret_cast`：底层位模式或指针类型转换，应谨慎使用。

#### 选择结构

```cpp
if (score >= 90) {
    grade = 'A';
} else if (score >= 80) {
    grade = 'B';
} else {
    grade = 'C';
}
```

当判断条件是若干离散的整数值或枚举值时，可以使用 `switch`：

```cpp
switch (choice) {
case 1:
    std::cout << "查询\n";
    break;
case 2:
    std::cout << "修改\n";
    break;
default:
    std::cout << "无效选项\n";
}
```

如果省略 `break`，程序会继续执行后续分支，这称为贯穿。

#### 循环结构

```cpp
for (int i = 0; i < 10; ++i) {
    std::cout << i << ' ';
}
```

```cpp
int i = 0;
while (i < 10) {
    std::cout << i << ' ';
    ++i;
}
```

```cpp
int input;
do {
    std::cin >> input;
} while (input < 0);
```

- `for`：适用于循环次数较明确的情况。
- `while`：先判断条件，再执行循环体。
- `do...while`：先执行一次循环体，再判断条件。
- `break`：立即结束当前循环。
- `continue`：跳过本次循环剩余语句，进入下一次循环。

### 利用函数实现指定功能

函数把一段具有独立功能的代码封装起来，有助于降低重复、提高可读性和方便测试。

#### 函数的定义与调用

```cpp
int add(int a, int b) {
    return a + b;
}

int main() {
    int result = add(3, 5);
    std::cout << result << '\n';
}
```

函数定义包括返回值类型、函数名、形参列表和函数体。调用函数时传入的值称为实参。

#### 函数声明

函数必须先声明后使用。可以把声明放在 `main` 前，把定义放在 `main` 后：

```cpp
int maxValue(int a, int b);

int main() {
    std::cout << maxValue(4, 7) << '\n';
}

int maxValue(int a, int b) {
    return a > b ? a : b;
}
```

函数声明也称函数原型，它告诉编译器函数的名称、参数类型和返回值类型。

#### 参数传递

值传递会复制实参，函数内部对形参的修改不会影响实参：

```cpp
void increase(int value) {
    ++value;
}
```

引用传递让形参成为实参的别名，可以直接修改实参：

```cpp
void increase(int& value) {
    ++value;
}
```

只读取较大对象时，推荐使用常量引用，避免复制且防止误修改：

```cpp
void printStudent(const Student& student);
```

#### 函数返回值

函数可以返回普通值，也可以返回引用或指针。返回局部变量的引用或指针是错误的，因为局部变量在函数结束后已经被销毁。

```cpp
int& wrong() {
    int value = 10;
    return value;  // 错误：返回局部变量的引用
}
```

#### 默认参数

```cpp
double power(double base, int exponent = 2);
```

调用 `power(3)` 相当于调用 `power(3, 2)`。默认参数应从参数列表右侧开始连续设置，并且通常只在函数声明中指定一次。

#### 函数重载

在同一作用域内，多个函数可以使用相同名称，只要参数列表不同：

```cpp
int maxValue(int a, int b);
double maxValue(double a, double b);
int maxValue(int a, int b, int c);
```

函数不能只通过返回值类型区分重载。

#### 内联函数

对于函数体很短且调用频繁的函数，可以使用 `inline`：

```cpp
inline int square(int x) {
    return x * x;
}
```

`inline` 只是向编译器提出建议，是否真正展开由编译器决定。现代 C++ 中，它还用于解决头文件中函数定义的多重定义问题。

#### 递归函数

递归函数直接或间接调用自身，必须包含：

- 递归终止条件。
- 向终止条件逐步靠近的递归过程。

```cpp
long long factorial(int n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}
```

递归表达清晰，但会产生函数调用开销。层数过深时可能导致栈溢出。

#### 变量的作用域与存储期

- 局部变量：定义在函数或复合语句内部，只在当前作用域可见。
- 全局变量：定义在所有函数外部，整个文件中可见，应谨慎使用。
- 静态局部变量：只初始化一次，生命周期持续到程序结束。

```cpp
int nextId() {
    static int id = 0;
    return ++id;
}
```

### 利用数组处理批量数据

数组用于存储一组类型相同、位置连续的数据，适合处理固定数量的批量数据。

#### 一维数组

```cpp
int scores[5] = {90, 85, 76, 88, 92};
```

数组下标从 `0` 开始，合法范围是 `0` 到 `长度 - 1`：

```cpp
for (int i = 0; i < 5; ++i) {
    std::cout << scores[i] << ' ';
}
```

访问越界属于未定义行为，编译器通常不会自动检查。

#### 数组初始化

```cpp
int a[5]{};                 // 全部初始化为 0
int b[] = {1, 2, 3, 4};    // 自动推导长度为 4
int c[5] = {1, 2};          // 后三个元素初始化为 0
```

#### 范围 `for` 循环

```cpp
for (int value : scores) {
    std::cout << value << ' ';
}
```

需要修改数组元素时，应使用引用：

```cpp
for (int& value : scores) {
    value += 5;
}
```

#### 数组作为函数参数

传统数组作为参数时会退化为指针，函数无法仅通过参数本身得知数组长度：

```cpp
double average(const int values[], int size) {
    int sum = 0;
    for (int i = 0; i < size; ++i) {
        sum += values[i];
    }
    return static_cast<double>(sum) / size;
}
```

现代 C++ 中应优先使用 `std::array` 或 `std::vector`，它们能够保存长度信息。

#### 二维数组

```cpp
int matrix[2][3] = {
    {1, 2, 3},
    {4, 5, 6}
};
```

二维数组按行存储。作为函数参数时，除第一维外，其余维度通常必须明确：

```cpp
void printMatrix(const int matrix[][3], int rows);
```

#### 字符数组与字符串

C 风格字符串以空字符 `'\0'` 结尾：

```cpp
char text[] = "hello";
```

现代 C++ 更推荐使用 `std::string`：

```cpp
#include <string>

std::string first = "Hello";
std::string second = "C++";
std::string result = first + ", " + second;
```

常用操作：

```cpp
result.size();          // 字符数量
result.empty();         // 是否为空
result.find("C++");     // 查找子串
result.substr(0, 5);    // 获取子串
```

#### `std::array`

`std::array` 表示长度在编译期固定的数组：

```cpp
#include <array>

std::array<int, 5> values{1, 2, 3, 4, 5};
std::cout << values.size() << '\n';
std::cout << values.at(2) << '\n';
```

`at` 会检查下标是否合法，而 `operator[]` 不检查。

#### `std::vector`

`std::vector` 是可动态扩展的顺序容器：

```cpp
#include <vector>

std::vector<int> values{1, 2, 3};
values.push_back(4);
values.pop_back();
```

常用成员：

- `size()`：元素数量。
- `empty()`：是否为空。
- `push_back()`：在末尾添加元素。
- `pop_back()`：删除末尾元素。
- `clear()`：删除所有元素。
- `front()`、`back()`：访问首元素和尾元素。

#### 常用排序与查找

```cpp
#include <algorithm>

std::sort(values.begin(), values.end());

auto position = std::find(values.begin(), values.end(), 3);
if (position != values.end()) {
    std::cout << "找到元素\n";
}
```

算法通过迭代器表示操作范围，通常采用左闭右开区间 `[begin, end)`。

### 善于使用指针与引用

指针保存对象的内存地址，引用是已有对象的别名。它们是理解动态内存、函数参数、多态和数据结构的基础。

#### 指针的定义与使用

```cpp
int value = 10;
int* pointer = &value;

std::cout << pointer << '\n';   // 地址
std::cout << *pointer << '\n';  // 解引用，得到 10
```

- `&value`：取地址。
- `*pointer`：访问指针指向的对象。
- `int* pointer`：定义指向 `int` 的指针。

#### 空指针

不指向任何有效对象的指针应初始化为 `nullptr`：

```cpp
int* pointer = nullptr;

if (pointer != nullptr) {
    std::cout << *pointer << '\n';
}
```

不要使用未初始化的野指针，也不要解引用空指针。

#### 指针与 `const`

```cpp
const int* p1 = &value;       // 不能通过 p1 修改所指对象
int* const p2 = &value;       // p2 不能改指向
const int* const p3 = &value; // 指向和内容都不能通过 p3 修改
```

可以从右向左理解声明：

- `const int*`：指向常量整数的指针。
- `int* const`：常量指针，指向整数。

#### 指针与数组

数组名在多数表达式中会转换为指向首元素的指针：

```cpp
int numbers[4] = {10, 20, 30, 40};
int* p = numbers;

std::cout << *(p + 2) << '\n'; // 30
std::cout << p[2] << '\n';     // 30
```

指针加一移动到下一个同类型元素，而不是简单增加一个字节。

#### 引用

引用必须在定义时绑定对象，且之后不能改为引用另一个对象：

```cpp
int value = 10;
int& reference = value;
reference = 20; // value 同时变为 20
```

常量引用可以绑定常量、变量和临时对象：

```cpp
const int& reference = 10;
```

#### 指针参数与引用参数

使用指针交换两个变量：

```cpp
void swapByPointer(int* a, int* b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}
```

使用引用更加直观：

```cpp
void swapByReference(int& a, int& b) {
    int temp = a;
    a = b;
    b = temp;
}
```

当参数允许为空时可以使用指针；当参数必须对应有效对象时，引用通常更合适。

#### 动态内存

传统 C++ 使用 `new` 和 `delete` 管理动态内存：

```cpp
int* value = new int(10);
delete value;
value = nullptr;
```

动态数组：

```cpp
int* values = new int[100]{};
delete[] values;
values = nullptr;
```

必须遵守：

- `new` 与 `delete` 配对。
- `new[]` 与 `delete[]` 配对。
- 释放后不要继续访问内存。
- 同一块内存不能重复释放。

#### 智能指针

现代 C++ 应优先使用智能指针管理动态对象：

```cpp
#include <memory>

auto p = std::make_unique<int>(10);
std::cout << *p << '\n';
```

- `std::unique_ptr`：独占对象所有权，不能复制，可以移动。
- `std::shared_ptr`：多个智能指针共享对象所有权，通过引用计数管理生命周期。
- `std::weak_ptr`：观察 `shared_ptr` 管理的对象，不增加引用计数，可避免循环引用。

只有确实需要动态生命周期和所有权语义时才使用智能指针。普通局部对象、`std::string` 和 `std::vector` 往往已经足够。

### 用户自定义数据类型

C++ 允许通过类型别名、枚举、结构体、联合体和类描述实际问题中的数据。

#### 类型别名

```cpp
using StudentId = unsigned long long;
StudentId id = 20260001;
```

现代 C++ 推荐使用 `using`，它比 `typedef` 更易读，也更适合模板。

#### 枚举

普通枚举的成员名会进入所在作用域，可能造成命名冲突：

```cpp
enum Color {
    Red,
    Green,
    Blue
};
```

推荐使用作用域枚举：

```cpp
enum class Color {
    Red,
    Green,
    Blue
};

Color color = Color::Red;
```

`enum class` 不会隐式转换为整数，类型安全性更高。

#### 结构体

结构体把多个不同类型的数据组合为一个整体：

```cpp
struct Student {
    std::string name;
    int age{};
    double score{};
};

Student student{"张三", 18, 92.5};
std::cout << student.name << '\n';
```

结构体可以作为函数参数和返回值：

```cpp
void printStudent(const Student& student) {
    std::cout << student.name << ' ' << student.score << '\n';
}
```

#### 联合体

联合体的所有成员共享同一段内存，同一时刻通常只有一个成员的值有效：

```cpp
union Number {
    int integer;
    double decimal;
};
```

直接使用联合体容易产生类型状态错误。现代 C++ 中，可以优先考虑 `std::variant`：

```cpp
#include <variant>

std::variant<int, double> number = 10;
number = 3.14;
```

#### 作用域与命名空间

命名空间用于组织名称并避免冲突：

```cpp
namespace math {
    constexpr double PI = 3.1415926;

    double square(double value) {
        return value * value;
    }
}

double area = math::PI * math::square(radius);
```

大型程序应避免在头文件中使用 `using namespace`。

## 基于对象的程序设计

基于对象的程序设计以类和对象为核心，通过封装把数据和操作数据的函数组合在一起。它强调对象的独立性和复用，但不一定涉及继承和运行时多态。

### 类和对象的特征

#### 类与对象

类是对一类对象共同属性和行为的抽象，对象是类的具体实例。

```cpp
class Rectangle {
public:
    double area() const {
        return width_ * height_;
    }

private:
    double width_{};
    double height_{};
};
```

- 数据成员表示对象的状态。
- 成员函数表示对象的行为。
- 类定义末尾必须有分号。

#### 封装与访问控制

C++ 使用访问限定符控制成员的可见性：

- `public`：类外可以直接访问。
- `private`：只能由类的成员函数和友元访问。
- `protected`：类自身、友元和派生类可以访问。

类的默认访问权限是 `private`，结构体的默认访问权限是 `public`。

良好的封装应隐藏实现细节，通过稳定的公共接口维护对象的不变量。

#### 抽象

抽象是提取对象的关键特征并忽略无关细节。例如，银行账户类只暴露存款、取款和查询余额等操作，而不允许外部代码随意修改余额。

```cpp
class BankAccount {
public:
    void deposit(double amount) {
        if (amount > 0) {
            balance_ += amount;
        }
    }

    bool withdraw(double amount) {
        if (amount <= 0 || amount > balance_) {
            return false;
        }
        balance_ -= amount;
        return true;
    }

    double balance() const {
        return balance_;
    }

private:
    double balance_{};
};
```

### 怎么使用类和对象

#### 类的声明与成员函数定义

成员函数可以定义在类内部，也可以使用作用域解析运算符 `::` 定义在类外：

```cpp
class Circle {
public:
    Circle(double radius);
    double area() const;

private:
    double radius_;
};

Circle::Circle(double radius) : radius_(radius) {
}

double Circle::area() const {
    return 3.1415926 * radius_ * radius_;
}
```

较短的成员函数可定义在类内；较长的成员函数通常放在源文件中。

#### 构造函数

构造函数用于初始化对象，其名称与类名相同，没有返回值类型：

```cpp
class Student {
public:
    Student() = default;

    Student(std::string name, int age)
        : name_(std::move(name)), age_(age) {
    }

private:
    std::string name_;
    int age_{};
};
```

成员初始化列表直接初始化数据成员，通常比在函数体内赋值更合适。以下成员必须在初始化列表中初始化：

- 引用成员。
- `const` 成员。
- 没有默认构造函数的成员对象。

#### 默认构造函数与委托构造

不接收参数或所有参数都有默认值的构造函数称为默认构造函数。

```cpp
class Point {
public:
    Point() : Point(0, 0) {
    }

    Point(int x, int y) : x_(x), y_(y) {
    }

private:
    int x_;
    int y_;
};
```

一个构造函数调用同类的另一个构造函数，称为委托构造。

#### 析构函数

析构函数在对象生命周期结束时自动调用，用于释放对象拥有的资源：

```cpp
class Resource {
public:
    ~Resource() {
        // 释放资源
    }
};
```

析构函数名称为 `~类名`，没有参数和返回值，一个类只能有一个析构函数。

现代 C++ 推荐使用 RAII：让资源的生命周期与对象生命周期绑定，优先使用标准容器、字符串和智能指针，减少手工释放资源的代码。

#### 拷贝构造与拷贝赋值

```cpp
class Buffer {
public:
    Buffer(const Buffer& other);
    Buffer& operator=(const Buffer& other);
};
```

- 拷贝构造：用一个已有对象初始化新对象。
- 拷贝赋值：把已有对象的状态赋给另一个已经存在的对象。

如果类直接管理动态内存等资源，编译器生成的浅拷贝可能导致重复释放。此时需要正确实现资源复制，或者使用标准库类型管理资源。

#### 移动构造与移动赋值

移动操作把资源从临时对象或即将销毁的对象转移到新对象，避免昂贵复制：

```cpp
class Buffer {
public:
    Buffer(Buffer&& other) noexcept;
    Buffer& operator=(Buffer&& other) noexcept;
};
```

常见设计原则：

- 零法则：优先使用标准库资源管理类型，使类不需要自定义析构、拷贝和移动操作。
- 三法则：若自定义析构、拷贝构造或拷贝赋值中的一个，通常需要考虑另外两个。
- 五法则：在三法则基础上，还应考虑移动构造和移动赋值。

#### `this` 指针

非静态成员函数中隐含一个 `this` 指针，指向调用该函数的对象：

```cpp
class Counter {
public:
    Counter& increase() {
        ++value_;
        return *this;
    }

private:
    int value_{};
};
```

返回 `*this` 可以支持链式调用。

#### 常成员函数与常对象

不会修改对象状态的成员函数应声明为 `const`：

```cpp
double area() const;
```

常对象只能调用常成员函数：

```cpp
const Circle circle(2.0);
std::cout << circle.area() << '\n';
```

#### 静态成员

静态数据成员由类的所有对象共享，静态成员函数不依赖具体对象：

```cpp
class User {
public:
    User() {
        ++count_;
    }

    static int count() {
        return count_;
    }

private:
    inline static int count_ = 0;
};
```

静态成员函数没有 `this` 指针，不能直接访问非静态成员。

#### 对象组合

一个类可以把其他类的对象作为成员，这种关系称为组合，表示“拥有一个”：

```cpp
class Engine {
};

class Car {
private:
    Engine engine_;
};
```

构造对象时先构造成员对象，再执行外层类的构造函数体；析构顺序与构造顺序相反。

#### 友元

友元函数或友元类可以访问类的私有成员：

```cpp
class Point {
    friend std::ostream& operator<<(std::ostream& out, const Point& point);

private:
    int x_{};
    int y_{};
};
```

友元会削弱封装，应只在确有必要时使用。

### 运算符重载

运算符重载让自定义类型具有接近内置类型的表达方式。

#### 基本规则

- 不能创建新的运算符。
- 不能改变运算符的优先级、结合性和操作数个数。
- 至少有一个操作数必须是用户自定义类型。
- 运算符含义应符合直觉，不应滥用。
- `.`、`.*`、`::`、`?:`、`sizeof` 等运算符不能重载。

#### 成员函数重载

```cpp
class Complex {
public:
    Complex(double real = 0, double imaginary = 0)
        : real_(real), imaginary_(imaginary) {
    }

    Complex operator+(const Complex& other) const {
        return {
            real_ + other.real_,
            imaginary_ + other.imaginary_
        };
    }

private:
    double real_;
    double imaginary_;
};
```

对于成员运算符，左操作数是当前对象，作为隐含的 `*this` 传入。

#### 非成员函数重载

当左操作数不是当前类对象，或者希望两侧操作数具有对称转换能力时，可以使用非成员函数：

```cpp
class Complex {
public:
    Complex(double real = 0, double imaginary = 0)
        : real_(real), imaginary_(imaginary) {
    }

    double real() const {
        return real_;
    }

    double imaginary() const {
        return imaginary_;
    }

private:
    double real_;
    double imaginary_;
};

Complex operator+(const Complex& left, const Complex& right) {
    return {
        left.real() + right.real(),
        left.imaginary() + right.imaginary()
    };
}
```

#### 输入输出运算符

流对象不能复制，因此输入输出运算符通常定义为非成员函数，并返回流的引用以支持连续操作：

```cpp
class Point {
    friend std::ostream& operator<<(std::ostream& out, const Point& point);
    friend std::istream& operator>>(std::istream& in, Point& point);

private:
    int x_{};
    int y_{};
};

std::ostream& operator<<(std::ostream& out, const Point& point) {
    return out << '(' << point.x_ << ", " << point.y_ << ')';
}

std::istream& operator>>(std::istream& in, Point& point) {
    return in >> point.x_ >> point.y_;
}
```

#### 前置与后置自增

```cpp
class Counter {
public:
    Counter& operator++() {
        ++value_;
        return *this;
    }

    Counter operator++(int) {
        Counter old = *this;
        ++(*this);
        return old;
    }

private:
    int value_{};
};
```

后置版本中的无名 `int` 参数仅用于区分前置和后置形式。

#### 下标与函数调用运算符

```cpp
class IntArray {
public:
    int& operator[](std::size_t index) {
        return data_[index];
    }

    const int& operator[](std::size_t index) const {
        return data_[index];
    }

private:
    std::vector<int> data_;
};
```

`operator()` 可以让对象像函数一样被调用，这类对象称为函数对象：

```cpp
class Multiply {
public:
    explicit Multiply(int factor) : factor_(factor) {
    }

    int operator()(int value) const {
        return value * factor_;
    }

private:
    int factor_;
};
```

#### 类型转换

单参数构造函数可能成为隐式转换构造函数。若不希望发生隐式转换，应使用 `explicit`：

```cpp
class Distance {
public:
    explicit Distance(double meters) : meters_(meters) {
    }

private:
    double meters_;
};
```

转换运算符的写法：

```cpp
explicit operator bool() const {
    return value_ != 0;
}
```

## 面向对象的程序设计

面向对象程序设计在封装的基础上进一步引入继承和多态，使程序能够围绕对象之间的共同特征、层次关系和动态行为进行设计。

### 类的继承

#### 基类与派生类

继承表示“是一个”的关系。派生类继承基类已有的成员，并可以扩展新的状态和行为：

```cpp
class Person {
public:
    explicit Person(std::string name) : name_(std::move(name)) {
    }

    const std::string& name() const {
        return name_;
    }

private:
    std::string name_;
};

class Student : public Person {
public:
    Student(std::string name, int studentId)
        : Person(std::move(name)), studentId_(studentId) {
    }

private:
    int studentId_;
};
```

#### 继承方式

| 继承方式 | 基类 `public` 成员在派生类中 | 基类 `protected` 成员在派生类中 |
| --- | --- | --- |
| `public` 继承 | `public` | `protected` |
| `protected` 继承 | `protected` | `protected` |
| `private` 继承 | `private` | `private` |

基类的 `private` 成员仍存在于派生类对象中，但派生类不能直接访问，只能通过基类提供的接口使用。

公有继承最常用，它表示派生类对象可以当作基类对象使用。

#### 构造与析构顺序

构造派生类对象时：

1. 构造基类部分。
2. 按声明顺序构造成员对象。
3. 执行派生类构造函数体。

析构顺序完全相反：

1. 执行派生类析构函数体。
2. 析构成员对象。
3. 析构基类部分。

派生类构造函数应通过初始化列表调用基类构造函数。

#### 名称隐藏

派生类声明与基类同名的成员后，可能隐藏基类中的所有同名重载：

```cpp
class Base {
public:
    void print(int value);
    void print(double value);
};

class Derived : public Base {
public:
    using Base::print;
    void print(const std::string& value);
};
```

`using Base::print;` 可以把基类重载重新引入派生类作用域。

#### 多重继承

一个派生类可以同时继承多个基类：

```cpp
class Printer {
};

class Scanner {
};

class AllInOne : public Printer, public Scanner {
};
```

多重继承可能导致名称冲突和菱形继承问题，应谨慎使用。对于只包含抽象接口的多重继承，风险通常较低。

#### 虚继承

当两个中间类继承同一个基类，而最终派生类又同时继承两个中间类时，会形成菱形结构。虚继承可使最终对象只保留一份公共基类子对象：

```cpp
class Person {
};

class Student : virtual public Person {
};

class Employee : virtual public Person {
};

class TeachingAssistant : public Student, public Employee {
};
```

虚基类通常由最底层的派生类负责初始化。

#### 组合优于继承

只有真正满足“派生类是基类的一种”时才适合公有继承。如果只是复用实现，优先考虑组合。组合耦合更低，也更容易替换内部实现。

### C++的多态性

多态表示同一接口可以表现出不同的行为。C++ 中的多态分为编译时多态和运行时多态。

#### 编译时多态

编译时多态在编译阶段确定调用目标，主要包括：

- 函数重载。
- 运算符重载。
- 函数模板和类模板。

#### 虚函数与运行时多态

基类通过虚函数定义统一接口，派生类重写具体行为：

```cpp
class Shape {
public:
    virtual double area() const = 0;
    virtual ~Shape() = default;
};

class Circle : public Shape {
public:
    explicit Circle(double radius) : radius_(radius) {
    }

    double area() const override {
        return 3.1415926 * radius_ * radius_;
    }

private:
    double radius_;
};
```

通过基类指针或引用调用虚函数时，程序会根据对象的实际类型选择函数：

```cpp
void printArea(const Shape& shape) {
    std::cout << shape.area() << '\n';
}
```

#### `override` 与 `final`

- `override`：明确表示函数重写基类虚函数，签名不匹配时编译器会报错。
- `final`：禁止派生类继续重写某个虚函数，或禁止一个类继续被继承。

```cpp
class FinalCircle final : public Shape {
public:
    double area() const override {
        return 0;
    }
};
```

#### 纯虚函数与抽象类

虚函数声明末尾写 `= 0` 后成为纯虚函数：

```cpp
virtual void draw() const = 0;
```

含有纯虚函数的类称为抽象类，不能直接创建对象，主要用于规定派生类必须实现的接口。

#### 虚析构函数

如果可能通过基类指针删除派生类对象，基类析构函数必须是虚函数：

```cpp
class Base {
public:
    virtual ~Base() = default;
};
```

否则只调用基类析构函数会产生未定义行为，并可能导致资源泄漏。

#### 对象切片

把派生类对象按值赋给基类对象时，只保留基类部分，派生类特有信息会丢失：

```cpp
Derived derived;
Base base = derived; // 对象切片
```

实现运行时多态时应使用基类引用或指针，而不是基类值对象。

#### 动态类型转换

对于多态基类，可以使用 `dynamic_cast` 安全判断对象的实际类型：

```cpp
Shape* shape = new Circle(2.0);

if (auto* circle = dynamic_cast<Circle*>(shape)) {
    std::cout << circle->area() << '\n';
}

delete shape;
```

指针转换失败返回 `nullptr`；引用转换失败抛出 `std::bad_cast`。

#### 多态对象的所有权

推荐使用智能指针保存多态对象：

```cpp
std::vector<std::unique_ptr<Shape>> shapes;
shapes.push_back(std::make_unique<Circle>(2.0));

for (const auto& shape : shapes) {
    std::cout << shape->area() << '\n';
}
```

这种写法能够同时避免对象切片和手工内存管理。

### 输入输出流

C++ 使用流统一处理控制台、文件和字符串中的输入输出。流可以理解为数据从源到目标的有序传输。

#### 标准流对象

- `std::cin`：标准输入。
- `std::cout`：标准输出。
- `std::cerr`：标准错误输出，通常不缓冲。
- `std::clog`：日志输出，通常有缓冲。

#### 格式化输出

```cpp
#include <iomanip>

double value = 3.1415926;

std::cout << std::fixed
          << std::setprecision(2)
          << value
          << '\n';
```

常用控制符：

- `std::setw(n)`：设置下一个输出项的字段宽度。
- `std::setfill(ch)`：设置填充字符。
- `std::setprecision(n)`：设置精度。
- `std::fixed`：按定点格式输出浮点数。
- `std::scientific`：按科学计数法输出。
- `std::left`、`std::right`：左对齐或右对齐。
- `std::hex`、`std::oct`、`std::dec`：十六进制、八进制和十进制。

#### 流状态

输入失败后，流会进入错误状态：

```cpp
int value;

if (!(std::cin >> value)) {
    std::cin.clear();
    std::cin.ignore(
        std::numeric_limits<std::streamsize>::max(),
        '\n'
    );
}
```

常用状态检查：

- `good()`：流状态正常。
- `eof()`：到达文件末尾。
- `fail()`：发生格式错误或读取失败。
- `bad()`：发生严重输入输出错误。
- `clear()`：清除错误状态。

#### 文件输入输出

```cpp
#include <fstream>

std::ofstream output("data.txt");
if (!output) {
    std::cerr << "文件打开失败\n";
    return 1;
}

output << "C++ file stream\n";
```

读取文件：

```cpp
std::ifstream input("data.txt");
std::string line;

while (std::getline(input, line)) {
    std::cout << line << '\n';
}
```

文件流对象离开作用域时会自动关闭文件，也可以显式调用 `close()`。

#### 文件打开模式

| 模式 | 含义 |
| --- | --- |
| `std::ios::in` | 读取 |
| `std::ios::out` | 写入 |
| `std::ios::app` | 每次写入都追加到文件末尾 |
| `std::ios::ate` | 打开后定位到文件末尾 |
| `std::ios::trunc` | 打开时清空已有内容 |
| `std::ios::binary` | 二进制模式 |

多个模式可以使用按位或组合：

```cpp
std::fstream file(
    "data.bin",
    std::ios::in | std::ios::out | std::ios::binary
);
```

#### 字符串流

字符串流可以在字符串与其他类型之间进行格式化转换：

```cpp
#include <sstream>

std::string record = "1001 Alice 92.5";
std::istringstream input(record);

int id;
std::string name;
double score;
input >> id >> name >> score;
```

生成字符串：

```cpp
std::ostringstream output;
output << "编号：" << id << "，成绩：" << score;
std::string text = output.str();
```

#### 二进制文件

二进制读写使用 `read` 和 `write`：

```cpp
int value = 100;

std::ofstream output("number.bin", std::ios::binary);
output.write(
    reinterpret_cast<const char*>(&value),
    sizeof(value)
);
```

直接保存对象的内存表示需要特别谨慎，因为对象可能包含指针、虚函数表、填充字节，并且不同平台的字节序和类型大小可能不同。复杂数据更适合使用明确的序列化格式。

### C++工具

本节中的“工具”包括模板、异常处理、标准模板库、现代语言特性以及编译调试工具。它们能够提高程序的通用性、安全性和开发效率。

#### 函数模板

函数模板用于描述适用于多种类型的通用函数：

```cpp
template <typename T>
T maxValue(const T& a, const T& b) {
    return a > b ? a : b;
}
```

调用时通常由编译器推导模板参数：

```cpp
std::cout << maxValue(3, 5) << '\n';
std::cout << maxValue(2.5, 1.8) << '\n';
```

#### 类模板

```cpp
template <typename T>
class Box {
public:
    explicit Box(T value) : value_(std::move(value)) {
    }

    const T& value() const {
        return value_;
    }

private:
    T value_;
};

Box<int> intBox(10);
Box<std::string> stringBox("C++");
```

模板的声明和定义通常放在头文件中，使编译器在实例化时能够看到完整定义。

#### 异常处理

异常用于报告当前函数无法局部处理的错误：

```cpp
double divide(double a, double b) {
    if (b == 0) {
        throw std::invalid_argument("除数不能为 0");
    }
    return a / b;
}

try {
    std::cout << divide(10, 0) << '\n';
} catch (const std::invalid_argument& error) {
    std::cerr << error.what() << '\n';
}
```

异常处理由三部分构成：

- `throw`：抛出异常。
- `try`：包含可能抛出异常的代码。
- `catch`：捕获并处理异常。

异常通常应按常量引用捕获。析构函数一般不应让异常向外传播。

#### 标准模板库

标准模板库（STL）主要由容器、迭代器、算法和函数对象组成。

常用序列容器：

- `std::vector`：动态连续数组。
- `std::deque`：双端队列。
- `std::list`：双向链表。
- `std::array`：固定长度数组。

常用关联容器：

- `std::set`：有序且元素唯一。
- `std::multiset`：有序且允许重复。
- `std::map`：有序键值映射。
- `std::unordered_set`：基于哈希表的集合。
- `std::unordered_map`：基于哈希表的键值映射。

容器适配器：

- `std::stack`：后进先出。
- `std::queue`：先进先出。
- `std::priority_queue`：优先队列。

#### 迭代器

迭代器提供统一的元素访问方式：

```cpp
for (auto iterator = values.begin();
     iterator != values.end();
     ++iterator) {
    std::cout << *iterator << ' ';
}
```

更简洁的范围循环：

```cpp
for (const auto& value : values) {
    std::cout << value << ' ';
}
```

修改容器结构后，已有迭代器可能失效。具体失效规则取决于容器类型和执行的操作。

#### 常用算法

```cpp
#include <algorithm>
#include <numeric>

std::sort(values.begin(), values.end());
std::reverse(values.begin(), values.end());

int sum = std::accumulate(values.begin(), values.end(), 0);

int count = std::count_if(
    values.begin(),
    values.end(),
    [](int value) {
        return value % 2 == 0;
    }
);
```

优先使用标准算法表达意图，通常比手写循环更清晰，也更不容易出错。

#### Lambda 表达式

Lambda 表达式用于定义匿名函数对象：

```cpp
int threshold = 60;

auto passed = [threshold](int score) {
    return score >= threshold;
};
```

基本格式：

```cpp
[捕获列表](参数列表) -> 返回类型 {
    函数体
}
```

常见捕获方式：

- `[]`：不捕获外部变量。
- `[value]`：按值捕获指定变量。
- `[&value]`：按引用捕获指定变量。
- `[=]`：默认按值捕获。
- `[&]`：默认按引用捕获。

引用捕获时必须保证被引用对象在 Lambda 使用期间仍然有效。

#### `auto` 与类型推导

```cpp
auto count = values.size();
auto iterator = values.begin();
```

`auto` 能减少冗长类型名称，但变量含义仍应清晰。它不会自动保留引用和顶层 `const`，需要时应显式写出：

```cpp
const auto& value = object;
```

#### 范围与资源管理

RAII 是现代 C++ 最重要的资源管理思想：对象构造时获得资源，析构时释放资源。

适合用 RAII 管理的资源包括：

- 动态内存。
- 文件句柄。
- 网络连接。
- 互斥锁。
- 数据库连接。

优先使用：

- `std::vector` 代替手工动态数组。
- `std::string` 代替手工字符缓冲区。
- `std::unique_ptr`、`std::shared_ptr` 代替裸 `new`。
- `std::lock_guard` 管理互斥锁。

#### 头文件与源文件

较大的程序通常拆分为头文件和源文件：

```cpp
// calculator.h
#pragma once

int add(int a, int b);
```

```cpp
// calculator.cpp
#include "calculator.h"

int add(int a, int b) {
    return a + b;
}
```

```cpp
// main.cpp
#include <iostream>
#include "calculator.h"

int main() {
    std::cout << add(2, 3) << '\n';
}
```

头文件主要放声明，源文件主要放定义。头文件应使用 `#pragma once` 或包含保护，避免重复包含。

#### 编译过程

C++ 程序从源代码到可执行文件通常经历：

1. 预处理：展开头文件和宏。
2. 编译：把各源文件编译为目标文件。
3. 链接：把目标文件和库组合为可执行文件。

使用 GCC：

```bash
g++ -std=c++20 -Wall -Wextra -Wpedantic main.cpp -o main
```

使用 Clang：

```bash
clang++ -std=c++20 -Wall -Wextra -Wpedantic main.cpp -o main
```

建议始终开启较严格的警告，并认真处理警告信息。

#### 调试与测试

常用调试方法：

- 阅读编译器错误和警告，从第一条错误开始处理。
- 使用调试器设置断点、单步执行并观察变量。
- 使用断言检查程序内部不变量。
- 为独立函数编写单元测试。
- 使用 AddressSanitizer 检查越界、释放后使用等内存错误。
- 使用 UndefinedBehaviorSanitizer 检查常见未定义行为。

GCC 或 Clang 的调试构建示例：

```bash
g++ -std=c++20 -g -O0 \
    -fsanitize=address,undefined \
    -Wall -Wextra -Wpedantic \
    main.cpp -o main
```

断言示例：

```cpp
#include <cassert>

int divide(int a, int b) {
    assert(b != 0);
    return a / b;
}
```

#### 编程习惯总结

- 变量在使用前初始化。
- 优先使用 `const` 表达只读意图。
- 优先使用标准容器和算法。
- 避免裸 `new`、裸 `delete` 和不清晰的所有权关系。
- 使用引用传递较大对象，并在只读时添加 `const`。
- 使用 `override` 明确虚函数重写。
- 通过 RAII 自动管理资源。
- 保持函数短小、职责单一。
- 使用有意义的名称，减少全局变量。
- 开启编译器警告，并通过测试和调试工具验证程序行为。
