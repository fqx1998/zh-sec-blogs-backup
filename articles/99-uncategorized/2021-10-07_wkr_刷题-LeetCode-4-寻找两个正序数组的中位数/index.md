---
title: '[刷题]LeetCode 4. 寻找两个正序数组的中位数'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/leetcode/641.html
published_at: '2021-10-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 力扣
summary: 代码git：History for 4. 寻找两个正序数组的中位数.py - WankkoRee/LeetCodeAnswersWithPython3 这题的话，大致思路就是合并一下俩数组然后排序取中间。 但是因为用了python，本身自带排序方法，所以难度就给削没了，照着思路写就一次过了。
  from typing i...
license: 版权归原作者所有
content_hash: sha256:c5f853e2b9ddb8f586f79d7755fc404afbc597187b69f2c5042e6423f79cd829
---

> **原文标题**：[刷题]LeetCode 4. 寻找两个正序数组的中位数
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/leetcode/641.html>
> **发布日期**：2021-10-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

代码git：[History for 4. 寻找两个正序数组的中位数.py - WankkoRee/LeetCodeAnswersWithPython3](https://github.com/WankkoRee/LeetCodeAnswersWithPython3/commits/master/4.%20%E5%AF%BB%E6%89%BE%E4%B8%A4%E4%B8%AA%E6%AD%A3%E5%BA%8F%E6%95%B0%E7%BB%84%E7%9A%84%E4%B8%AD%E4%BD%8D%E6%95%B0.py)

这题的话，大致思路就是合并一下俩数组然后排序取中间。

但是因为用了`python`，本身自带排序方法，所以难度就给削没了，照着思路写就一次过了。

```python
from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums = nums1+nums2
        nums.sort()
        n = len(nums)
        if n % 2 == 1:
            return nums[n // 2]
        else:
            return (nums[n // 2 - 1] + nums[n // 2]) / 2

solution = Solution()
assert solution.findMedianSortedArrays([1,3], [2]) == 2
assert solution.findMedianSortedArrays([1,2], [3,4]) == 2.5
assert solution.findMedianSortedArrays([0,0], [0,0]) == 0
assert solution.findMedianSortedArrays([], [1]) == 1
assert solution.findMedianSortedArrays([2], []) == 2
```

> 执行用时： `40 ms` , 在所有 `Python3` 提交中击败了 `81.00%` 的用户
> 内存消耗： `15.1 MB` , 在所有 `Python3` 提交中击败了 `63.43%` 的用户
> 通过测试用例： `2094 / 2094`

---

The End
