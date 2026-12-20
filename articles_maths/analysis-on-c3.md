# __Analysis on $\mathbb{C}^{3}$__

## Introduction

This article treats the basic analysis on the complex three-dimensional space: the Cauchy–Riemann equations in three complex variables, the Wirtinger operators, the ring $\mathcal{O}(\mathbb{C}^{3})$, the maximum principle and the identity theorem, and the iterated Cauchy formula on the polydisc. The space is *The Complex Three-Dimensional Space*; the domains are *The Ball and the Bicylinder in $\mathbb{C}^{3}$*; the general theory is *Several Complex Variables*.

**The main facts are these.** A function $f:\mathbb{C}^{3}\to\mathbb{C}$ is holomorphic exactly when $\partial f/\partial\bar Q_{j}=0$ for $j=1,2,3$; locally it is a convergent power series in $Q_{1},Q_{2},Q_{3}$. The ring $\mathcal{O}(\mathbb{C}^{3})$ is an integral domain, the maximum principle and the identity theorem hold, and the Cauchy formula holds as an iterated integral over the three circles of a polydisc.

## The Cauchy–Riemann Equations and the Wirtinger Operators

**Holomorphy in three complex variables is the system of three Cauchy–Riemann equations, one for each coordinate.**

**Definition.** Write $Q_{j}=x_{j}+iy_{j}$ and set
$$
\frac{\partial}{\partial Q_{j}}=\frac12\left(\frac{\partial}{\partial x_{j}}-i\frac{\partial}{\partial y_{j}}\right),\qquad
\frac{\partial}{\partial\bar Q_{j}}=\frac12\left(\frac{\partial}{\partial x_{j}}+i\frac{\partial}{\partial y_{j}}\right).
$$
A $C^{1}$ function $f$ on an open set $\Omega\subset\mathbb{C}^{3}$ is **holomorphic** when
$$
\frac{\partial f}{\partial\bar Q_{j}}=0,\qquad j=1,2,3.
$$

**Proposition (real form and local expansion).** Writing $f=u+iv$, the equations are equivalent to
$$
\frac{\partial u}{\partial x_{j}}=\frac{\partial v}{\partial y_{j}},\qquad
\frac{\partial u}{\partial y_{j}}=-\frac{\partial v}{\partial x_{j}},\qquad j=1,2,3.
$$
Every holomorphic function is locally a convergent power series in $Q_{1},Q_{2},Q_{3}$.

*Proof.* Substitute the Wirtinger operators and separate real and imaginary parts. The power-series expansion follows by applying the one-variable theorem successively in the three variables, using the iterated Cauchy formula below.

**Remark (the Laplacian).** With $\Delta=\sum_{j=1}^{3}(\partial_{x_j}^{2}+\partial_{y_j}^{2})$,
$$
\Delta=4\sum_{j=1}^{3}\frac{\partial^{2}}{\partial Q_{j}\partial\bar Q_{j}},
$$
so every holomorphic function is harmonic.

## The Ring of Holomorphic Functions

**The holomorphic functions on $\mathbb{C}^{3}$ form an integral domain whose units are the nowhere-vanishing functions.**

**Definition.** $\mathcal{O}(\mathbb{C}^{3})$ is the set of entire functions $f:\mathbb{C}^{3}\to\mathbb{C}$ holomorphic at every point, with pointwise operations.

**Proposition.** $\mathcal{O}(\mathbb{C}^{3})$ is a commutative integral domain containing the constants; its units are exactly the nowhere-vanishing entire functions.

*Proof.* A product $fg$ of nonzero holomorphic functions is nonzero: at a point where $f\neq0$, restrict $g$ and $fg$ to a complex line and use the one-variable identity theorem. A unit must be nowhere vanishing; conversely a nowhere-vanishing entire function has an entire logarithm because $\mathbb{C}^{3}$ is simply connected, hence an entire reciprocal.

## Maximum Principle and Identity Theorem

**A holomorphic function on a domain in $\mathbb{C}^{3}$ satisfies the maximum modulus principle and the identity theorem by restriction to complex lines.**

