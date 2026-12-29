---
title: 基于Diffie-Hellman的公钥加密
author: Crypto0
blog_name: Crypto0
blog_url: https://averbeih.github.io/
source_url: https://averbeih.github.io/2023/12/12/%E5%9F%BA%E4%BA%8EDiffie-Hellman%E7%9A%84%E5%85%AC%E9%92%A5%E5%8A%A0%E5%AF%86
published_at: '2023-12-11'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags: []
summary: 在那篇划时代的论文《New Directions in Cryptography》中，作者Diffie和Hellman虽然并没有提出一个实际的公钥密码加密算法，但却提出了一个可以在不安全信道中交换密钥的协议，这个密钥交换协议就是基于离散对数难题的。
license: 版权归原作者所有
content_hash: sha256:26d23a834baa8f742010e047e96a13135a1a809d1370e9d057043b54a5f34692
---

> **原文标题**：基于Diffie-Hellman的公钥加密
> **作者 / 博客**：Crypto0（[Crypto0](https://averbeih.github.io/)）
> **原文链接**：<https://averbeih.github.io/2023/12/12/%E5%9F%BA%E4%BA%8EDiffie-Hellman%E7%9A%84%E5%85%AC%E9%92%A5%E5%8A%A0%E5%AF%86>
> **发布日期**：2023-12-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在那篇划时代的论文《New Directions in Cryptography》中，作者Diffie和Hellman虽然并没有提出一个实际的公钥密码加密算法，但却提出了一个可以在不安全信道中交换密钥的协议，这个密钥交换协议就是基于离散对数难题的。

Diffie-Hellman密钥交换协议︰

1.首先通信双方Alice和Bob先共享两个公共参数，模数p和Z~~p~~​^*^,中的一个原根g。

1. Alice本地随机生成一个私钥a，并计算公钥A = g^a^，发送A给Bob
2. Bob在收到A后，也本地随机生成一个私钥b，并计算公钥B=g^b^，发送B给Alice;此外，Bob还可以计算共享密钥k = A^b^ = g^ab^
3. Alice收到Bob发过来的B后，也可以计算共享密钥k = B^a^ = g^ab^
   5．至此，密钥交换结束，双方都可以得到一份共享密钥
