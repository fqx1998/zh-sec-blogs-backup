---
title: 2555. 两个线段获得的最多奖品 Python-Leetcode
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/2555-liang-ge-xian-duan-huo-de-de-zui-duo-jiang-pin-python-leetcode
published_at: '2024-09-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- leetcode
- 动态规划
- 滑动窗口
summary: 📕 题干 https://leetcode.cn/problems/maximize win from two segments/description/ 中等 在 X轴 上有一些奖品。给你一个整数数组 prizePositions
  ，它按照 非递减 顺序排列，其中 prizePositions i 是第 i 件奖品
license: 版权归原作者所有
content_hash: sha256:6c95b67c08cba7e74bf8443634cddc7a9f595bcd0ed252b715d7badbf19e44da
---

> **原文标题**：2555. 两个线段获得的最多奖品 Python-Leetcode
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/2555-liang-ge-xian-duan-huo-de-de-zui-duo-jiang-pin-python-leetcode>
> **发布日期**：2024-09-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 📕[题干](https://leetcode.cn/problems/maximize-win-from-two-segments/description/)

中等

在 **X轴** 上有一些奖品。给你一个整数数组 `prizePositions` ，它按照 **非递减** 顺序排列，其中 `prizePositions[i]` 是第 `i` 件奖品的位置。数轴上一个位置可能会有多件奖品。再给你一个整数 `k` 。

你可以同时选择两个端点为整数的线段。每个线段的长度都必须是 `k` 。你可以获得位置在任一线段上的所有奖品（包括线段的两个端点）。注意，两个线段可能会有相交。

- 比方说 `k = 2` ，你可以选择线段 `[1, 3]` 和 `[2, 4]` ，你可以获得满足 `1 <= prizePositions[i] <= 3` 或者 `2 <= prizePositions[i] <= 4` 的所有奖品 i 。

请你返回在选择两个最优线段的前提下，可以获得的 **最多** 奖品数目。

**示例 1：**

```
输入：prizePositions = [1,1,2,2,3,3,5], k = 2输出：7
```

**示例 2：**

```
输入：prizePositions = [1,2,3,4], k = 0输出：2
```

**提示：**

- `1 <= prizePositions.length <= 105`
- `1 <= prizePositions[i] <= 109`
- `0 <= k <= 109`
- `prizePositions` 有序非递减。

## 📖题解

### 仅此一解

#### 💻代码

```python
class Solution:
    def maximizeWin(self, prizePositions: List[int], k: int) -> int:
        n = len(prizePositions)
        left = 0
        dp = [0]*n
        max_dp = 0
        result = 0
        for right in range(n):
            while prizePositions[right] - prizePositions[left] > k:
                left += 1
            counts = right - left + 1
            dp[right] = max(counts,max_dp)
            max_dp = dp[right]
            if left > 0:
                result = max(result,counts + dp[left-1])
            else:
                result = max(result,counts)
        return result
```

执行用时：163ms 消耗内存：27.5MB

#### 🤔思路

用`left`，`right`确定窗口的左右边界，在移动`right`的时候保持`prizePositions[right]`，`prizePositions[left]`间距离不超过`k`。计算每种窗口包含的数量，并将最大值存储于`dp`中。对于每种遍历`right`的窗口下，要使当前数量最大，需要另外一段区间取最大，即`dp[left-1]`。最终输出最大`result`。

#### ⏱时间复杂度

*O(n)*
