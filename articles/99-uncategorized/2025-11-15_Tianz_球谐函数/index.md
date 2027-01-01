---
title: 球谐函数
author: Tianz
blog_name: Tianz's Blog
blog_url: https://gendo.dpdns.org/
source_url: https://gendo.dpdns.org/%E7%90%83%E8%B0%90%E5%87%BD%E6%95%B0
published_at: '2025-11-15'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 物理
summary: 球谐函数球谐函数是拉普拉斯方程在球坐标系中形式解的角度部分。 Laplace 方程在球坐标下，Laplace 方程的形式如下：$$\nabla^{2}f = \frac{1}{r^{2}} \frac{\partial}{\partial
  r} \left( r^{2} \frac{\partial f}{\parti...
license: 版权归原作者所有
content_hash: sha256:993330c00137994399e6c6127f506dd78eb97f6695011f0c61fb84b1d5e89eab
---

> **原文标题**：球谐函数
> **作者 / 博客**：Tianz（[Tianz's Blog](https://gendo.dpdns.org/)）
> **原文链接**：<https://gendo.dpdns.org/%E7%90%83%E8%B0%90%E5%87%BD%E6%95%B0>
> **发布日期**：2025-11-15 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

球谐函数是拉普拉斯方程在球坐标系中形式解的角度部分。

## Laplace 方程

在球坐标下，Laplace 方程的形式如下：
$$
\nabla^{2}f = \frac{1}{r^{2}} \frac{\partial}{\partial r} \left( r^{2} \frac{\partial f}{\partial r} \right) + \frac{1}{r^{2} \sin \theta} \frac{\partial}{\partial \theta} \left( \sin \theta \frac{\partial f}{\partial \theta} \right) + \frac{1}{r^{2} \sin^{2} \theta} \frac{\partial^{2} f}{\partial \varphi^{2}} = 0
$$

通过**分离变量法**，设
$$
f(r \theta \varphi) = R(r) Y(\theta , \varphi) = R(r) \Theta(\theta) \Phi(\varphi),
$$
其中 $Y(\theta , \varphi)$ 代表角度部分的解，也就是球谐函数。

代入 Laplace 方程，得到：
$$
\frac{\Theta \Phi}{r^{2}} \frac{d}{dr} \left( r^{2} \frac{dR}{dr} \right) + \frac{R \Phi}{r^{2} \sin \theta} \frac{d}{d\theta} \left( \sin \theta \frac{d\Theta}{d\theta} \right) + \frac{R \Theta}{r^{2} \sin^{2} \theta} \frac{d^{2} \Phi}{d\varphi^{2}} = 0
$$
两边同乘 $\frac{r^2}{R \Theta \Phi}$
分离变量后：
$$
\begin{cases}
\dfrac{1}{R} \dfrac{d}{dr} \left( r^{2} \dfrac{dR}{dr} \right) = \lambda \\
\dfrac{1}{\Phi} \dfrac{d^{2} \Phi}{d\varphi^{2}} = -m^{2} \\
\lambda + \dfrac{1}{\Theta \sin \theta} \dfrac{d}{d\theta} \left( \sin \theta \dfrac{d\Theta}{d\theta} \right) - \dfrac{m^{2}}{\sin^{2} \theta} = 0
\end{cases}
$$

整理得到：
$$
\begin{cases}
r^{2} R’’ + 2r R’ - \lambda R = 0 \\
\Phi’’ + m^{2} \Phi = 0 \\
\sin \theta \dfrac{d}{d\theta} (\sin \theta \Theta’) + (\lambda \sin^{2} \theta - m^{2}) \Theta = 0
\end{cases}
$$

## 本征方程求解

其中 $\Phi$ 是一个以 $2\pi$ 为周期的函数，即满足周期性边界条件 $\Phi(\varphi) = \Phi(\varphi + 2\pi)$，因此 $m$ 必须为整数。解得：
$$
\Phi(\varphi) = e^{i m \varphi}, \quad m \in \mathbb{Z}
$$

对于 $\Theta$ 的方程，作变量替换 $t = \cos \theta$，则 $dt = -\sin \theta d\theta$，且 $|t| \leq 1$。记 $Y(t) = \Theta(\theta)$，方程化为：
$$
(1 - t^{2}) Y’’ - 2t Y’ + \left[ \lambda - \frac{m^{2}}{1 - t^{2}} \right] Y = 0
$$
即关于 $t$ 的**伴随勒让德方程**（Associated Legendre Equation）。

勒让德方程是一个 Sturm–Liouville 问题，其标准形式为：
$$
\frac{d}{dx} \left[ p(x) y’ \right] + \lambda w(x) y = 0
$$
其中 $p(x) = 1 - x^{2}$，权函数 $w(x) = 1$。要求解在 $(-1, 1)$ 内可积，且在端点 $x = \pm 1$ 处不发散。

采用 Frobenius 方法并施加正则性条件，设幂级数解：
$$
y(x) = \sum_{n=0}^{\infty} a_n x^n
$$
代入后得递推关系：
$$
a_{n+2} = \frac{n(n+1) - \lambda}{(n+2)(n+1)} a_n
$$
为保证级数不发散（即在 $x = \pm 1$ 收敛），必须使级数在某项后截断，即存在 $n = \ell$ 使得 $n(n+1) - \lambda = 0$，从而得到特征值：
$$
\lambda = \ell(\ell + 1), \quad \ell \in \mathbb{N}
$$

对应解为 **伴随勒让德函数** $P_{\ell}^{m}(t)$，其定义为：
$$
P_{\ell}^{m}(x) = (1 - x^{2})^{m/2} \frac{d^{m}}{dx^{m}} P_{\ell}(x)
$$
其中 $P_{\ell}(x)$ 是 $\ell$ 阶勒让德多项式，由罗德里格公式给出：
$$
P_{\ell}(x) = \frac{1}{2^{\ell} \ell!} \frac{d^{\ell}}{dx^{\ell}} (x^{2} - 1)^{\ell}
$$

因此可得：
$$
\Theta(\theta) = P_{\ell}^{m}(\cos \theta), \quad \ell \in \mathbb{N}, \quad |m| \leq \ell
$$

故球谐函数可表示为：
$$
Y_{\ell}^{m}(\theta, \varphi) = N e^{i m \varphi} P_{\ell}^{m}(\cos \theta), \quad m = 0, \pm 1, \pm 2, \ldots, \pm \ell
$$

经归一化后，标准球谐函数为：
$$
Y_{\ell}^{m}(\theta, \varphi) = (-1)^{m} \sqrt{ \frac{2\ell + 1}{4\pi} \cdot \frac{(\ell - m)!}{(\ell + m)!} } P_{\ell}^{m}(\cos \theta) e^{i m \varphi}
$$

这里的 $Y_{\ell}^{m}$ 称为 $\ell$ 和 $m$ 的球谐函数。以上推导中，$i$ 为虚数单位，$P_{\ell}^{m}$ 为伴随勒让德多项式。

[球谐函数查表](http://www.shuxueji.com/w/662)

而对于R,$R$的径向方程为欧拉方程
$$r^2 \frac{d^2 R}{dr^2} + 2r \frac{dR}{dr} - \lambda R = 0$$
代入 $\lambda = \ell(\ell+1)$，代入试探解 $R(r) = r^k$
$$k(k-1)r^k + 2kr^k - l(l+1)r^k = 0$$
特征方程：
$$k(k-1) + 2k - l(l+1) = 0$$
得到两个根：$k_1 = l$ 以及 $k_2 = -(l+1)$。
因为 $l$ 为非负整数，这两个根总是不相等的实数。因此，三维球坐标下的径向通解为：
$$R(r) = C_1 r^l + C_2 r^{-(l+1)}$$
