---
title: 主席树的学习
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2022/04/02/hjtTree
published_at: '2022-04-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 主席树应用之一：区间第k大，中间还有用到vector离散化
license: 版权归原作者所有
content_hash: sha256:c1a686b65bf9c7d4b1d7665fdfeba3753fecdd54ee0fc53032e16d9afaf9d7e1
---

> **原文标题**：主席树的学习
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2022/04/02/hjtTree>
> **发布日期**：2022-04-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

主席树应用之一：区间第k大，中间还有用到vector离散化

```c++
#include<iostream>
#include<cstdio>
#include<algorithm>
#include<vector>
using namespace std;
const int maxn=2e5+10;
vector<int>v;
typedef struct A{
    int l,r,sum;
    //l为一个离散化变量的左边界，r为右边界，都是对于值域而言的，sum存储数值在[l,r]区间内的数的个数
}node;
node tree[maxn*20];
inline int getid(int x){
    return lower_bound(v.begin(),v.end(),x)-v.begin()+1;
}
inline int read(){
    int a=0,po=1;char ch=getchar();
    while(!isdigit(ch)&&ch!='-') ch=getchar();
    if (ch=='-') po=-1,ch=getchar();
    while (isdigit(ch)) a=a*10+ch-'0',ch=getchar();
    return a*po;
}
int n,m,a[maxn],root[maxn],cnt;//n,m如题意所示，a为原数组，cnt为已分配节点数量
inline void insert(int l,int r,int pre,int &now,int p){
    tree[++cnt]=tree[pre];
    now=cnt;
    tree[now].sum++;
    if(l==r)return;
    int m=l+r>>1;
    if(p<=m)insert(l,m,tree[pre].l,tree[now].l,p);
    else insert(m+1,r,tree[pre].r,tree[now].r,p);
}
int query(int l,int r,int start,int end,int k){
    if(l==r)return l;
    int m=l+r>>1;
    int tmp=tree[tree[end].l].sum-tree[tree[start].l].sum;
    if(k<=tmp)return query(l,m,tree[start].l,tree[end].l,k);
    else return query(m+1,r,tree[start].r,tree[end].r,k-tmp);
}
int main(){
     n=read(),m=read();
    for(int i=1;i<=n;i++)
        v.push_back(a[i]=read());
    sort(v.begin(),v.end());
    v.erase(unique(v.begin(),v.end()),v.end());
    for(int i=1;i<=n;i++){
        insert(1,v.size(),root[i-1],root[i],getid(a[i]));
    }
    int l,r,k;

    while(m--){
        l=read(),r=read(),k=read();
        cout<<v[query(1,v.size(),root[l-1],root[r],k)-1]<<endl;
    }
    return 0;
}
```
