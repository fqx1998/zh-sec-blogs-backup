---
title: '函数式编程 | #01 | Lambda 演算中的自然数'
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2021/c34c1456
published_at: '2021-02-22'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 学习
- 数学
summary: 在定义了布尔值并且实现了“布尔运算”之后，我们要迈入下一步探索：自然数在 Lambda 演算中应该如何定义？
license: 版权归原作者所有
content_hash: sha256:67026bc7722fcea40bc76c557fc2c1804b5f59476e61152a6483f1235f7dedab
---

> **原文标题**：函数式编程 | #01 | Lambda 演算中的自然数
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2021/c34c1456>
> **发布日期**：2021-02-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 函数式编程

目录

#00 | [初识 Lambda 演算](/posts/2021/e3c6ebb4)
#01 | [Lambda 演算中的自然数](/posts/2021/c34c1456)
#02 | [Lambda 演算中的循环与递归](/posts/2021/2ff32c0f)

## Lambda 演算 #01

在定义了布尔值并且实现了“布尔运算”之后，我们要迈入下一步探索：自然数在 Lambda 演算中应该如何定义？

### 自然数的定义

我们依然采用 Alonzo Church 的方案来构造所谓的**邱奇数（Church numerals）**，这个方案也满足皮亚诺公理，可以形成一个皮亚诺算术系统。

介绍这一方案前，我想定义一下函数的复合的表示形式，以便后文使用：

f∘n=f∘f∘⋯∘f⏟n timesf^{\circ n}=\underbrace {f\circ f\circ \cdots \circ f} _{n{\text{ times}}}f∘n=n timesf∘f∘⋯∘f​​

而这一表示方案即利用函数复合的次数来表示对应的自然数，同时000以不应用函数来表示，写作定义的形式即：

0:=λ f x.x1:=λ f x.f x2:=λ f x.f (f x)…N:=λ f x.f∘n x\begin{align*} 0 &:= \lambda \ f \ x. x\\\\ 1 &:= \lambda \ f \ x. f \ x\\\\ 2 &:= \lambda \ f \ x. f \ (f \ x)\\\\ &\dots\\\\ N &:= \lambda \ f \ x. f^{\circ n} \ x \end{align*}012N​:=λ f x.x:=λ f x.f x:=λ f x.f (f x)…:=λ f x.f∘n x​

为避免歧义，我们定义的自然数用NNN表示，而其对应的数字意义的NNN用小写字母nnn表示。

可以发现，我们的000和FFF是**α\alphaα等价**的，这对于学过编程——尤其是 C 语言——的同学似乎是理所当然的：
毕竟计算机里确实就是用 0 去表示 False。

#### 后继算子的构造

根据皮亚诺公理，现在需要得到一个后继算子succsuccsucc来实现自然数的递增，即我们希望有succ 0=1succ \ 0 = 1succ 0=1，succ 1=2succ \ 1 = 2succ 1=2，succ 2=3succ \ 2 = 3succ 2=3以此类推。将其展开，即：

succ (λ f x.x)=λ f x.f xsucc (λ f x.f x)=λ f x.f (f x)succ (λ f x.f (f x))=λ f x.f (f (f x))…\begin{align*} succ \ (\lambda \ f \ x. {\color{red}x}) &= \lambda \ f \ x. f \ {\color{red}x}\\\\ succ \ (\lambda \ f \ x. {\color{red}f \ x}) &= \lambda \ f \ x. f \ ({\color{red}f \ x})\\\\ succ \ (\lambda \ f \ x. {\color{red}f \ ( f \ x)}) &= \lambda \ f \ x. f \ ({\color{red}f \ ( f \ x)})\\\\ &\dots \end{align*}succ (λ f x.x)succ (λ f x.f x)succ (λ f x.f (f x))​=λ f x.f x=λ f x.f (f x)=λ f x.f (f (f x))…​

这意味着succsuccsucc算子将接收一个“自然数 n”作为参数并且返回“自然数 n+1”，但注意，这里的“自然数”的本质亦是一个**函数**。

