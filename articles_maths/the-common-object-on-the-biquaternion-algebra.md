# __The Common Object on the Biquaternion Algebra: Space, Star, Forms, Trace and Cone__

## Introduction

This is the biquaternion instance of the Part V Foundations articles [The Space and the Adjoint Involution](the-space-and-the-adjoint-involution.html), [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html) and [The Standing Hypotheses](the-standing-hypotheses.html). The general definitions stay in Part V; this article verifies them on
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C),
\qquad
{}^{*}=\overline{{}^{\natural}},
$$
with explicit bases, Gram matrices and signatures. The sources in the Biquaternions Algebra category are the subspace, conjugation and form articles linked in the source table below. The article adds no new structure.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the Hermitian and anti-Hermitian subspaces | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four conjugations and their sign patterns | [The Four Conjugations](the-four-conjugations.html) |
| the four products and their halves | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the four algebraic norms | [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html) |
| the basis and the matrix model | [The Peirce Basis at the Direction $\vec e_z$ and the Pauli Matrix Representation](the-peirce-basis-at-the-direction-ez-and-the-pauli-matrix-representation.html) |
| the minimal left ideals | [The Minimal Left Ideals of the Biquaternion Algebra](the-minimal-left-ideals-of-the-biquaternion-algebra.html) |
| the quaternionic norm and its multiplicativity | [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |

## The Space and the Operator Algebra

Let $S=\mathbb C^2$ with the standard Hermitian form $h$. The adjoint involution on $\operatorname{End}(S)$ is the conjugate transpose $T\mapsto T^{\dagger}$. The biquaternion algebra is
$$
\mathbb B\cong\operatorname{End}(S)\cong M_2(\mathbb C).
$$
The dictionary between the space-first and algebra-first readings of [The Space and the Adjoint Involution](the-space-and-the-adjoint-involution.html) is the matrix model: the algebra-first involution ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ is the conjugate transpose on $M_2(\mathbb C)$.

The carrier is the minimal left ideal $S=\mathbb B\tilde\Pi_{\mathrm{id}}\cong\mathbb C^2$ at a primitive idempotent $\tilde\Pi_{\mathrm{id}}$. The Peirce coordinates at the direction $\vec e_z$ give the matrix units $(E_{11},E_{21},E_{12},E_{22})$ and the Pauli representation; the general theory is [Primitive Idempotents and Minimal Left Ideals](primitive-idempotents-and-minimal-left-ideals.html) and [The Peirce Carrier as an Algebra](the-peirce-carrier-as-an-algebra.html). In the matrix model at the primitive idempotent $Q_{\mathrm{id}}=E_{11}$ the Peirce carrier is $\mathbb C E_{11}\oplus\mathbb C E_{21}$, a nonunital algebra $\mathcal D$; it is not a $^*$-algebra with the inherited involution, because the adjoint of $E_{21}$ is $E_{12}$. The positive cone and the trace live in $\mathbb B_\Psi$ and in $\mathbb B$, not in $\mathcal D$.

## The Star and the Sectors

Write the real coordinates of an element as
$$
\tilde Q=q_te_t+q'_t ie_t+\vec q+i\vec q',
\qquad q_t,q'_t\in\mathbb R,\quad \vec q,\vec q'\in\mathbb R^3.
$$
On the four real blocks $A_1=\mathbb Re_t$, $A_2=i\mathbb Re_t$, $B_1=\mathbb R^3$, $B_2=i\mathbb R^3$ the star acts by
$$
{}^{*}:(q_t,q'_t,\vec q,\vec q')\mapsto(q_t,-q'_t,-\vec q,\vec q').
$$
Hence
$$
\mathbb B_\Psi=A_1\oplus B_2=\{q_te_t+i\vec q'\},\qquad
\mathbb B_\Phi=A_2\oplus B_1=\{iq'_te_t+\vec q\},
$$
with real bases $(e_t,i\vec e_x,i\vec e_y,i\vec e_z)$ and $(ie_t,\vec e_x,\vec e_y,\vec e_z)$. Both have dimension four, $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$, and ${}^{*}=+\mathrm{id}$ on $\mathbb B_\Psi$ and $-\mathrm{id}$ on $\mathbb B_\Phi$:
$$
\tilde Q=\underbrace{\tfrac12(\tilde Q+\tilde Q^{*})}_{\in\mathbb B_\Psi}
+\underbrace{\tfrac12(\tilde Q-\tilde Q^{*})}_{\in\mathbb B_\Phi}.
$$
The sectors are the fixed and anti-fixed spaces of ${}^{*}$; the other two non-identity involutions of the Klein group $\{\mathrm{id},{}^{\natural},\bar{\cdot},{}^{*}\}$ give the quaternion and the real splittings. Their intersections with the six remarkable subspaces are in [Relations Between the Subspaces of the Biquaternion Algebra](relations-between-the-subspaces-of-the-biquaternion-algebra.html).

## The Four Forms

The four forms are:

- $H$, positive definite: in coordinates $H(\tilde Q)=q_t^2+q'_t{}^2+|\vec q|^2+|\vec q'|^2$;
- $N$, the non-degenerate quaternionic norm, complex-valued: in coordinates $N(\tilde Q)=\bigl(q_t^2+|\vec q|^2-q'_t{}^2-|\vec q'|^2\bigr)+2i\bigl(q_tq'_t+\vec q\cdot\vec q'\bigr)$; its restrictions to the two sectors are real;
- $P(x,y)=\tau_{0}(xy)$ with $\tau_{0}=\mathrm{Sc}$ the cyclic functional normalised at the identity, $\tau_{0}(e_t)=1$; the canonical trace is $\tau=2\,\mathrm{Sc}=2\tau_{0}$, so $P=\tfrac12\tau(xy)$ and the table below is written with $\tau_{0}$;
- $\mathrm{Kr}(x,y)=H(J_0x,y)$ with the fundamental symmetry $J_0={}^{\natural}$.

On the two sector bases the four forms restrict as follows. The basis of $\mathbb B_\Psi$ is $(e_t,i\vec e_x,i\vec e_y,i\vec e_z)$; the basis of $\mathbb B_\Phi$ is $(ie_t,\vec e_x,\vec e_y,\vec e_z)$.

| form | Gram matrix on $\mathbb B_\Psi$ | inertia | Gram matrix on $\mathbb B_\Phi$ | inertia | whole algebra (realified) |
|---|---|---|---|---|---|
| $H$ | $\mathrm{diag}(1,1,1,1)$ | $(4,0)$ | $\mathrm{diag}(1,1,1,1)$ | $(4,0)$ | $(8,0)$ |
| $P$ | $\mathrm{diag}(1,1,1,1)$ | $(4,0)$ | $\mathrm{diag}(-1,-1,-1,-1)$ | $(0,4)$ | $(4,4)$ |
| $N$ | $\mathrm{diag}(1,-1,-1,-1)$ | $(1,3)$ | $\mathrm{diag}(-1,1,1,1)$ | $(3,1)$ | $(4,4)$ |
| $\mathrm{Kr}$ | $\mathrm{diag}(1,-1,-1,-1)$ | $(1,3)$ | $\mathrm{diag}(1,-1,-1,-1)$ | $(1,3)$ | $(2,6)$ |

The restriction table is
$$
\begin{array}{c|cc}
 & \mathbb B_\Psi & \mathbb B_\Phi\\ \hline
P & H & -H\\
N & \mathrm{Kr} & -\mathrm{Kr}
\end{array}
$$
that is $P=H$, $N=\mathrm{Kr}$ on $\mathbb B_\Psi$ and $P=-H$, $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$. The signs are the two sign patterns of the star on the blocks: $P$ is $\tau_{0}(xy)=\mathrm{Sc}(xy)=\tfrac12\tau(xy)$, whose restriction is half of the Frobenius form $\operatorname{tr}(xy)=\tau(xy)$ on the Hermitian sector and its negative on the anti-Hermitian sector; $N$ and $\mathrm{Kr}$ are quadratic in the complex slot and differ by the fundamental symmetry $J_0={}^{\natural}$.

With $\operatorname{Re}N$ the real part of the complex-valued norm, the identities
$$
H(\tilde Q)+\operatorname{Re}N(\tilde Q)=2\bigl(q_t^2+|\vec q|^2\bigr),\qquad
H(\tilde Q)-\operatorname{Re}N(\tilde Q)=2\bigl(q'_t{}^2+|\vec q'|^2\bigr)
$$
hold on the whole algebra. On $\mathbb B_\Psi$ and $\mathbb B_\Phi$, where $N$ is real and $\operatorname{Re}N=N$, they reduce to $H+N=2q_t^2$, $H-N=2|\vec q'|^2$ on $\mathbb B_\Psi$ and to $H+N=2|\vec q|^2$, $H-N=2q'_t{}^2$ on $\mathbb B_\Phi$. The norm $N$ is multiplicative, $N(\tilde Q\tilde R)=N(\tilde Q)N(\tilde R)$. The form $H$ is definite but not multiplicative:
$$
(1+ie_x)(1-ie_x)=0,\qquad H(1+ie_x)=H(1-ie_x)=2\ne H(0)=0.
$$
This is the zero-divisor pair of the biquaternion algebra; $H$ is the Euclidean form of the real coordinates, not an algebra norm. The algebra sources for the table are [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) and [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html).

## The Trace and the Positive Cone

The canonical trace is
$$
\tau=2\,\mathrm{Sc},\qquad \tau(\tilde Q)=2q_t.
$$
It is $\mathbb C$-linear, cyclic ($\tau(xy)=\tau(yx)$) and complex-valued on $\mathbb B$; it is real on $\mathbb B_\Psi$ because $q'_t$ and the vector blocks do not enter $\mathrm{Sc}$ on the Hermitian sector. Its values on the order unit and on a rank-one Hermitian idempotent are
$$
\tau(e_t)=2,\qquad \tau(\tilde\Pi_{\mathrm{id}})=1.
$$
In the matrix model it is the matrix trace, $\tau(T)=\operatorname{tr}T$ under $\mathbb B\cong M_2(\mathbb C)$.

The positive cone is
$$
C=\{\tilde Q\in\mathbb B_\Psi:\tilde Q\ge0\}
 =\{q_te_t+i\vec q':q_t\ge|\vec q'|\}.
$$
It is a pointed closed convex cone in $\mathbb B_\Psi$, with interior $\{q_t>|\vec q'|\}$, and $e_t$ is its order unit. Pointedness follows from the matrix model: $M_2(\mathbb C)$ is a finite-dimensional $\mathrm C^{*}$-algebra and is reduced, so the cone is pointed; this is the finite-dimensional case of the general condition in [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The state slice is
$$
\{\tilde\rho\in C:\tau(\tilde\rho)=1\}
 =\left\{\tfrac12(e_t+i\vec r\cdot\mathbf e):|\vec r|\le1\right\},
$$
the Bloch ball. The pure states are the boundary $|\vec r|=1$, the rank-one Hermitian idempotents; the maximally mixed state is $e_t/2$.

The material sector has no positive cone: $C\subseteq\mathbb B_\Psi$ and $\mathbb B_\Psi\cap\mathbb B_\Phi=\{0\}$. A material element $\tilde Q=iq'_te_t+\vec q$ has square $\tilde Q^2=-(q'_t{}^2+|\vec q|^2)e_t+2iq'_t\vec q\in\mathbb B_\Psi$ with scalar part $\le0$, so the only material element whose square lies in $C$ is $0$. The cone and the state theory are developed in [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html).

## The Six Standing Hypotheses

Following [The Standing Hypotheses](the-standing-hypotheses.html), a hypothesis is in force only when a statement names it; no implication among them is used. At $\mathbb B$:

| label | statement | verification at $\mathbb B$ | consequence |
|---|---|---|---|
| (H-iso) | $H(\sigma x,\sigma y)=H(x,y)$ | $\sigma={}^{*}$ is an isometry of the Euclidean form | $H$ is invariant under the star and under $J_0={}^{\natural}$ |
| (N-iso) | $N(\sigma x)=\overline{N(x)}$ | $N$ is real on the real form and $\overline{N}=N$; for $\sigma={}^{*}$, $N(x^{*})=\overline{N(x)}$ | $N$ maps the sectors to the real line with the sector sign |
| (N-mult) | $N(xy)=N(x)N(y)$ | determinant multiplicativity in $M_2(\mathbb C)$ | $N(\tilde Q^2)=N(\tilde Q)^2$; invertibility by $N\ne0$ on the N-regular strata |
| (H-compat) | $H(xy,z)=H(y,\sigma(x)z)$ | cyclicity of $\mathrm{Sc}$ and $\sigma(x)={x}^{*}$ | $H$ is invariant under the left action of the unitary group |
| (trace) | $\tau$ cyclic, real on $\mathbb B_\Psi$ | $\tau=2\,\mathrm{Sc}=2\tau_{0}$, $\tau(xy)=\tau(yx)$ | $P(x,y)=\tau_{0}(xy)=\tfrac12\tau(xy)$ is a symmetric bilinear form |
| (fs) | $J_0$ is a fundamental symmetry for $H$ | $J_0={}^{\natural}$, $J_0^2=\mathrm{id}$, $J_0$ is $H$-orthogonal | $\mathrm{Kr}(x,y)=H(J_0x,y)=H(x,J_0y)$ |

The verifications of (H-iso), (N-iso) and (H-compat) are immediate from the coordinate form of $H$ and $N$: $H$ is the sum of squares of the eight real coordinates and ${}^{*}$ only changes signs of $q'_t$ and $\vec q$; $N$ is complex-valued on $\mathbb B$, real on each sector, and satisfies $N(\tilde Q^{*})=\overline{N(\tilde Q)}$; cyclicity of $\mathrm{Sc}$ is the trace property of the regular representation. The fundamental symmetry $J_0={}^{\natural}$ acts by the quaternion conjugation on the vector blocks; the exact sign pattern is in [The Four Conjugations](the-four-conjugations.html), and the resulting form is the table's $\mathrm{Kr}$.

## Real and Complex Types

$\mathbb B$ is a finite-dimensional unital complex $\mathrm C^{*}$-algebra with the conjugate transpose; it is simple and is isomorphic to $M_2(\mathbb C)$. The real form $M_2(\mathbb R)$ is the split-quaternion algebra $\mathbb H_{\mathrm{spl}}$ with the positive involution (the transpose); its Hermitian sector $\mathrm{Sym}_2(\mathbb R)$ has real dimension $3$. The quaternion algebra $\mathbb H$ with quaternion conjugation has Hermitian sector $\mathbb R$ of dimension $1$ and is a division algebra. The complexifications satisfy
$$
\mathbb H\otimes_{\mathbb R}\mathbb C\cong M_2(\mathbb C)\cong\mathbb H_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb C\cong\mathbb B.
$$
The sector identification is
$$
\mathbb B_\Psi=\mathbb H^{+}\oplus i\mathbb H^{-}=\mathbb R\oplus i\operatorname{Im}\mathbb H\cong\mathrm{Herm}_2(\mathbb C),
$$
so the scalar part of $\mathbb H$ becomes the trace direction and the three imaginary quaternion directions become the three Bloch directions. The classification and the comparison are [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html) and [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html).

## Limits

The article is algebraic. It defines the space, the star, the sectors, the four forms, the trace and the cone, and it verifies the six standing hypotheses. It does not define a state, a channel, an entropy or a protocol (those are in the Informational series), and it does not develop the material sector's strata (that is the Material series). The forms are quadratic forms on a real vector space; the trace is a linear functional; the positive cone is the algebraic cone in $\mathbb B_\Psi$. No physical model, metric signature, time or probability interpretation is used beyond the algebraic names.

## Summary

On $\mathbb B=M_2(\mathbb C)$ the star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ cuts the algebra into $\mathbb B_\Psi=\{q_te_t+i\vec q'\}$ and $\mathbb B_\Phi=\{iq'_te_t+\vec q\}$, each of real dimension four. The four forms $H,P,N,\mathrm{Kr}$ have the Gram matrices and inertias of the table: $H$ is positive definite on both sectors and on the whole algebra; $P$ is positive on $\mathbb B_\Psi$ and negative on $\mathbb B_\Phi$; $N$ has inertia $(1,3)$ on $\mathbb B_\Psi$ and $(3,1)$ on $\mathbb B_\Phi$; $\mathrm{Kr}$ has $(1,3)$ on both. The trace $\tau=2\,\mathrm{Sc}$ is cyclic, real on $\mathbb B_\Psi$, with $\tau(e_t)=2$ and $\tau(\tilde\Pi_{\mathrm{id}})=1$. The positive cone $C=\{q_t\ge|\vec q'|\}$ lies in $\mathbb B_\Psi$, is pointed with order unit $e_t$, and has the Bloch ball as its trace-one slice. The six standing hypotheses hold at $\mathbb B$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Psi,\mathbb B_\Phi$ | the fixed and anti-fixed sectors of ${}^{*}$ |
| $(e_t,i\vec e_x,i\vec e_y,i\vec e_z)$ | real basis of $\mathbb B_\Psi$ |
| $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ | real basis of $\mathbb B_\Phi$ |
| $H$ | positive definite Euclidean form |
| $N$ | quaternionic norm, complex-valued on $\mathbb B$, $N(\tilde Q)=\bigl(q_t^2+|\vec q|^2-q'_t{}^2-|\vec q'|^2\bigr)+2i\bigl(q_tq'_t+\vec q\cdot\vec q'\bigr)$ |
| $P(x,y)=\tau_{0}(xy)$ | companion form of the trace, $\tau_{0}=\mathrm{Sc}$ normalised at the identity, $\tau_{0}=\tfrac12\tau$ |
| $\mathrm{Kr}(x,y)=H(J_0x,y)$ | companion form of the fundamental symmetry |
| $\tau=2\,\mathrm{Sc}$ | canonical trace |
| $C$ | positive cone $\{q_te_t+i\vec q':q_t\ge|\vec q'|\}$ |
| $J_0={}^{\natural}$ | quaternion conjugation, fundamental symmetry |

## Further Reading

- [The Space and the Adjoint Involution](the-space-and-the-adjoint-involution.html). The Part V space-first definition.
- [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html). The Part V forms, trace and cone.
- [The Standing Hypotheses](the-standing-hypotheses.html). The six hypotheses stated once.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The algebra source for the sectors.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The algebra source for the four forms.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The norms and their values.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The general cone and its pointedness.
- [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html). The real-type comparison.
