---
title: 【从0到0.1】对称密码随心笔记 | M0D1.TOP
author: 莫折眉
blog_name: 莫折眉的风暴枢纽 | M0D1.TOP
blog_url: https://m0d1.top/
source_url: https://m0d1.top/2022/03/11/blockcipher021
published_at: '2022-03-11'
archived_at: '2027-01-01'
category: 12-cryptography
tags:
- crypto
summary: 【从0到0.1】对称密码随心笔记
license: 版权归原作者所有
content_hash: sha256:fd6a9b74498ab80356177137afd98b97242ff2110ac727888ab8334c02a50412
---

> **原文标题**：【从0到0.1】对称密码随心笔记 | M0D1.TOP
> **作者 / 博客**：莫折眉（[莫折眉的风暴枢纽 | M0D1.TOP](https://m0d1.top/)）
> **原文链接**：<https://m0d1.top/2022/03/11/blockcipher021>
> **发布日期**：2022-03-11 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

我对对称其实并不熟悉，缓更

欢迎捉虫！

# 0. 前言

# 1. 密码分析

不讨论侧信道攻击和故障攻击

## 1.1. 差分分析

对于一个加密函数 EEE ，

令(P,P∗)(P,P^*)(P,P∗)为明文对，则PPP和P∗P*P∗的差分值定义为

ΔP=P⊕P∗\Delta P = P \oplus P^*ΔP=P⊕P∗

于是

P∗=P⊕ΔPP^* = P \oplus \Delta PP∗=P⊕ΔP

ΔC=E(P)⊕E(P∗)=E(P)⊕E(P⊕ΔP)\Delta C = E(P) \oplus E(P^*) = E(P) \oplus E(P \oplus \Delta P)ΔC=E(P)⊕E(P∗)=E(P)⊕E(P⊕ΔP)

上述性质可以用来恢复密钥，通常用在选择明文攻击中。

我们依此法表示加密过程：

E=ρr⋅...⋅ρ2⋅ρ1E = \rho_r \cdot ...\cdot \rho_2 \cdot \rho_1E=ρr​⋅...⋅ρ2​⋅ρ1​

ρi\rho_iρi​ 表示第iii轮的轮函数 ，r 表示最后一轮

令明文 P1=PP_1 = PP1​=P (可以理解为经过第0轮的轮函数输出的值)

则有 Pi+1=ρi(Pi)P_{i+1} = \rho_i(P_i)Pi+1​=ρi​(Pi​)

不难推出

密文 C=Pr+1=ρr(Pr)C = P_{r+1} = \rho_r(P_r)C=Pr+1​=ρr​(Pr​) （可以理解为经过第r轮的轮函数输出的值）

类似地，Pi∗P_i^*Pi∗​ 和 C∗C_*C∗​ 是另一串明文P∗P^*P∗ 使用**相同的密钥**若干轮加密后的结果

为简化讨论，我们令

δi=ΔPi,Δ=ΔP1,and ∇=ΔPr+1\delta_i = \Delta P_i , \Delta = \Delta P_1 , and\ \nabla = \Delta P_{r+1}δi​=ΔPi​,Δ=ΔP1​,and ∇=ΔPr+1​

即第iii轮差分用δi\delta_iδi​ 表示，明文差分值用 Δ\DeltaΔ 表示 ，密文差分值用 ∇\nabla∇ 表示.

用 pip_ipi​表示 δi→δi+1\delta_i \rightarrow \delta_{i+1}δi​→δi+1​的概率，即

pi=Pρi(δi,δi+1)=P[ρi(x+δi)−ρi(x)=δi+1]p_i = \mathcal{P}_{\rho_i}(\delta_i,\delta_{i+1}) = \mathcal{P}[\rho_i(x+\delta_i)-\rho_i(x) = \delta_{i+1}]pi​=Pρi​​(δi​,δi+1​)=P[ρi​(x+δi​)−ρi​(x)=δi+1​]

也就是

“已知第iii轮输出值的差分值是δi\delta_{i}δi​，求第i+1i+1i+1轮的输出值的差分值是δi+1\delta_{i+1}δi+1​”的概率

于是我们有 差分特征：

# 参考

***A Salad of Block Ciphers:The State of the Art in Block Cipher and their Analysis***

[密码学学习笔记 之 差分分析入门篇——四轮DES | Van1sh的小屋](https://jayxv.github.io/2021/07/16/%E5%AF%86%E7%A0%81%E5%AD%A6%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%E4%B9%8B%E5%B7%AE%E5%88%86%E5%88%86%E6%9E%90%E5%85%A5%E9%97%A8%E7%AF%87%E2%80%94%E2%80%94%E5%9B%9B%E8%BD%AEDES/)
