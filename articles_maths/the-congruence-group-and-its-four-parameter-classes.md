# __The Congruence Group and Its Four Classes of One-Parameter Subgroups__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

Let $(A,\sigma)$ be an associative algebra with involution, let $A^{\pm}$ be its informational and material sectors, and let $N$ be a multiplicative quadratic form with $N(\sigma(g))=N(g)$ over a real coefficient field (respectively $N(\sigma(g))=\overline{N(g)}$ over $\mathbb C$). The congruence
$$
C_g(x)=g\,x\,\sigma(g),\qquad x\in A^{-},
$$
maps the material sector into itself for every $g\in A$. This article introduces the preserving group $G_N$, computes its kernel and its Lie algebra, and classifies its one-parameter subgroups in the four standard classes: elliptic, hyperbolic, parabolic and loxodromic. The classification is the algebraic reason a congruence flow can be periodic or hyperbolic, and it is the point at which the material sector and the informational sector share one group rather than two.

The biquaternion instance is $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with $\sigma={}^{*}$, where $G_N$ modulo the central phase acts as $\mathrm{PSL}_2(\mathbb C)$ and has effective Lie algebra
$$
\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}\quad(\text{as a vector space}),
$$
the rotation part $A^{-}_{\mathrm{tr}}\cong\mathfrak{su}(2)$ and the boost part $A^{+}_{\mathrm{tr}}\cong i\mathfrak{su}(2)$. The four classes are read from the eigenvalues of a traceless generator: pure imaginary (elliptic), real (hyperbolic), zero and non-zero (parabolic), or non-real and non-imaginary (loxodromic).

**Conventions.** $A$ is a finite-dimensional unital associative algebra over $\mathbb R$ or $\mathbb C$ with involution $\sigma$ and $A^{+\,-}$ as in [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). $N$ is a non-degenerate quadratic form on $A$, multiplicative and $\sigma$-invariant when it is an algebra norm; $H$ is a positive-definite form compatible with $\sigma$. The notation $N(\sigma(g))$ is read according to the coefficient field. No state, positive cone, Gibbs state or entropy is assumed or constructed.

## The Congruence and the Preserving Group

**Proposition (the sector is invariant).** For every $g\in A$ and every $x\in A^{-}$, $C_g(x)\in A^{-}$. The map $C_g$ is linear, $C_{g_1g_2}=C_{g_1}\circ C_{g_2}$, and $C_g$ is invertible exactly when $g$ is invertible, with $C_g^{-1}=C_{g^{-1}}$.

*Proof.* Since $\sigma$ is an anti-automorphism and $\sigma(x)=-x$,
$$
\sigma(gx\sigma(g))=\sigma(\sigma(g))\sigma(x)\sigma(g)=g\,\sigma(x)\,\sigma(g)=-gx\sigma(g),
$$
so the image is anti-fixed. Linearity and composition follow by expanding the products. If $g$ is invertible, $\sigma(g)^{-1}=\sigma(g^{-1})$ and $C_{g^{-1}}(C_g(x))=g^{-1}gx\sigma(g)\sigma(g)^{-1}=x$. $\square$

**Proposition (the norm multiplier).** Assume $N$ is multiplicative and $\sigma$-invariant. Then
$$
N(C_g(x))=N(g)\,N(x)\,N(\sigma(g)).
$$
Over a real coefficient field this is $N(g)^{2}N(x)$; over $\mathbb C$ with conjugate-linear $\sigma$ it is $\lvert N(g)\rvert^{2}N(x)$. Consequently the subgroup preserving $N$ is
$$
G_N=\{g\in A^{\times}:\lvert N(g)\rvert=1\}\quad(\mathbb C),\qquad
G_N=\{g\in A^{\times}:N(g)=\pm1\}\quad(\mathbb R),
$$
and in the algebra-norm case the first description reduces to the second on the real slice.

