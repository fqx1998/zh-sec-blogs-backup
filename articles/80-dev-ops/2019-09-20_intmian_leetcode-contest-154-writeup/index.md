---
title: leetcode contest 154 writeup
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/leetcodecontest154writeup
published_at: '2019-09-20'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: 发表于 2019-09-20 更新于 2023-04- 22 作者 mian 1317 分钟 阅读 根据字母的数量判断就行 将待翻转的字符串压栈就可以，类似的有用括号表示优先级的，都可以用这个方法。 因为理论上翻转两次可以抵消，我就写了注释里面的代码，但好像有点问题，我就懒得改进了。
  分成几种情况就可以。 1. 单周期...
license: 版权归原作者所有
content_hash: sha256:ee338eae1ab101d56cb823f93f575f3b656943f50f00db836181ebdb6bb90166
---

> **原文标题**：leetcode contest 154 writeup
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/leetcodecontest154writeup>
> **发布日期**：2019-09-20 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2019-09-20*

更新于
*2023-04-
22*

作者
*mian*

*13~17 分钟*
阅读

## 概要

> 比赛链接:[leetcode第154周周赛](https://leetcode-cn.com/contest/weekly-contest-154)

| 题目 | 难度 | 知识点 |
| --- | --- | --- |
| [“气球” 的最大数量](https://leetcode-cn.com/contest/weekly-contest-154/problems/maximum-number-of-balloons) | 简单 | 无 |
| [反转每对括号间的子串](https://leetcode-cn.com/contest/weekly-contest-154/problems/reverse-substrings-between-each-pair-of-parentheses) | 中等 | 无 |
| [K 次串联后最大子数组之和](https://leetcode-cn.com/contest/weekly-contest-154/problems/k-concatenation-maximum-sum) | 中等 | lcs/分类讨论 |
| [查找集群内的「关键连接」](https://leetcode-cn.com/contest/weekly-contest-154/problems/critical-connections-in-a-network) | 困难 | tarjan算法 |

> 注:思路是理想思路,代码有可能是我比赛时写的,就不那么理想.
>
> 所以代码与思路不一定等价

## 第一题

### 思路

根据字母的数量判断就行

### 代码

```python
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d = dict()
        d["b"] = d["a"] = d["l"] = d["o"] = d["n"] = 0
        for c in text:
            if c not in d:
                d[c] = 1
            else:
                d[c] += 1
        num_b = d["b"]
        num_a = d["a"]
        num_l = d["l"]
        num_o = d["o"]
        num_n = d["n"]
        m_single = min(num_b, num_a, num_n)
        m_double = min(num_l, num_o)
        return min(m_single, int(m_double / 2))

s = Solution()
print(s.maxNumberOfBalloons("leetcode"))
```

## 第二题

### 思路

将待翻转的字符串压栈就可以，类似的有用括号表示优先级的，都可以用这个方法。

因为理论上翻转两次可以抵消，我就写了注释里面的代码，但好像有点问题，我就懒得改进了。

### 代码

```python
import typing

class Solution:
    def reverseParentheses(self, s: str) -> str:
        ans = ['']
        for c in s:
            if c == '(':
                ans += ['']
            elif c == ')':
                ans[-2] += ans[-1][:: -1]  # 倒数第二个串压入倒数第一个的翻转
                ans.pop()
            else:
                ans[-1] += c  # 压入最后一个字符串
        return ans[0]
        # ans: typing.List[(str, int)] = []
        # level = 0  # 翻转等级
        # temp = ""
        # for c in s:
        #     if c == '(':
        #         ans.append((temp, level))
        #         level += 1
        #         temp = ""
        #     elif c == ')':
        #         ans.append((temp, level))
        #         level -= 1
        #         temp = ""
        #     else:
        #         temp += c
        # result = ""
        # for a, l in ans:
        #     if l % 2 == 1:
        #         result += a[::-1]
        #     else:
        #         result += a
        # return result

s = Solution()
print(s.reverseParentheses("a(bcdefghijkl(mno)p)q"))
```

## 第三题

### 思路

分成几种情况就可以。

1. 单周期总和为负数：结果为单周期最大的子序列和，用lcs就行。
2. 单周期总数为正数：结果为中间的加起来，加上头尾两端为首的最大的连续子序列和，用前/后缀和就可以了。如果这个值比单周期的最大子序列和还大的话，就用上面的。

小于零去领，大于零记得模。

### 代码

```python
#!/usr/bin/env Python
# coding=utf-8
from typing import List

def find_max_child(l: List) -> (int, int, int):
    # return left right sum
    dp = [0] * len(l)
    lefts = [0] * len(l)  # 以i结尾的最大的子序列的左界
    dp[0] = l[0]  # 以i为结尾的最大子序列
    lefts[0] = 0
    for i in range(1, len(l)):
        if l[i] > dp[i - 1] + l[i]:
            dp[i] = l[i]
            lefts[i] = i
        else:
            dp[i] = dp[i - 1] + l[i]
            lefts[i] = lefts[i - 1]
    maxi = 0
    for i in range(1, len(l)):
        if dp[i] > dp[maxi]:
            maxi = i
    return lefts[maxi], maxi, dp[maxi]

class Solution:
    def kConcatenationMaxSum(self, arr: List[int], k: int) -> int:
        length = len(arr)
        one_max = find_max_child(arr)[2]  # 一个周期内最大
        if k == 1:
            return max(0, one_max)
        s = sum(arr)
        pre_sum = [arr[0]]
        for i in range(1, length):
            pre_sum.append(pre_sum[i - 1] + arr[i])
        after_sum = [arr[-1]]
        for i in range(1, length):
            after_sum.append(after_sum[i - 1] + arr[- i - 1])
        return (max(pre_sum + [0]) + max(after_sum + [0]) + (k - 2) * max(s, 0)) % 1000000007

s = Solution()
s.kConcatenationMaxSum([1, 2], 3)
```

## 第四题

### 思路

tarjan算法一把梭，听说中文版比赛少一组测试用例，可以取巧（已经修复。

这题的时间卡的有问题，不修常数的话，有些语言能过，py过不了。不过我就不修常数了

### 代码

```python
class Solution:
    def __init__(self):
        self.maxV = 100001
        self.dfn = [0 for _ in range(self.maxV)]
        self.low = [self.maxV for _ in range(self.maxV)]
        self.vis = [0 for _ in range(self.maxV)]
        self.edgs = [[] for _ in range(self.maxV)]
        self.ans = []
        self.times = 0

    def tarjan(self, curr, parent):
        self.times += 1
        self.low[curr] = self.times
        self.dfn[curr] = self.times
        self.vis[curr] = 1

        for e in self.edgs[curr]:
            if e == parent:
                continue

            if self.vis[e] == 0:
                self.tarjan(e, curr)
                self.low[curr] = min(self.low[curr], self.low[e])
                if self.low[e] > self.dfn[curr]:
                    self.ans.append([curr, e])
            else:
                self.low[curr] = min(self.low[curr], self.dfn[e])

    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        for conn in connections:
            self.edgs[conn[0]].append(conn[1])
            self.edgs[conn[1]].append(conn[0])

        self.tarjan(0, -1)
        return self.ans
```

## 后记

不得不提，自从我花了一点时间写出了根据模板自动生成文档的程序，写周赛题解方便了很多。

[从零开始的编程之路](/categories/从零开始的编程之路)

[编程](/tags/编程)[算法](/tags/算法)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[11月 8, 2019

#### 右值、右值引用、移动语义与完美转发](/archives/%E5%8F%B3%E5%80%BC%E5%8F%B3%E5%80%BC%E5%BC%95%E7%94%A8%E7%A7%BB%E5%8A%A8%E8%AF%AD%E4%B9%89%E4%B8%8E%E5%AE%8C%E7%BE%8E%E8%BD%AC%E5%8F%91)

[9月 23, 2019

#### leetcode contest 155 writeup](/archives/leetcodecontest155writeup)

[9月 20, 2019

#### leetcode contest 154 writeup](/archives/leetcodecontest154writeup)

[下一篇

设计模式读后感](/archives/%E8%AE%BE%E8%AE%A1%E6%A8%A1%E5%BC%8F%E8%AF%BB%E5%90%8E%E6%84%9F)
[上一篇

leetcode contest 155 writeup](/archives/leetcodecontest155writeup)
