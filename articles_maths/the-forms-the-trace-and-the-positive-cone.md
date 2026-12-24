# __The Forms, the Trace and the Positive Cone__

## Introduction

On an algebra with an involution $(A,\sigma)$ the common setting carries two quadratic forms, a non-degenerate form $N$ and a positive definite form $H$, and two companions that exist only when additional structure is present: the form $P(x,y)=\tau(xy)$ of a cyclic linear functional $\tau$, and the form $\mathrm{Kr}(x,y)=H(J_0x,y)$ of a fundamental symmetry $J_0$. This article states these objects, the trace and the positive cone
$$
C_+=\Bigl\{\sum_i a_i\sigma(a_i):a_i\in A\Bigr\}\subseteq A^{+},
$$
with its order unit $1$. It states pointedness in the finite-dimensional semisimple case and records where it fails. The comparison of the restrictions $N^{\pm}$, $H^{\pm}$ and the collapse signs on the two sectors is [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html); the positive cone of the informational sector is [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html); the positivity of a general involutive algebra is [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html).

**Conventions.** $(A,\sigma)$ is an algebra over a field $k$ of characteristic not two, with an involution $\sigma$; $A^{\pm}$ are its sectors. $N$ is a non-degenerate quadratic form on $A$ and $H$ is a positive definite quadratic form on $A$; the polar form of a quadratic form $q$ is $b_q(x,y)=\tfrac12(q(x+y)-q(x)-q(y))$. The restrictions to $A^{\pm}$ are $N^{\pm}$ and $H^{\pm}$. The hypotheses (N-mult), (trace), (fs) are the standing hypotheses of [The Standing Hypotheses](the-standing-hypotheses.html) and are used only where named.

## The Two Forms

**The form $N$.** $N:A\to k$ is a quadratic form with non-degenerate polar form $b_N$. In the real case $N$ is real-valued; in a complex-valued instance $N$ is complex-valued and the matching condition of (N-iso) is $N(\sigma x)=\overline{N(x)}$. Under the hypothesis (N-mult) $N$ is multiplicative, $N(xy)=N(x)N(y)$: it is an algebra norm. The general theory assumes $N$ non-degenerate only; multiplicativity is named where a statement uses it, for instance in the norm identity $N(x^{2})=N(x)^{2}$ of the squaring map.

**The form $H$.** $H:A\to k$ is a positive definite quadratic form: $H(x)>0$ for $x\ne0$ in the real case, and $H$ Hermitian positive in the complex case. Under (H-iso) the involution is an isometry of $H$, $H(\sigma x,\sigma y)=H(x,y)$, and the sectors are orthogonal for $b_H$; the orthogonality is [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html).

**The restrictions.** The restrictions $N^{\pm}=N|_{A^{\pm}}$ and $H^{\pm}=H|_{A^{\pm}}$ are quadratic forms on the sectors. $H^{\pm}$ is positive definite. $N^{\pm}$ is non-degenerate when (N-iso) holds and $N$ is real-valued; without the invariance the radical of $N^{\pm}$ can be non-zero even when $N$ is non-degenerate on $A$. The inertias and signatures of the restrictions are [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html).

## The Trace and the Companions

**The trace $\tau$.** Under the hypothesis (trace) a linear functional $\tau:A\to\mathbb R$ is cyclic,
$$
\tau(xy)=\tau(yx)\qquad (x,y\in A),
$$
with a normalisation such as $\tau(1)=1$ imposed only where a statement uses it; in a complex-valued instance $\tau$ is read through its real and imaginary parts. Its companion form is
$$
P(x,y)=\tau(xy).
$$
$P$ is symmetric by cyclicity. On a finite-dimensional algebra with $N$ multiplicative the trace of the regular representation is cyclic; in the quadratic instances the cyclic functional agrees with the linear coefficient of the reduced polynomial up to normalisation: on $\mathbb H$ and the split quaternions $\tau(x)=\operatorname{tr}(x)$ with $\tau(1)=2$, and on the biquaternion algebra $\tau(x)=2\,\mathrm{Sc}(x)$ with $\tau(e_t)=2$, while the cyclic functional of $P$ normalised at the identity is $\mathrm{Sc}$.

**The fundamental symmetry and $\mathrm{Kr}$.** Under the hypothesis (fs) a linear map $J_0\in\operatorname{End}(A)$ satisfies $J_0^{2}=\mathrm{id}$ and $H(J_0x,y)=H(x,J_0y)$; its companion form is
$$
\mathrm{Kr}_{J_0}(x,y)=H(J_0x,y).
$$
The companions $P$ and $\mathrm{Kr}$ exist only when the additional structure (a cyclic trace, a fundamental symmetry) is present; the general theory writes $(N,H)$ alone. The collapse signs on a sector, $P=\pm H$ and $\mathrm{Kr}=\pm N$, and the conditions under which they hold are [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html).

