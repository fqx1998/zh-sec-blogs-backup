---
title: 哈夫曼编码&哈夫曼树
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/dd0fd71c
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 图论
- 编码
summary: 哈夫曼编码&哈夫曼树 [toc] 前置芝士 WPL $所有叶子节点的权值*路径长度（深度）$ $WPL = \sum_{i=1}^nl_iw_i$。 e.g. 如图为一颗二叉
license: 版权归原作者所有
content_hash: sha256:b7c39d8312491297aba3515097c11c7f27bea0288ab3ef433b4bfcce82e12939
---

> **原文标题**：哈夫曼编码&哈夫曼树
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/dd0fd71c>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

哈夫曼编码&哈夫曼树

[toc]

## 前置芝士

#### WPL

。

e.g. 如图为一颗二叉树

![graph](./images/01.webp)

graph

它的

显然有一个性质: =所有非叶子节点权值的和

## 哈夫曼树

### 1.定义

最小的**二叉树**

上面的即为一颗哈夫曼树

### 2.构造原则

权值越大越靠近根节点

### 3.构造过程

贪心算法，用优先队列，每次取出权值最小和次小的两项，作为叶子节点构造一棵二叉树。

演示：

第一步

![graph (1)](./images/02.webp)

graph (1)

第二步

![graph (2)](./images/03.webp)

graph (2)

第三步

![graph (3)](./images/04.webp)

graph (3)

第四步

![](./images/05.webp)

### 4.代码实现

```cpp
    FOR(i,1,n){
        int tmp;
        cin>>tmp;
        q.push(make_tuple(tmp,1));
    }
    cnt=n;
    while(cnt>1){
        // cout<<"cnt="<<cnt<<endl;
        sum=h=0;
        FOR(i,1,2){
            auto [w,hh] = q.top();q.pop();
            sum+=w;
            h=max(hh,h);
        }
        h++;
        cnt--;
        ans+=sum;
        q.push(make_tuple(sum,h));
    }
    cout<<ans<<endl<<get<1>(q.top())-1<<endl;

```

### 5.练习题

[P2168 NOI2015](https://www.luogu.com.cn/problem/P2168)

#### 题意

建造一颗k叉哈夫曼树，并输出它的,以及它的高度

#### 代码

```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define int long long
#define FOR(i,l,r) for(register int i=l;i<=r;++i)
using namespace std;
int n,k,cnt,sum,ans,h;
typedef tuple<int,int> node;
priority_queue<node,vector<node> ,greater<node>> q;
signed main(){
    // freopen("1.in","r",stdin);
    cin>>n>>k;
    FOR(i,1,n){
        int tmp;
        cin>>tmp;
        q.push(make_tuple(tmp,1));
    }
    if((n-1)%(k-1))cnt=(k-1)-(n-1)%(k-1);
    FOR(i,1,cnt)q.push(make_tuple(0,1));
    cnt+=n;
    while(cnt>1){
        // cout<<"cnt="<<cnt<<endl;
        sum=h=0;
        FOR(i,1,k){
            auto [w,hh] = q.top();q.pop();
            sum+=w;
            h=max(hh,h);
        }
        h++;
        cnt-=(k-1);
        ans+=sum;
        q.push(make_tuple(sum,h));
    }
    cout<<ans<<endl<<get<1>(q.top())-1<<endl;
}

```

## 哈夫曼编码（初赛知识）

哈夫曼编码是广泛地用于数据文件压缩的十分有效的编码方法。其压缩率通常在20%～90%之间。在电讯通信业务中，通常用二进制编码来表示字母或其他字符，并用这样的编码来表示字符序列。

## 参考

BV1hK4y1k7Wr
