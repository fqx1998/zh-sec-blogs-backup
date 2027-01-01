---
title: Linear Algebra
author: L0x1c
blog_name: L0x1c's Blog
blog_url: http://l0x1c.com/
source_url: https://l0x1c.com/posts/linear-algebra
published_at: '2026-11-01'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: Essence of Linear Algebra (3Blue1Brown) 课程链接：Essence of Linear Algebra Playlist 01. 向量究竟是什么 “The introduction of
  numbers as coordinates is an act of violence.”...
license: 版权归原作者所有
content_hash: sha256:e2ac285a92a11430964bf2e1d39c0f09b32ff5a2a6db28e0713ad5a7104f95a0
---

> **原文标题**：Linear Algebra
> **作者 / 博客**：L0x1c（[L0x1c's Blog](http://l0x1c.com/)）
> **原文链接**：<https://l0x1c.com/posts/linear-algebra>
> **发布日期**：2026-11-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Essence of Linear Algebra (3Blue1Brown)

课程链接：[Essence of Linear Algebra Playlist](https://www.youtube.com/watch?v=fNk_zzaMoSs&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)

## 01. 向量究竟是什么

> “The introduction of numbers as coordinates is an act of violence.” — Hermann Weyl

这一节开头引用了外尔的这句话：空间里的几何对象本来和数字没关系，坐标系其实是我们硬贴上去的一张网格

### 看待向量的三种视角

不同学科里，大家对“向量（Vector）”的第一反应不太一样：

[![Three Perspectives of a Vector](./images/01.webp)](/posts/linear-algebra/ch01-three-perspectives.png)

Three Perspectives of a Vector

- **物理视角**：空间中的箭头。只要**长度**和**方向**不变，把箭头平移到空间里的任何位置，它都还是同一个向量。平面里的是二维向量，立体空间里的是三维向量
- **计算机 / 数据视角**：有序的数字列表，比如做房价分析时，只看面积和价格，一套房子就能写成 $\begin{bmatrix} 2600 \\ 300000 \end{bmatrix}$。在这里“向量”基本就是列表（list）的别名，关键在于**顺序不能乱**——面积和房价互换含义就全变了，列表有几个数，向量就是几维
- **数学视角**：最抽象也最通用。数学家不在乎它到底是个箭头还是数组，只要一类对象能合理地定义**相加**（$\vec{v} + \vec{w}$）和**数乘**（$c \cdot \vec{v}$），都可以当成向量来研究。

### 用坐标系把箭头翻译成数字

物理里的箭头到处都可以放，但在线性代数里，我们通常会做一个统一约定：**把向量的起点（尾部）固定在原点 $(0, 0)$ 上**

[![Coordinates as Movement Instructions](./images/02.webp)](/posts/linear-algebra/ch01-coordinates.png)

Coordinates as Movement Instructions

起点锁死在原点之后，每个箭头就和一组坐标一一对应了。理解坐标最直观的办法，是把它当成**从原点出发的行走指令**：

- 比如二维平面 $\mathbb{R}^2$ 里的 $\vec{v} = \begin{bmatrix} -2 \\ 3 \end{bmatrix}$：第一个数 $-2$ 表示沿 $x$ 轴向左走 $2$ 格，第二个数 $3$ 表示再向上走 $3$ 格。
- **写法习惯**：为了和平面上的点 $(-2, 3)$ 区分开，向量一般用方括号**竖着写**成 $\begin{bmatrix} -2 \\ 3 \end{bmatrix}$（行内写不开时也会记作 $[-2, 3]^T$）
- 放到三维空间 $\mathbb{R}^3$ 里也一样，多加一条垂直的 $z$ 轴，每个向量变成三个数，比如 $\vec{w} = \begin{bmatrix} 2 \\ 1 \\ 3 \end{bmatrix}$，依次对应沿 $x$、$y$、$z$ 轴走几步

### 向量加法：首尾相接 = 分量相加

线性代数里最基础的运算就两个：**向量加法**和**向量数乘**。几乎后面所有概念都是从这两个运算长出来的

[![Vector Addition](./images/03.webp)](/posts/linear-algebra/ch01-vector-addition.png)

Vector Addition

把 $\vec{v}$ 和 $\vec{w}$ 相加时，几何上的做法是保持 $\vec{v}$ 在原点不动，把 $\vec{w}$ 平移过去，让它的尾部接在 $\vec{v}$ 的箭头上（Tip-to-Tail），再从原点直接连到新的终点，得到的箭头就是 $\vec{v} + \vec{w}$

把每个向量想成**一段位移**：

- 一维数轴上算 $2 + 5 = 7$，本质就是先向右走 $2$ 步，再从落点接着向右走 $5$ 步，合起来等于直接走 $7$ 步
- 二维里完全一样：先走 $\vec{v} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$（右 $1$、上 $2$），再接着走 $\vec{w} = \begin{bmatrix} 3 \\ -1 \end{bmatrix}$（右 $3$、下 $1$）

把水平和竖直分开算总位移，立刻就能看出为什么几何上的“首尾相接”刚好等价于代数上的“对应分量相加”：

$$\begin{bmatrix} 1 \\ 2 \end{bmatrix} + \begin{bmatrix} 3 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 + 3 \\ 2 + (-1) \end{bmatrix} = \begin{bmatrix} 4 \\ 1 \end{bmatrix}$$

一般形式：

$$\begin{bmatrix} x_1 \\ y_1 \end{bmatrix} + \begin{bmatrix} x_2 \\ y_2 \end{bmatrix} = \begin{bmatrix} x_1 + x_2 \\ y_1 + y_2 \end{bmatrix}$$

### 向量数乘：拉伸、压缩与反向

用一个普通数字去乘一个向量，几何上就是沿着它原本所在的直线做**缩放（Scaling）**：

[![Scalar Multiplication](./images/04.webp)](/posts/linear-algebra/ch01-scalar-multiplication.png)

Scalar Multiplication

以 $\vec{v} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$ 为例：

- 乘以 $2$：方向不变，长度拉长到原来的 $2$ 倍，得到 $\begin{bmatrix} 4 \\ 2 \end{bmatrix}$
- 乘以 $\frac{1}{3}$：方向不变，压缩成原来的 $\frac{1}{3}$，得到 $\begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix}$
- 乘以 $-1.8$：负号先把箭头翻转 $180^\circ$ 指向反方向，再拉长到 $1.8$ 倍，得到 $\begin{bmatrix} -3.6 \\ -1.8 \end{bmatrix}$
- 乘以 $0$：缩回原点，变成零向量 $\begin{bmatrix} 0 \\ 0 \end{bmatrix}$。

英文里缩放向量的动作叫 **Scaling**，用来缩放向量的那个数自然就叫 **Scalar（标量）** 在线性代数里，单个数字几乎一直在干缩放向量的活，所以“数字”和“标量”基本可以混用

落到坐标计算上也很直接，每个分量分别乘以这个标量就行：

$$c \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} cx \\ cy \end{bmatrix}$$

