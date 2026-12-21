# __The Duo-Complex Quadratic Family and Its Filled Julia Sets__

## Introduction

For $C\in\mathcal{D}$ the quadratic map of the duo-complex algebra is
$$
F_C:\mathcal{D}\longrightarrow\mathcal{D},\qquad F_C(Q)=Q^{2}+C.
$$
This article writes $F_C$ in Peirce coordinates, records its relation to the classical quadratic family, and defines the filled Julia set and the Julia set.

## The Quadratic Map in Coordinates

**The map is a skew product over the classical quadratic polynomial.**

Using $Q^{2}=Q_+Q$ and the product formula,
$$
F_C(Q)=\bigl(Q_+^{2}+C_+\bigr)Q_{\mathrm{id}}
+\bigl(Q_+Q_-+C_-\bigr)Q_{\mathrm{nil}}.
$$
Thus, writing $z=Q_+$ and $w=Q_-$,
$$
F_C(z,w)=\bigl(z^{2}+c,\ z w+d\bigr),\qquad c=C_+,\quad d=C_-.
$$

**Proposition (the projection).** Let $\pi:\mathcal{D}\to\mathbb{C}$ be $\pi(Q)=Q_+$, and let $f_c(z)=z^{2}+c$ with $c=C_+$. Then
$$
\pi\circ F_C=f_c\circ\pi.
$$
Consequently, if $Q$ has bounded orbit under $F_C$, then $Q_+$ has bounded orbit under $f_c$.

*Proof.* The first coordinate of $F_C(Q)$ is $Q_+^{2}+C_+=f_c(Q_+)$. Iterating gives the semiconjugacy. ∎

**The fiber dynamics.** For a fixed first-coordinate orbit $z_n=f_c^{\,n}(z_0)$, the second coordinate satisfies the affine recurrence
$$
w_{n+1}=z_n w_n+d.
$$
It is linear in $w_n$ with coefficient $z_n$ and forcing $d$, and the homogeneous solution is multiplied by the product $z_0z_1\cdots z_{n-1}$.

**The invariant plane.** When $d=C_-=0$, the plane $\{w=0\}$ is invariant and the restriction of $F_C$ to it is the classical map $z\mapsto z^{2}+c$. More generally, the equation $F_C(Q)=0$ forces $Q_+^{2}=-C_+$ and $Q_+Q_-=-C_-$.

## The Derivative and the Nilpotent Direction

**The derivative in the nilpotent direction is multiplication by the idempotent coordinate.**

For $R\in\mathcal{D}$,
$$
D F_C(Q)(R)=QR+RQ=R_+Q+Q_+R.
$$
If $R=R_-Q_{\mathrm{nil}}$ lies in the nilradical, then $R_+=0$ and
$$
D F_C(Q)(R)=Q_+R.
$$
Thus the linearisation along the nilradical line is multiplication by $Q_+$, the same scalar that drives the classical quadratic map.

**The critical set in the nilpotent direction.** The derivative in the nilpotent direction vanishes exactly when $Q_+=0$, that is on the nilradical line $\mathbb{C}Q_{\mathrm{nil}}$.

## The Filled Julia Set and the Julia Set

**The filled Julia set is the set of bounded orbits; the Julia set is its boundary.**

**Definition.** The **filled Julia set** of $F_C$ is
$$
K_C=\{Q\in\mathcal{D}:\{F_C^{\,n}(Q)\}_{n\ge0}\text{ is bounded in }\mathcal{D}\}.
$$
The **Julia set** is its boundary,
$$
J_C=\partial K_C.
$$

**Proposition (elementary properties).** The set $K_C$ is closed and contains all points with bounded orbit; its complement, the escaping set, is open. The Julia set $J_C$ is closed and contained in $K_C$.

*Proof.* The orbit depends continuously on $Q$, so the set of points whose orbit leaves a fixed ball is open; $K_C$ is the complement of an open set, hence closed. The boundary of a closed set is closed and contained in it. ∎

**Proposition (the projection of the filled Julia set).** With $c=C_+$ and $f_c(z)=z^{2}+c$,
$$
\pi(K_C)\subseteq K_{f_c},
$$
where $K_{f_c}$ is the classical filled Julia set of $z\mapsto z^{2}+c$. In particular, if $Q\in K_C$ then $Q_+$ belongs to the classical filled Julia set.

