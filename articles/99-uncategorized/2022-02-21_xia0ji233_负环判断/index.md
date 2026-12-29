---
title: 负环判断
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2022/02/21/%E8%B4%9F%E7%8E%AF%E5%88%A4%E6%96%AD
published_at: '2022-02-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 前面讲到了`spfa`，然后有一个判断负环的操作，这个判断负环有更好的思路。
license: 版权归原作者所有
content_hash: sha256:d92208aea94a9641c8b024c793093c41f4b842a2e42c2054e1eed81b6302eccb
---

> **原文标题**：负环判断
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2022/02/21/%E8%B4%9F%E7%8E%AF%E5%88%A4%E6%96%AD>
> **发布日期**：2022-02-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前面讲到了`spfa`，然后有一个判断负环的操作，这个判断负环有更好的思路。

设$cnt[i]$为$s$到$i$的最短路中已经经过的路径条数，如果超过 $n$ 个边，那就说明有 $n-1$ 个点，必产生了负环，如果没有负环绝对是不会找到回路的。

## [洛谷P3385](https://www.luogu.com.cn/problem/P3385)

emm直接给标程吧，就是最朴实无华的 $spfa$ 负环判断。

标程

```c++
#include<bits/stdc++.h>
#define maxn 2005
using namespace std;
struct eee{
    int next;
    int to;
    int w;
}edge[maxn<<2];
int root[maxn],dis[maxn],e_cnt[maxn],in_que[maxn],cnt;
int n,m;
void add(int x,int y,int w){
    edge[++cnt].to=y;
    edge[cnt].w=w;
    edge[cnt].next=root[x];
    root[x]=cnt;
}
void sync(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
}

int spfa(int s){
    memset(dis,0x3f,sizeof(dis));
    memset(e_cnt,0,sizeof(e_cnt));
    memset(in_que,0,sizeof(in_que));
    queue<int>q;
    dis[s]=0;
    q.push(s);
    e_cnt[s]=0;
    while(q.size()){
        int u=q.front();
        q.pop();
        in_que[u]=0;
        for(int i=root[u];i;i=edge[i].next){
            int v=edge[i].to,w=edge[i].w;
            if(dis[v]>dis[u]+w){
                dis[v]=dis[u]+w;
                if(!in_que[v]){
                    q.push(v);
                    e_cnt[v]++;
                    if(e_cnt[v]>n){
                        return false;
                    }
                    in_que[v]=1;
                }
            }
        }
    }
    return true;
}
int main(){
    //freopen("P3385_9.in","r",stdin);
    sync();
    int t;
    cin>>t;
    while(t--){
        cnt=0;
        memset(root,0,sizeof(root));
        memset(edge,0,sizeof(edge));
        cin>>n>>m;
        for(int i=1;i<=m;i++){
            int x,y,w;
            cin>>x>>y>>w;
            add(x,y,w);
            if(w>=0){
                add(y,x,w);
            }
        }
        if(!spfa(1)){
            cout<<"YES"<<endl;
        }
        else{
            cout<<"NO"<<endl;
        }
    }
    return 0;
}
```