### 这一节真正想建立的观念

3Blue1Brown 结尾那句话：**线性代数真正的威力，不在于单独选几何视角还是数字视角，而在于能在两者之间来回翻译** 那么世纪上做数据分析或 AI 时，它能把一堆数字列表翻译成空间里的几何结构来思考；做物理或图形学时，它又能把空间里的运动和变化翻译成数组交给计算机去算

## 02. 线性组合. 张成的空间与基

> “Mathematics requires a small dose, not of genius, but of an imaginative freedom which, in a larger dose, would be insanity.” — Angus K. Rodgers

### 换个眼光看坐标：坐标其实是标量

第一节里我们把坐标看作“沿坐标轴走几步”，这一节要换一个更有力的看法：**把坐标看成用来缩放基向量的标量**。

在二维 $xy$ 坐标系里，有两个特别的基础向量，叫做**标准基向量（Basis Vectors）**：

- $\hat{i} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$：沿 $x$ 轴正方向、长度为 $1$ 的单位向量
- $\hat{j} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$：沿 $y$ 轴正方向、长度为 $1$ 的单位向量

当你看到向量 $\vec{v} = \begin{bmatrix} 3 \\ -2 \end{bmatrix}$ 时，可以把它理解成：拿 $3$ 去缩放 $\hat{i}$，拿 $-2$ 去缩放 $\hat{j}$，再把两个缩放后的向量加起来：

