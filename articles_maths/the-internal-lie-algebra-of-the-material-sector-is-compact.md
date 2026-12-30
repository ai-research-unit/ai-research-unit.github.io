# __The Internal Lie Algebra of the Material Sector Is Compact__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

Let $(A,\sigma)$ be a finite-dimensional complex $\mathrm{C}^{*}$-algebra with its conjugate-linear involution, and let
$$
A^{-}=\{x\in A:\sigma(x)=-x\},\qquad A^{+}=\{x\in A:\sigma(x)=x\}
$$
be its material and informational sectors. The commutator closes on $A^{-}$, so $A^{-}$ is a real Lie algebra. This article proves the structural fact that governs the whole material thermal series: in the complex finite-dimensional case $A^{-}$ is a **compact real Lie algebra**. Every internal one-parameter subgroup $e^{tX}$, $X\in A^{-}$, has compact closure, its eigenvalues lie on the unit circle, and no non-zero $X\in A^{-}$ generates exponential growth. In the biquaternion instance $A^{-}=\mathbb{B}_{\Phi}\cong\mathfrak{u}(2)$.

The compactness is an internal statement: it concerns the Lie algebra of the material sector itself. It is not a statement about the congruence group $G_N$ of the algebra, which also contains the boosts. A boost generator is Hermitian traceless, lies in $A^{+}_{\mathrm{tr}}$, and is not in $A^{-}$; the distinction between the compact internal algebra and the non-compact congruence algebra is the reason a hyperbolic flow can act on the material sector without belonging to it. The article closes with the contrast with real algebras with involution, where $A^{-}$ can be non-compact, and with the boundary that compactness of $A^{-}$ does not manufacture a thermal circle.

**Conventions.** $A$ is a finite-dimensional complex associative algebra (in the applications a $\mathrm{C}^{*}$-algebra) with a conjugation-linear involution $\sigma$. The fixed and anti-fixed subspaces are $A^{+}$ and $A^{-}$. The unitary group is $U(A)=\{u\in A:u\sigma(u)=1\}$; for the biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with $\sigma={}^{*}$, the sectors are $\mathbb B_{\Psi}$ and $\mathbb B_{\Phi}$. The norm $N$ is the algebra norm, and $H$ is the positive-definite Hermitian form; neither is used to define the compactness theorem.

## The Material Sector as a Lie Algebra

**Proposition (closure of the commutator).** For $x,y\in A^{-}$ one has $[x,y]=xy-yx\in A^{-}$. Hence $A^{-}$ is a real Lie algebra under the commutator.

*Proof.* Because $\sigma$ is an anti-automorphism,
$$
\sigma(xy-yx)=\sigma(y)\sigma(x)-\sigma(x)\sigma(y)=(-y)(-x)-(-x)(-y)=yx-xy=-(xy-yx).
$$
The anti-fixed subspace is therefore closed under the bracket. It is a real vector subspace because $\sigma$ is conjugate-linear and $\sigma(x)=-x$ is a real-linear condition. $\square$

**Proposition (the sector is the tangent space of the unitary group).** In a complex algebra with involution,
$$
A^{-}=T_{1}U(A)=\{X\in A:\exp(tX)\in U(A)\ \text{for all}\ t\in\mathbb R\}.
$$
Equivalently, $A^{-}=iA^{+}$, and $A^{+}$ is the fixed space of the adjoint.

*Proof.* For $x\in A^{-}$ we have $\sigma(ix)=\overline{i}\,\sigma(x)=(-i)(-x)=ix$, so $iA^{-}\subseteq A^{+}$; applying the same computation to $A^{+}$ and using $i^{-1}=-i$ gives $iA^{+}\subseteq A^{-}$. Both inclusions are equalities and $A=A^{+}\oplus A^{-}$ from the eigenspace decomposition of $\sigma$. Differentiating $u(t)\sigma(u(t))=1$ at $t=0$ with $u(0)=1$ gives $\dot u(0)+\sigma(\dot u(0))=0$, so $\dot u(0)\in A^{-}$; conversely, for $X\in A^{-}$ the series $\exp(X)$ satisfies $\sigma(\exp X)=\exp(\sigma X)=\exp(-X)=\exp(X)^{-1}$, hence $\exp(X)\in U(A)$. $\square$

**The finite-dimensional classification.** Every finite-dimensional complex $\mathrm{C}^{*}$-algebra is a finite direct sum of matrix algebras,
$$
A\cong\bigoplus_{j=1}^{r}M_{n_j}(\mathbb C),
$$
with $\sigma$ the conjugate transpose on each summand (up to unitary equivalence). Then
$$
A^{+}\cong\bigoplus_{j=1}^{r}\operatorname{Herm}_{n_j},\qquad
A^{-}\cong\bigoplus_{j=1}^{r}\mathfrak{u}(n_j),
$$
and $\dim_{\mathbb R}A^{-}=\sum_j n_j^{2}$. The material Lie algebra is therefore a direct sum of compact unitary Lie algebras; in particular it is reductive with a centre consisting of the imaginary scalars on the matrix blocks.

