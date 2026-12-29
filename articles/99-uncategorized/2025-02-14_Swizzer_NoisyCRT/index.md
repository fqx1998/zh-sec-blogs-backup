---
title: NoisyCRT
author: Swizzer
blog_name: Swizzer's Sound
blog_url: https://blog.swizzer.cc/
source_url: https://blog.swizzer.cc/blog/noisycrt
published_at: '2025-02-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 带噪声的CRT也不是不能恢复
license: 版权归原作者所有
content_hash: sha256:6cf8ec499d2156c57a34bf6da3413cc427e69c0f70963a7811f514d5419641de
---

> **原文标题**：NoisyCRT
> **作者 / 博客**：Swizzer（[Swizzer's Sound](https://blog.swizzer.cc/)）
> **原文链接**：<https://blog.swizzer.cc/blog/noisycrt>
> **发布日期**：2025-02-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Feb 14, 2025

3 min read

[crypto](/tags/crypto)  /

[lattice](/tags/lattice)

> "带噪声的CRT也不是不能恢复"

CRT一般是在已知

x≡a1(modp1)x\equiv{a_1}\pmod{p_1}x≡a1​(modp1​)

x≡a2(modp2)x\equiv{a_2}\pmod{p_2}x≡a2​(modp2​)

⋮\vdots⋮

x≡am(modpm)x\equiv{a_m}\pmod{p_m}x≡am​(modpm​)

时用于求

x≡a(mod∏pi)x\equiv{a}\pmod{\prod{p_i}}x≡a(mod∏pi​)

的解的方法。但是，如果已知的条件并非一一对应的(ai,pi)(a_i,p_i)(ai​,pi​)，而是经过了shuffle的呢？

Noisy CRT就是为了解决此种情况而提出的（一次shuffle就可以看作一次noise的掺入不是吗），这一点是基于一个观察：

我们在正常的CRT求解时，其实很像是在每个Zmod(Ni)\mathbb{Z}_{mod}(N_i)Zmod​(Ni​)里找了一个basis，最终用这些basis去线性表示我们最终的解。具体地来说，是这么一回事：

先取 TiT_iTi​ 符合

Ti≡1( mod pi)Ti≡0( mod pj≠i)\begin{array}{ll}
T_i \equiv 1 & \left(\bmod p_i\right) \\
T_i \equiv 0 & \left(\bmod p_{j \neq i}\right)
\end{array}Ti​≡1Ti​≡0​(modpi​)(modpj=i​)​

那么对于一个 x≡ai( mod pi)x \equiv a_i\left(\bmod p_i\right)x≡ai​(modpi​) 的系統，可以得出解为 x≡∑aiTi( mod ∏pi)x \equiv \sum a_i T_i\left(\bmod \prod p_i\right)x≡∑ai​Ti​(mod∏pi​) 。

默认情况下我们是用直接的CRT求T的，但是在noisy CRT情况下，因为经过了shuffle，所以我们需要再把TiT_iTi​摊开一下：
x≡∑i=1∑j=1δi,jri,jai(mod∏pi)x\equiv \sum_{i=1}\sum_{j=1}\delta_{i,j} r_{i,j}a_i\pmod{\prod{p_i}}x≡∑i=1​∑j=1​δi,j​ri,j​ai​(mod∏pi​)
其中ri,jr_{i,j}ri,j​是正常CRT下我们求出的T，δ\deltaδ在r和a对应时取1，不对应时取0。这时我们构造格

(∏pi0……0r1,1a1B0…0r1,2a10B⋱⋮⋮⋮⋱⋱0rm,man0…0B)\left(\begin{array}{ccccc}
\prod{p_i} & 0 & \ldots & \ldots & 0 \\
r_{1,1} a_1 & B & 0 & \ldots & 0 \\
r_{1,2} a_1 & 0 & B & \ddots & \vdots \\
\vdots & \vdots & \ddots & \ddots & 0 \\
r_{m, m} a_n & 0 & \ldots & 0 & B
\end{array}\right)​∏pi​r1,1​a1​r1,2​a1​⋮rm,m​an​​0B0⋮0​…0B⋱…​……⋱⋱0​00⋮0B​​

那么(x,δ→)(x,\overrightarrow{\delta})(x,δ)就在这个格子里,适当选取B优化我们的格子就很有可能规约出我们想要的x。

> 有线性组合的地方就有格！

以上的情况实际上是shuffle了以下CRT矩阵的列(并且是nx1大小的矩阵):

(N1 mod p1N2 mod p1⋯Nm mod p1N1 mod p2N2 mod p2⋯⋮N1 mod pn⋯Nm mod pn)\left(\begin{array}{ccccc}
N_1\bmod{p_1}&N_2\bmod{p_1}&\cdots&N_m\bmod{p_1}\\
N_1\bmod{p_2}&N_2\bmod{p_2}&\cdots&\\
\vdots\\
N_1\bmod{p_n}&\cdots& & N_m\bmod{p_n}
\end{array}\right)​N1​modp1​N1​modp2​⋮N1​modpn​​N2​modp1​N2​modp2​⋯​⋯⋯​Nm​modp1​Nm​modpn​​​

这种情况有一个很麻烦的地方——在摊平CRT矩阵时，每一行具体要乘上的rir_iri​是不确定的。
一般情况下我们遇见的noisy CRT是对以上CRT矩阵的行进行shuffle，这样每一行需要乘上的是确定的，那么摊平后LLL就变得更容易了。

不管怎么说，最终需要的格子都很大，所以规约的时候一般都需要flatter去加速。
