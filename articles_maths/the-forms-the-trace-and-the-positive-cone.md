# __The Forms, the Trace and the Positive Cone__

## Introduction

On an algebra with an involution $(A,\sigma)$ the common setting carries two quadratic forms, a non-degenerate form $N$ and a positive definite form $H$, and two companions that exist only when additional structure is present: the form $P(x,y)=\tau(xy)$ of a cyclic linear functional $\tau$, and the form $\mathrm{Kr}(x,y)=H(J_0x,y)$ of a fundamental symmetry $J_0$. This article states these objects, the trace and the positive cone
$$
C_+=\Bigl\{\sum_i a_i\sigma(a_i):a_i\in A\Bigr\}\subseteq A^{+},
$$
with its order unit $1$. It states pointedness under the hypothesis (fs) and records where it fails. The comparison of the restrictions $N^{\pm}$, $H^{\pm}$ and the collapse signs on the two sectors is [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html); the positive cone of the informational sector is [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html); the positivity of a general involutive algebra is [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html).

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

*Proof.* Each summand $a\sigma(a)$ is fixed by $\sigma$. Conversely, for $u\sigma(u)=1$ one has $u a\sigma(u)=\sum_i (ua_i)(ua_i)^{\sigma}$. Convexity and closure under addition are immediate. $\square$

**The order unit.** The identity $1=1\cdot\sigma(1)$ lies in $C_+$, and $1$ is an order unit for the preorder $x\le y\iff y-x\in C_+$ when the cone is proper.

**Relation to the trace and the states.** Under (trace) and (fs) the cone is the positive cone of the finite-dimensional $\mathrm{C}^{*}$-algebra: $C_+=\{a\in A^{+}:\operatorname{spec}(a)\subseteq[0,\infty)\}$. A state is a linear functional positive on $C_+$ and normalised on $1$; in the matrix instances it is $\rho\mapsto\tau(\rho\,\cdot)$ with $\rho\in C_+$, $\tau(\rho)=1$. The cone of $A^+$, the states built on it, and the entropy are Informational Theory; this category states only the cone and its algebra.

**Pointedness.** Pointedness, $C_+\cap(-C_+)=\{0\}$, is not a consequence of the definition in a general $*$-algebra: it requires the hypothesis (fs) (a finite-dimensional semisimple complex $*$-algebra with a positive involution), or reducedness as a standing hypothesis. The failure of reducedness is witnessed by
$$
A=\mathbb C[x]/(x^2),\qquad x^{*}=x,
$$
where $x^{*}x=x^{2}=0$ with $x\ne0$: the cone does not separate the non-zero nilpotent from $0$, and the state theory is not available. The decomposition $A=A^{+}\oplus A^{-}$ still holds in this example. The article states pointedness under (fs) and does not present it as automatic.

**The image of the squaring map.** For $x\in A^{-}$ one has $x^{*}=-x$, so $x^{*}x=-x^{2}\in C_+$ and
$$
x^{2}=-x^{*}x\in -C_+;
$$
the squaring map $S:A^{-}\to A^{+}$, $S(x)=x^{2}$, has image in $-C_+$. Its fibres and critical set are [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html); the cone of the informational sector is [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html).

## The Real and Complex Types

In the complex case the scalar $i$ exchanges the sectors, $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$, and the invariance of the forms under conjugation gives the conjugate-linear statements: $N(ix)=-N(x)$ for a complex-valued form with the matching conjugation. In the real case the exchange is available only after complexification, or through an internal central element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$; the central exchange is [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). For the forms on the real-type algebras $M_n(\mathbb R)$ and $M_n(\mathbb H)$ the associated real forms are [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html).

## Delegation and Boundaries

- The restrictions, their inertias, the collapse signs and the norms are The Two Sectors: [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html), [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html).
- The cone of an involutive algebra is Part III: [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html); the $JB^{*}$-case is [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html).
- The positive definite and complete form is Part II: [Hilbert Algebras](hilbert-algebras.html).
- No state, channel, measurement, entropy, probability or physics is defined here; the states are Informational Theory.

## Summary

On an algebra with involution $(A,\sigma)$ the common setting carries a non-degenerate quadratic form $N$ and a positive definite quadratic form $H$, with restrictions $N^{\pm}$, $H^{\pm}$ to the sectors; under (trace) a cyclic functional $\tau$ with companion form $P(x,y)=\tau(xy)$; under (fs) a fundamental symmetry $J_0$ with companion form $\mathrm{Kr}(x,y)=H(J_0x,y)$. The positive cone is $C_+=\{\sum_i a_i\sigma(a_i)\}\subseteq A^{+}$, convex, stable under congruences and unitary similarities, with order unit $1$. Pointedness requires (fs) or reducedness; the non-reduced algebra $\mathbb C[x]/(x^2)$ with $x^{*}=x$ is the witness that it is not automatic. For $x\in A^{-}$, $x^{2}=-x^{*}x\in -C_+$.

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
