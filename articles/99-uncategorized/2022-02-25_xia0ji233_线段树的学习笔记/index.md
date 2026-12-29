---
title: 线段树的学习笔记
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2022/02/25/%E7%BA%BF%E6%AE%B5%E6%A0%91%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0
published_at: '2022-02-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 最近复习一下线段树的板子。
license: 版权归原作者所有
content_hash: sha256:aa90a5009d2e7e23e6bd3d811fd74ca78276e5c2d2cab97ef7f52e182618d62e
---

> **原文标题**：线段树的学习笔记
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2022/02/25/%E7%BA%BF%E6%AE%B5%E6%A0%91%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0>
> **发布日期**：2022-02-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近复习一下线段树的板子。

## 线段树

就随便写吧，就写给自己看看的，因为即便是我学过板子，也基本会交错很多次。首先一个就是一定在开头加上一句话：

```c++
#define int long long
```

然后就是push_down的操作，一定是有标记的时候已经加完了，push_down的时候就是把标记分发下去然后给子节点加上值和lazy标记。

在add操作的时候一定要加上先push_down再加。

## 线段树解决问题的范围

要求在线，并且含有区间加法和区间查询的操作，下面是洛谷的板子题并给出标程，也可以当板子用。

## 板子

```c++
#include<bits/stdc++.h>
#define int long long
#define maxn 1000005
using namespace std;
struct eee{
    int lazy;
    int l;
    int r;
    int sum;
    int operator+(const eee &a){
        return sum+a.sum;
    }
    int length(){
        return (r-l+1);
    }
    int mid(){
        return l+r>>1;
    }
}tree[maxn<<1];
int a[maxn],ans;
inline void build(int l,int r ,int now){
    tree[now].l=l;
    tree[now].r=r;
    if(l==r){
        tree[now].sum=a[l];
        return;
    }
    int mid=l+r>>1;
    build(l,mid,now<<1);
    build(mid+1,r,now<<1|1);
    tree[now].sum=tree[now<<1]+tree[now<<1|1];
}
inline void push_down(int now){
    //if(tree[now].l==tree[now].r)return;
    int lazy=tree[now].lazy;
    tree[now<<1].sum+=lazy*tree[now<<1].length();
    tree[now<<1].lazy+=lazy;
    tree[now<<1|1].sum+=lazy*tree[now<<1|1].length();
    tree[now<<1|1].lazy+=lazy;
    tree[now].lazy=0;

}
inline void add(int l,int r,int num,int i){
    if(l<=tree[i].l&&r>=tree[i].r){
        tree[i].sum+=num*(tree[i].r-tree[i].l+1);
        //tree[i].sum%=mod;
        tree[i].lazy+=num;
    }
    else{
        int mid=tree[i].l+tree[i].r>>1;
        if(tree[i].lazy)push_down(i);
        if(l<=mid)add(l,r,num,i<<1);
        if(r>mid)add(l,r,num,i<<1|1);
        tree[i].sum=(tree[i<<1].sum+tree[i<<1|1].sum);//%mod;
    }
}

inline void query(int l,int r,int i){
    if(l<=tree[i].l&&r>=tree[i].r){
        ans+=tree[i].sum;
    //    ans%=mod;
    }
    else{
        if(tree[i].lazy)push_down(i);
        int mid=tree[i].l+tree[i].r>>1;
        if(l<=mid)query(l,r,i<<1);
        if(r>mid)query(l,r,i<<1|1);
    }
}
void sync(){
    //freopen("1.in","r",stdin);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
}

signed main(){
    sync();
    int n,t;
    cin>>n>>t;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    build(1,n,1);
    while(t--){
        int op,x,y,z;
        cin>>op;
        if(op==1){
            cin>>x>>y>>z;
            add(x,y,z,1);
        }
        else{
            cin>>x>>y;
            ans=0;
            query(x,y,1);
            cout<<ans<<endl;
        }
    }
    return 0;
}
```
