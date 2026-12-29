---
title: 快速幂（模板）
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/b9452287
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 快速幂
summary: 封面来源 Pixiv 七色の人形遣い-28669466 只放函数部分 1 2 3 4 5 6 7 8 9 10 11 12 int Qpow(int a,int b){ //计算a的b次方 int ans=1; while(b){
  if(b&1){ ans*=a; } a=a*a; b>>=1; } return an...
license: 版权归原作者所有
content_hash: sha256:49246b17330230a19593c13117cd6383001a7db8134f7e7315f961e5b62c7fa3
---

> **原文标题**：快速幂（模板）
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/b9452287>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

封面来源

Pixiv 七色の人形遣い-28669466

只放函数部分

```cpp
int Qpow(int a,int b){
//计算a的b次方
int ans=1;
while(b){
if(b&1){
ans*=a;
}
a=a*a;
b>>=1;
}
return ans;
}

```
