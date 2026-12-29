---
title: 矩阵快速幂(模板)
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/88e05dae
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 快速幂
- 模板
summary: 封面来源 Pixiv frontierC-76377786 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
  32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 4...
license: 版权归原作者所有
content_hash: sha256:ff557cc98cc1235fc81191606dbd7f6589f17c9282eec27c4d96220b2729f294
---

> **原文标题**：矩阵快速幂(模板)
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/88e05dae>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

封面来源

Pixiv frontierC-76377786

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long LL;
// const int Mod = 1e9+7;
int n,m;
inline int read(){
register int f=1,k=0;
register char c=getchar();
while(c!='-'&&(c<'0'||c>'9')) c=getchar();
if(c=='-') f=-1,c=getchar();
while(c>='0'&&c<='9') k=(k<<3)+(k<<1)+(c^48),c=getchar();
return f*k;
}
struct matrix{
    int m[31][31];
    matrix operator * (const matrix & b){
        matrix res;
        memset(res.m,0,sizeof(res.m));
        for(register int i=1;i<=n;i++){
            for(register int j=1;j<=n;j++){
                for(register int k=1;k<=n;k++){
                    res.m[i][j]+=(m[i][k])*(b.m[k][j]);
                    // res.m[i][j]%=Mod;
                }
            }
        }
        return res;
    }
    matrix(){memset(m,0,sizeof(m));}
matrix operator ^ (int p){
matrix ans;
for(int i=1;i<=n;i++){
ans.m[i][i]=1;
}
while(p){
if(p&1){
ans=ans*(*this);
}
(*this)=(*this)*(*this);
p>>=1;
}
return ans;
}
}Ans,base;
int main(){
n=read();
m=read();
// init();
for(register int i=1;i<=n;i++){
for(register int j=1;j<=n;j++){
Ans.m[i][j]=base.m[i][j]=read();
}
}
Ans = base^(m);
for(register int i=1;i<=n;i++){
for(register int j=1;j<=n;j++){
printf("%d ",Ans.m[i][j]);
}
puts("");
}
    return 0;
}

```
