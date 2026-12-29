---
title: 洛谷P5367题解
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/146b4e9d
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 哈希
- 数据结构
- 树状数组
- 题解
summary: 封面来源 Pixiv carbonated chiwawa-68295064 康托展开可以用来求哈希 公式 $$ X = \sum^n_{i-1}A[i]\times(n-i)!+1 $$ 然后还要用树状数组优化 1 2 3
  4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21...
license: 版权归原作者所有
content_hash: sha256:6004798a254d4b1506ac0ff577e772662f28f65d57639ff07c8c5fea0cb9bc33
---

> **原文标题**：洛谷P5367题解
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/146b4e9d>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

封面来源

Pixiv carbonated chiwawa-68295064

康托展开可以用来求哈希

公式

然后还要用树状数组优化

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod = 998244353;
const int N = 1000010;
int fac[N]={1,1},a[N],c[N];
int n;
inline int lowbit(int x){
    return x&(-x);
}
inline void modify(int p){
    while(p<=n){
        ++c[p];
        p+=lowbit(p);
    }
    return;
}
inline int ask(int p){
    int s =0 ;
    while(p){
        s+=c[p];
        p-=lowbit(p);
    }
    return s;
}
signed main(){
    int s=0;
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    for(int i=2;i<=n;i++){
        fac[i]=(fac[i-1]*i)%mod;
    }
    for(int i=1;i<=n;i++){
        (s+=(fac[n-i])*(a[i]-1-ask(a[i]-1))%mod)%=mod;
        modify(a[i]);
    }
    cout<<s+1<<endl;
}

```
