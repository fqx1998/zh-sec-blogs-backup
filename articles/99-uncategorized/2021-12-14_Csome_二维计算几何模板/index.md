---
title: 二维计算几何模板
author: Csome
blog_name: Csome
blog_url: https://blog.csome.cc/
source_url: https://blog.csome.cc/p/cg-template
published_at: '2021-12-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 二维计算几何模板 - Csome
license: 版权归原作者所有
content_hash: sha256:7b876723ef9582e892712e97eaa6153f9dda0a70b5063c530d1f29bf67812d73
---

> **原文标题**：二维计算几何模板
> **作者 / 博客**：Csome（[Csome](https://blog.csome.cc/)）
> **原文链接**：<https://blog.csome.cc/p/cg-template>
> **发布日期**：2021-12-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

1014 字

5 分钟

阅读量 --

 [![Hits](./images/01.svg)](https://hits.sh/blog.csome.cc/p/cg-template)

二维计算几何模板 2D Computational Geometry Template

2021-12-14

[算法](/archive/?category=%E7%AE%97%E6%B3%95)

/

 [计算几何](/archive/?tag=%E8%AE%A1%E7%AE%97%E5%87%A0%E4%BD%95)

/

 [算法](/archive/?tag=%E7%AE%97%E6%B3%95)

# 前提条件

```c++
#include <iostream>#include <cmath>#include <algorithm>using namespace std;typedef double temType; // 需要用到的类型
```

# 点（向量）

## 已知

(x,y)(x,y)(x,y)，点坐标或向量坐标

## 函数

相加、相减、与常数相加、点乘、叉乘、旋转、标准化

### 向量旋转

[cos⁡θ−sin⁡θsin⁡θcos⁡θ][xy]=[xcos⁡θ−ysin⁡θxsin⁡θ+ycos⁡θ]\begin{bmatrix} \cos \theta & -\sin \theta \\ \sin \theta & \cos \theta \end{bmatrix}
\begin{bmatrix} x \\ y \end{bmatrix} =
\begin{bmatrix} x\cos\theta-y\sin\theta \\ x\sin\theta+y\cos\theta \end{bmatrix}[cosθsinθ​−sinθcosθ​][xy​]=[xcosθ−ysinθxsinθ+ycosθ​]

## 代码

```c++
// 点或向量struct point{    temType x, y;    point(): x(0), y(0){}    point(temType _x, temType _y): x(_x), y(_y){}    point(const point &t){x = t.x;y = t.y;};    point operator-(const point& t) const{return {x-t.x, y-t.y};}   // 相减    point operator+(const point& t) const{return {t.x+x, t.y+y};}   // 相加    point operator*(temType t) const{return {x*t, y*t};}            // 与常数相乘    temType cdot(const point& t) const{return t.x*x+t.y*y;}                // 点乘    temType times(const point& t) const{return x*t.y-y*t.x;}               // 叉乘    bool operator==(const point& t) const{return x==t.x && y==t.y;}    bool operator!=(const point& t) const{return x!=t.x || y!=t.y;}    temType length() const{return sqrt(x*x+y*y); }    void normalize() {                                                  //标准化        temType sqt = sqrt(x*x+y*y);        x = x/sqt; y = y/sqt;    }    point rotation(temType t) const{                                    //向量旋转        temType cost=cos(t), sint=sin(t);        return {x*cost-y*sint, x*sint+y*cost};    }};typedef struct point pit;typedef struct point vtr;
```

# 极坐标点

```c++
struct polar{    temType p, e;    polar(temType _p, temType _e): p(_p), e(_e){}};typedef struct polar plr;
polar toPolar(const pit& t){ return {sqrt(t.x*t.x+t.y*t.y),atan2(t.y,t.x)}; }pit toRect(const plr& t){ return {t.p*cos(t.e), t.p*sin(t.e)}; }
```

# 线段

## 已知

已知线段两端端点A,BA,BA,B

## 函数

跨立实验，快速排斥实验

## 代码

```c++
// 线段struct segment{    pit A, B;    segment(const pit& _A, const pit& _B): A(_A), B(_B){}    pit midpoint() const{return {(A.x+B.x)/2.0, (A.y,B.y)/2.0};} // 中点    bool rapidRejectionExp(const segment& t) const { // 快速排斥实验 TODO 这里有一些错误        pit minTmp(min(A.x, B.x), min(A.y, B.y));        pit maxTmp(max(A.x, B.x), max(A.y, B.y));        return  (t.A.x >= minTmp.x && t.A.x <= maxTmp.x) && (t.A.y >= minTmp.y && t.A.y <= maxTmp.y) ||                (t.B.x >= minTmp.x && t.B.x <= maxTmp.x) && (t.B.y >= minTmp.y && t.B.y <= maxTmp.y);    }    bool straddleExp(const segment& t) const{ // 跨立实验//        if(!rapidRejectionExp(t)) return false;        vtr AB = B-A, tba = t.A-t.B;        temType t1 = AB.times(t.A-A) * AB.times(t.B-A), t2 = tba.times(A-t.B)*tba.times(B-t.B);        if(t1 < 0 && t2 < 0) return true;        else return false;    }};typedef struct segment seg;
```

# 直线与射线

## 已知

已知直线上一点和向量，P,s⃗P,\vec{s}P,s

## 函数

获得直线上的一点

### 求两直线交点

![image-20211208010814258.png](./images/02.webp)

公式

P=A−b⃗⋅BA⃗b⃗⋅a⃗⋅a⃗P=A-\frac{\vec{b}\cdot\vec{BA}}{\vec{b}\cdot\vec{a}}\cdot\vec{a}P=A−b⋅ab⋅BA​⋅a

## 代码

```c++
struct line{    pit P;    vtr s;    line(const pit& _P, const vtr& _s): P(_P), s(_s) {s.normalize();}    pit getPoint(temType t) const {return P + s*t;}    bool ispParallel(const line& t) const{return s.times(t.s)==0;} // 平行    bool isCoincide(const line& t) const{return s.times(t.s)==0 && ((s.times(P-t.P)==0));} // 重合    pit intersection(const line& t) const{ return P - s * (t.s.times(P-t.P) / t.s.times(s)); }};typedef struct line line; // 直线typedef struct line ray; // 射线
```

# 圆

## 已知

圆心OOO，半径rrr

## 代码

```c++
struct circle{    pit O;    temType r;    circle(const pit& _O, temType _r): O(_O), r(_r){}};typedef struct circle cle;
```

# 直线与圆

![image-20211207210954395](./images/03.webp)

## 已知

直线：PPP点坐标(Px,Py)(P_x,P_y)(Px​,Py​)，s⃗=(sx,sy)\vec{s}=(s_x,s_y)s=(sx​,sy​)

圆：OOO点坐标(Ox,Oy)(O_x,O_y)(Ox​,Oy​)，圆的半径rrr

## 推导

∣OE∣=s⃗×PO⃗∣s⃗∣∣PE∣=s⃗⋅PO⃗∣s⃗∣∣AE∣=∣BE∣=r2−∣OE∣2∣PA∣=∣PE∣−∣AE∣∣PB∣=∣PE∣+∣BE∣A=P+∣PA∣∣s⃗∣⋅s⃗B=P+∣PB∣∣s⃗∣⋅s⃗|OE|= \frac{\vec{s} \times \vec{PO}}{|\vec{s}|} \\
|PE|= \frac{\vec{s} \cdot \vec{PO}}{|\vec{s}|}\\
|AE|=|BE|=\sqrt{r^2-|OE|^2}\\
|PA|=|PE|-|AE|\\
|PB|=|PE|+|BE|\\
A=P+\frac{|PA|}{|\vec{s}|}\cdot\vec{s}\\
B=P+\frac{|PB|}{|\vec{s}|}\cdot\vec{s}∣OE∣=∣s∣s×PO​∣PE∣=∣s∣s⋅PO​∣AE∣=∣BE∣=r2−∣OE∣2​∣PA∣=∣PE∣−∣AE∣∣PB∣=∣PE∣+∣BE∣A=P+∣s∣∣PA∣​⋅sB=P+∣s∣∣PB∣​⋅s

## 代码

```c++
seg intersectionOfLineAndCircle(const line& p, const cle& c){    vtr PO = c.O - p.P;    temType OE = p.s.times(PO), PE = p.s.times(PO);    temType tmp = sqrt(c.r*c.r-OE*OE);    return {p.getPoint(PE-tmp), p.getPoint(PE+tmp)};}
```

# 凸包

## 已知

已知一个二维坐标图中每个顶点，求**最小周长**能够包含所有所有顶点的凸包

## 思路

先将点双关键字排序，横坐标为第一关键字，纵坐标为第二关键字

排序之后

![image-20211212014228314](./images/04.webp)

图片向量方向迭代方向

之后维护单调单调栈，其中栈顶为S1S_1S1​，栈顶第二元素为S2S_2S2​，当前检查的点为PPP，由于凸包是不会出现右转的，所以当出现S2S1⃗×S1P⃗<0\vec{S_2S_1}\times\vec{S_1P}<0S2​S1​​×S1​P​<0说明栈顶的元素不是最优凸包，弹出栈顶重复上一步。

![image-20211212015343214](./images/05.webp)

![image-20211212015443970](./images/06.webp)

![image-20211212020720648](./images/07.webp)

第一次循环迭代之后，会发现求完了下凸包先在需要倒转迭代方向，再次遍历

![image-20211212020937318](./images/08.webp)

![image-20211212021008797](./images/09.webp)

![image-20211212021050303](./images/10.webp)

![image-20211212021139971](./images/11.webp)

第二次迭代完善上凸包，最终会形成一个最短周长的能够包含所有顶点的凸包

注意：运行结果最后还会添加一次初始节点，那么周长就为∑i=0tp−1∣pipi+1⃗∣\sum_{i=0}^{tp-1}|\vec{p_ip_{i+1}}|∑i=0tp−1​∣pi​pi+1​​∣

## 代码

```c++
const int N = 1e5+10;pit p[N];int stk[N<<1];int tp;
bool cmp(pit &a, pit &b){    if(a.x == b.x) return a.y < b.y;    return a.x < b.x;}
int main() {    debug;    int n;    temType xt, yt;    cin >> n;    for(int i = 0; i < n; ++i) {        cin >> xt >> yt;        p[i] = point(xt, yt);    }    sort(p, p+n, cmp);    stk[++tp] = 0;    for(int i = 1; i < n; ++i) {        while (tp >= 2 && ((p[stk[tp]]-p[stk[tp-1]]).times(p[i]-p[stk[tp]]) < 0)) tp--;        stk[++tp] = i;    }    int tmp = tp;    for(int i = n-1; i >= 0; --i){        while (tp > tmp && ((p[stk[tp]]-p[stk[tp-1]]).times(p[i]-p[stk[tp]]) < 0)) tp--;        stk[++tp] = i;    }    temType ans = 0;    for(int i = 1; i <= tp; ++i) {        ans += (p[stk[i]] - p[stk[i-1]]).length();    }    printf("%.2f", ans);}
```

*Translate by [Kimi-K3](https://www.kimi.com)*

# Prerequisites

```c++
#include <iostream>#include <cmath>#include <algorithm>using namespace std;typedef double temType; // the type we will use
```

# Point (Vector)

## Given

(x,y)(x,y)(x,y), the coordinates of a point or a vector

## Operations

Addition, subtraction, addition with a constant, dot product, cross product, rotation, normalization

### Vector Rotation

[cos⁡θ−sin⁡θsin⁡θcos⁡θ][xy]=[xcos⁡θ−ysin⁡θxsin⁡θ+ycos⁡θ]\begin{bmatrix} \cos \theta & -\sin \theta \\ \sin \theta & \cos \theta \end{bmatrix}
\begin{bmatrix} x \\ y \end{bmatrix} =
\begin{bmatrix} x\cos\theta-y\sin\theta \\ x\sin\theta+y\cos\theta \end{bmatrix}[cosθsinθ​−sinθcosθ​][xy​]=[xcosθ−ysinθxsinθ+ycosθ​]

## Code

```c++
// point or vectorstruct point{    temType x, y;    point(): x(0), y(0){}    point(temType _x, temType _y): x(_x), y(_y){}    point(const point &t){x = t.x;y = t.y;};    point operator-(const point& t) const{return {x-t.x, y-t.y};}   // subtraction    point operator+(const point& t) const{return {t.x+x, t.y+y};}   // addition    point operator*(temType t) const{return {x*t, y*t};}            // multiplication by a constant    temType cdot(const point& t) const{return t.x*x+t.y*y;}                // dot product    temType times(const point& t) const{return x*t.y-y*t.x;}               // cross product    bool operator==(const point& t) const{return x==t.x && y==t.y;}    bool operator!=(const point& t) const{return x!=t.x || y!=t.y;}    temType length() const{return sqrt(x*x+y*y); }    void normalize() {                                                  //normalization        temType sqt = sqrt(x*x+y*y);        x = x/sqt; y = y/sqt;    }    point rotation(temType t) const{                                    //vector rotation        temType cost=cos(t), sint=sin(t);        return {x*cost-y*sint, x*sint+y*cost};    }};typedef struct point pit;typedef struct point vtr;
```

# Point in Polar Coordinates

```c++
struct polar{    temType p, e;    polar(temType _p, temType _e): p(_p), e(_e){}};typedef struct polar plr;
polar toPolar(const pit& t){ return {sqrt(t.x*t.x+t.y*t.y),atan2(t.y,t.x)}; }pit toRect(const plr& t){ return {t.p*cos(t.e), t.p*sin(t.e)}; }
```

# Segment

## Given

The two endpoints A,BA,BA,B of the segment are known

## Operations

Straddle test, rapid rejection test

## Code

```c++
// segmentstruct segment{    pit A, B;    segment(const pit& _A, const pit& _B): A(_A), B(_B){}    pit midpoint() const{return {(A.x+B.x)/2.0, (A.y,B.y)/2.0};} // midpoint    bool rapidRejectionExp(const segment& t) const { // rapid rejection test TODO there are some errors here        pit minTmp(min(A.x, B.x), min(A.y, B.y));        pit maxTmp(max(A.x, B.x), max(A.y, B.y));        return  (t.A.x >= minTmp.x && t.A.x <= maxTmp.x) && (t.A.y >= minTmp.y && t.A.y <= maxTmp.y) ||                (t.B.x >= minTmp.x && t.B.x <= maxTmp.x) && (t.B.y >= minTmp.y && t.B.y <= maxTmp.y);    }    bool straddleExp(const segment& t) const{ // straddle test//        if(!rapidRejectionExp(t)) return false;        vtr AB = B-A, tba = t.A-t.B;        temType t1 = AB.times(t.A-A) * AB.times(t.B-A), t2 = tba.times(A-t.B)*tba.times(B-t.B);        if(t1 < 0 && t2 < 0) return true;        else return false;    }};typedef struct segment seg;
```

# Line and Ray

## Given

A point on the line and a vector are known, P,s⃗P,\vec{s}P,s

## Operations

Get a point on the line

### Finding the Intersection of Two Lines

![image-20211208010814258.png](./images/02.webp)

Formula

P=A−b⃗⋅BA⃗b⃗⋅a⃗⋅a⃗P=A-\frac{\vec{b}\cdot\vec{BA}}{\vec{b}\cdot\vec{a}}\cdot\vec{a}P=A−b⋅ab⋅BA​⋅a

## Code

```c++
struct line{    pit P;    vtr s;    line(const pit& _P, const vtr& _s): P(_P), s(_s) {s.normalize();}    pit getPoint(temType t) const {return P + s*t;}    bool ispParallel(const line& t) const{return s.times(t.s)==0;} // parallel    bool isCoincide(const line& t) const{return s.times(t.s)==0 && ((s.times(P-t.P)==0));} // coincident    pit intersection(const line& t) const{ return P - s * (t.s.times(P-t.P) / t.s.times(s)); }};typedef struct line line; // linetypedef struct line ray; // ray
```

# Circle

## Given

Center OOO, radius rrr

## Code

```c++
struct circle{    pit O;    temType r;    circle(const pit& _O, temType _r): O(_O), r(_r){}};typedef struct circle cle;
```

# Line and Circle

![image-20211207210954395](./images/03.webp)

## Given

Line: coordinates of point PPP (Px,Py)(P_x,P_y)(Px​,Py​), s⃗=(sx,sy)\vec{s}=(s_x,s_y)s=(sx​,sy​)

Circle: coordinates of point OOO (Ox,Oy)(O_x,O_y)(Ox​,Oy​), radius of the circle rrr

## Derivation

∣OE∣=s⃗×PO⃗∣s⃗∣∣PE∣=s⃗⋅PO⃗∣s⃗∣∣AE∣=∣BE∣=r2−∣OE∣2∣PA∣=∣PE∣−∣AE∣∣PB∣=∣PE∣+∣BE∣A=P+∣PA∣∣s⃗∣⋅s⃗B=P+∣PB∣∣s⃗∣⋅s⃗|OE|= \frac{\vec{s} \times \vec{PO}}{|\vec{s}|} \\
|PE|= \frac{\vec{s} \cdot \vec{PO}}{|\vec{s}|}\\
|AE|=|BE|=\sqrt{r^2-|OE|^2}\\
|PA|=|PE|-|AE|\\
|PB|=|PE|+|BE|\\
A=P+\frac{|PA|}{|\vec{s}|}\cdot\vec{s}\\
B=P+\frac{|PB|}{|\vec{s}|}\cdot\vec{s}∣OE∣=∣s∣s×PO​∣PE∣=∣s∣s⋅PO​∣AE∣=∣BE∣=r2−∣OE∣2​∣PA∣=∣PE∣−∣AE∣∣PB∣=∣PE∣+∣BE∣A=P+∣s∣∣PA∣​⋅sB=P+∣s∣∣PB∣​⋅s

## Code

```c++
seg intersectionOfLineAndCircle(const line& p, const cle& c){    vtr PO = c.O - p.P;    temType OE = p.s.times(PO), PE = p.s.times(PO);    temType tmp = sqrt(c.r*c.r-OE*OE);    return {p.getPoint(PE-tmp), p.getPoint(PE+tmp)};}
```

# Convex Hull

## Given

Given every vertex in a 2D coordinate plane, find the convex hull with the **minimum perimeter** that contains all the vertices

## Approach

First sort the points by two keys, with the x-coordinate as the primary key and the y-coordinate as the secondary key

After sorting

![image-20211212014228314](./images/04.webp)

The vector direction in the picture is the iteration direction

Then maintain a monotonic stack, where the top of the stack is S1S_1S1​, the second element from the top is S2S_2S2​, and the point currently being checked is PPP. Since a convex hull never makes a right turn, when S2S1⃗×S1P⃗<0\vec{S_2S_1}\times\vec{S_1P}<0S2​S1​​×S1​P​<0 it means the element at the top of the stack is not part of the optimal convex hull, so pop the top and repeat the previous step.

![image-20211212015343214](./images/05.webp)

![image-20211212015443970](./images/06.webp)

![image-20211212020720648](./images/07.webp)

After the first iteration, you will find that the lower hull has been computed; now you need to reverse the iteration direction and traverse again

![image-20211212020937318](./images/08.webp)

![image-20211212021008797](./images/09.webp)

![image-20211212021050303](./images/10.webp)

![image-20211212021139971](./images/11.webp)

The second iteration completes the upper hull, eventually forming a convex hull with the shortest perimeter that contains all vertices

Note: the result will add the initial node once more at the end, so the perimeter is ∑i=0tp−1∣pipi+1⃗∣\sum_{i=0}^{tp-1}|\vec{p_ip_{i+1}}|∑i=0tp−1​∣pi​pi+1​​∣

## Code

```c++
const int N = 1e5+10;pit p[N];int stk[N<<1];int tp;
bool cmp(pit &a, pit &b){    if(a.x == b.x) return a.y < b.y;    return a.x < b.x;}
int main() {    debug;    int n;    temType xt, yt;    cin >> n;    for(int i = 0; i < n; ++i) {        cin >> xt >> yt;        p[i] = point(xt, yt);    }    sort(p, p+n, cmp);    stk[++tp] = 0;    for(int i = 1; i < n; ++i) {        while (tp >= 2 && ((p[stk[tp]]-p[stk[tp-1]]).times(p[i]-p[stk[tp]]) < 0)) tp--;        stk[++tp] = i;    }    int tmp = tp;    for(int i = n-1; i >= 0; --i){        while (tp > tmp && ((p[stk[tp]]-p[stk[tp-1]]).times(p[i]-p[stk[tp]]) < 0)) tp--;        stk[++tp] = i;    }    temType ans = 0;    for(int i = 1; i <= tp; ++i) {        ans += (p[stk[i]] - p[stk[i-1]]).length();    }    printf("%.2f", ans);}
```

二维计算几何模板

<https://blog.csome.cc/p/cg-template/>

作者

Csome

发布于

2021-12-14

许可协议

[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)

[[TQLCTF]Pwn Tunbelievable_write wp](/p/TqlCTF-unbelievable-write/) [微调Hexo主题Anatolo接入gitalk](/p/Anatolo-pug-gitalk/)

© 2026 Csome. All Rights Reserved. /
[RSS](/rss.xml) /
[Sitemap](/sitemap-index.xml)
Powered by
[Astro](https://astro.build) &
[Fuwari](https://github.com/saicaca/fuwari)
