---
title: CTF+Binary练习题-Re-Day4
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/06/13/CTF+Binary%E7%BB%83%E4%B9%A0%E9%A2%98-Re-Day4
published_at: '2025-06-12'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: CTF+Binary练习题-Re-Day4 判断输入是否为数字 这里就是核心代码 这里 搞到了 这里截图截错了 应该再往上搞一位 1234567891011121314151617181920212223242526272829303132333435363738394041424344454
license: 版权归原作者所有
content_hash: sha256:b27ad98af95dd03e41ee93a16083d4fa9e5a68d84f252016d34a0c010c3fd2de
---

> **原文标题**：CTF+Binary练习题-Re-Day4
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/06/13/CTF+Binary%E7%BB%83%E4%B9%A0%E9%A2%98-Re-Day4>
> **发布日期**：2025-06-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-06-132025-06-13

# CTF+Binary练习题-Re-Day4

![image](./images/01.webp)

判断输入是否为数字

![image](./images/02.webp)

这里就是核心代码

![image](./images/03.webp)

这里

![image](./images/04.webp)

搞到了 这里截图截错了 应该再往上搞一位

```
def solve_sudoku(grid):
    # Find an empty cell (with value 0)
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                # Try all possible numbers
                for num in range(1, 10):
                    if is_valid(grid, i, j, num):
                        # Try this number
                        grid[i][j] = num

                        # Recursively solve the rest
                        if solve_sudoku(grid):
                            return True

                        # Backtrack if solution not found
                        grid[i][j] = 0

                # No valid number found
                return False

    # All cells filled
    return True

def is_valid(grid, row, col, num):
    # Check row
    if num in grid[row]:
        return False

    # Check column
    for i in range(9):
        if grid[i][col] == num:
            return False

    # Check 3x3 subgrid
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if grid[start_row + i][start_col + j] == num:
                return False

    return True

def print_grid(grid):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - -")
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(grid[i][j] if grid[i][j] != 0 else ".", end=" ")
        print()

def grid_to_string(grid):
    return ''.join(''.join(str(num) for num in row) for row in grid)

# Sudoku grid
sudoku = [
    [0,8,0,0,0,0,0,7,0],
    [7,0,2,0,0,0,0,5,1],
    [0,6,0,0,0,7,9,0,8],
    [0,5,0,0,0,2,0,0,4],
    [1,0,0,0,0,0,2,3,0],
    [2,0,4,0,1,3,0,8,0],
    [0,0,5,0,8,9,1,0,0],
    [9,0,0,0,0,0,8,0,0],
    [0,1,7,2,5,6,4,0,3]
]

print("Original Sudoku:")
print_grid(sudoku)
original_str = grid_to_string(sudoku)
print("\nOriginal as string:", original_str)

print("\nSolving...\n")

if solve_sudoku(sudoku):
    print("Solved Sudoku:")
    print_grid(sudoku)
    solved_str = grid_to_string(sudoku)
    print("\nSolved as string:", solved_str)
else:
    print("No solution exists for this Sudoku puzzle.")
```

![image](./images/05.webp)

‍
