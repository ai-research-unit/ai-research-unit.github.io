# __The Internal Lie Algebra of the Material Sector Is Compact__

----> <a href="../articles_physics_simplified/the-internal-lie-algebra-of-the-material-sector-is-compact_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

Let $(A,\sigma)$ be a finite-dimensional complex $\mathrm{C}^{*}$-algebra with conjugate-linear involution, and let
$$
A^{-}=\{x\in A:\sigma(x)=-x\},\qquad A^{+}=\{x\in A:\sigma(x)=x\}
$$
be the material and informational sectors. The commutator closes on $A^{-}$, so $A^{-}$ is a real Lie algebra. This article states the structural fact that governs the material thermal series: in the complex finite-dimensional case $A^{-}$ is a **compact real Lie algebra**. Every internal one-parameter subgroup $e^{tX}$, $X\in A^{-}$, has compact closure, its eigenvalues lie on the unit circle, and no non-zero $X\in A^{-}$ generates exponential growth. In the biquaternion instance $A^{-}=\mathbb{B}_{\Phi}\cong\mathfrak{u}(2)$.

Compactness is an internal statement about $A^{-}$. It is not a statement about the congruence group $G_N$, which also contains the boosts. A boost generator is Hermitian traceless, lies in $A^{+}_{\mathrm{tr}}$, and is not in $A^{-}$; the distinction between the compact internal algebra and the non-compact congruence algebra is why a hyperbolic flow can act on the material sector without belonging to it.

## The Material Sector as a Lie Algebra

**Commutator closure.** For $x,y\in A^{-}$,
$$
\sigma(xy-yx)=\sigma(y)\sigma(x)-\sigma(x)\sigma(y)=(-y)(-x)-(-x)(-y)=yx-xy=-(xy-yx),
$$
so $[x,y]\in A^{-}$.

**Tangent of the unitary group.** In a complex algebra with involution,
$$
A^{-}=T_{1}U(A)=\{X\in A:\exp(tX)\in U(A)\ \text{for all}\ t\in\mathbb R\}.
$$
For $x\in A^{-}$, $\sigma(ix)=\overline{i}\sigma(x)=ix$, so $iA^{-}\subseteq A^{+}$; the same computation gives $iA^{+}\subseteq A^{-}$ and hence $A^{-}=iA^{+}$.

**Finite-dimensional classification.** Every finite-dimensional complex $\mathrm{C}^{*}$-algebra is a finite direct sum of matrix algebras,
$$
A\cong\bigoplus_{j=1}^{r}M_{n_j}(\mathbb C),
\qquad
A^{-}\cong\bigoplus_{j=1}^{r}\mathfrak{u}(n_j).
$$
The material Lie algebra is therefore a direct sum of compact unitary Lie algebras.

## Compactness and Absence of Growth

For $X\in A^{-}$ the element $iX$ is Hermitian. With the spectral theorem,
$$
e^{tX}=U\operatorname{diag}(e^{it\lambda_1},\dots,e^{it\lambda_m})U^{*},
\qquad \lambda_k\in\mathbb R.
$$
Every eigenvalue has modulus one, $\lVert e^{tX}\rVert=1$ for all $t$, and the closure of $t\mapsto e^{tX}$ is a compact subgroup of the unitary group. No non-zero $X\in A^{-}$ has exponential growth.

In the biquaternion algebra
$$
\mathbb B_{\Phi}=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\}
=A_2\oplus B_1,\qquad A_2=i\mathbb R e_t,\quad B_1=\mathbb R^3,
$$
with centre $i\mathbb R e_t$ and derived algebra
$$
[\vec q_1,\vec q_2]=2\,\vec q_1\times\vec q_2.
$$
Rescaling the vector basis by $\frac12$ gives $\mathfrak{su}(2)$, so $\mathbb B_{\Phi}\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)\cong\mathfrak{u}(2)$. The central element $ie_t$ acts trivially by congruence; the effective internal action is $\mathrm{SU}(2)$. The boost generator $i\vec u\in A^{+}_{\mathrm{tr}}$ acts by
$$
x\longmapsto g_\theta xg_\theta^{*},\qquad
g_\theta=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,\qquad N(g_\theta)=1.
$$
It is not an element of $\mathfrak{u}(2)$ and its orbit is a hyperbola.

## Boundary

No state, positive cone, Gibbs state or entropy is constructed. Compactness of $A^{-}$ makes an internal thermal circle impossible to obtain from $A^{-}$ alone: an internal flow is periodic in real time but carries no state and no KMS condition. The thermal circle of the informational sector is a circle of the positive-cone theory on $A^{+}$, not a by-product of the compactness of $A^{-}$.

## Further Reading

- Mathematics source: [The Internal Lie Algebra of the Material Sector Is Compact](../articles_maths/the-internal-lie-algebra-of-the-material-sector-is-compact.html).
- [The Congruence Group and Its Four Parameter Classes](the-congruence-group-and-its-four-parameter-classes.html).
- [The Absence of a Thermal Circle: Signature and Positive Cone](the-absence-of-a-thermal-circle-signature-and-positive-cone.html).