由上篇文章关于柯里化的讨论，我们可以认为succsuccsucc算子应该是一个“**三元函数**”，它的第一个参数是一个“自然数”，而第二、第三个参数则是“自然数”本身应该具有的两个参数，如此，当我们给定一个“自然数 n”时，它的值便成为了我们所需要的“自然数”的样子。

在这样的思路下，succsuccsucc的作用就很显而易见了：

succ N f x=f (N f x)succ \ N \ f \ x = f \ (N \ f \ x)succ N f x=f (N f x)

于是，很显然得：

succ:=λ N f x.f (N f x)succ := \lambda \ N \ f \ x. f \ (N \ f \ x)succ:=λ N f x.f (N f x)

#### 后继之上——加法，乘法与指数

有了后继算子，我们可以思考如何构造加法和乘法算子了。

由于我们定义了“自然数”的 Lambda 项是函数的复合，那么对于函数复合的一些基本的运算律我们就可以拿来使用并借此进行算子的构造。

首先，是加法算子，函数复合n+mn+mn+m次的意义其实可以理解为：函数复合nnn次，而后复合mmm次。即：

f∘(n+m)(x)=f∘n(f∘m(x))f^{\circ (n+m)}(x)=f^{\circ n}(f^{\circ m}(x))f∘(n+m)(x)=f∘n(f∘m(x))

于是，利用构造后继算子的经验，加法算子plusplusplus理应是一个“四元函数”，且返回值是两个“自然数”的“复合”：

plus:=λ N M f x.M f (N f x)plus := \lambda \ N \ M \ f \ x. M \ f \ (N \ f \ x)plus:=λ N M f x.M f (N f x)

其次，轮到了乘法算子，函数复合n×mn\times mn×m次的意义其实可以理解为：函数复合nnn次后作为一个新的函数，而后让这个新的函数复合mmm次。即：

f∘(n×m)(x)=(f∘n)∘m(x)f^{\circ (n\times m)}(x)=(f^{\circ n})^{\circ m}(x)f∘(n×m)(x)=(f∘n)∘m(x)

和加法算子极其类似，不过在乘法算子中我们需要注意的是fff需要变为(N f)(N \ f)(N f)，而不变的是xxx：

mult:=λ N M f x.M (N f) xmult := \lambda \ N \ M \ f \ x. M \ (N \ f) \ xmult:=λ N M f x.M (N f) x

对于指数算子的构造，我们需要先从指数到底做了什么这件事情入手。一个函数复合nmn^mnm次可以理解为：函数复合nnn次后作为一个新的函数继续复合nnn次，将这个过程持续进行mmm遍。即：

f∘(nm)(x)=((f∘n)∘n… )∘n⏟m times(x)f^{\circ (n^m)}(x) = \underbrace{((f^{\circ n})^{\circ n}\dots )^{\circ n}}_{m \ times}(x)f∘(nm)(x)=m times((f∘n)∘n…)∘n​​(x)

这会可能有点不好办了，但别急，我们看一下“自然数”的定义：(N f)(N \ f)(N f)可以做到将fff复合nnn次得到f∘nf^{\circ n}f∘n，而“自然数”NNN又可以理解为一个复合函数的函数——但它依旧是个**函数**——虽然它会接受两个参数。

于是，我们产生了一个想法：是否可以将NNN复合呢？如果N→MN \rightarrow MN→M，f→Nf \rightarrow Nf→N是不是就能实现将NNN复合MMM次了呢？我们尝试着计算一下如下的 Lambda 项：

M N f x=N (N…N (N (N⏟_m times f)))x=N (N…N (N⏟_m−1 times (f∘n )))x=N (N…N⏟_m−2 times (f∘(n2 ) ))x…=N (N…⏟_m−k times (f∘(nk ) ))x=(f∘(nm ) ) x\begin{align*} M \ N \ f \ x &= \underbrace {N \ (N \dots N \ (N \ (N}\_{m \ times} \ f)))x\\\\ &= \underbrace {N \ (N \dots N \ (N}\_{m-1 \ times} \ (f^{\circ n}\ ))) x\\\\ &= \underbrace {N \ (N \dots N}\_{m-2 \ times} \ (f^{\circ (n^2\ )}\ )) x\\\\ & \dots\\\\ &= \underbrace {N \ (N \dots}\_{m-k \ times} \ (f^{\circ (n ^ k\ )}\ )) x\\\\ &= (f^{\circ (n ^ m\ )\ }) \ x \end{align*}M N f x​=N (N…N (N (N​_m times f)))x=N (N…N (N​_m−1 times (f∘n )))x=N (N…N​_m−2 times (f∘(n2 ) ))x…=N (N…​_m−k times (f∘(nk ) ))x=(f∘(nm ) ) x​

