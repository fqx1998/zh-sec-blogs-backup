---
title: 第三届黄河流域公安院校网络安全技能挑战赛 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/sdpcctf2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 第三届黄河流域公安院校网络安全技能挑战赛中的两道Misc题writeup，涉及杀手数独求解与回溯算法、Rot47/Rot13解码、图片XOR叠加、DataMatrix条码读取、base85解码及ZIP密码掩码攻击。
license: 版权归原作者所有
content_hash: sha256:0288bbf498a4e8da20512c97795a1b8d75917bc2a52d24b5cd0e6fd6791090b0
---

> **原文标题**：第三届黄河流域公安院校网络安全技能挑战赛 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/sdpcctf2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Misc

## 数学天才

### Challenge

> 森莫？要爆零了！那来签个到吧。
>
> hint:试炼一和试练二两个一起看解压葵花宝典

### Solution

`数学天才.txt`给出的提示如下：

> 小伙子，我看你骨骼清奇，必是旷世奇才，那就考验一下你的悟性吧！
> 试炼一：斜下对角线的数字，是打开葵花宝典的密钥。
> 试炼二：为师不想要死，为师喜欢$。
> 试炼三：你是第60位前来考核的人员，想想该怎么读懂葵花宝典呢？

![sdpcctf2025-1](./images/01.webp)

题目给的图片是一个杀手数独（Killer Sudoku），要求实现：

1. 标准数独的规则（行、列和3×3方块不能重复）
2. Killer Sudoku特有的笼子(cage)约束
3. 使用回溯算法寻找解决方案

python

```python
1# 初始化问题
2N = 9
3sudoku = [[0,0,0,0,0,3,0,8,0],
4          [3,0,0,1,0,0,0,0,0],
5          [6,0,0,0,0,0,3,0,0],
6          [0,0,0,0,6,0,7,0,0],
7          [0,0,0,9,0,0,0,0,4],
8          [0,6,0,0,0,5,0,0,0],
9          [0,0,8,0,0,0,4,0,9],
10          [0,7,0,3,0,0,0,0,0],
11          [0,0,4,0,9,0,0,0,0]]
12
13cages = [
14    (6,[(0,0),(0,1)]),
15    (6,[(0,2),(0,3)]),
16    (25,[(0,4),(0,5),(1,5),(2,5)]),
17    (23,[(0,6),(0,7),(1,6),(1,7)]),
18    (11,[(0,8),(1,8)]),
19    (24,[(1,0),(2,0),(3,0),(4,0)]),
20    (17,[(1,1),(2,1)]),
21    (10,[(1,2),(1,3),(2,3)]),
22    (12,[(1,4),(2,4)]),
23    (14,[(2,6),(2,7),(3,6),(3,7)]),
24    (9,[(2,8),(3,8)]),
25    (14,[(2,2),(3,2)]),
26    (6,[(3,1),(4,1)]),
27    (16,[(3,3),(4,2),(4,3)]),
28    (19,[(3,4),(3,5),(4,4),(5,3),(5,4)]),
29    (19,[(4,5),(4,6),(5,5)]),
30    (14,[(4,7),(5,7)]),
31    (22,[(4,8),(5,8),(6,8),(7,8)]),
32    (9,[(5,0),(6,0)]),
33    (19,[(5,1),(5,2),(6,1),(6,2)]),
34    (5,[(5,6),(6,6)]),
35    (26,[(6,3),(7,3),(8,3),(8,4)]),
36    (6,[(6,4),(7,4)]),
37    (14,[(6,5),(7,5),(7,6)]),
38    (9,[(6,7),(7,7)]),
39    (10,[(7,0),(8,0)]),
40    (19,[(7,1),(7,2),(8,1),(8,2)]),
41    (12,[(8,5),(8,6)]),
42    (9,[(8,7),(8,8)]),
43]
44
45# 创建cage_map，将每个单元格映射到它的笼子
46cage_map = {}
47for cage_sum, cells in cages:
48    for cell in cells:
49        cage_map[cell] = (cage_sum, cells)
50
51def print_sudoku(board):
52    """打印数独"""
53    for i in range(N):
54        if i % 3 == 0 and i != 0:
55            print("-" * 22)
56        for j in range(N):
57            if j % 3 == 0 and j != 0:
58                print(" |", end="")
59            print(f"{board[i][j]:2d}", end="")
60        print()
61    print()
62
63def is_valid(board, row, col, num):
64    """检查在指定位置放置数字是否合法"""
65    # 检查行
66    for x in range(N):
67        if board[row][x] == num:
68            return False
69
70    # 检查列
71    for x in range(N):
72        if board[x][col] == num:
73            return False
74
75    # 检查3x3方块
76    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
77    for i in range(3):
78        for j in range(3):
79            if board[start_row + i][start_col + j] == num:
80                return False
81
82    # 检查笼子约束
83    cage_sum, cage_cells = cage_map[(row, col)]
84    current_sum = num
85
86    # 计算当前笼子中已经填充的数字之和
87    for cell_row, cell_col in cage_cells:
88        if board[cell_row][cell_col] != 0:
89            current_sum += board[cell_row][cell_col]
90
91    # 如果已填充的数字之和超过了笼子的和，则不合法
92    if current_sum > cage_sum:
93        return False
94
95    # 如果这是最后一个未填充的单元格，检查总和是否正好等于笼子的和
96    remaining_cells = sum(1 for r, c in cage_cells if board[r][c] == 0)
97    if remaining_cells == 1 and current_sum != cage_sum:
98        return False
99
100    return True
101
102def find_smallest_empty_cage(board, cage_map):
103    """找到具有最小可能值的空单元格（用于优化）"""
104    for i in range(N):
105        for j in range(N):
106            if board[i][j] == 0:
107                return (i, j)
108    return None
109
110def solve_killer_sudoku(board, cage_map):
111    """使用回溯法解决killer数独"""
112    # 找到一个空位置
113    empty_pos = find_smallest_empty_cage(board, cage_map)
114
115    if not empty_pos:
116        return True  # 没有空位置，问题已解决
117
118    row, col = empty_pos
119
120    # 尝试填入1-9之间的数字
121    for num in range(1, N+1):
122        if is_valid(board, row, col, num):
123            # 如果当前位置有效，则尝试填入
124            board[row][col] = num
125
126            # 递归尝试解决剩余部分
127            if solve_killer_sudoku(board, cage_map):
128                return True
129
130            # 如果当前数字导致后面无解，回溯
131            board[row][col] = 0
132
133    # 尝试了1-9都不行，返回False
134    return False
135
136# 解决 Killer Sudoku
137solution = [row[:] for row in sudoku]
138if solve_killer_sudoku(solution, cage_map):
139    print_sudoku(solution)
140else:
141    print("无解")
```

