---
title: Schrödinger Equation求解氢原子轨道
author: Tianz
blog_name: Tianz's Blog
blog_url: https://gendo.dpdns.org/
source_url: https://gendo.dpdns.org/Schrodinger-Equation%E6%B1%82%E8%A7%A3%E6%B0%A2%E5%8E%9F%E5%AD%90%E8%BD%A8%E9%81%93
published_at: '2025-11-12'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 物理
summary: IntroductionAs we all know, the Schrödinger equation forms the foundation of quantum mechanics. But how can this
  equation be derived?We can begin with the class...
license: 版权归原作者所有
content_hash: sha256:c0ddc4a70175b0745b4b8f8df1086804e19037b0a57e0a2ec1cd3e53bf8adc0e
---

> **原文标题**：Schrödinger Equation求解氢原子轨道
> **作者 / 博客**：Tianz（[Tianz's Blog](https://gendo.dpdns.org/)）
> **原文链接**：<https://gendo.dpdns.org/Schrodinger-Equation%E6%B1%82%E8%A7%A3%E6%B0%A2%E5%8E%9F%E5%AD%90%E8%BD%A8%E9%81%93>
> **发布日期**：2025-11-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Introduction

As we all know, the Schrödinger equation forms the foundation of quantum mechanics. But how can this equation be derived?
We can begin with the classical expression for the total energy of a particle:
$$E = \frac{p^2}{2m}+V$$
and then substitute the corresponding quantum-mechanical operators for energy and momentum into it.
According to the **de Broglie relations**, the momentum and energy of a particle are related to the wave properties by
$$p = \frac{h}{\lambda}, \quad E = h\nu = \hbar \omega$$
Thus, the classical expression for the total energy — the sum of kinetic and potential energy — becomes the starting point for constructing the quantum form.
For a free particle, the wave function can be represented as
$$\Psi(x, t) = A e^{i(kx - \omega t)}$$
where A is the amplitude,$k = \frac{2\pi}{\lambda}$ is the wave number, and ω is the angular frequency.
By substituting the wave function $\Psi(x, t) = A e^{i(kx - \omega t)}$ into the classical energy equation, we can express the kinetic and total energy in terms of wave parameters.
For a free particle, the kinetic energy is given by

$$E = \frac{p^2}{2m} = \frac{(\hbar k)^2}{2m}$$

Meanwhile, from the time dependence $e^{-i\omega t}$, we know that the total energy is also related to the time derivative of the wave function:
$$E \Psi = i\hbar \frac{\partial \Psi}{\partial t}$$

and the momentum operator can be represented as

$$p \Psi = -i\hbar \frac{\partial \Psi}{\partial x}$$

Substituting these operator forms into the classical energy expression (E = \frac{p^2}{2m} + V(x)) gives

$$i\hbar \frac{\partial \Psi}{\partial t} = \left[-\frac{\hbar^2}{2m} \frac{\partial^2}{\partial x^2} + V(x)\right]\Psi$$

This is the **time-dependent Schrödinger equation** in one dimension. It describes how the wave function of a quantum system evolves over time under the influence of a potential $V(x)$.

When we generalize the one-dimensional case to three dimensions, the spatial derivative $\frac{\partial^2}{\partial x^2}$ is replaced by the **Laplacian operator** $\nabla^2$, which represents the sum of second derivatives with respect to all spatial coordinates:

$$\nabla^2 = \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}$$

Accordingly, the **time-dependent Schrödinger equation** in three dimensions takes the form:

$$i\hbar \frac{\partial \Psi(\mathbf{r}, t)}{\partial t}
= \left[-\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r}, t)\right]\Psi(\mathbf{r}, t)$$
where

- $\Psi(\mathbf{r}, t)$ is the wave function depending on both position $\mathbf{r} = (x, y, z)$ and time $t$;
- $\nabla^2$ describes the spatial curvature of the wave function;
- $V(\mathbf{r}, t)$ represents the potential energy field.

This equation serves as the fundamental dynamical law of non-relativistic quantum mechanics, governing the time evolution of all quantum states.

## Time-Independent Schrödinger Equation (TISE)

For stationary states (energy eigenstates), we use the time-independent Schrödinger equation:
$$\hat{H} \psi(\mathbf{r}) = E \psi(\mathbf{r})$$
For the hydrogen atom, the Hamiltonian $\hat{H}$ includes the kinetic energy of the electron and the Coulomb potential energy between the electron and the proton:
$$\hat{H} = -\frac{\hbar^2}{2\mu} \nabla^2 - \frac{e^2}{4\pi \varepsilon_0 r}$$
$$\mu \text{: reduced mass of the electron–proton system}$$

## Use of Spherical Coordinates

Because the potential is spherically symmetric $V = V(r)$, it’s natural to use spherical coordinates $(r, \theta, \phi)$. In these coordinates, the Laplacian becomes:
$$\nabla^2 = \frac{1}{r^2} \frac{\partial}{\partial r} \left( r^2 \frac{\partial}{\partial r} \right) + \frac{1}{r^2 \sin\theta} \frac{\partial}{\partial \theta} \left( \sin\theta \frac{\partial}{\partial \theta} \right) + \frac{1}{r^2 \sin^2\theta} \frac{\partial^2}{\partial \phi^2}$$
We seek separable solutions of the form:
$$\psi(r, \theta, \phi) = R(r) Y(\theta, \phi) = R(r) \Theta(\theta) \Phi(\phi)$$

The angular part $Y(\theta, \phi)$ turns out to be the spherical harmonics $Y_\ell^m(\theta, \phi)$ , which are eigenfunctions of the angular momentum operators.
