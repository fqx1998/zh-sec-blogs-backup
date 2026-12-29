---
title: 动态规划
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2018/a80d0031
published_at: '2018-09-19'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 学习
- 算法
summary: 定义及分类 多阶段决策过程的最优化问题。 动态规划一般可分为线性动规，区域动规，树形动规，背包动规四类。
license: 版权归原作者所有
content_hash: sha256:d547efd4ba8a6db4bf53f3a0ef1f0777fcc9f59b0c6aeeef9a0112c070480803
---

> **原文标题**：动态规划
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2018/a80d0031>
> **发布日期**：2018-09-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 定义及分类

> 多阶段决策过程的最优化问题。
> 动态规划一般可分为**线性动规，区域动规，树形动规，背包动规**四类。

## Code 实例

### 01Bag

#### 题目

> 01 背包是在 M 件物品取出若干件放在空间为 W 的背包里，每件物品的体积为W1W_1W1​，W2W_2W2​至WnW_nWn​，与之相对应的价值为P1P_1P1​,P2P_2P2​至PnP_nPn​。
> 在 01 背包问题中，因为每种物品只有一个，对于每个物品只需要考虑选与不选两种情况。如果不选择将其放入背包中，则不需要处理。
> 求解将哪些物品装入背包可使价值总和最大。

#### 主要思路

每一个物品有 2 种状态：不装 (0) 和装 (1)，将其分解后的最终问题是能不能放进这个物品？
我们可以构建如下表格
每一栏表示在当前最大重量和物品数的时候的最大价值
最大重量:10
重量:{2,2,6,5,4}
价值:{6,3,5,4,6}
以如上数据为例，根据状态转移方程，可构建如下表格。

| 物品数\质量 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| 2 | 0 | 0 | 6 | 6 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| 3 | 0 | 0 | 6 | 6 | 9 | 9 | 9 | 9 | 11 | 11 | 14 |
| 4 | 0 | 0 | 6 | 6 | 9 | 9 | 9 | 10 | 11 | 13 | 14 |
| 5 | 0 | 0 | 6 | 6 | 9 | 9 | 12 | 12 | 15 | 15 | 15 |

#### 核心代码

cont:物品数量 maxw:最大重量 bag:表示背包的二维数组

```cpp
for(int i=1;i<=cont;i++){
    for (int j = 1;j<=maxw;j++){
        if(j>=weights[i]){
            //如果当前重量>=最大重量
            bag[i][j] = max(bag[i - 1][j], bag[i - 1][j - weights[i]] + values[i]);
        }else{
           bag[i][j] = bag[i - 1][j];
        }
    }
}

cout<<bag[cont][maxw]<<endl;
```

### 最大子序和

#### 题目

> [LeetCode](https://leetcode-cn.com/problems/maximum-subarray/description/)
> 给定一个整数数组，找到一个具有最大和的连续子数组（子数组最少包含一个元素），返回其最大和。

#### 主要思路

从前往后依次加
遇到负数归 0 继续加，继续往后会变小
每一步取最大

#### 核心代码

```cpp
int maxSubArray(vector<int>& nums) {
    int maxn = INT_MIN;
    int result = 0;
    for(int i = 0; i < nums.size(); i++)
    {
        if(result < 0) result=0;
        result+=nums[i];
        maxn = max(maxn,result);
    }
    return maxn;
}
```

### 正则表达式匹配

#### 题目

> [LeetCode](https://leetcode-cn.com/problems/regular-expression-matching/description/)
> 给定一个字符串 (s) 和一个字符模式 (p)。实现支持 ‘.’ 和 ‘*’ 的正则表达式匹配。
> '*’ 匹配零个或多个**前面的元素**
> ‘.’ 匹配**任意**单个字符。
> 匹配应该覆盖整个字符串 (s) ，而不是部分字符串。
>
> s 可能为空，且只包含从 a-z 的小写字母。
> p 可能为空，且只包含从 a-z 的小写字母，以及字符 . 和 *。

#### 主要思路

- 若 p 为空，且 s 也为空，返回 true，反之返回 false
- 若 p 的长度为 1，且 s 长度也为 1，且相同或是 p 为’.'则返回 true，反之返回 false
- 若 p 的第二个字符不为*，且此时 s 为空则返回 false，否则判断首字符是否匹配，且从各自的第二个字符开始调用递归函数匹配
- 若 p 的第二个字符为*，s 不为空且字符匹配，调用递归函数匹配 s 和去掉前两个字符的 p，若匹配返回 true，否则 s 去掉首字母
- 返回调用递归函数匹配 s 和去掉前两个字符的 p 的结果

#### 核心代码

```cpp
bool isMatch(string s, string p)
{
    if (p.empty())
        return s.empty();
    //若 p 为空，且 s 也为空，返回 true，反之返回 false
    if (p.size() == 1)
        return (s.size() == 1 && (s[0] == p[0] || p[0] == '.'));
    //若 p 的长度为 1，且 s 长度也为 1，且相同或是 p 为'.'则返回 true，反之返回 false
    if (p[1] != '*')
    {
        if (s.empty())
            return false;
        return (s[0] == p[0] || p[0] == '.') && isMatch(s.substr(1), p.substr(1));
    }
    //若 p 的第二个字符不为*，且此时 s 为空则返回 false，否则判断首字符是否匹配，且从各自的第二个字符开始调用递归函数匹配
    while (!s.empty() && (s[0] == p[0] || p[0] == '.'))
    {
        if (isMatch(s, p.substr(2)))
            return true;
        s = s.substr(1);
    }
    //若 p 的第二个字符为*，s 不为空且字符匹配，调用递归函数匹配 s 和去掉前两个字符的 p，若匹配返回 true，否则 s 去掉首字母
    return isMatch(s, p.substr(2));
    //返回调用递归函数匹配 s 和去掉前两个字符的 p 的结果
}
```
