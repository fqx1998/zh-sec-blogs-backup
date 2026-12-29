---
title: 洛谷P2357题解
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/78385207
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags:
- 数据结构
- 线段树
- 题解
summary: 封面来源 Pixiv tragic heroine-74016100 线段树模板题，区间修改，区间求和 第一个墓碑其实和后面几块处理方法相同，相当于对$[1,1]$操作 1 2 3 4 5 6 7 8 9 10 11 12 13
  14 15
license: 版权归原作者所有
content_hash: sha256:d7294767e1575eed5221907c0c85bbfccfd87ae2a8081f4493d88abb4fa120b5
---

> **原文标题**：洛谷P2357题解
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/78385207>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

封面来源

Pixiv tragic heroine-74016100

线段树模板题，区间修改，区间求和

第一个墓碑其实和后面几块处理方法相同，相当于对操作

```cpp
#include<bits/stdc++.h>
#define int long long
#define FOR(i,l,r) for(register int i=l;i<=r;i++)
#define mid ((l+r)>>1)
#define differ(a,b) (b-a+1)
#define lc p<<1
#define rc p<<1|1
using namespace std;
// #define FOR(i,l,r) for(register int i=l;i<=r;i++)
const int N = 2e5+7;
int n,f;
struct SGN{
    int sum,lz;
}nd[N<<2];
int fs[N];
int ma;//
void pushup(int p){
    nd[p].sum=nd[lc].sum+nd[rc].sum;
}
void build(int p,int l,int r){
    if(l==r){
        nd[p].sum=fs[l];
        return;
    }
    build(lc,l,mid);
    build(rc,mid+1,r);
    pushup(p);
}
void pushdown(int p,int l,int r){
    if(nd[p].lz){
        nd[lc].lz+=nd[p].lz;
        nd[rc].lz+=nd[p].lz;
        nd[lc].sum+=nd[p].lz*differ(l,mid);
        nd[rc].sum+=nd[p].lz*differ((mid+1),r);
        nd[p].lz=0;
    }
}
void update(int p,int l,int r,int x,int y,int k){
    if(x<=l&&y>=r){
        nd[p].sum+=differ(l,r)*k;
        nd[p].lz+=k;
    }
    else{
        pushdown(p,l,r);
        if(x<=mid){
            update(lc,l,mid,x,y,k);
        }
        if(y>mid){
            update(rc,mid+1,r,x,y,k);
        }
        pushup(p);
    }
}
int Qsum(int p,int l,int r,int x,int y){
    if(l>=x&&r<=y){
        return nd[p].sum;
    }
    pushdown(p,l,r);
    int ans = 0;
    if(x<=mid){
        ans+=Qsum(lc,l,mid,x,y);
    }
    if(y>mid){
        ans+=Qsum(rc,mid+1,r,x,y);
    }
    return ans;
    // return Qsum(lc,l,mid,x,y)+Qsum(rc,mid+1,r,x,y);
}
signed main(){
#ifdef LOCAL
freopen("1.in","r",stdin);
#endif
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>f;
    FOR(i,1,n){
        cin>>fs[i];
    }
    build(1,1,n);
    int op;
    FOR(i,1,f){

        cin>>op;
        if(op==1){
            int l,r,k;
            cin>>l>>r>>k;
            update(1,1,n,l,r,k);
        }
        if(op==2){
            int k;
            cin>>k;
            update(1,1,n,1,1,k);
        }
        if(op==3){
            int k;
            cin>>k;
            update(1,1,n,1,1,-k);
        }
        if(op==4){
            int l,r;
            cin>>l>>r;
            cout<<Qsum(1,1,n,l,r)<<endl;
        }
        if(op==5){
            cout<<Qsum(1,1,n,1,1)<<endl;
        }
    }
}

```
