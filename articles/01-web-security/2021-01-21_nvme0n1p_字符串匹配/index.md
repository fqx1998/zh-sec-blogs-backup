---
title: 字符串匹配
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/ef3a3fcc
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 字符串
summary: 字符串匹配，有多少种方法？ 1.暴力（又名 Brute-Force 算法） 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 void bruteForce(string s,string p){//O(|P|·(|S|-|P|+1))
  int lenS = s.length(),lenP =
license: 版权归原作者所有
content_hash: sha256:e29091061007454a49f402010c268660e1245019f98d38221e2bc539627342d2
---

> **原文标题**：字符串匹配
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/ef3a3fcc>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

字符串匹配，有多少种方法？

1.暴力（又名 Brute-Force 算法）

```cpp
void bruteForce(string s,string p){//O(|P|·(|S|-|P|+1))
    int lenS = s.length(),lenP = p.length();//O(nm)
    for(int i=0;i<=lenS-lenP;i++){
        int flag=true;
        for(int j=0;P[j]!='\0';j++){
            if(s[i+j]!=p[j]){
                flag=false;
                break;
            }
        }
        if(flag){
            printf("%d\n",i);
        }
    }
}

```

当然，我们还可以对这个算法进行优化

```cpp
void bruteForce(string s,string p){
    int lenS = s.length(),lenP = p.length();
    for(int i=0;i<=lenS-lenP;i++){
        int flag=true;
        if(s[i]==p[0]){
            for(int j=0;P[j]!='\0';j++){
            if(s[i+j]!=p[j]){
                flag=false;
                break;
            }
        }
        }
        if(flag){
            printf("%d\n",i);
        }
    }
}

```

再优化：跳过不可能成功的情况

```cpp
string s,p;//O(n+m)
int getNext(int x){
    for(int i=x;i>=1;i--){
        if(P.substr(0,i)==P.substr(x-i+1,i)){
            return i;
        }
    }
    return 0;
}
vector<int> getNxt(string s){
    int lenS = s.length();
    vector<int> p(lenS);
    for(int i=0;i<lenS;i++){
        p[i]=getNext(i);
    }
    return p;
}
void Search(){
    int tar=0,pos=0;
    int lenS = s.length(),lenP = p.length();
    while(tar<lenS){
        if(s[tar]==p[pos]){
            tar++,pos++;
        }else if(pos==0){
            pos = Nxt[pos-1];
        }else{
            tar++;
        }
        if(pos==lenP){
            printf("%d\n",tar-pos);
            pos = Nxt[pos-1];
        }
    }
}

```

现在再次优化求 next 数组:

```cpp
vector<int> buildNxt(){
    vector<int> p;
    int x=1,now=0;
    p.push_back(0);
    while(x<lenP){
        if(p[now]==p[x]){
            now++;
            x++;
            p.push_back(now);
        }
        else if(now){
            now = p[now-1];
        }else{
            p.push_back(0);
            x++;
        }
    }
}

```

上述就是 KMP 算法:(全称 Knuth–Morris–Pratt 算法)