*Proof.* For the first identity, use $N(xy)=N(x)N(y)$ and $N(\sigma(g))=N(g)$ or $\overline{N(g)}$. If $N$ is only a quadratic form, the preserving subgroup is instead the algebraic group $G_N=\{g\in A^{\times}:N(C_g(x))=N(x)\ \text{for all}\ x\in A^{-}\}$; it agrees with the displayed group when $N$ is an algebra norm. $\square$

**The kernel of the congruence.** The kernel is
$$
K=\{g\in A^{\times}:gx\sigma(g)=x\ \text{for all}\ x\in A^{-}\}.
$$
It contains every central unitary element, because for central $g$ with $g\sigma(g)=1$ one has $C_g(x)=g\sigma(g)x=x$. In the biquaternion instance $K=\{e^{i\theta}e_t:\theta\in\mathbb R\}$, the circle of central phase factors; the effective congruence group is
$$
G_N/K\cong\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3).
$$
The kernel is not in general central in an arbitrary algebra, but it is the part of $G_N$ that acts trivially on every element of the material sector.

## The Lie Algebra of the Congruence Group

Differentiate the congruence along a one-parameter subgroup $g=e^{tZ}$:
$$
\left.\frac{d}{dt}\right|_{t=0}C_{e^{tZ}}(x)=Zx+x\sigma(Z).
$$
The formula depends only on the sector of $Z$.

- For $Z\in A^{-}$ we have $\sigma(Z)=-Z$, hence the derivative is $Zx-xZ=[Z,x]$, the adjoint action of the compact material Lie algebra $A^{-}$. Its flows are the inner rotations.
- For $Z\in A^{+}$ we have $\sigma(Z)=Z$, hence the derivative is $Zx+xZ$, the Jordan action. This is the direction of the boosts.
- A general $Z$ decomposes as $Z=Z^{+}+Z^{-}$ and the derivative is the sum of the two actions; the two summands commute as operators on $A^{-}$ in the biquaternion Cartan decomposition.

In the biquaternion instance, write $Z$ in the matrix image $M_2(\mathbb C)$ and subtract its trace because scalar matrices act trivially:
$$
\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}\quad(\text{as a vector space}),
\qquad
A^{-}_{\mathrm{tr}}=\operatorname{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\},\quad
A^{+}_{\mathrm{tr}}=\operatorname{span}_{\mathbb R}\{i\vec e_x,i\vec e_y,i\vec e_z\}.
$$
The first summand is the compact rotation algebra, the second the hyperbolic boost directions. The full Lie algebra of $G_N$ also contains the central line $i\mathbb R e_t$; its flow acts trivially, so the effective algebra is the displayed traceless part. This is the algebraic split behind the statement that a boost is a congruence effect, not an element of the material internal Lie algebra.

## The Four Classes of One-Parameter Subgroups

Let $X$ be a traceless generator in the biquaternion effective algebra (equivalently a traceless $2\times2$ complex matrix). Its characteristic polynomial is
$$
\lambda^{2}+\det X=0,\qquad
X^{2}=-\det(X)\,I.
$$
Put
$$
\Delta=-\det X=\lambda^{2}
$$
for either eigenvalue $\lambda$ of $X$. The sign and reality of $\Delta$ give the four classes.

**Definition (the four classes).** A non-zero one-parameter subgroup $\{\exp(tX):t\in\mathbb R\}$ is:

1. **elliptic** if $\Delta\in\mathbb R$ and $\Delta<0$; then $X$ is conjugate to $\begin{pmatrix}i\lambda&0\\0&-i\lambda\end{pmatrix}$ with $\lambda>0$;
2. **hyperbolic** if $\Delta\in\mathbb R$ and $\Delta>0$; then $X$ is conjugate to $\begin{pmatrix}\lambda&0\\0&-\lambda\end{pmatrix}$ with $\lambda>0$;
3. **parabolic** if $\Delta=0$ and $X\neq0$; then $X$ is conjugate to $\begin{pmatrix}0&\lambda\\0&0\end{pmatrix}$ with $\lambda>0$;
4. **loxodromic** if $\Delta\in\mathbb C\setminus\mathbb R$; then $X$ is conjugate to $\begin{pmatrix}\mu&0\\0&-\mu\end{pmatrix}$ with $\mu\in\mathbb C$, $\mu\notin\mathbb R\cup i\mathbb R$.

