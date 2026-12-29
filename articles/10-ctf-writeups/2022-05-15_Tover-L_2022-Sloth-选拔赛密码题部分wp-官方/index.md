---
title: 2022 Sloth 选拔赛密码题部分wp（官方）
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/hsctf-2022-trial-wp
published_at: '2022-05-15'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- writeup
summary: 给密码方向供了两道题目，由于上年三道都没人做出来，所以今年适当放低了难度（.
license: 版权归原作者所有
content_hash: sha256:9712e5ce75e612ea01a70346fd10f88715505009e20dd0cbe7b0320423d862b1
---

> **原文标题**：2022 Sloth 选拔赛密码题部分wp（官方）
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/hsctf-2022-trial-wp>
> **发布日期**：2022-05-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

给密码方向供了两道题目，由于上年三道都没人做出来，所以今年适当降低了难度（最后都有一解，还行

题目链接：https://github.com/scnu-sloth/hsctf-2022-trial/tree/main/Crypto

# moreRSA

普通的RSA，但是用了8个256位素数，并`leak`了其中2个，flag是`HSCTF{uuid}`，漏洞点是明文在加密时没有做padding。分析可得明文`m`的长度是uuid长度加7的bytes，即344bits，而泄露的素数（令其是pip_ipi​和pjp_jpj​）共512bits，也即m=(m(modpipj))m=(m \pmod {p_ip_j})m=(m(modpi​pj​))，模操作不起作用，在模pipjp_ip_jpi​pj​下算出的mmm就已经是明文了。而根据RSA的解密，m=cd(modpipj)m = c^d \pmod {p_ip_j}m=cd(modpi​pj​)，其中d≡e−1(mod(pi−1)(pj−1))d \equiv e^{-1} \pmod {(p_i-1)(p_j-1)}d≡e−1(mod(pi​−1)(pj​−1))，由于pip_ipi​和pjp_jpj​已经由`leak`泄露，所以可以顺利解密。其实即使没有以上的分析，用普通的RSA解密的方法试一次也就做出来了- -

参考Exp：

```python
from gmpy2 import invert
import libnum

e = 65537
n = 3063722943480635862237015121950954512389855637222268279562142439360092373772638451727868853897228017188009287997989686822326505963816355743751045839981623734324951907542470061214870877938345667445428799274729216487665512902821543660613371140582739693355049374075307925203465730389601758746721615119229450562856054135401000282972656280293087549115821475699821904403440347659526284524592016601374708799146492504125710267386604717353932221245458920934882010076768813518374136671178494756111675383329034142669899980752066580733483539249703449665382965798843404111880773840981973306922123554638583903318808646026150963883
c = 1893702332556285129715833178249948766640820056173780570677007145213596445254630012889699236155736800324933502446415186407909632789140125992824692017179103681425092386418797479952219681568195754688160375191024050569491383397224060174045371797275768530223432221460252759120509591464865791926840862114611672208438902892488878704864967513751405522118062827732160235469035655531992185997149368209429010016762576960972248958240651878560285806841878701901945221744091902653947560364942283301077395608980620408351811670796185806288241449971239536612761250415236225399223716711639959529979754889578964925028155331459750296227
p, q = [110884348586107266365898657364101883003745785631500488033253423256376926890429, 61166808060513244456035439636854096139839114052373310103599210439771425454931]

phi = (p-1)*(q-1)
d = invert(e, phi)
m = pow(c, d, p*q)
flag = libnum.n2s(int(m))
print(flag)
```

# linco2n

