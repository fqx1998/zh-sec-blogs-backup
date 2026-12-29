---
title: LeetCode快速入门
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/12/02/LeetCode%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8
published_at: '2023-12-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 算法
summary: 'LeetCode快速入门C++1234567891011121314class Solution {public: vector<int> twoSum(vector<int>& nums, int target) { vector<int>
  ans; for(int i=0;i<nums.si'
license: 版权归原作者所有
content_hash: sha256:a3583dbcf4b2fc54f78c072b3ba6cd3b2518012a9ea3932b1792053d05f50f40
---

> **原文标题**：LeetCode快速入门
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/12/02/LeetCode%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8>
> **发布日期**：2023-12-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## C++

```c++
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<int> ans;
        for(int i=0;i<nums.size();i++)
            for(int j=i+1;j<nums.size();j++)
                if(nums.at(i)+nums.at(j)==target){
                    ans.push_back(i);
                    ans.push_back(j);
                    return ans;
                };
        return ans;
    };
};
```

## Java

```java
class Solution {
    public int[] twoSum(int[] nums, int target) {
        int len=nums.length;
        for(int i=0;i<len;i++)
            for(int j=i+1;j<len;j++)
                if(nums[i]+nums[j]==target)
                    return new int[]{i,j};
        return new int[0];
    };
};
```

## Python

```python
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        n=len(nums)
        for i in range(0,n):
            for j in range(i+1,n):
                if nums[i]+nums[j]==target:
                    return [i,j]
        return []
```

## Python3

```python
#!python3
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        for i in range(0,n):
            for j in range(i+1,n):
                if nums[i]+nums[j]==target:
                    return [i,j]
        return []
```

## C

```c
/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* twoSum(int* nums, int numsSize, int target, int* returnSize){
    for(int i=0;i<numsSize;i++)
        for(int j=i+1;j<numsSize;j++)
            if(nums[i]+nums[j]==target){
                int* ans=malloc(sizeof(int)*2);
                ans[0]=i,
                ans[1]=j,
                *returnSize=2;
                return ans;
            };
    *returnSize=0;
    return NULL;
};
```

## Javascript

```javascript
/**
 * @param {number[]} nums
 * @param {number} target
 * @return {number[]}
 */
var twoSum = function(nums, target) {
    var n=nums.length;
    for(var i=0;i<n;i++)
        for(var j=i+1;j<n;j++)
            if(nums[i]+nums[j]==target){
                var ans=new Array(i,j);
                return ans;
            };
    return new Array(1);
};
```
