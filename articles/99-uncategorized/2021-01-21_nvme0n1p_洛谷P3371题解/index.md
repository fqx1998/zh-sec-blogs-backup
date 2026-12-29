---
title: 洛谷P3371题解
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/b60f0b7e
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 图论
- 最短路
- 题解
summary: 封面来源 Pixiv elevenses-66979494 SPFA 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29
  30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45...
license: 版权归原作者所有
content_hash: sha256:84014e8aa95b03f031b351fb48a431c3152c80201e38390bb08471217d9c4949
---

> **原文标题**：洛谷P3371题解
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/b60f0b7e>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

封面来源

Pixiv elevenses-66979494

SPFA

```cpp
#include<bits/stdc++.h>
#define FOR(i,l,r) for(register int i=l;i<=r;i++)
#define Graph(u) for(register int i=head[u];i;i=e[i].next)
using namespace std;

const int N=1e4+7,M = 5e5+5;
const int inf=2147483647;
int n,m,s;
bool trap[N];
struct Edge{
    int u,v,w,next;
}e[M];
int tot,head[M];
inline void addEdge(int u,int v,int w){
e[++tot].u=u;
e[tot].v=v;
e[tot].w=w;
e[tot].next=head[u];
head[u]=tot;
}
int dis[N],vis[N];
void spfa(int s){
    queue<int> q;
    // q.push({1,k+1-trap[s]});
    // memset(dis,0x3f,sizeof(dis));
    FOR(i,1,n){
        dis[i]=inf;
    }
    dis[s]=0;
    q.push(s);
    while(!q.empty()){
        int u = q.front();
        q.pop();
        vis[u]=0;
        Graph(u){
            int v=e[i].v;
            if(dis[v]>dis[u]+e[i].w){
                dis[v]=dis[u]+e[i].w;
                if(!vis[v]){
                    q.push(v);
                    vis[v]=1;
                }
            }
        }
    }
}
int main(){
#ifdef LOCAL
freopen("1.in","r",stdin);
#endif
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>m>>s;
    FOR(i,1,m){
        int u,v,w;
        cin>>u>>v>>w;
        addEdge(u,v,w);
    }
    spfa(s);
    FOR(i,1,n){
        cout<<dis[i]<<" ";
    }
    return 0;
}

```
