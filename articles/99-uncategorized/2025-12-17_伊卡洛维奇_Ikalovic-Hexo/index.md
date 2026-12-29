---
title: Ikalovic@Hexo
author: 伊卡洛维奇
blog_name: Ikalovic@Hexo
blog_url: https://lunereal.1kal0vic.top/
source_url: https://lunereal.1kal0vic.top/2025/12/17/%E5%9F%BA%E7%A1%80%E7%AE%97%E6%B3%95%E5%AD%A6%E4%B9%A0
published_at: '2025-12-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 签到
summary: 一.滑动窗口（同向双指针）适用情景：最长连续字串满足某某要求 例子：题目： 123给定一个含有 `n` 个正整数的数组和一个正整数 `target` **。**找出该数组中满足其总和大于等于 `target` 的长度最小的 **子数组**
  `[numsl, numsl+1, ..., numsr-1, numsr]`...
license: 版权归原作者所有
content_hash: sha256:e1a79fe954d08f51214480286825b8b7401508a477f0852efbca1891e432d587
---

> **原文标题**：Ikalovic@Hexo
> **作者 / 博客**：伊卡洛维奇（[Ikalovic@Hexo](https://lunereal.1kal0vic.top/)）
> **原文链接**：<https://lunereal.1kal0vic.top/2025/12/17/%E5%9F%BA%E7%A1%80%E7%AE%97%E6%B3%95%E5%AD%A6%E4%B9%A0>
> **发布日期**：2025-12-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 一.滑动窗口（同向双指针）

### 适用情景：

最长连续字串满足某某要求

### 例子：

题目：

```
给定一个含有 `n` 个正整数的数组和一个正整数 `target` **。**

找出该数组中满足其总和大于等于 `target` 的长度最小的 **子数组** `[numsl, numsl+1, ..., numsr-1, numsr]` ，并返回其长度**。**如果不存在符合条件的子数组，返回 `0` 。
```

代码：

```
#include <iostream>
#include <vector>
#include <algorithm>
#define INF 32767;
using namespace std ;
int Sum(vector<int>& nums, int i, int j) {
    int sum = 0;
    for(int m = i; m <=j; m++) {
        sum += nums[m];
    }
    return sum;
}
int main() {
    cout << "请输入数组长度" <<endl;
    vector<int> nums;
    int n;
    cin >> n;
    cout << "请输入n个数字" <<endl;
    int a;
    for(int i = 0; i < n; i++) {
        cin >> a;
        nums.push_back(a);
    }
    cout << "请输入target" << endl;
    int target;
    cin >> target;
    int i = 0;
    int j = 0;
    int min = INF;
    int left;
    int right;
    while(j < n) {
        int sum = Sum(nums, i, j);

        if(sum < target) {
            j++;
        }else {
            if(j - i + 1 < min) {
            min = j - i + 1;
            left = i;
            right = j;
        }
            i++;
        }
    }
    cout << "子数组[";
    for(int k = left; k <= right; k++) {
        cout << nums[k] << ',';
    }
    cout << ']';
}
```

思想：

大了就将左端点右移，小了就将右端点左移。
