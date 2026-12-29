---
title: 2. 两数相加 Python-Leetcode
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/2-liang-shu-xiang-jia-python-leetcode
published_at: '2024-09-28'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- leetcode
- 链表
summary: 📕题干 中等 给你两个 非空 的链表，表示两个非负的整数。它们每位数字都是按照 逆序 的方式存储的，并且每个节点只能存储 一位 数字。 请你将两个数相加，并以相同形式返回一个表示和的链表。 你可以假设除了数字 0 之外，这两个数都不会以
  0 开头。 示例 1： ! /uploads/article imports/2
license: 版权归原作者所有
content_hash: sha256:acc767a0e059c13f8bd7c12cc225e3f35246973735f352301f013ae81e958982
---

> **原文标题**：2. 两数相加 Python-Leetcode
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/2-liang-shu-xiang-jia-python-leetcode>
> **发布日期**：2024-09-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 📕题干

中等

给你两个 **非空** 的链表，表示两个非负的整数。它们每位数字都是按照 **逆序** 的方式存储的，并且每个节点只能存储 **一位** 数字。

请你将两个数相加，并以相同形式返回一个表示和的链表。

你可以假设除了数字 0 之外，这两个数都不会以 0 开头。

**示例 1：**

![](./images/01.webp)

```
输入：l1 = [2,4,3], l2 = [5,6,4]
输出：[7,0,8]
解释：342 + 465 = 807.
```

**示例 2：**

```
输入：l1 = [0], l2 = [0]
输出：[0]
```

**示例 3：**

```
输入：l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
输出：[8,9,9,9,0,0,0,1]
```

**提示：**

- 每个链表中的节点数在范围 `[1, 100]` 内
- `0 <= Node.val <= 9`
- 题目数据保证列表表示的数字不含前导零

## 📖题解

### 仅此一解

#### 💻代码

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1,cur2 = l1,l2
        ans = cur1
        n = 0
        while cur1 or cur2:
            cur1.val = cur2.val + cur1.val + n
            n = cur1.val // 10
            cur1.val = cur1.val % 10
            if not cur1.next and cur2.next:
                cur1.next = ListNode(0)
            elif not cur2.next and cur1.next:
                cur2.next = ListNode(0)
            elif not cur1.next and not cur2.next:
                if n == 1:
                    cur1.next = ListNode(1)
                    break
            cur1,cur2 = cur1.next,cur2.next
        return ans
```

执行用时：43ms 消耗内存：16.41MB

#### 🤔思路

将链表2的数据加到链表1的节点上，两个cur指针相加另外加上进位，对10取模，将进位存储到n，依次遍历，若节点为NONE，则添加节点0，直至两个链表都遍历到末尾，此时判断n是否为1，若为1，则再新建节点存储进位。最终返回ans指针，输出链表1。

#### ⏱时间复杂度

O(max(M,N))O(max(M,N))O(max(M,N))

#### 关于链表

链表就是类似一串隔间，其中包含了值（可以用val访问得到）以及指向下一个节点地址的指针（可以用next访问到）每经历一次的`cur.next = cur` 就相当于这个链表的指针向后移动一位。当移动至最后一位时，此时的下一个节点地址输出便为NONE

ps.此处解释的链表都为最简单的单向链表