运行即可得到输出

text

```
1 2 4 1 | 5 7 3 | 9 8 6
2 3 9 7 | 1 8 6 | 2 4 5
3 6 8 5 | 2 4 9 | 3 1 7
4----------------------
5 8 5 9 | 4 6 1 | 7 3 2
6 7 1 3 | 9 2 8 | 6 5 4
7 4 6 2 | 7 3 5 | 1 9 8
8----------------------
9 5 3 8 | 6 1 2 | 4 7 9
10 9 7 6 | 3 5 4 | 8 2 1
11 1 2 4 | 8 9 7 | 5 6 3
```

提取出主对角线上的数字`295425423`，根据试练二给出的提示用“替换（谐音死），得到解压密码25$23`

解压得到的`葵花宝典.txt`内容如下：

text

```
1DJ?ELtbo`0+o8F0Eb2G9dPN
```

Rot47->Rot13解码得到flag：

![sdpcctf2025-2](./images/02.webp)

flag

```
🚩flag{R3@1_M@th_g3niu5!}
```

## small_challenge

### Challenge

> 看了半天，没有收获？其实亦有收获。

### Solution

解压得到

![sdpcctf2025-3](./images/03.webp)

binwalk提取得到一个压缩包，里面包含压缩包`flag.zip`和下面这张图片

![sdpcctf2025-4](./images/04.webp)

用StegSolver的Image Combiner将两张图XOR处理，得到下面这个DataMatrix条码

![sdpcctf2025-5](./images/05.webp)

[在线阅读Data Matrix条码](https://products.aspose.app/barcode/zh-hans/recognize/datamatrix)扫码得到：

text

```
1<E:8E?W^Z<=tEZ)=lP6n>;.Tg>q@+!/6=B)/6_%hLg*.rH<gLN
```

base85解码得到：

text

```
1UV!W_X_YZ,U,Y∈[0,9], V,W,X,Z∈[A,z]
```

这就是压缩包密码的范围

先用John the Ripper提出哈希

text

```
1zip2john flag.zip > hash.txt
```

text

```
1flag.zip/flag.txt:$pkzip2$1*1*2*0*26*1c*405453ef*0*26*8*26*4054*5c53*c8ca4c0435c8b2f6eeb7fe58830b8956e16b669b8c970b8086fea94f45902d111e440e655857*$/pkzip2$:flag.txt:flag.zip::flag.zip
```

前后删一下把它修改成hashcat能识别的格式

text

```
1$pkzip2$1*1*2*0*26*1c*405453ef*0*26*8*26*4054*5c53*c8ca4c0435c8b2f6eeb7fe58830b8956e16b669b8c970b8086fea94f45902d111e440e655857
```

然后用hashcat进行掩码攻击

text

```
1hashcat -a 3 -m 17200 --custom-charset1=?d --custom-charset2=abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "hash.txt" ?1?2!?2_?2_?1?2
```

不到1分钟就解出来了

text

```
1$pkzip2$1*1*2*0*26*1c*405453ef*0*26*8*26*4054*5c53*c8ca4c0435c8b2f6eeb7fe58830b8956e16b669b8c970b8086fea94f45902d111e440e655857*$/pkzip2$:9h!Y_a_8D
```

因此解压密码就是`9h!Y_a_8D`，解压得到flag

flag

```
🚩flag{It3_s0_3@syIlIlIIlIllI}
```
