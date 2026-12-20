# __Duo-Complex Analysis__

## Introduction

The duo-complex algebra $\mathcal{D}$ has no unit, so a function of an element is defined first for analytic functions with zero constant term. Such a function collapses to a scalar multiple of the element. General analytic functions with a constant term take values in the unitisation $T_2(\mathbb{C})$. This article writes this calculus, the derivative and the elementary functions.

## The Power-Series Calculus

**For an analytic function with $f(0)=0$, the value at $Q$ is a scalar multiple of $Q$.**

Let $f(z)=\sum_{n\ge1}c_n z^n$ be a power series with radius of convergence $r$. For $Q\in\mathcal{D}$ with $|Q_{\mathrm{id}}|<r$, define
$$
f(Q)=\sum_{n\ge1}c_n Q^n.
$$
Since $Q^n=Q_{\mathrm{id}}^{\,n-1}Q$ for $n\ge1$, the series factors:
$$
f(Q)=\left(\sum_{n\ge1}c_n Q_{\mathrm{id}}^{\,n-1}\right)Q.
$$

**Definition.** The **difference quotient** of $f$ at $Q_{\mathrm{id}}$ is
$$
g(w)=\begin{cases}
\dfrac{f(w)}{w},&w\neq0,\\[4pt]
f'(0),&w=0.
\end{cases}
$$
Then the factorization above reads
$$
f(Q)=g(Q_{\mathrm{id}})\,Q
=g(Q_{\mathrm{id}})\bigl(Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}\bigr).
$$

**Theorem (the value in coordinates).** For $f(z)=\sum_{n\ge1}c_n z^n$ and $Q$ in the disc of convergence,
$$
f(Q)=\bigl(Q_{\mathrm{id}}g(Q_{\mathrm{id}})\bigr)\Pi_{\mathrm{id}}
+\bigl(Q_{\mathrm{nil}}g(Q_{\mathrm{id}})\bigr)\Pi_{\mathrm{nil}},
\qquad g(w)=\frac{f(w)}{w}\ (w\neq0),\quad g(0)=f'(0).
$$

*Proof.* Multiply the scalar $g(Q_{\mathrm{id}})$ by $Q$ in the basis. ∎

**The nilpotent coefficient is multiplied by the same scalar $g(Q_{\mathrm{id}})$; the value depends on the nilpotent direction only through the coefficient $Q_{\mathrm{nil}}$.** The function $f(Q)$ vanishes on the nilradical whenever $f(0)=0$ and $Q_{\mathrm{id}}=0$, since then $Q^2=0$.

**The case of a nonzero constant term.** Write $f(z)=c_0+h(z)$ with $h(0)=0$; then
$$
f(Q)=c_0\,1+h(Q)\in T_2(\mathbb{C})
$$
in the unitisation. Equivalently, the matrix of $f(Q)$ in the triangular model is
$$
\begin{pmatrix}f(Q_{\mathrm{id}})&0\\ Q_{\mathrm{nil}}g(Q_{\mathrm{id}})&c_0\end{pmatrix}.
$$
This is the functional calculus of *The Exponential and Lie Group Structure of the Duo-Complex Algebra*.

## The Derivative

**The derivative of a polynomial or analytic map in the direction of a nilpotent is scalar multiplication by the idempotent coefficient.**

**Definition.** For a map $F:\mathcal{D}\to\mathcal{D}$ and $Q,R\in\mathcal{D}$, the **directional derivative** is
$$
D F(Q)(R)=\left.\frac{d}{dt}F(Q+tR)\right|_{t=0},
$$
when the limit exists.

**Theorem (the derivative of the powers).** For $n\ge1$,
$$
D(Q\mapsto Q^{n})(Q)(R)
=\sum_{k=0}^{n-1}Q^{k}R\,Q^{n-1-k}.
$$
In particular, for $n=2$,
$$
D(Q\mapsto Q^{2})(Q)(R)=QR+RQ=R_{\mathrm{id}}Q+Q_{\mathrm{id}}R.
$$

*Proof.* The product rule for the $n$-fold product gives the displayed sum; for $n=2$ the two terms are $QR$ and $RQ$, and the formula for the products gives $QR=R_{\mathrm{id}}Q$, $RQ=Q_{\mathrm{id}}R$. ∎

**Corollary (the nilpotent direction).** If $R=R_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ lies in the nilradical, then $QR=0$ and $RQ=Q_{\mathrm{id}}R$, so
$$
D(Q\mapsto Q^{n})(Q)(R)=n\,Q_{\mathrm{id}}^{\,n-1}R.
$$
Thus on the nilpotent line the derivative of $Q^n$ is the ordinary scalar derivative evaluated at $Q_{\mathrm{id}}$.

