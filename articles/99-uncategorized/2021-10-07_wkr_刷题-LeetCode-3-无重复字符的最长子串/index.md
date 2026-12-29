---
title: '[刷题]LeetCode 3. 无重复字符的最长子串'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/leetcode/637.html
published_at: '2021-10-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 力扣
summary: 代码git：History for 3. 无重复字符的最长子串.py - WankkoRee/LeetCodeAnswersWithPython3 这题刚开始想错了，所以前两个提交的版本都是不正确的思路。 刚开始我以为只要出现重复，那就找上一次这个字符的出现位置然后求个差值就是这次的字串长度，比如说a…
license: 版权归原作者所有
content_hash: sha256:47b097ff2cc8bc57da0d592df5b6d3c9cad301a0e59ee43a8be183657f2cf0f5
---

> **原文标题**：[刷题]LeetCode 3. 无重复字符的最长子串
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/leetcode/637.html>
> **发布日期**：2021-10-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

代码git：[History for 3. 无重复字符的最长子串.py - WankkoRee/LeetCodeAnswersWithPython3](https://github.com/WankkoRee/LeetCodeAnswersWithPython3/commits/master/3.%20%E6%97%A0%E9%87%8D%E5%A4%8D%E5%AD%97%E7%AC%A6%E7%9A%84%E6%9C%80%E9%95%BF%E5%AD%90%E4%B8%B2.py)

这题刚开始想错了，所以前两个提交的版本都是不正确的思路。

刚开始我以为只要出现重复，那就找上一次这个字符的出现位置然后求个差值就是这次的字串长度，比如说`abcabcbb`，刚开始找到的重复是开头的`abca`的俩个`a`，那么长度就是`3-0=3`，然后`bcab`是`4-1=3`，`cabc`是`5-2=3`，`bcb`是`6-4=2`，所以取最大就是`3`。

然后就按这思路写了一下。

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = {_: -1 for _ in "abcdefghijklmnopqrstuvwxyz"}
        m = 0
        for i, x in enumerate(s):
            if a[x] == -1:
                a[x] = i
            else:
                m = max(m, i - a[x])
                a[x] = i
        if m:
            return m
        else:
            return len(s)

solution = Solution()
assert solution.lengthOfLongestSubstring("abcabcbb") == 3
assert solution.lengthOfLongestSubstring("bbbbb") == 1
assert solution.lengthOfLongestSubstring("pwwkew") == 3
assert solution.lengthOfLongestSubstring("") == 0
```

发现有些数据报错了，仔细看了下题目，原来字符范围不只是字母，于是修了一下。

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = {}
        m = 0
        for i, x in enumerate(s):
            if x not in a.keys():
                a[x] = i
            else:
                m = max(m, i - a[x])
                a[x] = i
        if m:
            return m
        else:
            return len(s)

solution = Solution()
assert solution.lengthOfLongestSubstring("abcabcbb") == 3
assert solution.lengthOfLongestSubstring("bbbbb") == 1
assert solution.lengthOfLongestSubstring("pwwkew") == 3
assert solution.lengthOfLongestSubstring("") == 0
```

然后就莫名其妙地在`aab`上报错了，于是就调试跟了下数据看看啥情况，结果发现之前的思路不完全对，因为可能存在`abcba`这种情况，而我的代码因为是往前找当前字符的，所以这种情况也会被认为是合理的，但实际上并不合理...再比如说题目这种`aab`的，第一回找到了个`aa`算出来长度`1`，但是最后本来应该算进来的字串`ab`却并不被我的代码认可，所以感觉是方向错了。

于是就重新构思一下，刚才的那个直觉应该没错，肯定是要找前后重复的然后进行最大判断，但是并不能简单地往前找，所以就搞个左右下标来记录之前找到的子串`s[l:r]`吧。

如果在之前的子串里找到了当前字符，那么就把这个子串的长度记一下，也就是`r-l`，然后把左下标改成子串中当前字符的位置的后一个，比如说以第一个样例为例，之前字串是`s[l:r] = s[0:3] = 'abc'`，然后当前字符是`s[3] = 'a'`，所以就找到了`s[0] = 'a'`，那么就把子串更新一下，变成`s[1:4] = 'bca'`，也就是把左下标变成`0+1`，这里的`0`是`s[0] = 'a'`的`0`。

那么大致写一下代码然后调试一下修修bug。

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        m = 0
        for i, x in enumerate(s):
            p = s[l:r].find(x)
            if p != -1:
                m = max(m, r-l)
                l += p+1
            r = i + 1
        m = max(m, r - l)
        return m

solution = Solution()
assert solution.lengthOfLongestSubstring("abcabcbb") == 3
assert solution.lengthOfLongestSubstring("bbbbb") == 1
assert solution.lengthOfLongestSubstring("pwwkew") == 3
assert solution.lengthOfLongestSubstring("") == 0

assert solution.lengthOfLongestSubstring("aab") == 2
```

成功a掉测试数据。

> 执行用时： `56 ms` , 在所有 `Python3` 提交中击败了 `77.65%` 的用户
> 内存消耗： `15 MB` , 在所有 `Python3` 提交中击败了 `66.36%` 的用户
> 通过测试用例： `987 / 987`

---

The End