$$\vec{v} = \begin{bmatrix} 3 \\ -2 \end{bmatrix} = 3\hat{i} + (-2)\hat{j}$$[![Basis Vectors and Linear Combination](./images/05.webp)](/posts/linear-algebra/ch02-basis-linear-combo.png)

Basis Vectors and Linear Combination

这里藏着一个很关键的观念：**其实我们完全可以选另一对不同的基向量**。只要基向量换了，同样一组数字 $\begin{bmatrix} 3 \\ -2 \end{bmatrix}$ 就会指向空间里完全不同的向量。所以任何用数字描述向量的坐标，背后都隐含着对“基向量”的选择。

### 线性组合（Linear Combination）

把两个向量 $\vec{v}$ 和 $\vec{w}$ 各自乘以一个标量再相加，得到的就是它们的**线性组合**：

$$a\vec{v} + b\vec{w}$$

为什么带一个“线性（Linear）”？因为如果固定其中一个标量（比如固定 $a$），只让另一个标量 $b$ 自由变化，合成向量的终点画出来的刚好是一条**直线**。

### 张成的空间（Span）

让 $a$ 和 $b$ 跑遍所有实数，所有能通过 $a\vec{v} + b\vec{w}$ 组合出来的向量集合，叫做 $\vec{v}$ 和 $\vec{w}$ **张成的空间（Span）**。说白了就是：**只靠加法和数乘这两个动作，这组向量能帮你到达空间里的哪些地方？**

[![Span of Two Vectors in 2D](./images/06.webp)](/posts/linear-algebra/ch02-span-2d.png)

Span of Two Vectors in 2D

在二维平面 $\mathbb{R}^2$ 里，两个向量张成的空间只有三种可能：

- **不共线（一般情况）**：能到达整个二维平面 $\mathbb{R}^2$ 里的任意一点
- **共线（落在同一条过原点的直线上）**：不管怎么缩放相加，终点都被锁死在这条直线上
- **两个都是零向量**：寸步难行，只能停在原点 $(0, 0)$

### 三维里的张成空间、线性相关与基

把视角拉到三维空间 $\mathbb{R}^3$，概念就更立体了：

- 两个不共线的三维向量，张成的是一个**过原点的二维平面**
- 再加入第三个向量 $\vec{u}$，就会分出两种截然不同的情况：

[![Linear Dependence vs. Independence in R3](./images/07.webp)](/posts/linear-algebra/ch02-span-3d-dependence.png)

Linear Dependence vs. Independence in R3

1. **线性相关（Linearly Dependent）**：如果 $\vec{u}$ 刚好躺在前两个向量张成的平面里，它能写成 $\vec{u} = a\vec{v} + b\vec{w}$，属于**多余的向量**——就算把它删掉，张成的空间也不会变小（还是那个二维平面）
2. **线性无关（Linearly Independent）**：如果 $\vec{u}$ 指向平面之外，它就真正带来了新的维度，把整个平面沿着 $\vec{u}$ 的方向来回推拉，扫过整个三维空间 $\mathbb{R}^3$

顺理成章就能得到**基（Basis）**的严格定义：

> 向量空间的一组**基**，就是**张成该空间的一组线性无关向量**（既能覆盖整个空间，又没有任何多余的向量）。

### 这一节真正想建立的观念

以后看到向量坐标，不要只把它当静态的“位置”，要习惯把它拆成**对基向量的缩放与叠加（线性组合）**；判断一组向量有没有冗余、能撑起几维空间，本质上就是在看它们的**张成空间（Span）**和**线性无关性**。

## 03. 矩阵与线性变换

> “Unfortunately, no one can be told what the Matrix is. You have to see it for yourself.” — Morpheus

### 变换就是“让空间动起来”的函数

“变换（Transformation）”本质上就是“函数（Function）”——输入一个向量，输出另一个向量。线性代数里偏爱叫它“变换”，是因为它提醒我们用**运动的画面**去理解：不是一个个孤立地算点，而是把整个空间里的所有点同时搬到新位置。

### 什么才叫“线性（Linear）”变换？

并不是所有空间变形都叫线性变换，几何上满足下面两条极其直观的条件就行：