而这也就是我们所期望得到的指数算子了，它看上去十分简单：

exp:=λ N M.M Nexp := \lambda \ N \ M . M \ Nexp:=λ N M.M N

#### 前驱和减法

为了定义减法算子，我们需要先定义一个前驱算子。而定义前驱算子是个比较困难的过程，为了实现它有两个方法，这里我选择较为简单的一条，另一条你可以在[Church encoding - Wikipedia](https://en.wikipedia.org/wiki/Church_encoding)中找到较为详细的描述。

首先，我们先定义一个数对算子pairpairpair，将两个数组成一对来用：

pair:=λ M N x.x M Npair := \lambda \ M \ N \ x. x \ M \ Npair:=λ M N x.x M N

为了方便，我们将他记作：[a,b]:=pair a b=λx.x a b[a, b] := pair \ a \ b = \lambda x. x \ a \ b[a,b]:=pair a b=λx.x a b，利用之前定义的布尔值的选择能力，我们可以用它来选择其中的某一项：

[a,b] T=pair a b T=T a b=a[a,b] F=pair a b F=F a b=b\begin{align*} [a, b] \ T &= pair \ a \ b \ T = T \ a \ b = a\\\\ [a, b] \ F &= pair \ a \ b \ F = F \ a \ b = b \end{align*}[a,b] T[a,b] F​=pair a b T=T a b=a=pair a b F=F a b=b​

然后，我们再为pairpairpair定义一个迭代算子phiphiphi，它的作用是将数对[n,m][n, m][n,m]忽略mmm的值，并迭代到[n+1,n][n + 1, n][n+1,n]，即在自增的同时能将自己的前驱保存在后一位：

phi:=λ p.[succ (p T),p T]phi := \lambda \ p . [succ \ (p \ T), p \ T]phi:=λ p.[succ (p T),p T]

比如：

phi [0,0]=[succ 0,0]=[1,0]phi [5,4]=[succ 5,4]=[6,5]\begin{align*} phi \ [0, 0] &= [succ \ 0, 0] = [1, 0]\\\\ phi \ [5, 4] &= [succ \ 5, 4] = [6, 5] \end{align*}phi [0,0]phi [5,4]​=[succ 0,0]=[1,0]=[succ 5,4]=[6,5]​

于是，我们可以借助”自然数“的复合迭代能力让数对在”加上来“的同时给了我们得到其前驱的机会，即定义predpredpred算子的机会：

pred:=λN.N phi [0,0] Fpred := \lambda N. N \ phi \ [0, 0] \ Fpred:=λN.N phi [0,0] F

其意义就是让pair[0,0]pair[0,0]pair[0,0]进行NNN次phiphiphi而后选取其后一位输出。
用 3 作为例子试一下：

pred 3=3 phi [0,0] F=2 phi [1,0] F=phi [2,1] F=[3,2] F=2\begin{align*} pred \ 3 &= 3 \ phi \ [0,0] \ F \\\\ &= 2 \ phi \ [1,0] \ F \\\\ &= phi \ [2,1] \ F\\\\ &= [3,2] \ F\\\\ &= 2 \end{align*}pred 3​=3 phi [0,0] F=2 phi [1,0] F=phi [2,1] F=[3,2] F=2​

而对于”自然数“0，依照皮亚诺公理，它没有前趋，而这里则用稍微变通一点的方式，不妨设定 0 的前趋就是 0 本身。在这种情况下，我们的predpredpred算子依然可用，检验一下：

pred 0=0 phi [0,0] F=[1,0] F=0\begin{align*} pred \ 0 &= 0 \ phi \ [0,0] \ F \\\\ &= [1,0] \ F \\\\ &= 0\\\\ \end{align*}pred 0​=0 phi [0,0] F=[1,0] F=0​

完美符合预期。而有了前驱算子predpredpred之后，定义减法算子minusminusminus就显得很简单了：如果要计算n−mn - mn−m则只需要让nnn连续求mmm次前驱即可：

minus:=λ N M.M pred Nminus := \lambda \ N \ M. M \ pred \ Nminus:=λ N M.M pred N

而注意到我们定义的运算是在自然数的范围内讨论，所以对于算子minusminusminus，当m>nm > nm>n时，minus N M=0minus \ N \ M = 0minus N M=0

而对于仅剩的除法运算，由于它较为复杂，暂时先不作讨论，你可以在[Division](https://en.wikipedia.org/wiki/Church_encoding#Division)找到相关内容。

#### 关系运算

在定义完基础的算数运算和布尔运算之后，我们的脚步可以迈入关系运算的领域了。

首先，我们考虑应该算子：IsZeroIsZeroIsZero，当输入为000输出为TTT，当输入为其他自然数时，输出为FFF。

IsZero:=λ N.N F not FIsZero := \lambda \ N. N \ F \ not \ FIsZero:=λ N.N F not F

这里需要用到上篇文章中关于FFF的一个特殊用处：F x=λ x.x=IF\ x = \lambda \ x. x = IF x=λ x.x=I

这个算子的核心在于(N F not)。(N \ F \ not)。(N F not)。当NNN为000时，相当于F F not=notF\ F\ not = notF F not=not。

IsZero 0=not F=TIsZero\ 0 = not \ F = TIsZero 0=not F=T

当NNN是大于 0 的自然数时，相当于：

IsZero N=N F not F=F(F…F(F⏟_n>0 times not)) F=F(F…F⏟_n−1 times I)) F=I F=F\begin{align*} IsZero \ N &= N \ F \ not \ F \\\\ &= \underbrace {F (F \dots F(F}\_{n > 0 \ times} \ not))\ F\\\\ &= \underbrace {F (F \dots F}\_{n - 1 \ times} \ I))\ F\\\\ &= I \ F = F \end{align*}IsZero N​=N F not F=F(F…F(F​_n>0 times not)) F=F(F…F​_n−1 times I)) F=I F=F​

