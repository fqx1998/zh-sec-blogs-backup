---
title: 牛客多校(2022-7-23)题解
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2022/07/23/%E7%89%9B%E5%AE%A2%E5%A4%9A%E6%A0%A1(2022-7-23)%E9%A2%98%E8%A7%A3
published_at: '2022-07-23'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 牛客多校碰到毒瘤括号dp题，题解记录一下。
license: 版权归原作者所有
content_hash: sha256:d5bd51f97949c3adfc60bf607f3d61689beb6158b2c31ca2faae0046b397b92e
---

> **原文标题**：牛客多校(2022-7-23)题解
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2022/07/23/%E7%89%9B%E5%AE%A2%E5%A4%9A%E6%A0%A1(2022-7-23)%E9%A2%98%E8%A7%A3>
> **发布日期**：2022-07-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

牛客多校碰到毒瘤括号dp题，题解记录一下。

## K题目描述

![](https://xia0ji233.pro/%E7%89%9B%E5%AE%A2%E5%A4%9A%E6%A0%A1(2022-7-23)%E9%A2%98%E8%A7%A3/1.png)

## 题目分析

给定长度为n的括号序列（不保证合法性），求在此基础上生成的长度为m括号序列的方案数。

设 $dp[i][j][k]$表示插入括号的数量为 $i$、使用的原来的序列中的括号数量为 $j$，左括号比右括号多 $k$ 时的方案数。那么最终答案为 $dp[m-nl[n][0]$。那么考虑如何设计状态转移：

首先枚举插入的括号数量，原来的括号序列和左括号比右括号多的数量。
如果目前枚举到的括号为左括号，并且使用的原括号的数量$< n$，就可以将该括号放入最终序列中，即为：
$$
dp[i][j+1][k+1]=(dp[i][j+1][k+1]+dp[i][j][k])%mod
$$
如果此时枚举到的是一个右括号，并且$k>0$，即左括号的数量大于右括号的数量，并且使用的原括号的数量$<n$，就将该右括号放入最终序列：
$$
dp[i][j+1][k-1]=(dp[i][j+1][k-1]+dp[i][j][k])%mod
$$
如果使用的括号数量为 $n$，或当前枚举到右括号，则可以插入左括号：
$$
dp[i+1][j][k+1]=(dp[i+1][j][k+1]+dp[i][j][k])%mod
$$
当 $k>0$ 时，如果使用原序列括号的数目为 $n$，或当前枚举到左括号，则可以插入右括号：
$$
dp[i+1][j][k-1]=(dp[i+1][j][k-1]+dp[i][j][k])%mod
$$

### 标程

```c++
#include <bits/stdc++.h>
#pragma gcc optimize(2)
//#define int long long
#define endl '\n'
using namespace std;

const int N = 2e5 + 10, mod = 1e9 + 7;
int dp[220][220][220];

inline void solve(){
    //memset(dp, 0, sizeof(dp));
    int n, m; cin >> m >> n;
    string s; cin >> s;
    //if(n & 1 || (m - n) & 1) { cout << 0 << endl; return; }
    dp[0][0][0]=1;
    for (int i = 0; i <= n - m; ++i)
    for (int j = 0; j <= m; ++j)
        for (int k = 0; k <= n; ++k){
            if (s[j] == '(' && j < m)
                dp[i][j + 1][k + 1] = (dp[i][j + 1][k + 1] + dp[i][j][k]) % mod;
            else
                dp[i + 1][j][k + 1] = (dp[i + 1][j][k + 1] + dp[i][j][k]) % mod;
            if (k > 0){
                if (s[j] == ')' && j < m)
                    dp[i][j + 1][k - 1] = (dp[i][j + 1][k - 1] + dp[i][j][k]) % mod;
                else
                    dp[i + 1][j][k - 1] = (dp[i + 1][j][k - 1] + dp[i][j][k]) % mod;
            }
        }
    cout << dp[n - m][m][0] << endl;
    for(int i = 0; i <= n + 2; i++){
        for(int j = 0; j <= m + 2; j++){
            for(int k = 0; k <= n + 2; k++) dp[i][j][k] = 0;
        }
    }
}

signed main(){
    ios_base::sync_with_stdio(false), cin.tie(0);
    int t = 1; cin >> t;
    while(t--) solve();
    return 0;
}
```