## The Positive Cone

**Definition.** The **positive cone** of $(A,\sigma)$ is
$$
C_+=\Bigl\{\sum_i a_i\sigma(a_i):a_i\in A\Bigr\}.
$$

**Proposition (elementary properties).** $C_+$ is a convex cone in $A^{+}$: it contains $0$, is closed under addition and under multiplication by positive scalars. It is stable under every congruence $a\mapsto g a\sigma(g)$ for invertible $g$ and every unitary similarity $a\mapsto u a\sigma(u)$ for $u\sigma(u)=1$.

*Proof.* Each summand $a\sigma(a)$ is fixed by $\sigma$, since $\sigma(a\sigma(a))=\sigma(\sigma(a))\sigma(a)=a\sigma(a)$; hence $C_+\subseteq A^{+}$. For any $g\in A$ and any generator $a\sigma(a)$,
$$
g\bigl(a\sigma(a)\bigr)\sigma(g)=(ga)\bigl(\sigma(a)\sigma(g)\bigr)=(ga)\sigma(ga),
$$
so a congruence maps $C_+$ into $C_+$; the inverse congruence is $C_{g^{-1}}$, so equality holds. Unitary similarity is the special case $u\sigma(u)=1$. Convexity and closure under addition are immediate from the definition. $\square$

**The order unit.** When $A$ is unital, the identity $1=1\cdot\sigma(1)$ lies in $C_+$. It is an order unit for the preorder $x\le y\iff y-x\in C_+$ when the cone is Archimedean and generating in $A^{+}$, in particular in a finite-dimensional semisimple complex $*$-algebra with a positive involution; properness of the cone alone does not imply this.

*Proof.* In each matrix block, the spectral theorem writes $h\in A^{+}$ as $h=\sum_k\lambda_ke_k$ with $e_k\ge0$ and real $\lambda_k$. For $\lambda=\max_k|\lambda_k|$ one has $\lambda1\pm h=\sum_k(\lambda\pm\lambda_k)e_k\in C_+$, hence $-\lambda1\le h\le\lambda1$. $\square$

**Relation to the trace and the states.** In a finite-dimensional semisimple complex $*$-algebra with a positive involution, the cone is the positive cone of the $\mathrm{C}^{*}$-algebra: $C_+=\{a\in A^{+}:\operatorname{spec}(a)\subseteq[0,\infty)\}$. A state is a linear functional positive on $C_+$ and normalised on $1$; in the matrix instances it is $\rho\mapsto\tau(\rho\,\cdot)$ with $\rho\in C_+$, $\tau(\rho)=1$. The cone of $A^+$, the states built on it, and the entropy are Informational Theory; this category states only the cone and its algebra.

*Proof.* In a finite-dimensional semisimple complex $*$-algebra the Wedderburn–Artin blocks are matrix algebras with conjugate-transpose involution. In each block $a^{*}a$ is positive semidefinite, so $C_+$ is contained in the spectral positive cone; conversely a positive semidefinite Hermitian matrix is the square of its positive square root, hence lies in $C_+$. Thus $C_+=\{a\in A^{+}:\operatorname{spec}(a)\subseteq[0,\infty)\}$. A positive linear functional $\omega$ with $\omega(1)=1$ is represented by $\rho\in C_+$ through $\omega(a)=\tau(\rho a)$ by the Riesz representation for the trace inner product; positivity gives $\rho\ge0$ and $\omega(1)=\tau(\rho)=1$. $\square$

**Pointedness.** Pointedness, $C_+\cap(-C_+)=\{0\}$, is not a consequence of the definition in a general $*$-algebra: it holds in a finite-dimensional semisimple complex $*$-algebra with a positive involution, and it follows from reducedness under the positivity hypotheses of [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). Reducedness is sufficient but not necessary for pointedness. The split-quaternion algebra $M_2(\mathbb R)$ with the symplectic involution has $C_+=\mathbb R I$, which is not pointed, and it is not reduced. The nilpotent algebra
$$
A=\mathbb C[x]/(x^2),\qquad x^{*}=x,
$$
where $x^{*}x=x^{2}=0$ with $x\ne0$, is also not reduced, but here $C_+=\{p+qx:p>0,\ q\in\mathbb R\}\cup\{0\}$ is pointed although not closed; the state theory is not available. The decomposition $A=A^{+}\oplus A^{-}$ still holds in this example. The article does not present pointedness as automatic.

