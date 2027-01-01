---
title: 几道算法题解
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2025/03/acm-fun1
published_at: '2025-03-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ACM
summary: 好久没写算法题了，一写才发现自己真忘光了。还好这几题基本上都是暴力题 A-子串分值 第一题一看就有点蒙，读完题发现不难，然后写了个暴力，过了样例，然后很显然地 TLE 了 于是写了个简单的记忆优化，但复杂度还是 O(n2logn)O(n^2logn)O(n2logn)
  ，所以又爆了 爆两次之后仔细分析了一下，他要求的字...
license: 版权归原作者所有
content_hash: sha256:b0df1897704a868716a68df458e7879fb9415d32b5e2c408997521e3d6853fc0
---

> **原文标题**：几道算法题解
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2025/03/acm-fun1>
> **发布日期**：2025-03-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

好久没写算法题了，一写才发现自己真忘光了。还好这几题基本上都是暴力题

## A-子串分值

第一题一看就有点蒙，读完题发现不难，然后写了个暴力，过了样例，然后很显然地 TLE 了

于是写了个简单的记忆优化，但复杂度还是 O(n2logn)O(n^2logn)O(n2logn) ，所以又爆了

爆两次之后仔细分析了一下，他要求的字符串中总共就 26 个字母，我们不妨从字符出发，求每个字符的贡献度。例如样例是`ababc`的话，对于第一个`a`贡献度就是 2，第二个`b`贡献度就是 4，以此类推。

因为该字符能做出贡献的 substr 中一定只包含一个它，所以我们往左右两边找上一个和下一个它即可。而贡献度 DiD_iDi​ 的计算方式可由乘法原理得：

Di=(i−l)(r−i)D_i=(i-l)(r-i)
Di​=(i−l)(r−i)

也就是左边字符数+1 乘右边字符数+1。而把两个乘数算出来再相乘的复杂度应该是O(n)O(n)O(n)，按理说是可以过的

那为什么没过呢，因为我忘记开`long long`了 XD
代码如下

```cpp
#include <algorithm>
#include <iostream>
#include <map>
#include <string>
using namespace std;
long long ans, l[114514], r[114514], c[32];
string s;
// map<string, long long> memory;
// long long count(string str)
// {
// if (memory.find(str) != memory.end())
// return memory[str];
// long long res = 0, a[256];
// for (long long i = 0; i < 256; i++)
// a[i] = 0;
// for (long long i = 0; i < str.length(); i++)
// a[str[i]]++;
// for (long long i = 0; i < 256; i++)
// if (a[i] == 1)
// res++;
// memory[str] = res;
// return res;
// }
//  O(n^2logn) -> O(n)
signed main()
{
    ios::sync_with_stdio(false);
    cin >> s;
    for (long long i = 0; i < 32; i++)
        c[i] = -1;
    for (long long i = 0; i < s.length(); i++)
        l[i] = i - c[(long long)(s[i] - 'a')], c[(long long)(s[i] - 'a')] = i; // find pre char
    for (long long i = 0; i <= 26; i++)
        c[i] = s.length();
    for (long long i = s.length() - 1; i >= 0; i--)
        r[i] = c[(long long)(s[i] - 'a')] - i, c[(long long)(s[i] - 'a')] = i;
    for (long long i = 0; i < s.length(); i++)
        ans += l[i] * r[i];
    // for (long long i = 2; i <= s.length(); i++)
    // for (long long j = 0; j < s.length() - i + 1; j++)
    // {
    // string subs = s.substr(j, i);
    // sort(subs.begin(), subs.end());
    // ans += count(subs);
    // }
    cout << ans;
    return 0;
}
```

## B-成绩分析

直接贴代码

```cpp
#include <algorithm>
#include <cstdio>
#include <iostream>
using namespace std;
int main()
{
    int n, sum = 0, minn = 114514, maxx = -1919810;
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        int a;
        cin >> a;
        maxx = max(maxx, a);
        minn = min(minn, a);
        sum += a;
    }
    printf("%d\n%d\n%.2lf", maxx, minn, sum * 1.0 / n);
    return 0;
}
```

## C-画中漂流

这道题一看就像 DP，再一看确实是的，找一下它的状态转移方程。由于距离大于等于 D 就寄了，所以变量应该找时间和体力，列关于时间iii和体力jjj的转移方程。当前状态应该等于上一状态用体力和不用体力的方案数之和，即

F(i,j)=F(i−1,j)+F(i−1,j+1)F(i,j)=F(i-1,j)+F(i-1,j+1)
F(i,j)=F(i−1,j)+F(i−1,j+1)

然后我们又知道时间为 0 时只要游了就不会似，所以初始化`ans[0][m]=1`。注意，每次还需要检查似了没，也就是`step=D+(m-j)-(i-m+j)`。（花一点体力就游 1 米，共 D 米）

输出`ans[t][0]`，也就是时间为 t 时，用完 m 点体力的总方案数，别忘了`long long`和取模。代码如下

```cpp
#include <iostream>
using namespace std;
#define ll long long
const int mod = 1e9 + 7;
int ans[3072][3072], d, t, m;
signed main()
{
    ios::sync_with_stdio(false);
    cin >> d >> t >> m;
    ans[0][m] = 1;
    for (int i = 1; i <= t; i++)
        for (int j = 0; j <= m; j++)
        {
            int step = d + (m - j) - (i - (m - j));
            if (step > 0)
                ans[i][j] = (ans[i - 1][j] + ans[i - 1][j + 1]) % mod;
        }
    cout << ans[t][0];
    return 0;
}
```

## D-乘法表

这题我们理解了进制转换的方法就行，注意大于等于 10 的数字用 ascii 字母表示。

代码如下