## Compact Closure and Absence of Growth

**Theorem (compactness).** Let $A$ be a finite-dimensional complex $\mathrm{C}^{*}$-algebra. Then:

1. $U(A)$ is a compact Lie group;
2. every one-parameter subgroup $e^{tX}$, $X\in A^{-}$, has compact closure in $U(A)$;
3. every eigenvalue of $X\in A^{-}$ is purely imaginary, and no non-zero $X\in A^{-}$ has exponential growth.

*Proof.* (1) $U(A)$ is closed in $A$ because $u\mapsto u\sigma(u)$ is continuous; it is bounded because every unitary element acts isometrically on the finite-dimensional Hilbert space of the regular representation, so $\lVert u\rVert=1$. A closed bounded subset of a finite-dimensional normed space is compact. (2) The curve $t\mapsto e^{tX}$ lies in $U(A)$ by the tangent-space proposition. Its closure is a closed subset of the compact group $U(A)$, hence compact. (3) Since $X^{*}=-X$, the element $iX$ is Hermitian. By the spectral theorem for Hermitian matrices, $iX=U\operatorname{diag}(\lambda_1,\dots,\lambda_m)U^{*}$ with $\lambda_k\in\mathbb R$ and $U$ unitary. Hence
$$
e^{tX}=U\operatorname{diag}(e^{it\lambda_1},\dots,e^{it\lambda_m})U^{*}.
$$
Every eigenvalue has modulus one, so no eigenvalue has non-zero real part and $\lVert e^{tX}\rVert=1$ for all $t\in\mathbb R$. No exponential growth is possible. $\square$

**Proposition (periodic and dense flows).** For $X\in A^{-}$ with eigenvalues $i\lambda_k$, the closure of the one-parameter subgroup is a torus of dimension equal to the rank over $\mathbb Q$ of the real numbers $\lambda_k$. The flow is periodic exactly when all the ratios $\lambda_k/\lambda_1$ are rational; otherwise it is dense in that torus and still has compact closure.

*Proof.* In the diagonal basis the flow is $t\mapsto(e^{it\lambda_1},\dots,e^{it\lambda_m})$. The closure of a one-parameter subgroup of the torus $\mathbb T^m$ is the subtorus cut out by the integer relations among the frequencies $\lambda_k$; its dimension is the $\mathbb Q$-rank of the frequencies. A one-parameter subgroup of a torus is periodic exactly when its closure is a circle, i.e. when all frequencies are commensurable. $\square$

**Corollary (no hyperbolic internal flow).** There is no $X\in A^{-}$ whose one-parameter subgroup has a real eigenvalue different from $1$ and no $X\in A^{-}$ with $\lVert e^{tX}\rVert$ unbounded. In particular the material sector itself never supplies a boost.

## Internal Flows against the Congruence Flow

The congruence $C_g(x)=gx\sigma(g)$ is the two-sided action of the ambient algebra. Its infinitesimal action on $A^{-}$ is read from $g=e^{tZ}$:
$$
\left.\frac{d}{dt}\right|_{t=0}C_{e^{tZ}}(x)=Zx+x\sigma(Z).
$$
There are two cases.

- If $Z\in A^{-}$, then $\sigma(Z)=-Z$ and the derivative is $Zx-xZ=[Z,x]$: the adjoint action of the compact internal Lie algebra. Its flow is the inner rotation flow of the compact group $U(A)$.
- If $Z\in A^{+}$, then $\sigma(Z)=Z$ and the derivative is $Zx+xZ$: the Jordan action. This is the direction in which boosts enter. The generator is Hermitian, not anti-Hermitian, and does not lie in $A^{-}$.

In the biquaternion instance $A=\mathbb B$,
$$
\mathbb B_{\Phi}=\{iq'_t e_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\}
=A_2\oplus B_1,\qquad
A_2=i\mathbb R e_t,\quad B_1=\mathbb R^3.
$$
With the commutator, the centre is $i\mathbb R e_t$, and the derived algebra is $B_1$ with
$$
[\vec q_1,\vec q_2]=2\,\vec q_1\times\vec q_2.
$$
Rescaling the vector basis by $\frac12$ gives the bracket of $\mathfrak{su}(2)$, so
$$
\mathbb B_{\Phi}\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)\cong\mathfrak{u}(2).
$$
The central element $ie_t$ acts trivially by congruence because it is central in $\mathbb B$. The effective internal action is therefore that of $\mathrm{SU}(2)$. For $X=ia e_t+\vec q$ the eigenvalues are $i(a\pm\lvert\vec q\rvert)$; the two frequencies are $\lvert a+\lvert\vec q\rvert\rvert$ and $\lvert a-\lvert\vec q\rvert\rvert$. If one of them vanishes or the two are rationally dependent the flow is periodic; otherwise it is dense in a torus. In no case does an internal flow have exponential growth.