**The derivative of a power series.** For $f(z)=\sum_{n\ge1}c_nz^n$ with $f(0)=0$ and $Q$ in the disc of convergence, the value is $f(Q)=g(Q_{\mathrm{id}})Q$ with $g(w)=f(w)/w$ for $w\neq0$ and $g(0)=f'(0)$. Differentiating this product in the direction $R$ gives
$$
D(f)(Q)(R)=g(Q_{\mathrm{id}})R+g'(Q_{\mathrm{id}})R_{\mathrm{id}}Q,
$$
where $R_{\mathrm{id}}$ is the derivative of the linear functional $Q\mapsto Q_{\mathrm{id}}$ in the direction $R$. In particular, for $R\in\mathbb{C}\Pi_{\mathrm{nil}}$ one has $R_{\mathrm{id}}=0$ and
$$
D(f)(Q)(R)=g(Q_{\mathrm{id}})R.
$$
The idempotent direction therefore carries both terms, while the nilpotent direction carries only the first.

## Holomorphic Maps of the Algebra

**A polynomial map of $\mathcal{D}$ is a pair of polynomial functions of the two coordinates.**

Every polynomial map $F:\mathcal{D}\to\mathcal{D}$ is written
$$
F(Q)=F_{\mathrm{id}}(Q_{\mathrm{id}},Q_{\mathrm{nil}})\Pi_{\mathrm{id}}
+F_{\mathrm{nil}}(Q_{\mathrm{id}},Q_{\mathrm{nil}})\Pi_{\mathrm{nil}},
$$
with $F_{\mathrm{id}},F_{\mathrm{nil}}\in\mathbb{C}[Q_{\mathrm{id}},Q_{\mathrm{nil}}]$. The map is **holomorphic** when its two coordinate functions are holomorphic functions of the two complex coordinates; the differential at $Q$ is the complex Jacobian matrix
$$
\begin{pmatrix}
\partial_{\mathrm{id}}F_{\mathrm{id}}&\partial_{\mathrm{nil}}F_{\mathrm{id}}\\
\partial_{\mathrm{id}}F_{\mathrm{nil}}&\partial_{\mathrm{nil}}F_{\mathrm{nil}}
\end{pmatrix}.
$$
The algebra multiplication and the power maps are polynomial, hence holomorphic; the character $\chi$ is holomorphic.

**Partial derivatives in the Peirce coordinates.** For a holomorphic $F=(F_{\mathrm{id}},F_{\mathrm{nil}})$,
$$
\frac{\partial F}{\partial Q_{\mathrm{id}}}
=\partial_{\mathrm{id}}F_{\mathrm{id}}\Pi_{\mathrm{id}}+\partial_{\mathrm{id}}F_{\mathrm{nil}}\Pi_{\mathrm{nil}},
\qquad
\frac{\partial F}{\partial Q_{\mathrm{nil}}}
=\partial_{\mathrm{nil}}F_{\mathrm{id}}\Pi_{\mathrm{id}}+\partial_{\mathrm{nil}}F_{\mathrm{nil}}\Pi_{\mathrm{nil}}.
$$
For the square map $Q\mapsto Q^{2}$ these are $2Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ and $Q_{\mathrm{id}}\Pi_{\mathrm{nil}}$, agreeing with the formula for the directional derivative.

## Integration

**The algebra is contractible, so holomorphic functions of the two coordinates admit primitives on convex domains.**

A continuous path $G:[0,1]\to\mathcal{D}$ has two coordinate paths $G_{\mathrm{id}},G_{\mathrm{nil}}:[0,1]\to\mathbb{C}$. For a continuous map $F:\mathcal{D}\to\mathcal{D}$ with coordinate functions $F_{\mathrm{id}},F_{\mathrm{nil}}$, the path integral is defined componentwise by
$$
\int_{G}F(Q)\,dQ
=\left(\int_{0}^{1}F_{\mathrm{id}}(G(t))\,dG_{\mathrm{id}}(t)\right)\Pi_{\mathrm{id}}
+\left(\int_{0}^{1}F_{\mathrm{nil}}(G(t))\,dG_{\mathrm{nil}}(t)\right)\Pi_{\mathrm{nil}}.
$$
Because the underlying space $\mathbb{C}^{2}$ is simply connected, each holomorphic coordinate function has a primitive on every convex domain, and the integrals of $F_{\mathrm{id}}$ and $F_{\mathrm{nil}}$ against $dG_{\mathrm{id}}$ and $dG_{\mathrm{nil}}$ are independent of the path in such a domain when the corresponding primitive exists. The integral of a constant map along a closed loop vanishes componentwise because the closed-loop integrals of $dG_{\mathrm{id}}$ and $dG_{\mathrm{nil}}$ vanish.

## The Elementary Functions

**The functions with zero constant term are scalar multiples of the element; the constant term lives in the unitisation.**

