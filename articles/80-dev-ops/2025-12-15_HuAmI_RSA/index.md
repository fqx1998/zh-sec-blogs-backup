---
title: RSA
author: HuAmI
blog_name: HuAmI
blog_url: https://hua-m1.github.io/
source_url: https://hua-m1.github.io/2025/12/15/RSA
published_at: '2025-12-15'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Hexo Theme Redefine
- Basics
summary: Hexo Theme Redefine, Redefine Your Hexo Journey.
license: 版权归原作者所有
content_hash: sha256:82ff8c7e2a5e7207802ad9c75e02266a24e3101e107724f082492422865d7142
---

> **原文标题**：RSA
> **作者 / 博客**：HuAmI（[HuAmI](https://hua-m1.github.io/)）
> **原文链接**：<https://hua-m1.github.io/2025/12/15/RSA>
> **发布日期**：2025-12-15 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

RSA算法是一种非对称加密算法，它依赖于大数因子分解的难度，通过一对密钥（公钥和私钥）来实现数据的加密和解密。RSA算法的核心是两个大质数的选择和一系列数学运算。
密钥生成过程

RSA算法的密钥生成过程涉及以下步骤：
选择两个大质数 (p) 和 (q)，并计算它们的乘积 (N = p * q)，这个 (N) 将作为公钥和私钥的一部分。
计算欧拉函数 (\Phi(N) = (p-1) * (q-1))。
选择一个整数 (e)，使得 (1 < e < \Phi(N)) 且 (e) 与 (\Phi(N)) 互质，这个 (e) 将作为公钥的另一部分。
计算 (e) 的乘法逆元 (d)，使得 (d * e≡1(mod\Phi(N)))，这个 (d) 将作为私钥。
加密和解密过程

加密和解密的数学表达式分别为：
加密：(C = M^e \mod N)
解密：(M = C^d \mod N)
其中，(M) 是明文，(C) 是密文，(e) 和 (N) 组成公钥，(d) 和 (N) 组成私钥。
数学证明

RSA算法的正确性基于数学证明，其中涉及到欧拉定理和模运算的性质。证明的核心是展示加密后的密文通过解密可以得到原始的明文，即 (M^{ed} \mod N = M)。
实现示例

以下是RSA算法的一个简化实现示例，展示了密钥生成、加密和解密的过程：

```iseeu
from sympy import isprime, mod_inverse
```

# 生成两个大质数p和q

```iseeu
while True:
num = random.getrandbits(512)
if isprime(num):
return num

p = generate_large_prime()
q = generate_large_prime()
```

# 计算N和Phi(N)

```iseeu
Phi_N = (p - 1) * (q - 1)
```

# 选择e

```iseeu
while math.gcd(e, Phi_N) != 1:
e = random.randrange(1, Phi_N)
```

# 计算d

```iseeu
d = mod_inverse(e, Phi_N)
```

# 公钥和私钥

```iseeu
private_key = (d, N)
```

# 加密和解密函数

```iseeu
e, N = public_key
ciphertext = [pow(ord(char), e, N) for char in plaintext]
return ciphertext

def decrypt(ciphertext, private_key):
d, N = private_key
plaintext = ’‘.join([chr(pow(char, d, N)) for char in ciphertext])
return plaintext
```

# 测试加密和解密

```iseeu
ciphertext = encrypt(plaintext, public_key)
decrypted_text = decrypt(ciphertext, private_key)

print(f’明文: {plaintext}‘)
print(f’加密后的密文: {ciphertext}‘)
print(f’解密后的明文: {decrypted_text}‘)
```

在这个示例中，我们首先生成了两个大质数 (p) 和 (q)，然后计算了 (N) 和 (\Phi(N))。接着，我们选择了一个与 (\Phi(N)) 互质的整数 (e) 作为公钥的一部分，并计算了 (e) 的乘法逆元 (d) 作为私钥。最后，我们定义了加密和解密函数，并对一个简单的明文进行了加密和解密操作。
