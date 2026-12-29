---
title: 3176. 求出最长好子序列 I Python-Leetcode
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/3176-qiu-chu-zui-chang-hao-zi-xu-lie-i-python-leetcode
published_at: '2024-09-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- leetcode
- 动态规划
- 哈希表
summary: 📕题干 中等 给你一个整数数组 nums 和一个 非负 整数 k 。如果一个整数序列 seq 满足在下标范围 0, seq.length 2 中 最多只有 k 个下标 i 满足 seq i != seq i + 1 ，那么我们称这个整数序列为
  好 序列。 请你返回 nums 中 好 子序列 的最长长度。 示例 1：
license: 版权归原作者所有
content_hash: sha256:e72a9e0ce9645f7a18b0726953080f4f1f556aea2a5ecd585f7987d561df809a
---

> **原文标题**：3176. 求出最长好子序列 I Python-Leetcode
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/3176-qiu-chu-zui-chang-hao-zi-xu-lie-i-python-leetcode>
> **发布日期**：2024-09-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 📕题干

中等

给你一个整数数组 `nums` 和一个 **非负** 整数 `k` 。如果一个整数序列 `seq` 满足在下标范围 `[0, seq.length - 2]` 中 **最多只有** `k` 个下标 `i` 满足 `seq[i] != seq[i + 1]` ，那么我们称这个整数序列为 **好** 序列。

请你返回 `nums` 中 **好**

子序列 的最长长度。

**示例 1：**

**输入：**nums = [1,2,1,1,3], k = 2

**输出：**4

**解释：**

最长好子序列为 `[1,2,1,1,3]` 。

**示例 2：**

**输入：**nums = [1,2,3,4,5,1], k = 0

**输出：**2

**解释：**

最长好子序列为 `[1,2,3,4,5,1]` 。

**提示：**

- `1 <= nums.length <= 500`
- `1 <= nums[i] <= 109`
- `0 <= k <= min(nums.length, 25)`

## 📖题解

### 谬论

#### 💻代码

```python
class Solution:
    def maximumLength(self, nums: List[int], k: int) -> int:
        l = 1
        for i in range(2**len(nums)):
            result = []
            n = 0
            a = bin(i)[2:]
            if len(a) < len(nums):
                a = '0'*(len(nums)-len(a)) + a
            for m,j in enumerate(a):
                if j == '0':
                    result += [nums[m]]
            for index in range(len(result)-1):
                if result[index] != result[index+1]:
                    n += 1
            if n <= k and len(result) > l:
                l = len(result)
        return l
```

执行用时：NaN 消耗内存：NaN

#### 🤔思路

直接暴力求解，用二进制表示去与舍，计算全部子集。

#### ❗ 后果

时间复杂度达到了_O(2N×N)_，荒谬至极。

### 正解

#### 💻代码

```python
class Solution:
    def maximumLength(self, nums: List[int], k: int) -> int:
        n = len(nums)
        dp = [[1]*(k+1) for _ in range(n)]
        for i in range (1,n):
            for j in range(k+1):
                for m in range(i):
                    if nums[m] == nums[i]:
                        dp[i][j] = max(dp[i][j],dp[m][j]+1)
                    elif j > 0:
                        dp[i][j] = max(dp[i][j],dp[m][j-1]+1)
        return max(max(a) for a in dp)
```

[执行用时：6357ms 消耗内存：16.78MB](https://leetcode.cn/problems/find-the-maximum-length-of-a-good-subsequence-i/submissions/562224438/?envType=daily-question&envId=2024-09-06)

#### 🤔思路

此题考虑动态规划，构建一个二维数组`dp`，用`dp[i][j]`表示以`nums[i]`结尾的含有`j`个不同数字的子序列的最长长度。

先对`dp`进行初始化，无论`j`为多少，`dp[i][j]`始终大于等于1，可以初始化`dp`中所有元素为1。然后对`dp`中的元素依次遍历，由于考虑的是以`nums[i]`结尾的子序列，也就是说遍历到的`nums[i]`必须取，所以只需要遍历`i`之前的元素。若`nums[i] == nums[m]`，此时的`dp[i][j]`可以表示为`dp[m][j]+1`，然后取最大值。若`nums[i] != nums[m]`，也就意味着`j`要增加1，此时的`dp[i][j]`可以表示为`dp[m][j-1]+1`，然后取最大值。

最终得到`dp`的最大值，返回。

时间复杂度O(N2\*k)O(N^2\*k)O(N2\*k)

#### 😅吐槽

对于新手我来说，这真的算不上中等，太困难了，做了一下午，光动态规划就理解了半天。
