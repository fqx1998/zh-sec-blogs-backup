---
title: 中国剩余定理
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/2cf738e6
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 数论
- 题解
summary: 封面来源 Pixiv 夕燒-95681740 CRT学习笔记 一、What is CRT(Chinese Remainder Theory) 中国剩余定理，小学奥数好像就讲过，不用学了吧 有物不知其数，三三数之剩二，五
license: 版权归原作者所有
content_hash: sha256:158efc4e86c0c5bc77f1820ce3cf73ac4e87119ef4e62a7f8095c2a26004f7b5
---

> **原文标题**：中国剩余定理
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/2cf738e6>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

封面来源

Pixiv 夕燒-95681740

# CRT学习笔记

## 一、What is CRT(Chinese Remainder Theory)

中国剩余定理，小学奥数好像就讲过，~~不用学了吧~~

> 有物不知其数，三三数之剩二，五五数之剩三，七七数之剩二。问物几何？

> —-《孙子算经》

根据这个问题，我们可以很快地写出一个~~暴力~~优雅的枚举

```cpp
#include<iostream>
using namespace std;
int main(){
     for(int i=1;;i++){
          if(i%3==2&&i%5==3&&i%7==2){
               cout<<i<<endl;
               break;
          }
     }
     return 0;
}

```

![image-20210529105934991](./images/01.webp)

image-20210529105934991

~~本文完。~~并没有

我们仔细观察一下这个问题，可以简化成一个一元线性同余方程组

且,, ,两两互质。

它的解为

## 二、CRT的应用

#### 例题 [P1495 【模板】中国剩余定理(CRT)/曹冲养猪](https://www.luogu.com.cn/problem/P1495)

![image-20210529141749002](./images/02.webp)

image-20210529141749002

就是套公式

```cpp
/*
 * @Date: 2021-05-28 19:10:36
 * @LastEditors: stevelbr
 * @LastEditTime: 2021-05-28 20:24:13
 * @FilePath: \c++\P1495.cpp
 */
#include<iostream>
using namespace std;
typedef long long ll;
ll n,a[16],m[16],Mi[16],mul = 1,X;
void exgcd(ll a,ll b,ll &x,ll &y){
    if(b == 0){
        x = 1,y = 0;
        return;
    }
    exgcd(b,a%b,x,y);
    ll z = x;
    x = y,y = z-y*(a/b);
}
int main(){
    cin>>n;
    for(int i = 1 ;i <= n;i++){
        int M;cin>>M,m[i] = M,mul *= M,cin>>a[i];
    }
    for(int i = 1;i<=n;i++){
        Mi[i] = mul /m[i];
        ll x = 0 ,y = 0;
        exgcd(Mi[i],m[i],x,y);
        X += a[i] * Mi[i] * (x<0?x+m[i]:x);
    }
    cout<<X%mul;
}

```

#### 练习题

[1006 – Biorhythms (poj.org)](http://poj.org/problem?id=1006)

## 三、Reference

1.[数论选讲（更新中）_zxyoi_dreamer的博客-CSDN博客](https://blog.csdn.net/zxyoi_dreamer/article/details/86761985#t5)

2.[孙子定理_百度百科](https://baike.baidu.com/item/%e5%ad%99%e5%ad%90%e5%ae%9a%e7%90%86/2841597)

3.~~《孙子算经》~~

4.[P1495 【模板】中国剩余定理(CRT)/曹冲养猪](https://www.luogu.com.cn/problem/solution/P1495)