**Theorem (the four classes are exhaustive and disjoint).** Every non-zero traceless generator $X$, and hence every non-trivial one-parameter subgroup modulo the kernel, belongs to exactly one of the four classes. The class is invariant under conjugation by $G_N$ and under positive rescaling of $X$. In terms of the matrix exponential:

- an elliptic flow is periodic: $e^{tX}$ has eigenvalues on the unit circle and the flow closes on a circle;
- a hyperbolic flow is non-periodic and unbounded: $e^{tX}$ has positive real eigenvalues;
- a parabolic flow is non-periodic and grows polynomially: $e^{tX}=I+tX$ when $X^{2}=0$;
- a loxodromic flow has both growth and oscillation: the eigenvalues are $e^{\pm t\mu}$ with $\operatorname{Re}\mu\neq0$ and $\operatorname{Im}\mu\neq0$, so the flow spirals.

*Proof.* The characteristic polynomial and the Cayley–Hamilton identity show that the eigenvalues of $X$ are $\pm\sqrt{\Delta}$. The four cases in the definition exhaust the possibilities for $\Delta\in\mathbb C$: negative real, positive real, zero, non-real. In each case the Jordan normal form of a traceless $2\times2$ matrix is the displayed one (for $\Delta=0$ the matrix is non-zero nilpotent and hence has a Jordan block of size two). Conjugation preserves the eigenvalues and the parameter $t$ is rescaled by the positive scalar. The exponential statements follow by exponentiating the normal forms. $\square$

**The element classification by trace.** For an element $g\in \mathrm{SL}(2,\mathbb C)$ rather than a generator, let $\tau=\operatorname{tr}g=\lambda+\lambda^{-1}$. Then $g$ is conjugate to $\operatorname{diag}(\lambda,\lambda^{-1})$, and the same four names apply: elliptic for $\tau\in(-2,2)$ real, hyperbolic for $\tau\in\mathbb R$ with $\lvert\tau\rvert>2$, parabolic for $\tau=\pm2$ with $g\neq\pm I$, and loxodromic for $\tau\notin\mathbb R$. The generator class is the infinitesimal shadow; the trace class is the group class. In $\mathrm{PSL}_2(\mathbb C)$ the sign of $g$ is forgotten, so $\tau$ is used through $\tau^{2}$.

## The Biquaternion Instance

In $\mathbb B$, a rotation rotor and a boost rotor are
$$
g^{\mathrm{rot}}_\theta=\cos(\theta/2)e_t+\sin(\theta/2)\vec u,\qquad
g^{\mathrm{bst}}_\theta=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,
$$
with $\vec u$ a real unit vector, $\vec u^{2}=-e_t$. Both satisfy $N(g)=1$. The rotation has matrix trace $2\cos(\theta/2)\in[-2,2]$, so it is elliptic; the boost has matrix trace $2\cosh(\theta/2)>2$, so it is hyperbolic. The corresponding traceless generators are
$$
X^{\mathrm{rot}}=\vec u\in A^{-}_{\mathrm{tr}},\qquad
X^{\mathrm{bst}}=i\vec u\in A^{+}_{\mathrm{tr}},
$$
and indeed $\Delta(\vec u)=-\lvert\vec u\rvert^{2}=-1$, while $\Delta(i\vec u)=+1$.

For a general traceless biquaternion generator write
$$
X=\alpha\vec u+i\beta\vec v,\qquad \alpha,\beta\in\mathbb R,\quad \vec u,\vec v\in S^{2},
$$
and let $c=\vec u\cdot\vec v$. In the matrix image one computes
$$
\Delta=-\det X=\beta^{2}-\alpha^{2}-2i\alpha\beta c.
$$
Thus:

