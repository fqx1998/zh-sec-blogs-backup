---
title: 【助记】国密算法初探 | M0D1.TOP
author: 莫折眉
blog_name: 莫折眉的风暴枢纽 | M0D1.TOP
blog_url: https://m0d1.top/
source_url: https://m0d1.top/2022/03/01/smstudy
published_at: '2022-03-01'
archived_at: '2027-01-01'
category: 12-cryptography
tags:
- crypto
summary: 【助记】国密算法初探
license: 版权归原作者所有
content_hash: sha256:cec0cf25c2db01c0d9ea2461fca72412f5c235ff61f88f08a32c3be106619db1
---

> **原文标题**：【助记】国密算法初探 | M0D1.TOP
> **作者 / 博客**：莫折眉（[莫折眉的风暴枢纽 | M0D1.TOP](https://m0d1.top/)）
> **原文链接**：<https://m0d1.top/2022/03/01/smstudy>
> **发布日期**：2022-03-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

粗略看了《商用密码——应用与安全性评估》的第一章和第三章（第三章没看完）

工程性太强了，过目即忘，便有此文

# 0. 前言

官方文档还没看呢，慢慢来……

# 1. SM2椭圆曲线公钥密码算法

其实在置顶文章已经写过了，我搬运一遍。

……

SM2、SM9是我国颁布的商用密码标准算法中的公钥密码算法，下面介绍SM2

Alice与Bob事先协商好相同的公开参数，包括p,n,E and G

其中p是大素数，E是定义在GF§上的椭圆曲线群，G是E的生成元

## 1.1. SM2数字签名算法

①密钥生成

a) 随机数 d∈[1,n−2]d \in [1,n-2]d∈[1,n−2]

b) 计算 P=dGP = dGP=dG，并将 P 作为公钥公开，d 作为私钥保存

②签名

a) Alice 选取随机数 k∈[1,n−1]k \in [1,n-1]k∈[1,n−1]，计算 kG=(x1,y1)kG = (x_1,y_1)kG=(x1​,y1​)

b) 计算 r=(H(M)+x1) mod nr = (H(M)+x_1)\ mod\ nr=(H(M)+x1​) mod n，其中 M=ZA∣∣mM = Z_A || mM=ZA​∣∣m ，Z_A 是关于用户的可辨别标识、部分椭圆曲线系统参数和用户的公钥hash值，m是待签名信息，H为国家密码管理局核准的杂凑函数，如SM3；若 r=0 mod nr = 0\ mod\ nr=0 mod n 或 r+k=0 mod nr + k = 0\ mod\ nr+k=0 mod n，则重新选取随机数 kkk

c) 计算 s=(1+d)−1(k−rd) mod ns = (1+d)^{-1}(k-rd)\ mod\ ns=(1+d)−1(k−rd) mod n ; 若 s≡0s \equiv 0s≡0，则重新选取随机数 kkk ，否则，将 (r,s)(r,s)(r,s) 作为签名结果

③验签

a) Bob 收到 MMM 和 (r,s)(r,s)(r,s) 后，先检查 r,s∈[1,n−1]r,s \in [1,n-1]r,s∈[1,n−1] 且 r+s≠0 mod nr + s \neq 0\ mod\ nr+s​=0 mod n ；然后计算 (x1’,y1’)=sG+(r+s)P(x_1’,y_1’) = sG + (r+s)P(x1​’,y1​’)=sG+(r+s)P

b) 计算 r′=(H(M)+x1′) mod nr' = (H(M)+x_1')\ mod\ nr′=(H(M)+x1′​) mod n ；判断 r’ 与 r 是否相等，若相等则签名验证通过。

## 1.2. SM2密钥交换

|  | Alice | Bob |
| --- | --- | --- |
| pk | PAP_APA​ | PBP_BPB​ |
| sk | dAd_AdA​ | dBd_BdB​ |
| 唯一标识 | ZAZ_AZA​ | ZBZ_BZB​ |

Alice:

1)选取随机数 rA∈[1,n−1]r_A \in [1,n-1]rA​∈[1,n−1]，计算RA=rAG=(x2,y2)R_A = r_AG = (x_2,y_2)RA​=rA​G=(x2​,y2​) 并发送给Bob

Bob：

1)选取随机数 rB∈[1,n−1]r_B \in [1,n-1]rB​∈[1,n−1] ，计算 RB=rBG=(x3,y3)R_B = r_BG = (x_3,y_3)RB​=rB​G=(x3​,y3​) 并发送给Alice

