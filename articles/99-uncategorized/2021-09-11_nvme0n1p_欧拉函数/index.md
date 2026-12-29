---
title: 欧拉函数
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/f60286b9
published_at: '2021-09-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 数论
summary: 定义 欧拉函数$\varphi(x)$表示不大于$x$的与$x$互质的正整数的数量。特别的，$\varphi(1)=1$。 $$ \begin{align*} & \varphi
license: 版权归原作者所有
content_hash: sha256:519a78f802fd035211465bd454ce4fa223fe2cbf6ee68ca1bd97b077b4b8c784
---

> **原文标题**：欧拉函数
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/f60286b9>
> **发布日期**：2021-09-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 定义

欧拉函数表示不大于的与互质的正整数的数量。特别的，。

## 性质

#### 1.

若是质数，则。

#### 2.

若，则

#### 3.

若互质，则

## 代码

既然公式都有了，那代码就很好写了

```cpp
int phi(int n){
    int res = n;
    for(int i=2;i*i<=n;i++){
        if(n%i==0)(res/=i)*=(i-1);
        while(n%i==0)n/=i;
    }
    if(n>1)(res/=n)*(n-1);
}

```

复杂度

可以用筛法来求

```cpp
int phi[MAXN];
void Init(int n){
    for(int i=1;i<=n;i++)phi[i]=i;
    for(int i=2;i<=n;i++)
        if(phi[i]==i)
            for(int j=i;j<=n;j+=i)phi[j]=phi[j]/i*(i-1);
}

```

复杂度

还可以优化

```cpp
int phi[MAXN],np[MAXN],primes[MAXN],m;
void Init(int n){
    phi[1]=1;
    for(int i=2;i<=n;i++){
        if(!np[i])primes[++m]=i,phi[i]=i-1;//性质一
        for(int j=1;j<=m;j++){
            int p = primes[j];
            if(p*i>n)break;
            np[p*i]=1;
            if(i%p==0)phi[p*i]=phi[i]*p;//性质二
            else phi[p*i]=phi[p]*phi[i];//性质三
        }
    }
}

```

这种做法用到了上面的三种性质，复杂度为。