*Proof.* In a finite-dimensional semisimple complex $*$-algebra, $C_+$ is blockwise the positive semidefinite cone. If $X$ and $-X$ are both positive semidefinite, every eigenvalue of $X$ is both non-negative and non-positive, hence $X=0$; this proves pointedness. For the split-quaternion case let $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ and $\sigma(X)=JX^{\mathsf T}J^{-1}$. Writing $X=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ gives $\sigma(X)=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$, so $A^{+}=\mathbb R I$. Moreover $X\sigma(X)=\det(X)I$; since the determinant takes all real values, $C_+=\mathbb R I$, which contains $I$ and $-I$ and is not pointed. Also $E_{11}\ne0$ satisfies $E_{11}\sigma(E_{11})=E_{11}E_{22}=0$, so the algebra is not reduced. For $A=\mathbb C[x]/(x^2)$ with $x^{*}=x$, a general element $p+qx$ satisfies $(p+qx)(p+qx)^{*}=|p|^{2}+2\operatorname{Re}(p\bar q)x$, which gives precisely $C_+=\{p+qx:p>0,\ q\in\mathbb R\}\cup\{0\}$ in real scalar coordinates; if both $p+qx$ and $-p-qx$ lie in $C_+$ then $p=0$ and then $q=0$, so the cone is pointed, while $(1/n)+x\in C_+$ converges to $x\notin C_+$, so the cone is not closed. $\square$

**The image of the squaring map.** For $x\in A^{-}$ one has $x^{*}=-x$, so $x^{*}x=-x^{2}\in C_+$ and
$$
x^{2}=-x^{*}x\in -C_+;
$$
the squaring map $S:A^{-}\to A^{+}$, $S(x)=x^{2}$, has image in $-C_+$. Its fibres and critical set are [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html); the cone of the informational sector is [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html).

## The Real and Complex Types

In the complex case the scalar $i$ exchanges the sectors, $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$, and the invariance of the forms under conjugation gives the conjugate-linear statements: $N(ix)=-N(x)$ for a complex-valued form with the matching conjugation. In the real case the exchange is available only after complexification, or through an internal central element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$; the central exchange is [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). For the forms on the real-type algebras $M_n(\mathbb R)$ and $M_n(\mathbb H)$ the associated real forms are [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html).

*Proof.* In the complex case $i\in k$ is central and $\sigma(i x)=\bar i\,\sigma(x)=-i\,\sigma(x)$, so multiplication by $i$ swaps the two sectors; applying it twice gives $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$. Since $N$ is a quadratic form over $k$, $N(ix)=i^{2}N(x)=-N(x)$. $\square$

## Delegation and Boundaries

- The restrictions, their inertias, the collapse signs and the norms are The Two Sectors: [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html), [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html).
- The cone of an involutive algebra is Part III: [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html); the $JB^{*}$-case is [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html).
- The positive definite and complete form is Part II: [Hilbert Algebras](hilbert-algebras.html).
- No state, channel, measurement, entropy, probability or physics is defined here; the states are Informational Theory.

## Summary

On an algebra with involution $(A,\sigma)$ the common setting carries a non-degenerate quadratic form $N$ and a positive definite quadratic form $H$, with restrictions $N^{\pm}$, $H^{\pm}$ to the sectors; under (trace) a cyclic functional $\tau$ with companion form $P(x,y)=\tau(xy)$; under (fs) a fundamental symmetry $J_0$ with companion form $\mathrm{Kr}(x,y)=H(J_0x,y)$. The positive cone is $C_+=\{\sum_i a_i\sigma(a_i)\}\subseteq A^{+}$, convex, stable under congruences and unitary similarities, with order unit $1$ in the unital case. Pointedness holds in the finite-dimensional semisimple complex $*$-algebra and follows from reducedness; the split-quaternion algebra is not pointed and not reduced, while $\mathbb C[x]/(x^2)$ with $x^{*}=x$ is not reduced and has a pointed but non-closed cone. For $x\in A^{-}$, $x^{2}=-x^{*}x\in -C_+$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $N,H$ | non-degenerate and positive definite quadratic forms on $A$ |
| $N^{\pm},H^{\pm}$ | restrictions of $N$ and $H$ to the sectors |
| $b_q$ | polar form $b_q(x,y)=\tfrac12(q(x+y)-q(x)-q(y))$ |
| $\tau,P$ | cyclic functional and the companion form $P(x,y)=\tau(xy)$ |
| $J_0,\mathrm{Kr}$ | fundamental symmetry and the companion form $\mathrm{Kr}(x,y)=H(J_0x,y)$ |
| $C_+$ | positive cone $\{\sum_i a_i\sigma(a_i)\}$ |
| $1$ | order unit |

## Further Reading

- [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The lead of the category.
- [The Standing Hypotheses](the-standing-hypotheses.html). (N-mult), (trace), (fs) stated once.
- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). Positivity in a general involutive algebra.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The cone of $A^{+}$.
- [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html). The restrictions and the companions on each sector.
- [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html). The inertias of $N^{\pm}$ and the positive definiteness of $H^{\pm}$.
- [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html). The image in $-C_+$.
- [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html). The Jordan algebra structure of $A^{+}$.
- [Hilbert Algebras](hilbert-algebras.html). The positive definite and complete case.
