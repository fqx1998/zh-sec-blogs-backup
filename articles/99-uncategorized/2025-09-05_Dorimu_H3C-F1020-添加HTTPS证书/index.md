---
title: H3C F1020 添加HTTPS证书
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/09/05/h3c-f1020-https
published_at: '2025-09-05'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: H3C F1020 V7版本自行签发root证书和IP证书并导入设备。
license: 版权归原作者所有
content_hash: sha256:5256fc0cdffe99043a3949981f62815879e5f632836c5237ae70c12c75c8aaa2
---

> **原文标题**：H3C F1020 添加HTTPS证书
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/09/05/h3c-f1020-https>
> **发布日期**：2025-09-05 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

83 字

1 分钟

H3C F1020 添加HTTPS证书

2025-09-05

[网络](/archive/?category=%E7%BD%91%E7%BB%9C)

/

 [H3C](/archive/?tag=H3C)

/

 [证书](/archive/?tag=%E8%AF%81%E4%B9%A6)

/

 [HTTPS](/archive/?tag=HTTPS)

统计加载中...

当前是H3C的V7版本，先自行签发root证书和IP证书。

> 因为H3C系统对于PEM文件的读取机制，我们还需要在记事本中将 `key.pem` 与 `cert.pem` 两个文件的内容组合到一起，生成 `mix.pem` 文件。

上传文件到flash，进入CLI页面的System-view：

```pgsql
// 配置pki domain server，关闭证书检查（或者在web界面取消勾选检查证书是否已经被CA吊销，否则会提示无法获取证书撤销列表）pki domain serverundo crl check enable
// 导入根证书pki import domain server pem ca filename root_cert.pem
// 导入子证书pki import domain server pem local filename mix.pem
// 配置SSL服务器端策略ssl server-policy mysslpki-domain server
undo ip http enableundo ip https enable
// 绑定ip https ssl-server-policy myssl
ip http enableip https enable
```

H3C F1020 添加HTTPS证书

<https://blog.dorimu.cn/2025/09/05/h3c-f1020-https/>

作者

Dorimu

发布于

2025-09-05

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[自建Umami访问统计服务并通过分享链接进行博客公开统计](/posts/umami-share-stats/) [部署k8s](/posts/install-k8s/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