这题是[2019 Xp0int新生赛的lincoln](http://blog.leanote.com/post/xp0int/2019%E6%9A%A8%E5%8D%97%E5%A4%A7%E5%AD%A6-%E5%8D%8E%E4%B8%BA%E6%9D%AF-%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E5%A4%A7%E8%B5%9BWriteup)的魔改，咋看上去只是把参数换了和`times`改大了，但其实解题的方法有很大差别，毕竟21002^{100}2100是不能枚举的，也就不能用暴力计算的方法做了，而题目给了运算后的结果，就是说是存在高效算法计算`LCG`的，先说结果，其实这个`LCG`是存在通项公式的。

首先根据`rand`函数，有递推关系：

Statei+1=a⋅Statei+b(modn)\rm{State}_{i+1} = a·\rm{State}_i +b \pmod {n}
Statei+1​=a⋅Statei​+b(modn)

令`seed`是初始状态State0\rm{State}_0State0​，不妨先推出前几项找规律：

State1=a⋅State0+b(modn)State2=a⋅State1+b(modn)=a2⋅State0+b(a+1)(modn)State3=a3⋅State0+b(a2+a+1)(modn)State4=a4⋅State0+b(a3+a2+a+1)(modn)... ...\begin{aligned}
\rm{State}_1 &= a·\rm{State}_0 +b &\pmod {n} \\
\rm{State}_2 &= a·\rm{State}_1 +b &\pmod {n} \\
&= a^2·\rm{State}_0 + b(a+1) &\pmod {n} \\
\rm{State}_3 &= a^3·\rm{State}_0 + b(a^2+a+1) &\pmod {n} \\
\rm{State}_4 &= a^4·\rm{State}_0 + b(a^3+a^2+a+1) &\pmod {n} \\
...\ ...
\end{aligned}
State1​State2​State3​State4​... ...​=a⋅State0​+b=a⋅State1​+b=a2⋅State0​+b(a+1)=a3⋅State0​+b(a2+a+1)=a4⋅State0​+b(a3+a2+a+1)​(modn)(modn)(modn)(modn)(modn)​

明显每次迭代State0\rm{State}_0State0​前面的aaa次数加1（加到aia^iai），b(⋅)b(·)b(⋅)括号里增加一项ai−1a^{i-1}ai−1，然后推出通项公式：

Statei=ai⋅State0+b⋅∑k=0i−1ak(modn)\rm{State}_i = a^i·\rm{State}_0 + b·\sum_{k=0}^{i-1}a^k \pmod{n}
Statei​=ai⋅State0​+b⋅k=0∑i−1​ak(modn)

到这似乎还不算高效，因为需要从000到i−1i-1i−1的求和，但是观察会发现这其实是个数列的求和，即有求和公式∑k=0i−1ak=ai−1a−1\sum_{k=0}^{i-1}a^k = \frac{a^i-1}{a-1}∑k=0i−1​ak=a−1ai−1​，而且在模nnn下也适用（证明略），只是需要a−1a-1a−1在模nnn下有逆，简单check一下是有的。所以进一步化简：

Statei=ai⋅State0+b⋅(ai−1)⋅(a−1)−1(modn)\rm{State}_i = a^i·\rm{State}_0 + b·(a^i-1)·(a-1)^{-1} \pmod{n}
Statei​=ai⋅State0​+b⋅(ai−1)⋅(a−1)−1(modn)

现在知道的是State2100+1\rm{State}_{2^{100}+1}State2100+1​（注意`__str__`里做了一次`rand`），需要求State0\rm{State}_0State0​，即整理下上式：

State0=a−i⋅(State2100+1−b⋅(ai−1)⋅(a−1)−1)\rm{State}_0 = a^{-i} · (\rm{State}_{2^{100}+1} - b·(a^i-1)·(a-1)^{-1})
State0​=a−i⋅(State2100+1​−b⋅(ai−1)⋅(a−1)−1)

参考Exp：

```python
from gmpy2 import invert
import libnum

a = 0x7d62d58188f9ab4ebd1a55620bd5152960eacc0016b2ae6241136979da8b59d3
b = 0xb6e6d2e6c34d71878e596b5ef97ce76ec63a09e279ff961ea86c845951063074
n = 0x5105b78d4fbfe202ee2e4c02aba41d59f435143897286ec801dfb307da928aa636b4b8524625a5117dea790a518e39f7e4cf240f414e6b61871ee56cd0d7cc17

times = 2 ** 100
x = times + 1
c = 0x9746d7770d1296870dbd8eaf03658d3e3ca2ceb5e28988ecc0557bdd0d44d811cacda444c91cafde598bf26ff108bfe36ca6e71f088f1eb2d648d59b3d96ab7
seed = (c - b*(pow(a, x, n)-1)*invert(a-1, n)) * pow(invert(a, n), x, n) % n
flag = libnum.n2s(int(seed))
print(flag)
```

另外在验题的时候，[@M0D1](https://m0d1.top/)提供了一种线性代数解法的思路，其实就是类似Fibonacci通项的求法：

[ab01][Statei1]=[a⋅Statei+b0⋅Statei+1]=[Statei+11]\begin{bmatrix} a & b \\ 0 & 1 \end{bmatrix}
\begin{bmatrix} \rm{State}_{i} \\ 1 \end{bmatrix} =
\begin{bmatrix} a·\rm{State}_{i}+b \\ 0·\rm{State}_{i}+1 \end{bmatrix} =
\begin{bmatrix} \rm{State}_{i+1} \\ 1 \end{bmatrix}
[a0​b1​][Statei​1​]=[a⋅Statei​+b0⋅Statei​+1​]=[Statei+1​1​]

从初始项开始即：

[ab01]i[State01]=[Statei1]\begin{bmatrix} a & b \\ 0 & 1 \end{bmatrix}^i
\begin{bmatrix} \rm{State}_{0} \\ 1 \end{bmatrix} =
\begin{bmatrix} \rm{State}_{i} \\ 1 \end{bmatrix}
[a0​b1​]i[State0​1​]=[Statei​1​]

所以：

[State01]=[ab01]−(2100+1)[State2100+11]=[lcg1]\begin{bmatrix} \rm{State}_{0} \\ 1 \end{bmatrix} =
\begin{bmatrix} a & b \\ 0 & 1 \end{bmatrix}^{-(2^{100}+1)}
\begin{bmatrix} \rm{State}_{2^{100}+1} \\ 1 \end{bmatrix} =
\begin{bmatrix} \rm{lcg} \\ 1 \end{bmatrix}
[State0​1​]=[a0​b1​]−(2100+1)[State2100+1​1​]=[lcg1​]