| Function | Value at $Q$ with $f(0)=0$ |
|---|---|
| $(1-\cos Q)$ | $\bigl(\frac{1-\cos Q_{\mathrm{id}}}{Q_{\mathrm{id}}}\bigr)Q$ for $Q_{\mathrm{id}}\neq0$, and $0$ at $Q_{\mathrm{id}}=0$ |
| $\sin Q$ | $\bigl(\frac{\sin Q_{\mathrm{id}}}{Q_{\mathrm{id}}}\bigr)Q$ for $Q_{\mathrm{id}}\neq0$, and $Q$ at $Q_{\mathrm{id}}=0$ |
| $\operatorname{arsinh} Q$ | $\bigl(\frac{\operatorname{arsinh} Q_{\mathrm{id}}}{Q_{\mathrm{id}}}\bigr)Q$ for $Q_{\mathrm{id}}\neq0$, and $Q$ at $Q_{\mathrm{id}}=0$ |
| $\log(1+Q)$ | $\bigl(\frac{\log(1+Q_{\mathrm{id}})}{Q_{\mathrm{id}}}\bigr)Q$ for $|Q_{\mathrm{id}}|<1$, $Q_{\mathrm{id}}\neq0$, and $Q$ at $Q_{\mathrm{id}}=0$ |

**The function $\exp$ requires the unit and is written in the unitisation.** In $T_2(\mathbb{C})$, for $X=\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}$,
$$
\exp X=\begin{pmatrix}e^{\rho}&0\\ \sigma\varphi(\rho,\tau)&e^{\tau}\end{pmatrix},
\qquad
\varphi(\rho,\tau)=\begin{cases}\dfrac{e^{\rho}-e^{\tau}}{\rho-\tau},&\rho\neq\tau,\\[4pt] e^{\rho},&\rho=\tau.\end{cases}
$$
The detailed construction is *The Exponential and Lie Group Structure of the Duo-Complex Algebra*.

## The Mean Value and the Boundedness

**On a bounded set the holomorphic functions satisfy the usual compactness estimates in the two coordinates.**

For $r>0$ let $D_r=\{Q:|Q_{\mathrm{id}}|\le r,\ |Q_{\mathrm{nil}}|\le r\}$. A holomorphic $F=(F_{\mathrm{id}},F_{\mathrm{nil}})$ on a neighborhood of $D_r$ is bounded on $D_r$, and the maximum modulus principle applies to each coordinate function $F_{\mathrm{id}},F_{\mathrm{nil}}$ separately. In particular, if $|F_{\mathrm{id}}|$ attains its maximum at an interior point of a domain, then $F_{\mathrm{id}}$ is constant; independently for $F_{\mathrm{nil}}$.

**Warning.** The algebra is not a field and the maximum modulus principle is applied to the two coordinate functions, not to a scalar-valued norm on the algebra. A holomorphic map $F$ with values in $\mathcal{D}$ need not have the form $f(Q)$ for a scalar analytic function $f$; the general map has two independent coordinate functions.

## Summary

For a power series $f(z)=\sum_{n\ge1}c_n z^n$ with zero constant term, the functional calculus on $\mathcal{D}$ is
$$
f(Q)=g(Q_{\mathrm{id}})Q,\qquad
g(w)=\frac{f(w)}{w}\ (w\neq0),\quad g(0)=f'(0).
$$
Its derivative is $Df(Q)(R)=g(Q_{\mathrm{id}})R+g'(Q_{\mathrm{id}})R_{\mathrm{id}}Q$. Functions with a constant term take values in the unitisation $T_2(\mathbb{C})$. Polynomial and holomorphic maps are pairs of holomorphic functions of the two Peirce coordinates; the algebra is contractible and the path integrals are componentwise. The elementary functions are read from the scalar functions by the factor $g$; the exponential is written in the unitisation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $f(Q)=\sum_{n\ge1}c_nQ^n$ | power series with zero constant term |
| $g(w)=f(w)/w$ for $w\neq0$, $g(0)=f'(0)$ | the difference quotient |
| $f(Q)=g(Q_{\mathrm{id}})Q$ | the value at $Q$ |
| $Df(Q)(R)$ | the directional derivative |
| $F=(F_{\mathrm{id}},F_{\mathrm{nil}})$ | a polynomial or holomorphic map of the algebra |
| $T_2(\mathbb{C})$ | the unitisation for functions with nonzero constant term |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Element and the Multiplication of the Duo-Complex Algebra](the-element-and-the-multiplication-of-the-duo-complex-algebra.html), for the powers.
- [The Exponential and Lie Group Structure of the Duo-Complex Algebra](duo-complex-exponential-and-lie-group-structure.html), for the exponential and the group of units.
- [Duo-Complex Topology](duo-complex-topology.html), for the topology of the two coordinates.
- [Several Complex Variables](several-complex-variables.html), for the general holomorphic theory of two variables.