**Theorem (maximum modulus).** If $f\in\mathcal{O}(\Omega)$ and $\lvert f\rvert$ has a local maximum at a point of the domain $\Omega$, then $f$ is constant on $\Omega$.

*Proof.* Restrict $f$ to a small disk in a complex line through the point; the one-variable maximum principle makes $f$ constant on the disk. Varying the line and joining nearby points by finitely many disks makes $f$ locally constant, hence constant on the connected domain.

**Theorem (identity theorem).** If $f,g\in\mathcal{O}(\Omega)$ agree on a nonempty open subset of a domain $\Omega$, then $f=g$ on $\Omega$.

*Proof.* The set on which all derivatives of $f-g$ vanish is closed by continuity and open by the power-series expansion and the one-variable identity theorem on polydiscs; it is nonempty, hence equal to $\Omega$.

## The Iterated Cauchy Formula

**On a polydisc the Cauchy formula in three variables is the product of the three one-variable Cauchy formulas.**

**Theorem (polydisc Cauchy formula).** Let $P=\Delta(Q_{1}^{0},r_{1})\times\Delta(Q_{2}^{0},r_{2})\times\Delta(Q_{3}^{0},r_{3})$ have closure in $\Omega$, and let $f\in\mathcal{O}(\Omega)$. For $Q$ in the interior of $P$,
$$
f(Q)=\frac{1}{(2\pi i)^{3}}\int_{\lvert\zeta_{1}-Q_{1}^{0}\rvert=r_{1}}\int_{\lvert\zeta_{2}-Q_{2}^{0}\rvert=r_{2}}\int_{\lvert\zeta_{3}-Q_{3}^{0}\rvert=r_{3}}
\frac{f(\zeta_{1},\zeta_{2},\zeta_{3})}{(\zeta_{1}-Q_{1})(\zeta_{2}-Q_{2})(\zeta_{3}-Q_{3})}\,d\zeta_{1}\,d\zeta_{2}\,d\zeta_{3}.
$$

*Proof.* Apply the one-variable Cauchy formula successively in $\zeta_{3}$, $\zeta_{2}$, $\zeta_{1}$; holomorphy in the remaining variables justifies each application.

**Corollary (Taylor series and estimates).** Every $f\in\mathcal{O}(\mathbb{C}^{3})$ is the sum of its Taylor series at every point, absolutely and uniformly on compact subsets. For $f(Q)=\sum_{\alpha\in\mathbb{N}^{3}}c_{\alpha}Q^{\alpha}$,
$$
c_{\alpha}=\frac{1}{\alpha!}\frac{\partial^{|\alpha|}f}{\partial Q^{\alpha}}(0),\qquad
\lvert c_{\alpha}\rvert\le\frac{M(r)}{r^{|\alpha|}},
$$
where $M(r)$ is the maximum of $\lvert f\rvert$ on the polydisc of polyradius $r$ around $0$.

*Proof.* Expand each factor $1/(\zeta_{j}-Q_{j})$ geometrically in the Cauchy formula; bounding the integral on the product of circles gives the Cauchy estimate.

## Summary

- $f$ is holomorphic iff $\partial f/\partial\bar Q_{j}=0$ for $j=1,2,3$; equivalently the three coordinate Cauchy–Riemann systems hold; holomorphic functions are harmonic for $\Delta=4\sum\partial_{Q_j}\partial_{\bar Q_j}$.
- $\mathcal{O}(\mathbb{C}^{3})$ is an integral domain with units the nowhere-vanishing entire functions.
- The maximum modulus principle and the identity theorem hold on every domain by restriction to complex lines.
- The Cauchy formula on a polydisc is the iterated product of the three one-variable formulas and yields the Taylor series and Cauchy estimates.

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the coordinates.
- [The Ball and the Bicylinder in $\mathbb{C}^{3}$](the-ball-and-the-bicylinder-in-c3.html), for the two fundamental domains.
- [The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^{3}$](the-dbar-problem-and-the-bochner-martinelli-integral-on-c3.html), for the inhomogeneous equation.
- *Several Complex Variables*, for the general theory.