- $\alpha\neq0$, $\beta=0$ gives $\Delta=-\alpha^{2}<0$: elliptic rotation;
- $\alpha=0$, $\beta\neq0$ gives $\Delta=\beta^{2}>0$: hyperbolic boost;
- $\lvert\alpha\rvert=\lvert\beta\rvert$ and $c=0$ gives $\Delta=0$: parabolic null rotation;
- $\alpha\beta c\neq0$, or $\lvert\alpha\rvert\neq\lvert\beta\rvert$ with the appropriate sign, gives a non-real $\Delta$ or a real sign already covered: the generic case is loxodromic, a rotation and a boost in non-orthogonal directions.

The pure hyperbolic class is exactly the boost direction $A^{+}_{\mathrm{tr}}$; the pure elliptic class is the rotation direction $A^{-}_{\mathrm{tr}}$. There is no hyperbolic one-parameter subgroup inside the internal material Lie algebra $\mathbb B_{\Phi}=\mathfrak{u}(2)$, because every element of $A^{-}$ has $\Delta\le0$ and every internal flow is elliptic or trivial.

## Boundary

The classification is purely algebraic: it classifies one-parameter subgroups of the congruence action and does not attach a state, a positive cone, a Gibbs weight, a temperature or an entropy to them. The elliptic class is periodic but carries no KMS condition; the hyperbolic class is the rapidity direction and carries no thermal circle. The four names are the four normal forms of traceless generators, not four thermal phases.

## Summary

The congruence $C_g(x)=gx\sigma(g)$ preserves the material sector, with $N(C_gx)=N(g)N(x)N(\sigma(g))$. The preserving group is $G_N$, with central unitary kernel $K$ and effective group $\mathrm{PSL}_2(\mathbb C)$ in the biquaternion case. Its effective Lie algebra is the traceless part $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}\quad(\text{as a vector space})$, rotations plus boosts. A non-zero traceless generator falls into exactly one of four classes according to $\Delta=-\det X$: elliptic ($\Delta<0$ real, periodic), hyperbolic ($\Delta>0$ real, boost), parabolic ($\Delta=0$, null), loxodromic ($\Delta$ non-real, spiral). In the biquaternion algebra the pure classes are the rotations in $A^{-}_{\mathrm{tr}}$ and the boosts in $A^{+}_{\mathrm{tr}}$; the mixed generators are loxodromic.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $C_g(x)=gx\sigma(g)$ | congruence by $g$ |
| $G_N$ | subgroup of $A^{\times}$ preserving $N$ |
| $K$ | kernel of the congruence action |
| $G_N/K$ | effective congruence group, $\mathrm{PSL}_2(\mathbb C)$ in the biquaternion case |
| $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}$ | effective Lie algebra $A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}$ |
| $\Delta=-\det X$ | class discriminant of a traceless generator |
| $\vec u^{\mathrm{rot}},\vec u^{\mathrm{bst}}$ | rotation and boost rotors |
| $X^{\mathrm{rot}},X^{\mathrm{bst}}$ | generators $\vec u$ and $i\vec u$ |

## Further Reading

- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The general congruence, its norm identity and its unitary subgroup.
- [The Internal Lie Algebra of the Material Sector Is Compact](the-internal-lie-algebra-of-the-material-sector-is-compact.html). The compactness of $A^{-}$ and the absence of hyperbolic internal flows.
- [The Hyperbolic Congruence Orbit on the Material Sector](the-hyperbolic-congruence-orbit-on-the-material-sector.html). The geometry of the hyperbolic class.
- [The Congruence Group and Its Four Parameter Classes](the-congruence-group-and-its-four-parameter-classes.html). This article.
- [Material Theory: The Congruence Group, the Operators and the Orbits](material-theory-congruence-group-operators-and-orbits.html). The biquaternion orbit table and the zero-divisor cone.
- [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html). The identification with $\mathrm{SO}^{+}(1,3)$.