于是我们可以更加轻松得使用之前的准备去构建相等算子EQEQEQ，小于或等于算子LEQLEQLEQ，大于算子GTGTGT，不等算子NEQNEQNEQ等等了。利用一些很简单的运算律：

m≤n⇔m−n=0m=n⇔(m≤n)∧(n≤m)\begin{align*} m \le n &\Leftrightarrow m - n = 0\\\\ m = n &\Leftrightarrow (m \le n)\wedge (n \le m) \end{align*}m≤nm=n​⇔m−n=0⇔(m≤n)∧(n≤m)​

我们可以得到：

LEQ=λ M N.IsZero (minus M N)EQ=λ M N.and (LEQ N M) (LEQ N M)GT=λ M N.not (LEQ N M)\begin{align*} LEQ &= \lambda \ M \ N. IsZero\ (minus \ M \ N)\\\\ EQ &= \lambda \ M \ N. and\ (LEQ \ N \ M) \ (LEQ \ N \ M)\\\\ GT &= \lambda \ M \ N. not\ (LEQ \ N \ M) \end{align*}LEQEQGT​=λ M N.IsZero (minus M N)=λ M N.and (LEQ N M) (LEQ N M)=λ M N.not (LEQ N M)​

不妨试试构造更多的关系算子吧！

---

**未完待续…** 下一篇：#02 | [Lambda 演算中的循环与递归](/posts/2021/2ff32c0f)

## Reference

1. [Functional programming - Wikipedia](https://en.wikipedia.org/wiki/Functional_programming)
2. [Lambda calculus - Wikipedia](https://en.wikipedia.org/wiki/Lambda_calculus)
3. [λ\lambdaλ演算 - 函数式语言的起源 - 知乎](https://zhuanlan.zhihu.com/p/164700404)
4. [神奇的λ\lambdaλ演算 - 简书](https://www.jianshu.com/p/e7db2f50b012)
5. [Church encoding - Wikipedia](https://en.wikipedia.org/wiki/Church_encoding)
