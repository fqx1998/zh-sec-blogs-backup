---
title: 浅谈博弈论
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/f8a6b5d2
published_at: '2021-08-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 博弈论
summary: 封面来源 Pixiv dirty rabbit-68874698 一、巴什博弈(Bash Game) A和B报数，最少报1个，最多报n个，最后取到的获胜 就是同余原理 1 2 3 4 5 6 if(n%(m+1)){ cout<<&
license: 版权归原作者所有
content_hash: sha256:bd70958194817fc405c7dcac96de384c289d2ed7b2788262164dc302e64082fe
---

> **原文标题**：浅谈博弈论
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/f8a6b5d2>
> **发布日期**：2021-08-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

封面来源

Pixiv dirty rabbit-68874698

### 一、巴什博弈(Bash Game)

> A和B报数，最少报1个，最多报n个，最后取到的获胜

就是同余原理

```cpp
if(n%(m+1)){
    cout<<"后手\n";
}
else{
    cout<<"先手\n";
}

```

### 二、威佐夫博弈(Wythoff’s game)

> 两堆物品，两人轮流从其中一堆去除至少**一件**物品，或者从两堆中取相同件物品，最后取完的获胜

看是否满足

例题: [P2252 SHOI2002取石](https://www.luogu.com.cn/problem/P2252)

```cpp
int a,b;
const double Gol = (sqrt(5.0)+1.0)/2.0;
int main(){
    cin>>a>>b;
    if(a<b){
        swap(a,b);
    }
    int del = a-b;
    if(b==int(Gol*double(del))){
        cout<<0;
        return 0;
    }
    cout<<1;
}

```

### 三、尼姆博弈(Nimm Game)

> 有任意堆物品，每堆物品的个数是任意的，双方轮流从中取物品，每一次只能从一堆物品中取部分或全部物品，最少取一件，取到最后一件物品的人获胜。

异或理论

把每堆物品数全部异或起来，如果得到的值为0，那么先手必败，否则先手必胜。

例题: [P2197 nim 游戏](https://www.luogu.com.cn/problem/P2197)

```cpp
int t,n;
int main(){
    cin>>t;
    while(t--){
        cin>>n;
        int ans = 0;
        for(register int i=1;i<=n;++i){
            int t;
            cin>>t;
            ans^=t;
        }
        if(ans){
            cout<<"Yes\n";
        }
        else{
            cout<<"No\n";
        }
    }
}

```

### 四、斐波那契博弈

> 有一堆物品，两人轮流取物品，先手最少取一个，至多无上限，但不能把物品取完，之后每次取的物品数不能超过上一次取的物品数的二倍且至少为一件，取走最后一件物品的人获胜

物品总数不是斐波那契数时先手胜

例题： [HDU 2516](https://acm.hdu.edu.cn/showproblem.php?pid=2516)

```cpp
const int N = 55;
int f[N];
void Init() {
    f[0] = f[1] = 1;
    for (int i = 2; i < N; i++)
        f[i] = f[i - 1] + f[i - 2];
}
int main() {
    Init();
    int n;
    while (cin >> n) {
        if (n == 0)
            break;
        bool flag = 0;
        for (int i = 0; i < N; i++) {
            if (f[i] == n) {
                flag = 1;
                break;
            }
        }
        if (flag)
            puts("Second win");
        else
            puts("First win");
    }
    return 0;
}

```
