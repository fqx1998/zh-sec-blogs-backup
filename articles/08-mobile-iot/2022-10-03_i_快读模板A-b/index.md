---
title: 快读模板A+b
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2022/10/%E5%BF%AB%E8%AF%BB%E6%A8%A1%E6%9D%BFA-b
published_at: '2022-10-03'
archived_at: '2026-12-29'
category: 08-mobile-iot
tags:
- 模板
summary: 'stdin A+B 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 #include <iostream>
  typedef long long ll; using std::cout; const c...'
license: 版权归原作者所有
content_hash: sha256:5043287491730d5dc4cd557a5e2c325016f2155ce996501e31a70f0fbc1c194a
---

> **原文标题**：快读模板A+b
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2022/10/%E5%BF%AB%E8%AF%BB%E6%A8%A1%E6%9D%BFA-b>
> **发布日期**：2022-10-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

October 3, 2022

[#模板](/tags/%E6%A8%A1%E6%9D%BF/)

1 min read

stdin A+B

```
#include <iostream>
typedef long long ll;
using std::cout;
const char endl = '\n';

namespace sscio {
    inline ll pull() {
        ll sign = 1LL,res = 0LL;
        char ch = getchar();
        for (;!isdigit(ch);ch=getchar()) {
            if (ch == '-') {
                sign *= -1LL;
            }
        }
        for (;isdigit(ch);ch = getchar()) {
            res = (res << 3) + (res << 1) - '0' + ch; // *10
        }
        return sign * res;
    }
}

void solve() {
    ll n=sscio::pull();
    ll p=sscio::pull();
    cout << n + p << endl;
}

signed main() {
    solve();
    return 0 ^ 0;
}
```

[#模板](/tags/%E6%A8%A1%E6%9D%BF/)