2)计算 xB=2w+(x3∧(2w−1))x_B = 2^w + (x_3 \land (2^w-1))xB​=2w+(x3​∧(2w−1)) 和 tB=(dB+xBrB) mod nt_B = (d_B + x_Br_B)\ mod\ ntB​=(dB​+xB​rB​) mod n

3)验证接收到的 RAR_ARA​ 是椭圆曲线 EEE 上的点，验证通过后计算 xA=2w+(x2∧(2w−1))x_A = 2^w + (x_2 \land (2^w-1))xA​=2w+(x2​∧(2w−1))

4)计算 V=tB(PA+xARA)=(xV,yV)V = t_B(P_A + x_AR_A) = (x_V,y_V)V=tB​(PA​+xA​RA​)=(xV​,yV​)；若 V 是椭圆曲线 E 上的无穷远点，则重新选取 rBr_BrB​

5)计算 KB=KDF(xV∣∣yV∣∣ZA∣∣ZB,klen)K_B = KDF(x_V||y_V||Z_A||Z_B,klen)KB​=KDF(xV​∣∣yV​∣∣ZA​∣∣ZB​,klen)

Alice:

2)计算 xA=2w+(x2∧(2w−1))x_A = 2^w + (x_2 \land (2^w-1))xA​=2w+(x2​∧(2w−1)) 和 tA=(dA+xArA) mod nt_A = (d_A+x_Ar_A)\ mod\ ntA​=(dA​+xA​rA​) mod n

3)验证接收到的 RBR_BRB​ 是椭圆曲线上的点，验证通过后计算 xB=2w+(x3∧(2w−1))x_B = 2^w + (x_3 \land (2^w-1))xB​=2w+(x3​∧(2w−1))

4)计算 U=tA(PB+xBRB)=(xU,yU)U = t_A(P_B+x_BR_B) = (x_U,y_U)U=tA​(PB​+xB​RB​)=(xU​,yU​) ; 若 U 是椭圆曲线 E 上的无穷远点，则重新选取 rAr_ArA​,重新协商。

5)计算 KA=KDF(xU∣∣yU∣∣ZA∣∣ZB,klen)K_A = KDF(x_U||y_U||Z_A||Z_B,klen)KA​=KDF(xU​∣∣yU​∣∣ZA​∣∣ZB​,klen)

经过以上协商，Alice与Bob共享密钥 KA=KBK_A = K_BKA​=KB​

## 1.3. SM2公钥加密算法

M：比特长度为mlen的明文

EncEncEnc

1）选取随机数 l∈[1,n−1]l \in [1,n-1]l∈[1,n−1] , 分别计算 C1=lG=(x4,y4) and lP=(x5,y5)C_1 = lG = (x_4,y_4)\ and\ lP = (x_5,y_5)C1​=lG=(x4​,y4​) and lP=(x5​,y5​)

2）计算 e=KDF(x5∣∣y5,mlen)e = KDF(x_5||y_5,mlen)e=KDF(x5​∣∣y5​,mlen)

3）计算 C2=M⊕eC_2 = M \oplus eC2​=M⊕e 和 C3=H(x5∣∣M∣∣y5)C_3 = H(x_5||M||y_5)C3​=H(x5​∣∣M∣∣y5​)

4）输出密文 C=C1∣∣C3∣∣C2C = C_1||C_3||C_2C=C1​∣∣C3​∣∣C2​

DecDecDec

1）验证 C1C_1C1​ 是否在椭圆曲线上，计算 d∗C1=(x5,y5)d*C_1 = (x_5,y_5)d∗C1​=(x5​,y5​)

2）计算 e=KDF(x5∣∣y5,mlen)e = KDF(x_5||y_5,mlen)e=KDF(x5​∣∣y5​,mlen)

3）计算 M=C2⊕eM = C_2 \oplus eM=C2​⊕e

4）计算 C3′=H(x5∣∣M∣∣y5)C_3' = H(x_5||M||y_5)C3′​=H(x5​∣∣M∣∣y5​) ，并验证 C3′=C3C_3' = C_3C3′​=C3​ 是否成立

输出明文 M

# 2. SM3密码杂凑算法

# 3. SM4分组密码算法

# 4. SM9标识密码算法

![](./images/01.webp)

最近在实验室打工，负责研究有限域层运算

## 有限域层

有限域层包括有限域下的模加、模减、模乘、模逆。其中模乘占据SM9系统接近7成的运算量，因此模乘的效率改善尤为重要。

# 5. ZUC序列密码算法

# 参考

[SM国产密码算法 — 晓鹿 (alienx.cn)](https://blog.alienx.cn/2020/12/06/E12061503/)

《商用密码——应用与安全性评估》