- **直线依然是直线**（不能变弯）
- **原点保持固定不动**

[![What Makes a Transformation Linear](./images/08.webp)](/posts/linear-algebra/ch03-linear-vs-nonlinear.png)

What Makes a Transformation Linear

合起来看，一个线性变换的视觉特征非常醒目：**所有网格线在变换后依然保持平行且等距分布**（Grid lines remain parallel and evenly spaced）。

### 矩阵的本质：记录基向量的落脚点

听起来要描述整个无限大的平面怎么动好像很复杂，但因为网格线始终平行且等距，**你只需要盯住 $\hat{i}$ 和 $\hat{j}$ 两个基向量最后落在了哪，整个空间的变换就被唯一锁死了**。

拿任意向量 $\vec{v} = \begin{bmatrix} -1 \\ 2 \end{bmatrix} = -1\hat{i} + 2\hat{j}$ 来说，不管网格怎么拉伸旋转，变换后的 $\vec{v}'$ 依然是**变换后的 $\hat{i}'$ 和 $\hat{j}'$ 的同一个线性组合**：

$$\vec{v}' = -1\hat{i}' + 2\hat{j}'$$

假设某个变换把 $\hat{i}$ 送到 $\begin{bmatrix} 1 \\ -2 \end{bmatrix}$，把 $\hat{j}$ 送到 $\begin{bmatrix} 3 \\ 0 \end{bmatrix}$，那么不用看动画也能直接算出 $\vec{v}$ 的新坐标：

$$\vec{v}' = -1\begin{bmatrix} 1 \\ -2 \end{bmatrix} + 2\begin{bmatrix} 3 \\ 0 \end{bmatrix} = \begin{bmatrix} -1 + 6 \\ 2 + 0 \end{bmatrix} = \begin{bmatrix} 5 \\ 2 \end{bmatrix}$$[![Matrix Equals Where Basis Vectors Land](./images/09.webp)](/posts/linear-algebra/ch03-matrix-as-basis.png)

Matrix Equals Where Basis Vectors Land

而**矩阵（Matrix）**其实就是把 $\hat{i}'$ 和 $\hat{j}'$ 的新坐标并排打包写在一起的记号——第一列记 $\hat{i}$ 的落脚点，第二列记 $\hat{j}$ 的落脚点。矩阵乘向量的公式也根本不用死背，它就是在算新基向量的线性组合：

$$\begin{bmatrix} a & b \\ c & d \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = x\begin{bmatrix} a \\ c \end{bmatrix} + y\begin{bmatrix} b \\ d \end{bmatrix} = \begin{bmatrix} ax + by \\ cx + dy \end{bmatrix}$$

### 几个经典的二维线性变换

记住“**每一列就是对应基向量的去向**”，很多经典矩阵看一眼就能在脑子里播动画：

[![Classic 2D Linear Transformations](./images/10.webp)](/posts/linear-algebra/ch03-classic-transforms.png)

Classic 2D Linear Transformations

- **逆时针旋转 $90^\circ$（Rotation）**：$\hat{i}$ 转到正上方 $\begin{bmatrix} 0 \\ 1 \end{bmatrix}$，$\hat{j}$ 转到正左方 $\begin{bmatrix} -1 \\ 0 \end{bmatrix}$，矩阵就是 $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$
- **剪切（Shear）**：$\hat{i}$ 原地不动留在 $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$，$\hat{j}$ 往右斜到 $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$，矩阵就是 $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$
- **列向量线性相关（降维压缩）**：比如 $\begin{bmatrix} 2 & -2 \\ 1 & -1 \end{bmatrix}$，变换后的 $\hat{i}'$ 和 $\hat{j}'$ 落在同一条直线上，整个二维平面会直接被**拍扁成一条一维直线**

### 这一节真正想建立的观念

以后只要在书上或代码里看到一个矩阵，别只把它当成一张静止的数字表格——**直接把它读成一种对空间的线性变换，第一列看成 $\hat{i}$ 去了哪，第二列看成 $\hat{j}$ 去了哪**。矩阵乘法、行列式、逆矩阵、特征向量，后面几乎全靠这个直觉一路贯通。

## 矩阵乘法即变换复合

## 三维线性变换

## 行列式
