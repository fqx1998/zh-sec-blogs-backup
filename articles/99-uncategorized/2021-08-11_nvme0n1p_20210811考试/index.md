---
title: 20210811考试
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/8df3431c
published_at: '2021-08-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 测试
- 题解
summary: 封面来源 bathroom-95649046 20210811考试 T1 补票 企鹅国最近开通了高铁，高铁一共有$ M $站（站台编号从$ 1$ 到 $M$），第 $i $站和第 $i+1$ 站之间 的距离是$Ai$
license: 版权归原作者所有
content_hash: sha256:38be3d6d8c84c0131c2eaad3ac1248c2138e53c9437b11ce7d426df6e14f0ec5
---

> **原文标题**：20210811考试
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/8df3431c>
> **发布日期**：2021-08-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

封面来源

bathroom-95649046

20210811考试

## T1

> 补票

> 企鹅国最近开通了高铁，高铁一共有站（站台编号从$ 1Mi i+1AiNiSiTiWi LWL × WN$​ 只企鹅一共需要花多少钱补票

模拟题，维护站点间距离的前缀和，可以在​时间内求出​到​​距离

```cpp
#include<bits/stdc++.h>
#define int long long
#define FOR(i,l,r) for(register int i=l;i<=r;i++)
using namespace std;
const int N = 1e5+7,M=1e5+7;
int n,m;
int a[M];
int sum;
inline int calc(int s,int t,int w){
    return w*(a[t]-a[s]);
}
signed main(){
    cin>>n>>m;
    a[1]=0;
    FOR(i,2,m){
        cin>>a[i];
        a[i]+=a[i-1];
    }
    FOR(i,1,n){
        int s,t,w;
        cin>>s>>t>>w;
        sum+=calc(s,t,w);
    }
    cout<<sum<<endl;
    return 0;
}

```

## T2

> N 个数排成一列，zxn 和 fsf 轮流进行以下操作，zxn 先手： 假设目前还剩 M 个数（M>=2），操作者任选一个整数 K（2<=K<=M），将当前数列的最左边 K 个数擦去，并在最左边添上一个新的数，这个新的数等于刚刚擦去的所有数的和。 每一次操作，操作者都可以得到一个分数，这个分数等于新添上去的数的值。 当数列只剩一个数时，游戏结束。 zxn 和 fsf 都是无限聪明的，她们都希望自己所有操作的得分和减去对方所有 操作的得分和的值最大。那么，最后 zxn 的得分和会比 fsf

一道搬运题。原题[CF731E](https://www.luogu.com.cn/problem/CF731E),大概方法就是dp

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 2e5+10;
int a[N],f[N],n;
int main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        a[i]+=a[i-1];
    }
    int ans = a[n];
    for(register int i=n-1;i>=1;i--){
        f[i]=ans;
        ans=max(ans,a[i]-f[i]);
    }
    cout<<f[1]<<endl;
}

```

## T3

> 企鹅豆豆拿到一列数字（我也不知道他怎么拿到的），这些数字很乱，他看着很不爽，于是他准备删掉一些数字，使得剩下的数字尽可能多的数字满足从左往右第 i 个数字的值是 i。 你需要告诉他最多能有多少个数字满足如上条件？

树状数组+DP

## T4

> 在企鹅国，企鹅们是通过滑冰出行的。每次滑冰需要选择一个营地作为起点，一个营地 作为终点，然后从营地 滑到营地 需要的时间是 。 现在企鹅豆豆在 1 号营地，他需要赶到 N 号营地参加活动，他想知道他最少需要花费多 少时间？ 可能存在营地重合的情况

简单单源最短路问题，有点麻烦的主要是对边的处理但是根据题目中的关于时间的限制，我们可以很简单地处理这个问题

```cpp
#include<bits/stdc++.h>
#define int long long
#define FOR(i,l,r) for(register int i=l;i<=r;i++)
#define Graph(i,u) for(register int i=head[u];i;i=e[i].next)
using namespace std;
int n;
const int N = 2e6+10;
const int inf = 1<<31-1;
struct Edge{
    int u,v,w,next;
}e[N];
int tot,head[N];
inline void addEdge(int u,int v,int w){
	e[++tot].u=u;
	e[tot].v=v;
	e[tot].w=w;
	e[tot].next=head[u];
	head[u]=tot;
}
int dis[N],vis[N];
void spfa(){
    queue<int> q;
    FOR(i,1,n){
        dis[i]=inf;
    }
    FOR(i,1,n){
        vis[i]=0;
    }
    dis[1]=0;
    q.push(1);
    while(!q.empty()){
        int u = q.front();
        q.pop();
        vis[u]=0;
        Graph(i,u){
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
struct node{
    int x,y,id;
}a[N];
bool cmpx(const node &w,const node &t){return w.x<t.x;}
bool cmpy(const node &w,const node &t){return w.y<t.y;}
int minn(node w,node t){return min(abs(w.x-t.x),abs(w.y-t.y));}
signed main(){
    cin>>n;
    FOR(i,1,n){cin>>a[i].x>>a[i].y;a[i].id=i;}
    sort(a+1,a+1+n,cmpx);
    FOR(i,1,n-1){
        int u = minn(a[i],a[i+1]);
        addEdge(a[i].id,a[i+1].id,u);
        addEdge(a[i+1].id,a[i].id,u);
    }
    sort(a+1,a+1+n,cmpy);
    FOR(i,1,n-1){
        int u = minn(a[i],a[i+1]);
        addEdge(a[i].id,a[i+1].id,u);
        addEdge(a[i+1].id,a[i].id,u);
    }
    spfa();
    cout<<dis[n];
}

```