```cpp
#include <iostream>
using namespace std;
int n;
string ch4nge(int x, int y)
{
    string str, res;
    while (x)
    {
        int add = x % y;
        if (add >= 10)
            str += add - 10 + 'A';
        else
            str += add + '0';
        x /= y;
    }
    for (int i = 0; i <= (str.length() / 2); i++)
        res += str[str.length() - i - 1];
    return res;
}
int main()
{
    ios::sync_with_stdio(false);
    cin >> n;
    for (int i = 1; i < n; i++)
    {
        for (int j = 1; j <= i; j++)
            cout << ch4nge(i, n) << '*' << ch4nge(j, n) << '=' << ch4nge(i * j, n) << ' ';
        cout << '\n';
    }
    return 0;
}
```

## E-日期识别

纯纯大模拟，代码如下

```cpp
#include <cstdio>
using namespace std;
short solve(char mon[])
{
    if (mon[0] == 'J' && mon[1] == 'a' && mon[2] == 'n')
        return 1;
    else if (mon[0] == 'F' && mon[1] == 'e' && mon[2] == 'b')
        return 2;
    else if (mon[0] == 'M' && mon[1] == 'a' && mon[2] == 'r')
        return 3;
    else if (mon[0] == 'A' && mon[1] == 'p' && mon[2] == 'r')
        return 4;
    else if (mon[0] == 'M' && mon[1] == 'a' && mon[2] == 'y')
        return 5;
    else if (mon[0] == 'J' && mon[1] == 'u' && mon[2] == 'n')
        return 6;
    else if (mon[0] == 'J' && mon[1] == 'u' && mon[2] == 'l')
        return 7;
    else if (mon[0] == 'A' && mon[1] == 'u' && mon[2] == 'g')
        return 8;
    else if (mon[0] == 'S' && mon[1] == 'e' && mon[2] == 'p')
        return 9;
    else if (mon[0] == 'O' && mon[1] == 'c' && mon[2] == 't')
        return 10;
    else if (mon[0] == 'N' && mon[1] == 'o' && mon[2] == 'v')
        return 11;
    else
        return 12;
}
int main()
{
    char mon[4], day[3];
    mon[0] = getchar();
    mon[1] = getchar();
    mon[2] = getchar();
    mon[3] = day[2] = '\0';
    day[0] = getchar();
    day[1] = getchar();
    if (day[0] != '0')
        printf("%d %s", solve(mon), day);
    else
        printf("%d %c", solve(mon), day[1]);
    return 0;
}
```

## F-Fibonacci 集合

又不是不能用本地（

感觉是维护一个集合依次算或维护一个堆 or 栈然后弹出较小的值，再迭代得到第 2020 个，但我懒得写了

```cpp
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
int nocode()
{
    vector<int> num;
    num.push_back(1);
    num.push_back(2);
    num.push_back(3);
    num.push_back(5);
    num.push_back(8);
    int cnt = 5, a, b, c, x;
    while (cnt < 2020)
    {
        for (int i = 0; i < 2021; i++)
        {
            x = num[i];
            a = 3 * x + 2, b = 5 * x + 3, c = 8 * x + 5;
            if (find(num.begin(), num.end(), a) == num.end())
            {
                num.push_back(a);
                cnt++;
            }
            if (find(num.begin(), num.end(), b) == num.end())
            {
                num.push_back(b);
                cnt++;
            }
            if (find(num.begin(), num.end(), c) == num.end())
            {
                num.push_back(c);
                cnt++;
            }
            sort(num.begin(), num.end());
        }
    }
    cout << num[2019];
    return 0;
}
int main()
{
    cout << 41269;
    // 你说的对，但是我在本地暴力了
    return 0;
}
```

## G-互质

计算器都行，也是面向答案，答案好像是`1008`（代码没留）

## H-数青蛙

6，这个我用记事本写的

```
#include <iostream>
using namespace std;
int main()
{
    // o.O
    cout << 14 * 2 + 15 * 3 + 16 + 17 * 4 + 18 * 2 + 20 * 8;
    return 0;
}
```

## J-蛇形填数

没找到代码（

找规律，分奇偶层，每一层的数字填充方向奇数层从右到左，偶数层从左到右，第 n 行第 n 列的数位于第 2n-1 层。对于第 n 行第 n 列的数，所在的层数为 2n-1 层，该层的起始数字 S(m)=1+(2n+1)(n−1)，其中 m 为层数 2n-1，而第 n 行第 n 列的数是该层的第 n 个位置，因此其值为 S(m)−(n−1)，即1+2n(n−1)1+2n(n−1)1+2n(n−1)。代入 n=20：1+2×20×19=1+760=761

## K-既约分数

若一个分数的分子和分母的最大公约数是 1，这个分数称为既约分数。问有多少个既约分数分母是 1 到 2020 之间的整数（包括 1 和 2020）？

没看完问题就脑抽写了个欧拉函数，然后发现不太对（第一遍甚至交了个整除上去，脑子昏了）

看完发现就是枚举和各数字对应的在区间[1,2020][1,2020][1,2020]内互质的数，然后统计

代码如下

```cpp
#include <bits/stdc++.h>
using namespace std;
int gcd(int a, int b)
{
    if (b == 0)
        return a;
    return gcd(b, a % b);
}
int euler_ex(int a) // o.o
{
    int cnt = 0;
    for (int n = 1; n <= 2020; n++)
        if (gcd(n, a) == 1) //&& ((n > a) ? (n / a * a == n) : (a / n * n == a)))
            cnt++;
    return cnt;
}
int main()
{
    int ans = 0;
    for (int i = 1; i <= 2020; i++)
        ans += euler_ex(i);
    cout << ans;
    return 0;
}
```
