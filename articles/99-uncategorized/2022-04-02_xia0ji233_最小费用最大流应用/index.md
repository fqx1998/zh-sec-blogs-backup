---
title: 最小费用最大流应用
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2022/04/02/%E6%9C%80%E5%B0%8F%E8%B4%B9%E7%94%A8%E6%9C%80%E5%A4%A7%E6%B5%81%E5%BA%94%E7%94%A8
published_at: '2022-04-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 一道小思维题
license: 版权归原作者所有
content_hash: sha256:7ad7255863300731612ce891568dca86ba15bd778781caa79ffcd17235674a93
---

> **原文标题**：最小费用最大流应用
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2022/04/02/%E6%9C%80%E5%B0%8F%E8%B4%B9%E7%94%A8%E6%9C%80%E5%A4%A7%E6%B5%81%E5%BA%94%E7%94%A8>
> **发布日期**：2022-04-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一道小思维题

题目描述

![](./images/01.webp)

```c++
#include<bits/stdc++.h>
#define maxn 6000
using namespace std;
struct eee{
    int to;
    int w;
    int next;

}e[maxn*3000];
int root[maxn],cnt=1,dep[maxn];
int n,m,q,x,y;
queue<int>que;

int rd() {
  int x = 0, w = 1;
  char ch = 0;
  while (ch < '0' || ch > '9') {
    if (ch == '-') w = -1;
    ch = getchar();
  }
  while (ch >= '0' && ch <= '9') {
    x = x * 10 + (ch - '0');
    ch = getchar();
  }
  return x * w;
}
inline void add(int x,int y,int w){
    e[++cnt]={y,w,root[x]};
    root[x]=cnt;
}

bool bfs(){
    while(que.size())que.pop();
    memset(dep,0,sizeof(dep));
    dep[0]=1;
    que.push(0);
    while(que.size()){
        int u=que.front();
        que.pop();
        for(int i=root[u];i;i=e[i].next){
            int w=e[i].w,v=e[i].to;
            if(!w||dep[v])continue;
            dep[v]=dep[u]+1;
            que.push(v);
        }

    }
    return dep[2*n+1];
}

int Dinic(int u,int in){
    if(u==2*n+1)return in;
    int ans=0;
    for(int i=root[u];i;i=e[i].next){
        int v=e[i].to,w=e[i].w;
        if(dep[v]>dep[u]&&w){
            int res=Dinic(v,min(in,w));
            e[i].w-=res;
            e[i^1].w+=res;
            in-=res;
            ans+=res;
            if(!in)return ans;
        }

    }
    if(ans==0)dep[u]=0;
    return ans;

}

int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);

    n=rd();
    m=rd();
    q=rd();
    while(m--){
        x=rd();
        add(0,x,1);
        add(x,0,0);
    }
    for(int i=1;i<=n;i++){
        add(i,i+n,1);
        add(i+n,i,0);
        x=rd();
        while(x--){
            y=rd();
            add(i+n,y,1);
            add(y,i+n,0);
        }
    }
    while(q--){
        x=rd();
        add(x+n,2*n+1,1);
        add(2*n+1,x+n,0);
    }

    int ans=0;
    while(bfs()){
        ans+=Dinic(0,0x7fffffff);
    }
    cout<<ans<<endl;
    return 0;
}
```