*Proof.* The semiconjugacy $\pi\circ F_C=f_c\circ\pi$ gives $F_C^{\,n}(Q)$ projecting to $f_c^{\,n}(Q_+)$; a bounded sequence has bounded projection. ∎

**Proposition (the invariant slice $C_-=0$).** If $C_-=0$, then the plane
$P_0=\{Q_-=0\}$ is invariant under $F_C$, and
$$
K_C\cap P_0=\{Q_+Q_{\mathrm{id}}:Q_+\in K_{f_{C_+}}\}.
$$
Thus the filled Julia set in the slice is exactly the classical filled Julia set.

*Proof.* When $d=0$, $F_C(z,0)=(z^{2}+c,0)$, so the slice is invariant and its dynamics is the classical map $z\mapsto z^{2}+c$; boundedness in the slice is boundedness in $\mathbb{C}$. ∎

**The escaping set.** A point $Q$ is escaping if $\|F_C^{\,n}(Q)\|\to\infty$; in the first coordinate this requires $|f_c^{\,n}(Q_+)|\to\infty$. In the second coordinate the growth rate is ruled by the recurrence $w_{n+1}=z_n w_n+d$.

## The Nilpotent Parameter

**The parameter $C_-$ enters the second coordinate as a constant forcing and does not affect the first coordinate.**

**Proposition.** For $C$ and $C'$ with the same first coordinate $C_+=C'_+$ and arbitrary nilpotent coordinates $C_-,C'_-$, the first coordinate of the iterates of $F_C$ and $F_{C'}$ agree at every point and every time:
$$
\pi\bigl(F_C^{\,n}(Q)\bigr)=\pi\bigl(F_{C'}^{\,n}(Q)\bigr).
$$

*Proof.* Both are $f_{C_+}^{\,n}(Q_+)$ by the semiconjugacy. ∎

**Corollary.** The projection $\pi(K_C)$ depends on $C$ only through $C_+$; the filled Julia set itself depends on $C_-$ only through the second-coordinate recurrence $w_{n+1}=z_nw_n+C_-$.

## Summary

The duo-complex quadratic family is
$$
F_C(Q)=Q^{2}+C,\qquad C=C_+Q_{\mathrm{id}}+C_-Q_{\mathrm{nil}},
$$
which in coordinates is the skew product
$$
F_C(z,w)=\bigl(z^{2}+c,\ z w+d\bigr),\qquad c=C_+,\quad d=C_-.
$$
It projects to the classical quadratic polynomial $f_c(z)=z^{2}+c$ via $\pi(Q)=Q_+$, the second coordinate satisfies the linear recurrence $w_{n+1}=z_n w_n+d$, and the derivative in the nilpotent direction is multiplication by $z=Q_+$. The filled Julia set is $K_C=\{Q:\{F_C^{\,n}(Q)\}\text{ bounded}\}$, the Julia set is $J_C=\partial K_C$, and $\pi(K_C)\subseteq K_{f_c}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $F_C(Q)=Q^{2}+C$ | the duo-complex quadratic map |
| $F_C(z,w)=(z^{2}+c,zw+d)$ | the map in Peirce coordinates |
| $f_c(z)=z^{2}+c$ | the classical quadratic polynomial |
| $\pi(Q)=Q_+$ | the projection to the first coordinate |
| $K_C=\{Q:\{F_C^{\,n}(Q)\}\text{ bounded}\}$ | the filled Julia set |
| $J_C=\partial K_C$ | the Julia set |
| $w_{n+1}=z_nw_n+d$ | the recurrence in the nilpotent coordinate |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Element and the Multiplication of the Duo-Complex Algebra](the-element-and-the-multiplication-of-the-duo-complex-algebra.html), for the powers and the product.
- [Duo-Complex Analysis](duo-complex-analysis.html), for the derivative.
- [Duo-Complex Topology](duo-complex-topology.html), for boundedness and closure.
- [Quadratic Family](the-mandelbrot-set-and-the-quadratic-family.html), for the classical one-variable family.