The boost generator is Hermitian traceless, $i\vec u\in A^{+}_{\mathrm{tr}}$, and acts by
$$
x\longmapsto g_\theta xg_\theta^{*},\qquad
g_\theta=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,\qquad N(g_\theta)=1.
$$
It is not an element of $\mathfrak{u}(2)$ and its orbit is a hyperbola. This is the biquaternion instance of the general distinction between the compact material Lie algebra $A^{-}$ and the non-compact congruence Lie algebra, whose effective traceless part is $A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}$.

## The Real Case and the Necessity of the Complex Structure

The theorem uses the complex scalar: it is what makes $A^{-}=iA^{+}$ and identifies the material sector with the tangent space of the compact unitary group. For a real algebra with involution the conclusion can fail.

**Example (split quaternions).** Let $A=M_2(\mathbb R)$ with the symplectic involution $\sigma(X)=JX^{\mathsf T}J^{-1}$, $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Then $A^{-}=\mathfrak{sl}_2(\mathbb R)$. The element $X=\operatorname{diag}(1,-1)$ is in $A^{-}$ and $e^{tX}=\operatorname{diag}(e^{t},e^{-t})$ grows exponentially; $A^{-}$ is not compact. The norm on this material sector has split signature, and the positive cone is not a cone in $A^{-}$.

The contrast is exact: a compact real form is supplied by the conjugate-linear involution of a complex $\mathrm{C}^{*}$-algebra, while a real algebra with involution can carry a non-compact material Lie algebra. The biquaternion algebra is the complex case, so its material sector is compact, while its norm on that sector is indefinite. The two facts are compatible: the compact group sits inside the indefinite norm's stabiliser, and the indefiniteness is carried by the congruence orbits, not by the internal Lie algebra.

## Boundary

This article defines no state, no positive cone, no Gibbs state and no entropy. It records the compactness that makes an internal thermal circle impossible to obtain from $A^{-}$ alone: a compact internal flow is periodic in real time but carries no state and no KMS condition. The thermal circle of the informational sector is a circle of the positive-cone theory on $A^{+}$, not a by-product of the compactness of $A^{-}$.

## Summary

The material sector $A^{-}$ of a finite-dimensional complex $\mathrm{C}^{*}$-algebra is the anti-fixed subspace of the involution, the tangent space $T_1U(A)$ of the unitary group, and a compact real Lie algebra. Every $X\in A^{-}$ is skew-Hermitian, so $iX$ is Hermitian with real eigenvalues $\lambda_k$; $e^{tX}$ has eigenvalues on the unit circle, has compact closure, and never grows exponentially. The internal flows are the adjoint flows $[X,\cdot]$; boosts come from $A^{+}$ and act by the Jordan action $Zx+xZ$, not by an element of $A^{-}$. In the biquaternion instance $\mathbb B_{\Phi}\cong\mathfrak{u}(2)=\mathfrak{u}(1)\oplus\mathfrak{su}(2)$, the centre acts trivially by congruence and the effective internal action is $\mathrm{SU}(2)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(A,\sigma)$ | finite-dimensional complex $\mathrm{C}^{*}$-algebra with conjugate-linear involution |
| $A^{+},A^{-}$ | informational and material sectors, fixed and anti-fixed subspaces of $\sigma$ |
| $U(A)$ | unitary group $\{u:u\sigma(u)=1\}$ |
| $\mathfrak{u}(n),\mathfrak{su}(2)$ | compact real Lie algebras of the material sector |
| $C_g(x)=gx\sigma(g)$ | congruence by $g$ |
| $X\in A^{-}$ | skew-Hermitian generator; $iX$ Hermitian with real eigenvalues |
| $Z\in A^{+}$ | Hermitian generator of a boost direction |

## Further Reading

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The sector decomposition, the product split and the tangent-space description.
- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The congruence and its norm multiplier.
- [The Congruence Group and Its Four Parameter Classes](the-congruence-group-and-its-four-parameter-classes.html). The four classes and the trace classification.
- [Material Theory: The Element, the Conjugations, the Lie Algebra and the Adjoint Action](material-theory-element-conjugations-and-the-lie-algebra.html). The biquaternion computation $\mathbb B_{\Phi}\cong\mathfrak{u}(2)$.
- [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html). The compact rotation directions and the hyperbolic boost directions in the congruence algebra.
- [Biquaternion Material: The Internal Lie Algebra $\mathfrak{u}(2)$ and Its Periodic Flows](biquaternion-material-internal-lie-algebra-u2-and-its-periodic-flows.html). The biquaternion instance of this article.
