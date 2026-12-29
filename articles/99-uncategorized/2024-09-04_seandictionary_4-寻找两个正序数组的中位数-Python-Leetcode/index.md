---
title: 4. 寻找两个正序数组的中位数 Python-Leetcode
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/4-xun-zhao-liang-ge-zheng-xu-shu-zu-de-zhong-wei-shu-python-leetcode
published_at: '2024-09-04'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- leetcode
- 归并排序
summary: 📕题干 困难 给定两个大小分别为 m 和 n 的正序（从小到大）数组 nums1 和 nums2 。请你找出并返回这两个正序数组的 中位数 。算法的时间复杂度应该为 O log m+n 。 示例 1： 输入：nums1 = 1,3
  , nums2 = 2 输出：2.00000 解释：合并数组 = 1,2,3 ，中位数
license: 版权归原作者所有
content_hash: sha256:24a742f05e2b4902c97649ff66f33773cedf24cfc6e830c24ceb3820c233fdc2
---

> **原文标题**：4. 寻找两个正序数组的中位数 Python-Leetcode
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/4-xun-zhao-liang-ge-zheng-xu-shu-zu-de-zhong-wei-shu-python-leetcode>
> **发布日期**：2024-09-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 📕题干

困难

给定两个大小分别为 `m` 和 `n` 的正序（从小到大）数组 `nums1` 和 `nums2`。请你找出并返回这两个正序数组的 **中位数** 。算法的时间复杂度应该为 `O(log (m+n))` 。

**示例 1：**

```
输入：nums1 = [1,3], nums2 = [2]
输出：2.00000
解释：合并数组 = [1,2,3] ，中位数 2
```

**示例 2：**

```
输入：nums1 = [1,2], nums2 = [3,4]
输出：2.50000
解释：合并数组 = [1,2,3,4] ，中位数 (2 + 3) / 2 = 2.5
```

**提示：**

- `nums1.length == m`
- `nums2.length == n`
- `0 <= m <= 1000`
- `0 <= n <= 1000`
- `1 <= m + n <= 2000`
- `-106 <= nums1[i], nums2[i] <= 106`

## 📖题解

### · 法一

#### 💻代码

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        all = nums1 + nums2
        all.sort()
        a = len(all)//2
        if len(all)%2 == 1:
            return all[a]
        else:
            return (all[a-1]+all[a])/2
```

执行用时：44ms 消耗内存：16.64MB

#### 🤔思路

直接暴力求解，对两个数列合并，sort()排序，然后二分求中位数。

#### ❗ 注意

虽然过程直接了当，但是题干要求的时间复杂度是_O_(*Log*(*m+n*))，很显然，此时代码的时间复杂度是_O(NLogn)_，所以说需要进一步优化算法。

### · 法二

#### 💻代码

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m,n = len(nums1),len(nums2)
        result = []
        i,j = 0,0
        while len(result) <= (m+n)/2:
            if i == len(nums1):
                while len(result) <= (m+n)/2:
                    result += [nums2[j]]
                    j += 1
            elif j == len(nums2):
                while len(result) <= (m+n)/2:
                    result += [nums1[i]]
                    i += 1
            else:
                if nums1[i] <= nums2[j]:
                    result += [nums1[i]]
                    i += 1

                else:
                    nums1,nums2 = nums2,nums1
                    i,j = j,i
                    m,n = n,m
        if (m+n)%2 == 1:
            return result[-1]
        else:
            return (result[-1]+result[-2])/2
```

执行用时：38ms 消耗内存：16.64MB

#### 🤔思路

由于法一是运用了sort()才会有_O(NLogn)*的时间复杂度，所以我在法二中避免了运用sort()。换种方式思考，能发现由于两个列表都是正序排列，我们可以逐一从开头取出较小的数塞进result中，当result中的数达到或者超过了一半时，便可以快速的算出中位数了，此时的运算结果时间复杂度便降到了_O(Log min(m,n))*,比题干要求还小。
