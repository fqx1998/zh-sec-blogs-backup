---
title: SSH Public Key
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2026/03/ssh-public-key
published_at: '2026-03-08'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Pubkey
summary: '这里放当前可用于加入 authorized_keys 的 SSH 公钥。 Raw URL Copy public key Raw URL: https://i.cauchy.top/keys/id_25519_akdk.pub
  Fingerprint: SHA256:F2BIJYZlOwsImHLKl7tcmDyESk...'
license: 版权归原作者所有
content_hash: sha256:4a191023d0ee9d14b3351684ea7c627183959ef3c0c3bbd8aa6850e4ff79a407
---

> **原文标题**：SSH Public Key
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2026/03/ssh-public-key>
> **发布日期**：2026-03-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

March 8, 2026

[#Pubkey](/tags/Pubkey/)

3 min read

这里放当前可用于加入 `authorized_keys` 的 SSH 公钥。

[Raw URL](/keys/id_25519_akdk.pub)
Copy public key

- Raw URL: [`https://i.cauchy.top/keys/id_25519_akdk.pub`](https://i.cauchy.top/keys/id_25519_akdk.pub)
- Fingerprint: `SHA256:F2BIJYZlOwsImHLKl7tcmDyESkT/IUo8XnkTL1d27xw`

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOkNHm/JN7O+ZjbeZbXma0XLcYTf+mrURpOoXBYdZZMW [email protected]
```

```bash
curl -fsSL https://i.cauchy.top/keys/id_25519_akdk.pub
```

```bash
curl -fsSL https://i.cauchy.top/keys/id_25519_akdk.pub >> ~/.ssh/authorized_keys
```

[#Pubkey](/tags/Pubkey/)
